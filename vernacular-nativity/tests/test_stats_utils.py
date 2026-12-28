import os
import sys

import numpy as np
import pandas as pd
from statsmodels.discrete.conditional_models import ConditionalLogit

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import stats_utils as su  # noqa: E402


def _sim(seed=0, groups=150):
    rng = np.random.default_rng(seed)
    rows = []
    for g in range(groups):
        n = rng.integers(2, 30)
        a = rng.normal()
        x = rng.binomial(1, .4, n)
        z = rng.normal(size=n)
        lang = rng.integers(0, 4, n)
        p = 1 / (1 + np.exp(-(a + 1.2 * x - 0.5 * z + 0.3 * lang)))
        rows += [dict(g=g, x=x[i], z=z[i], L=lang[i], y=rng.binomial(1, p[i])) for i in range(n)]
    return pd.DataFrame(rows)


def test_fast_gradient_matches_reference():
    d = _sim()
    dd = pd.concat([d, pd.get_dummies(d.L, prefix="L", drop_first=True, dtype=float)], axis=1)
    cols = ["x", "z", "L_1", "L_2", "L_3"]
    X, Y, M, _, _ = su._pad(dd, "y", cols, "g")
    K = Y.sum(1).astype(int)
    b = np.array([0.4, -0.2, 0.1, 0.3, -0.1])
    ll1, g1 = su._cl_loglik_grad(b, X, Y, M, K)
    ll2, g2 = su._cl_loglik_grad_fb(b, X, Y, M, K)
    assert np.isclose(ll1, ll2) and np.allclose(g1, g2)


def test_exact_clogit_matches_statsmodels():
    d = _sim(1)
    out = su.exact_clogit(d, "y", ["x", "z"], "g").set_index("term")
    k = d.groupby("g").y.transform("nunique") > 1
    ref = ConditionalLogit(d.y[k], d[["x", "z"]][k], groups=d.g[k]).fit(disp=False)
    assert np.allclose(out.loc[["x", "z"], "logodds"], ref.params.values, atol=1e-4)
    assert np.allclose(out.loc[["x", "z"], "se"], ref.bse.values, rtol=1e-3)


def test_fe_lpm_recovers_slope():
    rng = np.random.default_rng(2)
    n = 4000
    a = rng.integers(0, 200, n)
    b = rng.integers(0, 20, n)
    x = rng.normal(size=n) + 0.1 * a
    y = 0.7 * x + 0.05 * a - 0.1 * b + rng.normal(size=n)
    beta, _, _ = su.fe_lpm(y, x[:, None], [a, b])
    assert abs(beta[0] - 0.7) < 0.05
