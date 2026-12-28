"""One confirmatory estimate per pre-registered hypothesis, BH-FDR across secondary
hypotheses within each study, and a verdict against the pre-registered direction."""
import os

import numpy as np
import pandas as pd
from statsmodels.stats.multitest import multipletests

RES = os.environ.get("RES_DIR", "results")
fr = pd.read_csv(f"{RES}/fish_results_raw.csv")
pr = pd.read_csv(f"{RES}/plant_results_raw.csv")
fg = pd.read_csv(f"{RES}/fish_glmm.csv")
pg = pd.read_csv(f"{RES}/plant_glmm.csv")
fc1 = pd.read_csv(f"{RES}/fish_clogit_H1.csv")
fc2 = pd.read_csv(f"{RES}/fish_clogit_H2.csv")
pc1 = pd.read_csv(f"{RES}/plant_clogit_H1.csv")


def raw(df, hyp, model_prefix, term):
    r = df[(df.hypothesis == hyp) & df.model.str.startswith(model_prefix) & (df.term == term)].iloc[0]
    return r.estimate, r.ci_low, r.ci_high, r.p, r.n, r.scale


def glmm(df, model, term):
    r = df[(df.model == model) & (df.term == term)].iloc[0]
    return r.OR, r.OR_low, r.OR_high, r.p, None, "odds ratio"


def clog(df, term):
    r = df[df.term == term].iloc[0]
    return r.OR, r.OR_low, r.OR_high, r.p, r.n, "odds ratio"


M, I = "main effects", "status x trait interactions"
# (study, id, description, predicted direction (+1 = OR>1 / RD>0), estimate tuple)
spec = [
    ("fish", "H1", "Native > introduced (within species)", +1, clog(fc1, "nat")),
    ("fish", "H2", "Introduced > absent (exposure)", +1, clog(fc2, "intro")),
    ("fish", "H3", "Older introductions more often named (per 10x years)", +1,
     raw(fr, "H3", "logit", "log_years")),
    ("fish", "H4a", "Commercial species more often named", +1, glmm(fg, M, "commercialcommercial")),
    ("fish", "H4b", "Native-introduced gap smaller for commercial species", -1,
     glmm(fg, I, "nat:commercialcommercial")),
    ("fish", "H5a", "Dangerous species more often named", +1, glmm(fg, M, "dangerdangerous")),
    ("fish", "H5b", "Native-introduced gap smaller for dangerous species", -1,
     glmm(fg, I, "nat:dangerdangerous")),
    ("fish", "H6", "Harmful/invasive introductions more often named", +1,
     raw(fr, "H6", "logit, introduced rows: adverse", "harm_f")),
    ("fish", "H7", "Native-introduced gap smaller in colonial languages", -1,
     raw(fr, "H7", "two-way FE LPM", "nat_x_colonial")),
    ("fish", "H8", "Introduced species' names more often loanwords", +1, raw(fr, "H8", "logit", "intro")),
    ("fish", "H9a", "Larger species more often named (per 10x length)", +1, glmm(fg, M, "log_length_c")),
    ("fish", "H9b", "Freshwater species more often named", +1, glmm(fg, M, "freshwater")),
    ("fish", "H9c", "Deep-water species less often named", -1, glmm(fg, M, "deep")),
    ("plant", "H1", "Native > introduced (within species)", +1, clog(pc1, "nat")),
    ("plant", "H2", "Introduced > absent (exposure)", +1, raw(pr, "H2", "FE logit", "intro")),
    ("plant", "H7", "Native-introduced gap smaller in colonial languages", -1,
     raw(pr, "H7", "two-way FE LPM", "nat_x_colonial")),
    ("plant", "H8", "Introduced species' names more often loanwords", +1, raw(pr, "H8", "logit", "intro")),
    ("plant", "H10a", "Trees more often named than herbs", +1, glmm(pg, M, "lifeformtree")),
    ("plant", "H10b", "Shrubs more often named than herbs", +1, glmm(pg, M, "lifeformshrub")),
]
rows = []
for study, hid, desc, sign, (est, lo, hi, p, n, scale) in spec:
    rows.append(dict(study=study, hypothesis=hid, prediction=desc, estimate=est, ci_low=lo,
                     ci_high=hi, scale=scale, p=p, n=n, predicted_sign=sign))
S = pd.DataFrame(rows)
S["p_adj"] = S.p
for study in S.study.unique():
    sec = (S.study == study) & (S.hypothesis != "H1")
    S.loc[sec, "p_adj"] = multipletests(S.loc[sec, "p"].clip(lower=1e-300), method="fdr_bh")[1]
null = np.where(S.scale == "odds ratio", 1.0, 0.0)
obs_sign = np.sign(S.estimate - null)
S["verdict"] = np.where(S.p_adj >= 0.05, "H0 not rejected",
                        np.where(obs_sign == S.predicted_sign, "H0 rejected: supports H1",
                                 "H0 rejected, opposite to prediction"))
S.to_csv(f"{RES}/hypothesis_summary.csv", index=False)
pd.set_option("display.width", 250)
print(S[["study", "hypothesis", "prediction", "estimate", "ci_low", "ci_high", "scale", "p_adj", "verdict"]]
      .round(4).to_string())
