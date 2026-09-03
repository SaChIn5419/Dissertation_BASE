#!/usr/bin/env Rscript
# Bloc7 bootstrap for tail-median spread, block=250, B=1000, step=50, W=250, K=7, br
suppressPackageStartupMessages({library(quantreg); library(data.table)})
args <- commandArgs(trailingOnly=TRUE)
B <- if(length(args)>=1) as.integer(args[1]) else 1000L
block <- if(length(args)>=2) as.integer(args[2]) else 250L
step <- if(length(args)>=3) as.integer(args[3]) else 50L
df <- fread("data/processed/qvar_log_returns_bloc7.csv")
# df has no Date? Actually bloc7.csv has Date first col? Check
if("Date" %in% names(df)) df[, Date:=NULL]
num <- as.matrix(df); storage.mode(num) <- "double"
n <- nrow(num); k <- ncol(num)
window <- 250; horizon<-20; lags<-1; intercept<-TRUE
# rolling function as in run_bloc7.R but returns mean TCI
rolling_mean_tci <- function(data, tau){
  starts <- seq(1, nrow(data)-window, by=step)
  # need data with same K
  res <- parallel::mclapply(starts, function(t_start){
    n_obs <- window - lags
    dw <- lags*k + as.integer(intercept)
    X <- matrix(0, n_obs, dw)
    for(r in 1:n_obs){
      s <- t_start + r -1 + lags
      for(lag in 1:lags){
        base <- (lag-1)*k
        X[r, base + (1:k)] <- data[s - lag, ]
      }
      if(intercept) X[r, dw] <- 1
    }
    Y <- data[(t_start+lags):(t_start+window-1), , drop=FALSE]
    phi <- matrix(0,k,k); resid <- matrix(0,n_obs,k); conv<-0
    for(i in 1:k){
      y <- Y[,i]
      fit <- rq(y ~ 0 + X, tau=tau, method="br")
      b <- coef(fit)
      phi[i,] <- b[1:k]
      resid[,i] <- y - X %*% b
      if(is.null(fit$ierr) || fit$ierr==0) conv<-conv+1
    }
    sigma <- crossprod(resid)/n_obs
    theta<-matrix(0,k,k); psi_list<-vector("list",horizon); psi_list[[1]]<-diag(k)
    if(horizon>1) for(h in 2:horizon) psi_list[[h]]<-psi_list[[h-1]] %*% phi
    psi_sigma<-lapply(psi_list,function(ps) ps %*% sigma)
    for(i in 1:k){
      den<-sum(sapply(1:horizon,function(h) sum(psi_sigma[[h]][i,]*psi_list[[h]][i,])))
      for(j in 1:k){
        num<-sum(sapply(1:horizon,function(h) psi_sigma[[h]][i,j]^2))
        if(sigma[j,j]>1e-10 && den>1e-10) theta[i,j] <- (1/sigma[j,j])*num/den
      }
    }
    rs<-rowSums(theta); ok<-rs>1e-10; theta[ok,]<-theta[ok,]/rs[ok]
    tci<-(sum(theta)-sum(diag(theta)))/k*100
    tci
  }, mc.cores=4, mc.preschedule=FALSE)
  mean(unlist(res))
}
set.seed(42)
# empirical
cat(sprintf("Empirical bloc7 K=7 W=250 step=%d\n",step))
obs05 <- rolling_mean_tci(num, 0.05)
obs50 <- rolling_mean_tci(num, 0.50)
emp_spread <- obs05 - obs50
cat(sprintf("obs t05 %.3f t50 %.3f spread %.3f\n",obs05,obs50,emp_spread))
# block bootstrap
n_blocks <- n %/% block
spreads <- numeric(B)
for(b in 1:B){
  starts <- sample(0:(n-block), n_blocks, replace=TRUE)
  idx <- unlist(lapply(starts, function(s) (s+1):(s+block)))
  if(length(idx) < n) idx <- c(idx, 1:(n-length(idx)))
  idx <- idx[1:n]
  boot_data <- num[idx, , drop=FALSE]
  m05 <- rolling_mean_tci(boot_data, 0.05)
  m50 <- rolling_mean_tci(boot_data, 0.50)
  spreads[b] <- m05 - m50
  if(b %% 50==0) cat(sprintf("%d/%d mean spread %.3f\n",b,B,mean(spreads[1:b])))
}
# save
fwrite(data.table(spread=spreads), "results/bootstrap_bloc7.csv")
pval <- mean(spreads <= 0)
ci <- quantile(spreads, c(0.025,0.975))
lines <- c(
  sprintf("BLOC7 CORRECTED BOOTSTRAP K=7 W=250 step=%d block=%d B=%d seed 42",step,block,B),
  sprintf("Empirical t05 %.3f t50 %.3f spread %.3f",obs05,obs50,emp_spread),
  sprintf("Bootstrap mean %.3f sd %.3f",mean(spreads), sd(spreads)),
  sprintf("95%% CI [%.3f, %.3f]",ci[1],ci[2]),
  sprintf("p-value (spread<=0) %.4f",pval),
  sprintf("Verdict %s", ifelse(pval<=0.05,"SIGNIFICANT","NOT SIGNIFICANT"))
)
writeLines(lines, "results/bootstrap_bloc7_summary.txt")
cat(paste(lines,collapse="\n"),"\n")
# plot
pdf("results/publication_bloc7/Fig_bootstrap_bloc7.pdf"); png("results/publication_bloc7/Fig_bootstrap_bloc7.png",width=900,height=600,res=150)
hist(spreads, breaks=20, col="#2E7D32", border="black", main="Bloc7 Bootstrap Spread (t05-t50) block 250", xlab="Spread (pp)")
abline(v=emp_spread, col="red", lty=2, lwd=2); abline(v=mean(spreads), col="blue", lty=3, lwd=2); abline(v=0, col="black", lwd=1.5)
legend("topright", legend=c(sprintf("Empirical %.2f",emp_spread), sprintf("Boot mean %.2f",mean(spreads)), "Zero"))
dev.off()
cat("Done bootstrap bloc7\n")
