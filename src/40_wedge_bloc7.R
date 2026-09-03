#!/usr/bin/env Rscript
# Wedge tests for bloc7 K=7: Policy->South, ICLN->South, XLE->South, Brent->South, EUA->South, plus post-2021 split
suppressPackageStartupMessages({library(quantreg); library(data.table)})
df<-fread("data/processed/qvar_log_returns_bloc7.csv")
# df columns: North,South,Brent,EUA,Policy,ICLN,XLE - need to map
if("Date" %in% names(df)) df[, Date:=NULL]
num<-as.matrix(df); storage.mode(num)<-"double"
# column order as built: North South Brent EUA Policy ICLN XLE
# verify
print(colnames(df))
k<-ncol(num); n<-nrow(num); window<-250; step<-5; horizon<-20; lags<-1; intercept<-TRUE
# For wedge we need full 776 windows step5 GFE VD per window then compute net
# Compute all windows once at tau 0.05/0.50? Wedge test uses tau 0.05 as per old wedge (EUA->South at t5)
# We'll compute at tau 0.05 and 0.50 for comparison, but wedge test is tau 0.05
taus<-c(0.05,0.50)
# Function to get GFE VD list per window
rolling_gfevd <- function(tau){
  starts<-seq(1, n-window, by=step)
  res<-parallel::mclapply(starts, function(t_start){
    n_obs<-window - lags; dw<-lags*k+as.integer(intercept)
    X<-matrix(0,n_obs,dw)
    for(r in 1:n_obs){ s<-t_start+r-1+lags; for(lag in 1:lags){ base<-(lag-1)*k; X[r, base+(1:k)]<-num[s-lag,]}; if(intercept) X[r,dw]<-1}
    Y<-num[(t_start+lags):(t_start+window-1),,drop=FALSE]
    phi<-matrix(0,k,k); resid<-matrix(0,n_obs,k)
    for(i in 1:k){ y<-Y[,i]; fit<-rq(y~0+X,tau=tau,method="br"); b<-coef(fit); phi[i,]<-b[1:k]; resid[,i]<-y - X%*%b}
    sigma<-crossprod(resid)/n_obs
    theta<-matrix(0,k,k); psi<-vector("list",horizon); psi[[1]]<-diag(k)
    if(horizon>1) for(h in 2:horizon) psi[[h]]<-psi[[h-1]]%*%phi
    psi_sigma<-lapply(psi,function(ps) ps%*%sigma)
    for(i in 1:k){ den<-sum(sapply(1:horizon,function(h) sum(psi_sigma[[h]][i,]*psi[[h]][i,]))); for(j in 1:k){ num2<-sum(sapply(1:horizon,function(h) psi_sigma[[h]][i,j]^2)); if(sigma[j,j]>1e-10 && den>1e-10) theta[i,j]<-(1/sigma[j,j])*num2/den}}
    rs<-rowSums(theta); ok<-rs>1e-10; theta[ok,]<-theta[ok,]/rs[ok]
    theta
  }, mc.cores=2, mc.preschedule=FALSE)
  res
}
# Map indices
cn <- colnames(df)
idx <- setNames(seq_along(cn), cn)
# South is receiver
south <- idx["South"]
# Transmitters
trans <- c("Policy","ICLN","XLE","Brent","EUA","North")
# Compute for tau 0.05
cat("Computing GFE VD tau 0.05 for wedge\n")
g05 <- rolling_gfevd(0.05)
# For each window, net wedge = theta[South, j] - theta[j, South] ? Actually directional net South as receiver vs transmitter
# Old wedge: EUA_to_South = mean( theta[South, EUA] - theta[EUA, South])? Check qvar_engine/src/main.rs:347 green_wedge
# Use net = (to South - from South) per transmitter
starts <- seq(1, n-window, by=step)
dates_raw <- fread("data/processed/qvar_log_returns_bloc7.csv", select=1)[[1]]
dates <- as.Date(dates_raw)
# For each transmitter, compute time series of net
wedge_ts <- list()
for(tr in trans){
  j <- idx[tr]
  net <- sapply(g05, function(th) th[south, j] - th[j, south])
  # scale to pp *100 as in engine (eua_to_south / denom *100)
  net <- net * 100
  wedge_ts[[tr]] <- net
}
wedge_df <- as.data.table(wedge_ts)
wedge_df[, start:=starts]
# use explicit vector to avoid data.table scoping
wedge_df$date <- as.Date(dates[starts])
# Save
fwrite(wedge_df, "results/wedge_bloc7_t05.csv")
# Summary full sample
summ <- rbindlist(lapply(trans, function(tr){
  x <- wedge_df[[tr]]
  # NW p via t-test with Newey West? Simplify with mean and sd, and block boot CI
  m <- mean(x); s <- sd(x)/sqrt(length(x))
  # block bootstrap CI for mean
  B<-1000; block<-50; n<-length(x); boot_means<-numeric(B); set.seed(42)
  for(b in 1:B){
    nb <- n %/% block
    starts_b <- sample(0:(n-block), nb, replace=TRUE)
    idx_b <- unlist(lapply(starts_b, function(s) (s+1):(s+block)))
    if(length(idx_b) < n) idx_b <- c(idx_b, 1:(n-length(idx_b)))
    idx_b <- idx_b[1:n]
    boot_means[b] <- mean(x[idx_b])
  }
  ci <- quantile(boot_means, c(0.025,0.975), na.rm=TRUE)
  # post-2021
  post_idx <- which(wedge_df$date >= as.Date("2021-01-01"))
  m_post <- mean(x[post_idx], na.rm=TRUE); s_post <- sd(x[post_idx], na.rm=TRUE)/sqrt(length(post_idx))
  boot_post <- numeric(B)
  for(b in 1:B){
    nb <- length(post_idx) %/% block
    if(nb>0){
      starts_b <- sample(0:max(0,length(post_idx)-block), nb, replace=TRUE)
      idx_b <- unlist(lapply(starts_b, function(s) post_idx[(s+1):min(s+block, length(post_idx))]))
      if(length(idx_b) < length(post_idx)) idx_b <- c(idx_b, post_idx[1:(length(post_idx)-length(idx_b))])
      boot_post[b] <- mean(x[idx_b[1:length(post_idx)]], na.rm=TRUE)
    } else boot_post[b] <- m_post
  }
  ci_post <- quantile(boot_post, c(0.025,0.975), na.rm=TRUE)
  data.table(transmitter=tr, mean_full=m, ci_lo=ci[1], ci_hi=ci[2], p_full=mean(boot_means<=0), mean_post=m_post, ci_post_lo=ci_post[1], ci_post_hi=ci_post[2], p_post=mean(boot_post<=0), n_full=n, n_post=length(post_idx))
}))
fwrite(summ, "results/wedge_bloc7_summary.csv")
cat("Wedge summary bloc7 t05:\n"); print(summ)
# Plot wedge time series for Policy and GMB
pdf("results/publication_bloc7/Fig_wedge_bloc7.pdf", width=12, height=6); png("results/publication_bloc7/Fig_wedge_bloc7.png", width=1200, height=600, res=150)
matplot(wedge_df$date, wedge_df[, .(Policy,ICLN,XLE)], type="l", lty=1, col=c("#2E7D32","#1565C0","#6A1B9A"), xlab="Date", ylab="Net to South (pp) = theta[South,j]-theta[j,South] *100", main="Bloc7 Wedges: Policy/ICLN/XLE -> South (tau 0.05, W250)")
legend("topright", legend=c("Policy","ICLN (Green)","XLE (Brown)"), col=c("#2E7D32","#1565C0","#6A1B9A"), lty=1)
dev.off()
cat("Done wedge bloc7\n")
