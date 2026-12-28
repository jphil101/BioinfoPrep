"""Exact conditional logits (species strata + language dummies) for H1/H2 of either study.
Usage: python 06_clogit_runs.py <input.csv|parquet> <output.csv> <label> <term,term,...>"""
import os
import sys
import time

import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from stats_utils import exact_clogit  # noqa: E402

inp, outp, label, terms = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4].split(",")
d = pd.read_parquet(inp) if inp.endswith(".parquet") else pd.read_csv(inp)
t = time.time()
o = exact_clogit(d, "y", terms, "sid", lang_fe="Language")
o = o[o.term.isin(terms)].assign(label=label, n=o.attrs["n"], n_strata=o.attrs["n_strata"],
                                  converged=o.attrs["converged"])
print(o.to_string(), f"\n{time.time() - t:.0f}s", flush=True)
o.to_csv(outp, index=False)
