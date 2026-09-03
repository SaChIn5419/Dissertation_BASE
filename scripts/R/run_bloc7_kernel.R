suppressPackageStartupMessages({library(quantreg); library(data.table)})
source("scripts/R/kernel_qvar_engine.R")
args <- commandArgs(trailingOnly=TRUE)
tau <- as.numeric(args[1]); out_prefix <- args[2]; one_sided <- as.logical(args[3])
if(is.na(one_sided)) one_sided <- TRUE
df <- fread("data/processed/qvar_log_returns_bloc7.csv")
if("Date" %in% names(df)) df[, Date:=NULL]
num <- as.matrix(df); storage.mode(num) <- "double"
cat(sprintf("Bloc7 kernel %s tau %.2f h20 bw150 step5\n", ifelse(one_sided,"one-sided","two-sided"), tau))
res <- kernel_qvar_batched(num, tau=tau, horizon=20, bandwidth=150, lags=1, intercept=TRUE, step_size=5, cores=4, batch_size=50, out_prefix=out_prefix, one_sided=one_sided)
# save like run_kernel_batched
# need dates
dates_all <- fread("data/processed/qvar_log_returns_bloc7.csv", select=1)[[1]]
# actually bloc7.csv has Date first col? Check
if(!"Date" %in% names(fread("data/processed/qvar_log_returns_bloc7.csv", nrows=1))) dates_all <- seq_len(nrow(num))
target_times <- seq(1, nrow(num), by=5) # lags=1
# trim to n_win
tci <- res$tci; conv<-res$converged; ess<-res$ess; gfevd<-res$gfevd
n_win <- length(tci)
dates_win <- as.Date(dates_all)[target_times[1:n_win]]
dfout <- data.frame(start=target_times[1:n_win], start_date=dates_win, tci=tci, conv=conv, ess=ess)
# one-sided suffix
suf <- ifelse(one_sided, "_one", "_two")
fwrite(dfout, paste0(out_prefix,"_bloc7_kernel_t",tau,"_h20",suf,".csv"))
k<-ncol(num); n<-length(gfevd); arr<-array(0,dim=c(n,k,k)); for(i in 1:n) arr[i,,]<-gfevd[[i]]
saveRDS(arr, paste0(out_prefix,"_bloc7_kernel_fevd_t",tau,"_h20",suf,".rds"))
cat(sprintf("Wrote %s mean %.2f conv %.3f one_sided %s\n", paste0(out_prefix,"_bloc7_kernel_t",tau), mean(tci), mean(conv), one_sided))
