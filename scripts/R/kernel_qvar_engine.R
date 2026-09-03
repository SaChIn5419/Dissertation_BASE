suppressPackageStartupMessages({
  library(quantreg)
  library(parallel)
})

kernel_qvar_window <- function(t, data, tau, horizon, bandwidth, lags, intercept,
                               weight_cache, max_dist, one_sided = FALSE) {
  total_days <- nrow(data)
  k <- ncol(data)
  if (one_sided) {
    s_start <- if (t >= 3 * bandwidth) t - 3 * bandwidth else lags
    s_end <- t
  } else {
    s_start <- if (t >= 3 * bandwidth) t - 3 * bandwidth else lags
    s_end <- min(total_days - 1, t + 3 * bandwidth)
  }

  active <- integer(0)
  weights <- numeric(0)
  for (s in s_start:s_end) {
    if (s >= lags) {
      dist <- if (one_sided) t - s else abs(s - t)
      wgt <- if (dist <= max_dist) weight_cache[dist + 1] else 0.0
      active <- c(active, s)
      weights <- c(weights, wgt)
    }
  }
  wsum <- sum(weights)
  weights <- if (wsum > 1e-10) weights / wsum else rep(1, length(weights))
  n_obs <- length(active)
  ess <- 1.0 / sum(weights^2)

  dw <- lags * k + as.integer(intercept)
  X <- matrix(0, nrow = n_obs, ncol = dw)
  for (r in seq_along(active)) {
    s <- active[r]
    for (lag in 1:lags) {
      base <- (lag - 1) * k
      X[r, base + (1:k)] <- data[s - lag + 1, ]
    }
    if (intercept) X[r, dw] <- 1.0
  }

  Y <- data[active + 1, , drop = FALSE]

  phi <- matrix(0, nrow = k, ncol = k)
  residuals <- matrix(0, nrow = n_obs, ncol = k)
  conv_count <- 0

  # hybrid: br fast for small n at tau=0.05, fn reliable for large n (t=350, n_obs~800) and for median where br hangs on small n
  use_br <- n_obs < 650 && abs(tau - 0.5) > 1e-9
  for (i in 1:k) {
    y <- Y[, i]
    rq_fit <- tryCatch(
      rq(y ~ 0 + X, tau = tau, weights = weights, method = if (use_br) "br" else "fn"),
      error = function(e) rq(y ~ 0 + X, tau = tau, weights = weights, method = "fn")
    )
    beta <- coef(rq_fit)
    phi[i, ] <- beta[1:k]
    residuals[, i] <- y - X %*% beta
    ierr <- if (!is.null(rq_fit$ierr)) rq_fit$ierr else 0
    if (ierr == 0) conv_count <- conv_count + 1
  }

  sigma <- crossprod(residuals, weights * residuals)

  theta <- matrix(0, nrow = k, ncol = k)
  psi_matrices <- vector("list", horizon)
  psi_matrices[[1]] <- diag(k)
  if (horizon > 1) {
    for (h in 2:horizon) {
      psi_matrices[[h]] <- psi_matrices[[h - 1]] %*% phi
    }
  }
  psi_sigma_list <- lapply(psi_matrices, function(ps) ps %*% sigma)

  for (i in 1:k) {
    den_sum <- 0.0
    for (h in 1:horizon) {
      den_sum <- den_sum + sum(psi_sigma_list[[h]][i, ] * psi_matrices[[h]][i, ])
    }
    for (j in 1:k) {
      num_sum <- 0.0
      for (h in 1:horizon) {
        num_sum <- num_sum + psi_sigma_list[[h]][i, j]^2
      }
      if (sigma[j, j] > 1e-10 && den_sum > 1e-10) {
        theta[i, j] <- (1.0 / sigma[j, j]) * num_sum / den_sum
      }
    }
  }

  row_sum <- rowSums(theta)
  ok <- row_sum > 1e-10
  theta[ok, ] <- theta[ok, ] / row_sum[ok]

  off_diag <- sum(theta) - sum(diag(theta))
  tci <- (off_diag / k) * 100.0

  list(tci = tci, converged = conv_count / k, ess = ess, gfevd = theta)
}

kernel_qvar <- function(data, tau = 0.05, horizon = 20, bandwidth = 150, lags = 1,
                         intercept = TRUE, step_size = 5, cores = 4,
                         target_start = NULL, target_end = NULL,
                         progress = TRUE, one_sided = FALSE) {
  total_days <- nrow(data)
  k <- ncol(data)
  target_times <- seq(from = lags, to = total_days, by = step_size)
  if (!is.null(target_start)) target_times <- target_times[target_times >= target_start & target_times <= target_end]
  max_dist <- 3 * bandwidth
  weight_cache <- exp(-(0:max_dist)^2 / (2 * bandwidth^2))

  n_win <- length(target_times)
  # laptop-tuned: cap at physical cores (4) to avoid 8-thread oversubscription + swap on 7.6 GiB
  phys <- max(1L, parallel::detectCores(logical = FALSE))
  cores <- max(1L, min(cores, phys, 4L))

  t0 <- Sys.time()
  results <- parallel::mclapply(target_times, kernel_qvar_window,
    data = data, tau = tau, horizon = horizon, bandwidth = bandwidth,
    lags = lags, intercept = intercept, weight_cache = weight_cache,
    max_dist = max_dist, one_sided = one_sided, mc.cores = cores, mc.preschedule = FALSE,
    mc.set.seed = FALSE)

  tci_vec <- vapply(results, function(r) r$tci, numeric(1))
  converged_vec <- vapply(results, function(r) r$converged, numeric(1))
  ess_vec <- vapply(results, function(r) r$ess, numeric(1))
  gfevd_list <- lapply(results, function(r) r$gfevd)

  list(tci = tci_vec, converged = converged_vec, ess = ess_vec, gfevd = gfevd_list,
       lambda = rep(0, n_win), eua_to_south = rep(0, n_win), eur_to_south = rep(0, n_win))
}

# Batched wrapper for 8 GiB laptops: process in chunks, incremental save, GC per batch
kernel_qvar_batched <- function(data, tau = 0.05, horizon = 20, bandwidth = 150, lags = 1,
                                intercept = TRUE, step_size = 5, cores = 4,
                                batch_size = 100L, out_prefix = NULL, one_sided = FALSE) {
  total_days <- nrow(data)
  target_times <- seq(from = lags, to = total_days, by = step_size)
  n_win <- length(target_times)
  phys <- max(1L, parallel::detectCores(logical = FALSE))
  cores <- max(1L, min(cores, phys, 4L))
  max_dist <- 3 * bandwidth
  weight_cache <- exp(-(0:max_dist)^2 / (2 * bandwidth^2))

  tci_all <- numeric(n_win)
  conv_all <- numeric(n_win)
  ess_all <- numeric(n_win)
  gfevd_all <- vector("list", n_win)

  n_batches <- ceiling(n_win / batch_size)
  t0 <- Sys.time()
  for (b in seq_len(n_batches)) {
    idx <- ((b - 1L) * batch_size + 1L):min(b * batch_size, n_win)
    times_b <- target_times[idx]
    cat(sprintf("[batch %d/%d] windows %d:%d (t=%d..%d) cores=%d\n",
                b, n_batches, idx[1], idx[length(idx)], times_b[1], times_b[length(times_b)], cores))
    flush.console()
    res_b <- parallel::mclapply(times_b, kernel_qvar_window,
      data = data, tau = tau, horizon = horizon, bandwidth = bandwidth,
      lags = lags, intercept = intercept, weight_cache = weight_cache,
      max_dist = max_dist, one_sided = one_sided, mc.cores = cores, mc.preschedule = FALSE, mc.set.seed = FALSE)
    for (k in seq_along(idx)) {
      j <- idx[k]
      tci_all[j] <- res_b[[k]]$tci
      conv_all[j] <- res_b[[k]]$converged
      ess_all[j] <- res_b[[k]]$ess
      gfevd_all[[j]] <- res_b[[k]]$gfevd
    }
    rm(res_b); gc(verbose = FALSE)
    elapsed <- as.numeric(difftime(Sys.time(), t0, units = "secs"))
    cat(sprintf("  -> done batch %d (%.1fs elapsed, %.1f win/s) mean TCI so far %.2f\n",
                b, elapsed, max(idx) / max(elapsed, 1), mean(tci_all[idx])))
    if (!is.null(out_prefix)) {
      # checkpoint after each batch
      chk_df <- data.frame(idx = idx, t = times_b, tci = tci_all[idx], converged = conv_all[idx], ess = ess_all[idx])
      saveRDS(list(tci = tci_all, converged = conv_all, ess = ess_all, gfevd = gfevd_all,
                   target_times = target_times), paste0(out_prefix, "_checkpoint_t", tau, ".rds"))
    }
  }
  list(tci = tci_all, converged = conv_all, ess = ess_all, gfevd = gfevd_all,
       lambda = rep(0, n_win), eua_to_south = rep(0, n_win), eur_to_south = rep(0, n_win),
       target_times = target_times)
}