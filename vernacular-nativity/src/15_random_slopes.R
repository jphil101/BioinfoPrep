# G3 (PREREGISTRATION_ADDENDUM.md): does the native effect vary across languages?
# Compares (1|Language) with (1 + nat|Language), species and family as crossed random
# intercepts, by likelihood ratio; the null puts a variance on the boundary, so the p-value
# uses the 50:50 mixture of chi2(1) and chi2(2) (Self & Liang 1987).
#
# Usage: Rscript 15_random_slopes.R <input.csv> <output.csv> <fish|plant>
suppressPackageStartupMessages({library(lme4); library(data.table)})
args <- commandArgs(trailingOnly = TRUE)
d <- fread(args[1]); kind <- args[3]
fam <- if (kind == "fish") "Family" else "family"
d[, fam_ := ifelse(is.na(get(fam)) | get(fam) == "", "unknown", get(fam))]
extra <- if (kind == "fish") "+ db" else ""
ctrl <- glmerControl(optimizer = "nloptwrap", calc.derivs = FALSE)
f0 <- as.formula(paste("y ~ nat", extra, "+ (1|Language) + (1|fam_) + (1|sid)"))
f1 <- as.formula(paste("y ~ nat", extra, "+ (1 + nat|Language) + (1|fam_) + (1|sid)"))
t0 <- Sys.time()
m0 <- glmer(f0, data = d, family = binomial, nAGQ = 0, control = ctrl)
m1 <- glmer(f1, data = d, family = binomial, nAGQ = 0, control = ctrl)
cat(kind, "fitted in", format(Sys.time() - t0), "\n")
lr <- as.numeric(2 * (logLik(m1) - logLik(m0))); cat("LR", lr, "\n")
p <- 0.5 * pchisq(lr, 1, lower.tail = FALSE) + 0.5 * pchisq(lr, 2, lower.tail = FALSE)
vc <- as.data.table(VarCorr(m1))
sd_slope <- vc[grp == "Language" & var1 == "nat" & is.na(var2), sdcor]
rho <- vc[grp == "Language" & !is.na(var2), sdcor]
b <- fixef(m1)["nat"]; se <- sqrt(diag(vcov(m1)))["nat"]
# share of languages whose predicted native log-odds effect is > 0
re <- ranef(m1, condVar = FALSE)$Language
share_pos <- mean(b + re[, "nat"] > 0)
out <- data.table(study = kind, LR = lr, p_mixture = p, sd_slope_logodds = sd_slope, cor_intercept_slope = rho,
                  nat_logodds = b, nat_se = se, nat_OR = exp(b), share_languages_positive = share_pos,
                  AIC0 = AIC(m0), AIC1 = AIC(m1), n = nrow(d), n_lang = uniqueN(d$Language))
print(out)
fwrite(out, args[2])
