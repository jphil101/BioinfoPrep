"""Shared estimators: two-way FE linear probability model by alternating projections,
within-species permutation test, language-cluster bootstrap, exact conditional logit."""
import numpy as np
import pandas as pd


def _codes(x):
    return pd.factorize(x)[0]


def demean(M, groups, tol=1e-10, maxit=500):
    """Project columns of M off the span of several sets of group dummies."""
    M = np.array(M, dtype=float, copy=True)
    if M.ndim == 1:
        M = M[:, None]
    cnts = [np.bincount(g) for g in groups]
    for _ in range(maxit):
        delta = 0.0
        for g, c in zip(groups, cnts):
            for j in range(M.shape[1]):
                means = np.bincount(g, weights=M[:, j]) / c
                M[:, j] -= means[g]
                delta = max(delta, np.abs(means).max())
        if delta < tol:
            break
    return M


def fe_lpm(y, X, groups):
    """OLS slope(s) after two-way demeaning. Returns coefficients and residualised data."""
    Z = demean(np.column_stack([y, X]), groups)
    yt, Xt = Z[:, 0], Z[:, 1:]
    beta = np.linalg.lstsq(Xt, yt, rcond=None)[0]
    return beta, yt, Xt


def permutation_within(df, y, x, strata, fe, n_perm=2000, seed=1):
    """Permute x within strata (species), refit the two-way FE LPM each time.

    Returns observed coefficient, null distribution and two-sided p-value."""
    rng = np.random.default_rng(seed)
    groups = [_codes(df[strata]), _codes(df[fe])]
    yv = df[y].to_numpy(float)
    xv = df[x].to_numpy(float)
    yt = demean(yv, groups)[:, 0]
    obs = _slope(yt, demean(xv, groups)[:, 0])
    order = np.argsort(groups[0], kind="stable")
    bounds = np.flatnonzero(np.diff(groups[0][order])) + 1
    blocks = np.split(order, bounds)
    null = np.empty(n_perm)
    for b in range(n_perm):
        xp = xv.copy()
        for idx in blocks:
            if len(idx) > 1:
                xp[idx] = xv[rng.permutation(idx)]
        null[b] = _slope(yt, demean(xp, groups)[:, 0])
    p = (1 + np.sum(np.abs(null) >= abs(obs))) / (n_perm + 1)
    return obs, null, p


def _slope(yt, xt):
    return float(xt @ yt / (xt @ xt))


def cluster_bootstrap(df, y, xcols, fe_cols, cluster, n_boot=500, seed=2):
    """Pairs cluster bootstrap of the two-way FE LPM coefficients."""
    rng = np.random.default_rng(seed)
    cl = df[cluster].unique()
    parts = {c: g for c, g in df.groupby(cluster)}
    out = []
    for _ in range(n_boot):
        draw = rng.choice(cl, size=len(cl), replace=True)
        bd = pd.concat([parts[c].assign(_bc=i) for i, c in enumerate(draw)], ignore_index=True)
        groups = [_codes(bd[f] if f != cluster else bd["_bc"]) for f in fe_cols]
        beta, _, _ = fe_lpm(bd[y].to_numpy(float), bd[xcols].to_numpy(float), groups)
        out.append(beta)
    return np.array(out)


# ---------------------------------------------------------------------------
# Exact conditional logit, vectorised across strata.
# The conditional likelihood of stratum g is exp(sum_{y=1} eta_i) / e_k(w), where e_k is
# the k-th elementary symmetric polynomial of w_i = exp(eta_i) and k = sum(y) in g.
# e_k and its gradient are built by the standard recursion e_j <- e_j + w_t * e_{j-1},
# run over row positions for all strata at once (rows padded with w = 0).
def _pad(df, y, xcols, strata):
    d = df.copy()
    d = d[d.groupby(strata)[y].transform("nunique") > 1]       # uninformative strata drop out
    d = d.sort_values(strata, kind="stable")
    g = pd.factorize(d[strata])[0]
    pos = d.groupby(strata).cumcount().to_numpy()
    G, nmax, p = g.max() + 1, pos.max() + 1, len(xcols)
    X = np.zeros((G, nmax, p))
    X[g, pos] = d[xcols].to_numpy(float)
    Y = np.zeros((G, nmax))
    Y[g, pos] = d[y].to_numpy(float)
    M = np.zeros((G, nmax), bool)
    M[g, pos] = True
    return X, Y, M, len(d), G


def _cl_loglik_grad(beta, X, Y, M, K):
    """Reference implementation (carries the full gradient through the recursion).
    exact_clogit uses the faster _cl_loglik_grad_fb; the test suite checks they agree."""
    G, nmax, p = X.shape
    eta = X @ beta
    eta = np.where(M, eta, 0.0)
    c = eta.sum(1) / M.sum(1)
    eta = eta - c[:, None]
    w = np.where(M, np.exp(eta), 0.0)
    kmax = K.max()
    e = np.zeros((G, kmax + 1)); e[:, 0] = 1.0
    de = np.zeros((G, kmax + 1, p))
    logscale = np.zeros(G)
    for t in range(nmax):
        wt = w[:, t]
        es = e[:, :-1].copy()
        de[:, 1:, :] += wt[:, None, None] * (X[:, t, None, :] * es[:, :, None] + de[:, :-1, :])
        e[:, 1:] += wt[:, None] * es
        s = e.max(1)
        e /= s[:, None]; de /= s[:, None, None]; logscale += np.log(s)
    idx = np.arange(G)
    ek, dek = e[idx, K], de[idx, K, :]
    ll = float(((eta * Y).sum(1) - np.log(ek) - logscale).sum())
    grad = (X * Y[:, :, None]).sum((0, 1)) - (dek / ek[:, None]).sum(0)
    return ll, grad


def exact_clogit(df, y, xcols, strata, lang_fe=None, maxiter=500):
    """Exact conditional logit (strata = species) with optional language dummies.
    Returns a DataFrame of log-odds, SE (inverse numerical Hessian of the analytic score)."""
    from scipy.optimize import minimize
    d = df.copy()
    cols = list(xcols)
    if lang_fe is not None:
        # Languages whose outcome is constant in the sample have an infinite dummy and their
        # rows carry no information; drop them (and strata left constant) until stable,
        # as fixest does for fixed effects with an all-0 / all-1 outcome.
        while True:
            n0 = len(d)
            d = d[d.groupby(lang_fe)[y].transform("nunique") > 1]
            d = d[d.groupby(strata)[y].transform("nunique") > 1]
            if len(d) == n0:
                break
        dums = pd.get_dummies(d[lang_fe], prefix="L", drop_first=True, dtype=float)
        d = pd.concat([d, dums], axis=1)
        cols += list(dums.columns)
    X, Y, M, n, G = _pad(d, y, cols, strata)
    keep = X.reshape(-1, X.shape[2])[M.ravel()].std(0) > 0     # drop dummies with no variation
    X = X[:, :, keep]
    cols = [c for c, k in zip(cols, keep) if k]
    K = Y.sum(1).astype(int)
    f = lambda b: tuple(-v for v in _cl_loglik_grad_fb(b, X, Y, M, K))
    r = minimize(f, np.zeros(X.shape[2]), jac=True, method="L-BFGS-B",
                 options={"maxiter": maxiter, "gtol": 1e-6})
    b = r.x
    h = 1e-4
    H = np.zeros((len(b), len(b)))
    for j in range(len(b)):
        bp, bm = b.copy(), b.copy(); bp[j] += h; bm[j] -= h
        H[:, j] = (f(bp)[1] - f(bm)[1]) / (2 * h)
    H = (H + H.T) / 2
    V = np.linalg.pinv(H)
    se = np.sqrt(np.diag(V))
    out = pd.DataFrame({"term": cols, "logodds": b, "se": se})
    out["z"] = out.logodds / out.se
    from scipy.stats import norm
    out["p"] = 2 * norm.sf(np.abs(out.z))
    out["OR"] = np.exp(out.logodds)
    out["OR_low"] = np.exp(out.logodds - 1.96 * out.se)
    out["OR_high"] = np.exp(out.logodds + 1.96 * out.se)
    out.attrs.update(n=n, n_strata=G, converged=bool(r.success), loglik=-float(r.fun))
    return out


def _cl_loglik_grad_fb(beta, X, Y, M, K):
    """Same likelihood as _cl_loglik_grad, but the score is X'(y - pi), with pi_i the
    conditional inclusion probability of row i, from forward/backward ESP recursions.
    Cost O(G * n * k) instead of O(G * n * k * p)."""
    G, nmax, p = X.shape
    eta = np.where(M, X @ beta, 0.0)
    eta = eta - (eta.sum(1) / M.sum(1))[:, None]
    w = np.where(M, np.exp(eta), 0.0)
    kmax = int(K.max())
    F = np.zeros((G, nmax + 1, kmax + 1)); F[:, 0, 0] = 1.0
    lf = np.zeros((G, nmax + 1))
    for t in range(nmax):
        f = F[:, t].copy()
        f[:, 1:] += w[:, t, None] * F[:, t, :-1]
        s = f.max(1)
        F[:, t + 1] = f / s[:, None]; lf[:, t + 1] = lf[:, t] + np.log(s)
    B = np.zeros((G, nmax + 1, kmax + 1)); B[:, nmax, 0] = 1.0
    lb = np.zeros((G, nmax + 1))
    for t in range(nmax - 1, -1, -1):
        b = B[:, t + 1].copy()
        b[:, 1:] += w[:, t, None] * B[:, t + 1, :-1]
        s = b.max(1)
        B[:, t] = b / s[:, None]; lb[:, t] = lb[:, t + 1] + np.log(s)
    g = np.arange(G)
    log_ek = np.log(F[g, nmax, K]) + lf[:, nmax]
    # e_{k-1}(w without row t) = sum_j F[t, j] * B[t+1, k-1-j]
    j = np.arange(kmax)
    idx = K[:, None] - 1 - j[None, :]                     # (G, kmax)
    valid = idx >= 0
    Bsh = np.take_along_axis(B[:, 1:, :], np.clip(idx, 0, kmax)[:, None, :].repeat(nmax, 1), axis=2)
    Bsh = np.where(valid[:, None, :], Bsh, 0.0)           # (G, nmax, kmax)
    e_minus = (F[:, :nmax, :kmax] * Bsh).sum(2)
    log_em = np.log(np.maximum(e_minus, 1e-300)) + lf[:, :nmax] + lb[:, 1:]
    pi = np.where(M, w * np.exp(log_em - log_ek[:, None]), 0.0)
    ll = float(((eta * Y).sum(1) - log_ek).sum())
    grad = np.einsum("gnp,gn->p", X, Y - pi)
    return ll, grad


def wild_cluster_boot(df, y, x, fe_cols, cluster, reps=999, seed=3):
    """Wild cluster restricted (WCR) bootstrap-t for one regressor in a multi-way FE LPM.

    Null imposed (beta = 0): the restricted residual is y demeaned by the fixed effects; each
    draw multiplies it by Webb six-point weights constant within a cluster, re-demeans by all
    fixed effects and refits. The statistic is the CRV1 t (clustered by `cluster`), the
    recommended inference with few clusters (MacKinnon & Webb 2017). Returns (t_obs, p, reps)."""
    rng = np.random.default_rng(seed)
    groups = [_codes(df[f]) for f in fe_cols]
    cl = _codes(df[cluster])
    G = cl.max() + 1
    yv, xv = df[y].to_numpy(float), df[x].to_numpy(float)
    Z = demean(np.column_stack([yv, xv]), groups)
    yt, xt = Z[:, 0], Z[:, 1]
    sxx = xt @ xt

    def tstat(yy):
        b = xt @ yy / sxx
        e = yy - b * xt
        s = np.bincount(cl, weights=xt * e, minlength=G)
        v = (s @ s) / sxx ** 2 * G / (G - 1)
        return b / np.sqrt(v)

    t_obs = tstat(yt)
    w6 = np.array([-np.sqrt(1.5), -1, -np.sqrt(0.5), np.sqrt(0.5), 1, np.sqrt(1.5)])
    ts = np.empty(reps)
    for r in range(reps):
        v = w6[rng.integers(0, 6, G)][cl]
        ys = demean(yt * v, groups)[:, 0]
        ts[r] = tstat(ys)
    p = (1 + np.sum(np.abs(ts) >= abs(t_obs))) / (reps + 1)
    return float(t_obs), float(p), reps


def reml_tau2(y, v):
    """REML estimate of the between-language variance (maximises the restricted likelihood)."""
    from scipy.optimize import minimize_scalar

    def nrl(t2):
        w = 1 / (v + t2)
        mu = (w * y).sum() / w.sum()
        return 0.5 * (np.log(v + t2).sum() + np.log(w.sum()) + (w * (y - mu) ** 2).sum())

    hi = max(10 * np.var(y), 1e-6)
    r = minimize_scalar(nrl, bounds=(0, hi), method="bounded", options={"xatol": 1e-12})
    return float(r.x) if nrl(r.x) < nrl(0.0) else 0.0


def meta(y, se):
    """REML random-effects meta-analysis: pooled mean, SE, tau^2, I^2, Cochran Q, 95% prediction interval."""
    from scipy.stats import norm
    y, v = np.asarray(y, float), np.asarray(se, float) ** 2
    k = len(y)
    w0 = 1 / v
    mu0 = (w0 * y).sum() / w0.sum()
    Q = float((w0 * (y - mu0) ** 2).sum())
    t2 = reml_tau2(y, v)
    w = 1 / (v + t2)
    mu = (w * y).sum() / w.sum()
    se_mu = np.sqrt(1 / w.sum())
    I2 = max(0.0, (Q - (k - 1)) / Q) if Q > 0 else 0.0
    from scipy.stats import chi2, t as tdist
    pQ = chi2.sf(Q, k - 1)
    tcrit = tdist.ppf(0.975, k - 2)
    pi = (mu - tcrit * np.sqrt(t2 + se_mu ** 2), mu + tcrit * np.sqrt(t2 + se_mu ** 2))
    return dict(mu=mu, se=se_mu, tau2=t2, I2=I2, Q=Q, pQ=pQ, k=k, pi_lo=pi[0], pi_hi=pi[1],
                p=2 * norm.sf(abs(mu / se_mu)))
