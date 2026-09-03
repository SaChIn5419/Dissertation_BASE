suppressPackageStartupMessages({library(quantreg); library(data.table)})
source("scripts/R/kernel_qvar_engine.R")
# Override kernel_qvar_window is already generic K, so reuse but via rolling engine for W=250
# For bloc5 we use rolling QVAR (window 250 step5) via kernel_qvar with bandwidth large? Easier: use rolling via execute_dynamic equivalent in R
# Create simple rolling wrapper for bloc5
args <- commandArgs(trailingOnly=TRUE)
tau <- as.numeric(args[1]); out_prefix <- args[2]
df <- fread("data/processed/qvar_log_returns_bloc5.csv")
# df has no Date col? It has Date first col? Check
if("Date" %in% names(df)) df[, Date:=NULL]
num <- as.matrix(df); storage.mode(num) <- "double"
k <- ncol(num); cat("Bloc5",nrow(num),"x",k,"tau",tau,"\n")
# Rolling params: window 250 step5 - mimic MidasQvarEngine execute_dynamic_network_ext in R
# Adapt kernel_qvar to rolling by using uniform weights in kernel_qvar_window with bandwidth hack: set bandwidth huge so weights ~1
# Instead call kernel_qvar with bandwidth=1e6 to approximate rolling? Simpler: write rolling wrapper
rolling_qvar_window <- function(t_start, data, tau, horizon, window, lags, intercept){
  k <- ncol(data)
  # target_times for rolling: window w covers rows t_start+lags .. t_start+window-1 for Y, X uses t_start .. t_start+window-1- lags?
  # Use same build_design as kernel but uniform weights
  n_obs <- window - lags
  dw <- lags*k + as.integer(intercept)
  X <- matrix(0, n_obs, dw)
  for(r in 1:n_obs){
    s <- t_start + r -1 + lags # s is time index for Y row
    for(lag in 1:lags){
      base <- (lag-1)*k
      X[r, base + (1:k)] <- data[s - lag, ]
    }
    if(intercept) X[r, dw] <- 1
  }
  Y <- data[(t_start+lags):(t_start+window-1), , drop=FALSE] # Y rows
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
  # gfevd same as kernel_qvar_window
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
  list(tci=tci, conv=conv/k, ess=n_obs, gfevd=theta)
}
window<-250; step<-5; horizon<-20; lags<-1; intercept<-TRUE
starts <- seq(1, nrow(num)-window, by=step)
cat("Rolling bloc5 windows",length(starts),"\n")
res <- parallel::mclapply(starts, rolling_qvar_window, data=num, tau=tau, horizon=horizon, window=window, lags=lags, intercept=intercept, mc.cores=4, mc.preschedule=FALSE)
tci<-sapply(res,function(r) r$tci); conv<-sapply(res,function(r) r$conv); ess<-sapply(res,function(r) r$ess); gfevd<-lapply(res,function(r) r$gfevd)
# save
dfout <- data.frame(start=starts, tci=tci, conv=conv, ess=ess)
# need dates for start - use GB21 dates for alignment
dates <- fread("data/processed/qvar_log_returns_GB21.csv", select=1)[[1]] # first col Date? Actually GB21.csv has no Date? Use bloc5 Date
# bloc5 Date is from common_idx
dates_all <- fread("data/processed/qvar_log_returns_bloc5.csv", select=1)[[1]]
# but bloc5.csv has no Date? It has no Date header? Let's read with header
# Simpler: use index positions
dfout$start_date <- dates_all[dfout$start]
fwrite(dfout, paste0(out_prefix,"_bloc5_t",tau,"_h",horizon,".csv"))
# save fevd
k<-ncol(num); n<-length(gfevd); arr<-array(0,dim=c(n,k,k)); for(i in 1:n) arr[i,,]<-gfevd[[i]]
saveRDS(arr, paste0(out_prefix,"_bloc5_fevd_t",tau,"_h",horizon,".rds"))
cat("Wrote",paste0(out_prefix,"_bloc5_t",tau,"_h",horizon,".csv"),"mean TCI",mean(tci),"conv",mean(conv),"\n")
