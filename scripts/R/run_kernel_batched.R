#!/usr/bin/env Rscript
# Batched runner tuned for 8GiB / i5-8250U (4C/8T). Uses Polars/DuckDB only if CSV missing.
suppressPackageStartupMessages({
  library(quantreg)
  library(data.table)
})
source("scripts/R/kernel_qvar_engine.R")

args <- commandArgs(trailingOnly = TRUE)
# usage: Rscript scripts/R/run_kernel_batched.R <tau> <step> <horizon> <bandwidth> <out_prefix> [cores] [batch_size]
if (length(args) < 5) stop("usage: run_kernel_batched.R <tau> <step> <horizon> <bandwidth> <out_prefix> [cores] [batch_size]")
tau <- as.numeric(args[1])
step_size <- as.integer(args[2])
horizon <- as.integer(args[3])
bandwidth <- as.integer(args[4])
out_prefix <- args[5]
cores <- if (length(args) >= 6) as.integer(args[6]) else 4L
batch_size <- if (length(args) >= 7) as.integer(args[7]) else 100L

# Prefer parquet via arrow if CSV not present, else fast fread. DuckDB fallback.
load_data <- function() {
  csv_path <- "data/processed/qvar_log_returns_ext2010.csv"
  pq_path <- "data/processed/qvar_log_returns_ext2010.parquet"
  if (file.exists(csv_path)) {
    df <- fread(csv_path)
    return(list(num = {m <- as.matrix(df[, -1, with=FALSE]); storage.mode(m) <- "double"; m}, dates = df[[1]]))
  }
  if (requireNamespace("arrow", quietly = TRUE) && file.exists(pq_path)) {
    df <- arrow::read_parquet(pq_path)
    dates <- df[[1]]; df[[1]] <- NULL
    m <- as.matrix(df); storage.mode(m) <- "double"
    return(list(num = m, dates = dates))
  }
  if (requireNamespace("duckdb", quietly = TRUE) && file.exists(pq_path)) {
    con <- duckdb::dbConnect(duckdb::duckdb())
    on.exit(duckdb::dbDisconnect(con, shutdown = TRUE), add = TRUE)
    df <- duckdb::dbGetQuery(con, paste0("SELECT * FROM read_parquet('", pq_path, "')"))
    dates <- df[[1]]; df[[1]] <- NULL
    m <- as.matrix(df); storage.mode(m) <- "double"
    return(list(num = m, dates = dates))
  }
  stop("No data found: need ", csv_path, " or ", pq_path)
}

dat <- load_data()
num <- dat$num; dates <- dat$dates
cat(sprintf("Data %d x %d | tau=%.3f step=%d h=%d bw=%d cores=%d batch=%d\n",
            nrow(num), ncol(num), tau, step_size, horizon, bandwidth, cores, batch_size))

t0 <- Sys.time()
res <- kernel_qvar_batched(num, tau = tau, horizon = horizon, bandwidth = bandwidth,
                           lags = 1, intercept = TRUE, step_size = step_size,
                           cores = cores, batch_size = batch_size, out_prefix = out_prefix)
elapsed_m <- as.numeric(difftime(Sys.time(), t0, units = "mins"))
cat(sprintf("Elapsed %.2f min | windows %d | converged %.4f | mean TCI %.2f\n",
            elapsed_m, length(res$tci), mean(res$converged), mean(res$tci)))

# write CSV
target_times <- res$target_times
window_df <- data.frame(
  start_time = dates[target_times],
  tci = res$tci,
  mean_converged = res$converged,
  ess = res$ess,
  lambda = res$lambda,
  eua_to_south = res$eua_to_south,
  eur_to_south = res$eur_to_south
)
csv_out <- paste0(out_prefix, "_results_t", tau, "_h", horizon, ".csv")
fwrite(window_df, csv_out)
cat("Wrote", csv_out, "\n")

# save FEVD tensor (compressed)
k <- ncol(num); n <- length(res$gfevd)
tensor <- array(0, dim = c(n, k, k))
for (i in seq_len(n)) tensor[i,,] <- res$gfevd[[i]]
rds_out <- paste0(out_prefix, "_fevd_t", tau, "_h", horizon, ".rds")
saveRDS(tensor, rds_out, compress = "gzip")
cat("Wrote", rds_out, sprintf("(%.1f MB)\n", file.info(rds_out)$size / 1e6))
cat(sprintf("Window0 TCI %.4f | last TCI %.4f\n", res$tci[1], res$tci[n]))
