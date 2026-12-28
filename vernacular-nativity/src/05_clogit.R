# Conditional (species-stratified) logistic regression with language fixed effects.
# Exact conditional likelihood via survival::clogit; strata without outcome variation drop out.
# Usage: Rscript 05_clogit.R <input.csv> <output.csv> <label> <term1,term2,...>
suppressPackageStartupMessages({library(survival); library(data.table)})
a <- commandArgs(trailingOnly = TRUE)
d <- fread(a[1]); terms <- strsplit(a[4], ",")[[1]]
d <- d[, if (uniqueN(y) > 1) .SD, by = sid]
cat(a[3], ": rows", nrow(d), "informative species", uniqueN(d$sid), "\n")
f <- as.formula(paste("y ~", paste(terms, collapse = " + "), "+ factor(Language) + strata(sid)"))
t0 <- Sys.time()
m <- clogit(f, data = d, method = "exact")
cat("fit time", format(Sys.time() - t0), "\n")
cf <- summary(m)$coefficients
out <- data.table(label = a[3], term = terms, logodds = cf[terms, "coef"], se = cf[terms, "se(coef)"],
                  p = cf[terms, "Pr(>|z|)"], n = nrow(d), n_strata = uniqueN(d$sid))
out[, `:=`(OR = exp(logodds), OR_low = exp(logodds - 1.96 * se), OR_high = exp(logodds + 1.96 * se))]
print(out)
fwrite(out, a[2])
