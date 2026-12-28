# Mixed-effects logistic regressions for species-level traits (H4a/b, H5a/b, H9, H10).
# Species traits are constant within species, so they cannot sit next to species fixed
# effects; here species, family and language enter as crossed random intercepts.
#
# Usage: Rscript 03_glmm.R <input.csv> <output_prefix> <fish|plant>
suppressPackageStartupMessages({library(lme4); library(data.table)})
args <- commandArgs(trailingOnly = TRUE)
inp <- args[1]; outp <- args[2]; kind <- args[3]
d <- fread(inp)
cat("rows", nrow(d), "species", uniqueN(d$sid), "languages", uniqueN(d$Language), "\n")

tidy <- function(m, label) {
  cf <- summary(m)$coefficients
  out <- data.table(model = label, term = rownames(cf), logodds = cf[, 1], se = cf[, 2],
                    z = cf[, 3], p = cf[, 4])
  out[, `:=`(OR = exp(logodds), OR_low = exp(logodds - 1.96 * se), OR_high = exp(logodds + 1.96 * se))]
  re <- as.data.table(VarCorr(m))[, .(model = label, term = paste0("sd(", grp, ")"), logodds = sdcor)]
  rbind(out, re, fill = TRUE)
}
ctrl <- glmerControl(optimizer = "nloptwrap", calc.derivs = FALSE)

if (kind == "fish") {
  d[, commercial := relevel(factor(commercial), ref = "noncommercial")]
  d[, danger := relevel(factor(danger), ref = "harmless")]
  d[, len_missing := as.integer(is.na(log_length))]
  d[is.na(log_length), log_length := mean(d$log_length, na.rm = TRUE)]
  d[, log_length_c := log_length - mean(log_length)]
  d[, Family := ifelse(is.na(Family) | Family == "", "unknown", Family)]
  base <- "nat + commercial + danger + aquaculture + aquarium + game + freshwater + deep +
           log_length_c + len_missing + db + (1|Language) + (1|Family) + (1|sid)"
  inter <- "nat*commercial + nat*danger + aquaculture + aquarium + game + freshwater + deep +
           log_length_c + len_missing + db + (1|Language) + (1|Family) + (1|sid)"
} else {
  d[, lifeform := relevel(factor(lifeform), ref = "herb")]
  d[, family := ifelse(is.na(family) | family == "", "unknown", family)]
  d[, log_range_c := log10(n_native_l3) - mean(log10(n_native_l3))]
  base <- "nat + lifeform + log_range_c + (1|Language) + (1|family) + (1|sid)"
  inter <- "nat*lifeform + log_range_c + (1|Language) + (1|family) + (1|sid)"
}

t0 <- Sys.time()
m1 <- glmer(as.formula(paste("y ~", base)), data = d, family = binomial, nAGQ = 0, control = ctrl)
cat("main model", format(Sys.time() - t0), "\n")
t0 <- Sys.time()
m2 <- glmer(as.formula(paste("y ~", inter)), data = d, family = binomial, nAGQ = 0, control = ctrl)
cat("interaction model", format(Sys.time() - t0), "\n")
res <- rbind(tidy(m1, "main effects"), tidy(m2, "status x trait interactions"), fill = TRUE)
fwrite(res, paste0(outp, "_glmm.csv"))
print(res[, .(model, term, OR = round(OR, 3), OR_low = round(OR_low, 3), OR_high = round(OR_high, 3),
              p = signif(p, 3), logodds = round(logodds, 3))])
