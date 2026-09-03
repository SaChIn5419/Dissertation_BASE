#!/usr/bin/env Rscript
# Null permutation for bloc7 K=7, 9 taus, B=300, step 50, W250
suppressPackageStartupMessages({library(quantreg); library(data.table)})
B<-300; step<-50
df<-fread("data/processed/qvar_log_returns_bloc7.csv")
if("Date" %in% names(df)) df[, Date:=NULL]
num<-as.matrix(df); storage.mode(num)<-"double"
n<-nrow(num); k<-ncol(num); window<-250; horizon<-20; lags<-1; intercept<-TRUE
taus<-c(0.05,0.10,0.15,0.25,0.5,0.75,0.85,0.90,0.95)
rolling_mean <- function(data, tau){
  starts<-seq(1, nrow(data)-window, by=step)
  res<-parallel::mclapply(starts, function(t_start){
    n_obs<-window - lags; dw<-lags*k+as.integer(intercept)
    X<-matrix(0,n_obs,dw)
    for(r in 1:n_obs){ s<-t_start+r-1+lags; for(lag in 1:lags){ base<-(lag-1)*k; X[r, base+(1:k)]<-data[s-lag,]}; if(intercept) X[r,dw]<-1}
    Y<-data[(t_start+lags):(t_start+window-1),,drop=FALSE]
    phi<-matrix(0,k,k); resid<-matrix(0,n_obs,k)
    for(i in 1:k){ y<-Y[,i]; fit<-rq(y~0+X,tau=tau,method="br"); b<-coef(fit); phi[i,]<-b[1:k]; resid[,i]<-y - X%*%b}
    sigma<-crossprod(resid)/n_obs
    theta<-matrix(0,k,k); psi<-vector("list",horizon); psi[[1]]<-diag(k)
    if(horizon>1) for(h in 2:horizon) psi[[h]]<-psi[[h-1]]%*%phi
    psi_sigma<-lapply(psi,function(ps) ps%*%sigma)
    for(i in 1:k){ den<-sum(sapply(1:horizon,function(h) sum(psi_sigma[[h]][i,]*psi[[h]][i,]))); for(j in 1:k){ num<-sum(sapply(1:horizon,function(h) psi_sigma[[h]][i,j]^2)); if(sigma[j,j]>1e-10 && den>1e-10) theta[i,j]<-(1/sigma[j,j])*num/den}}
    rs<-rowSums(theta); ok<-rs>1e-10; theta[ok,]<-theta[ok,]/rs[ok]
    (sum(theta)-sum(diag(theta)))/k*100
  }, mc.cores=2, mc.preschedule=FALSE)
  mean(unlist(res))
}
# empirical
emp <- sapply(taus, function(t) rolling_mean(num, t))
names(emp)<-taus
cat("Empirical bloc7 null baseline:\n"); print(emp)
# null: permute columns independently
set.seed(42)
null_mat <- matrix(NA, nrow=B, ncol=length(taus))
colnames(null_mat)<-taus
for(b in 1:B){
  perm <- apply(num, 2, function(col) sample(col))
  for(j in seq_along(taus)){
    null_mat[b,j] <- rolling_mean(perm, taus[j])
  }
  if(b%%30==0) cat(sprintf("%d/%d\n",b,B))
}
fwrite(as.data.table(null_mat), "results/null_bloc7.csv")
# summary
summ<-data.table(tau=taus, obs=emp, null_mean=colMeans(null_mat), null_sd=apply(null_mat,2,sd), ci_lo=apply(null_mat,2,quantile,0.025), ci_hi=apply(null_mat,2,quantile,0.975), excess=emp-colMeans(null_mat), p=sapply(1:length(taus), function(j) mean(null_mat[,j] >= emp[j])))
fwrite(summ, "results/null_bloc7_summary.csv")
cat("Null bloc7 summary:\n"); print(summ)
# plot smile with null
pdf("results/publication_bloc7/Fig_null_smile_bloc7.pdf"); png("results/publication_bloc7/Fig_null_smile_bloc7.png",width=900,height=600,res=150)
matplot(taus, rbind(emp, colMeans(null_mat)), type="b", pch=19, lty=1, col=c("#2E7D32","grey"), xlab="τ", ylab="TCI (%)", main="Bloc7 Null vs Observed (B=300, permuted columns)")
legend("top", legend=c("Observed","Null mean"), col=c("#2E7D32","grey"), pch=19, lty=1)
dev.off()
cat("Done null bloc7\n")
