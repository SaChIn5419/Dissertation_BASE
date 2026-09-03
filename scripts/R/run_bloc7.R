suppressPackageStartupMessages({library(quantreg); library(data.table)})
args <- commandArgs(trailingOnly=TRUE)
tau <- as.numeric(args[1]); out_prefix <- args[2]
df <- fread("data/processed/qvar_log_returns_bloc7.csv")
if("Date" %in% names(df)) df[, Date:=NULL]
num <- as.matrix(df); storage.mode(num) <- "double"
k <- ncol(num); cat("Bloc7",nrow(num),"x",k,"tau",tau,"\n")
rolling_qvar_window <- function(t_start, data, tau, horizon, window, lags, intercept){
  k <- ncol(data)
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
  list(tci=tci, conv=conv/k, ess=n_obs, gfevd=theta)
}
window<-250; step<-5; horizon<-20; lags<-1; intercept<-TRUE
starts <- seq(1, nrow(num)-window, by=step)
cat("Rolling bloc7 windows",length(starts),"\n")
res <- parallel::mclapply(starts, rolling_qvar_window, data=num, tau=tau, horizon=horizon, window=window, lags=lags, intercept=intercept, mc.cores=4, mc.preschedule=FALSE)
tci<-sapply(res,function(r) r$tci); conv<-sapply(res,function(r) r$conv); ess<-sapply(res,function(r) r$ess); gfevd<-lapply(res,function(r) r$gfevd)
dates_all <- fread("data/processed/qvar_log_returns_bloc7.csv", select=1)[[1]]
# actually bloc7.csv has no Date? It has Date first col? Check
if("Date" %in% names(fread("data/processed/qvar_log_returns_bloc7.csv", nrows=1))) {
  dates_all <- fread("data/processed/qvar_log_returns_bloc7.csv", select=1)[[1]]
} else {
  dates_all <- seq_along(starts)
}
dfout <- data.frame(start=starts, tci=tci, conv=conv, ess=ess)
# try to get dates from GB21
try({
  d <- fread("data/processed/qvar_log_returns_GB21.csv", select=1)[[1]]
  dfout$start_date <- d[dfout$start]
}, silent=TRUE)
fwrite(dfout, paste0(out_prefix,"_bloc7_t",tau,"_h",horizon,".csv"))
k<-ncol(num); n<-length(gfevd); arr<-array(0,dim=c(n,k,k)); for(i in 1:n) arr[i,,]<-gfevd[[i]]
saveRDS(arr, paste0(out_prefix,"_bloc7_fevd_t",tau,"_h",horizon,".rds"))
cat("Wrote",paste0(out_prefix,"_bloc7_t",tau,"_h",horizon,".csv"),"mean TCI",mean(tci),"conv",mean(conv),"\n")
