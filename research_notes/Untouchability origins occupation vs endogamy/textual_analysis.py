"""Pre-registered analysis (textual_analysis_plan.md). Usage: python3 textual_analysis.py <folder>"""
import sys, os, itertools, warnings, importlib.util
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
import statsmodels.formula.api as smf
from statsmodels.miscmodels.ordinal_model import OrderedModel
warnings.filterwarnings('ignore')
D = sys.argv[1]
spec = importlib.util.spec_from_file_location('btd', os.path.join(D, 'build_textual_datasets.py')); btd = importlib.util.module_from_spec(spec); spec.loader.exec_module(btd)
rng = np.random.default_rng(20261230)
A = pd.read_csv(os.path.join(D, 'textual_mixed_castes.csv'), dtype=str, keep_default_na=False)
C = pd.read_csv(os.path.join(D, 'textual_mixed_castes_by_caste.csv'))
L = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); L.append(s)

def tau_perm(x, y, nperm=200000):
    x = np.asarray(x, float); y = np.asarray(y, float); n = len(x)
    if n < 3 or np.all(x == x[0]) or np.all(y == y[0]): return dict(n=n, tau=np.nan, p=np.nan, method='degenerate')
    tau = stats.kendalltau(x, y).statistic
    Sx = np.sign(x[:, None] - x[None, :]); Sy = np.sign(y[:, None] - y[None, :]); obs = abs((Sx * Sy).sum())
    if n <= 9:
        cnt = tot = 0
        for p in itertools.permutations(range(n)):
            p = np.array(p); tot += 1
            if abs((Sx * Sy[np.ix_(p, p)]).sum()) >= obs - 1e-9: cnt += 1
        return dict(n=n, tau=tau, p=cnt / tot, method=f'exact enumeration ({tot})')
    cnt = done = 0
    while done < nperm:
        b = min(2000, nperm - done); pm = np.argsort(rng.random((b, n)), axis=1)
        v = np.abs((Sy[pm[:, :, None], pm[:, None, :]] * Sx[None]).sum(axis=(1, 2)))
        cnt += int((v >= obs - 1e-9).sum()); done += b
    return dict(n=n, tau=tau, p=(cnt + 1) / (nperm + 1), method=f'Monte Carlo ({nperm})')
def boot_tau(x, y, B=10000):
    x = np.asarray(x, float); y = np.asarray(y, float); n = len(x); vals = []
    for _ in range(B):
        i = rng.integers(0, n, n)
        if np.all(x[i] == x[i][0]) or np.all(y[i] == y[i][0]): continue
        vals.append(stats.kendalltau(x[i], y[i]).statistic)
    return (np.percentile(vals, [2.5, 97.5]) if vals else [np.nan, np.nan]), len(vals)
def fisher(expo, out):
    a = np.asarray(expo, int); b = np.asarray(out, int)
    t = np.array([[((a == 1) & (b == 1)).sum(), ((a == 1) & (b == 0)).sum()], [((a == 0) & (b == 1)).sum(), ((a == 0) & (b == 0)).sum()]])
    p = stats.fisher_exact(t)[1]; orh = ((t[0, 0] + .5) * (t[1, 1] + .5)) / ((t[0, 1] + .5) * (t[1, 0] + .5))
    return t, orh, p
def mde_tau(n, z=1.959964 + 0.841621): return z * np.sqrt(2 * (2 * n + 5) / (9 * n * (n - 1)))
def fisher_power(n1, n0, p0, OR=10, sims=4000):
    o1 = p0 / (1 - p0) * OR; p1 = o1 / (1 + o1); h = 0
    for _ in range(sims):
        a = rng.binomial(n1, p1); c = rng.binomial(n0, p0)
        h += stats.fisher_exact([[a, n1 - a], [c, n0 - c]])[1] < 0.05
    return h / sims

def primary(Cd, label, st='status_rank', occ='occupation_pathogen_contact', end='end_index', nperm=200000, boot=False):
    res = {}
    s1 = Cd[Cd[occ].notna()]; r1 = tau_perm(s1[occ], s1[st], nperm)
    s2 = Cd[Cd[end].notna()]; r2 = tau_perm(s2[end], s2[st], nperm)
    t3, or3, p3 = fisher((s1[occ] == 2).astype(int), (s1[st] == 3).astype(int))
    s4 = Cd[Cd['pratiloma_major'].notna()]; t4, or4, p4 = fisher(s4['pratiloma_major'].astype(int), (s4[st] == 3).astype(int))
    rho1 = stats.spearmanr(s1[occ], s1[st]).statistic if len(s1) > 2 else np.nan
    rho2 = stats.spearmanr(s2[end], s2[st]).statistic if len(s2) > 2 else np.nan
    P(f'--- {label}')
    P(f'  P1 tau_b(status, occ_contact) = {r1["tau"]:.3f}, n={r1["n"]}, p={r1["p"]:.4g} [{r1["method"]}]; Spearman rho={rho1:.3f}')
    P(f'  P2 tau_b(status, end_index)   = {r2["tau"]:.3f}, n={r2["n"]}, p={r2["p"]:.4g} [{r2["method"]}]; Spearman rho={rho2:.3f}')
    P(f'  P3 Fisher lowest vs occ==2: table {t3.tolist()} (rows: exposed/unexposed; cols: lowest/not), OR(Haldane)={or3:.2f}, p={p3:.4g}')
    P(f'  P4 Fisher lowest vs pratiloma_major: table {t4.tolist()}, OR(Haldane)={or4:.2f}, p={p4:.4g}')
    ps = [r1['p'], r2['p'], p3, p4]
    if all(np.isfinite(ps)):
        h = multipletests(ps, method='holm')[1]; P(f'  Holm-adjusted p (P1..P4): {np.round(h, 4).tolist()}')
    if boot:
        ci1, b1 = boot_tau(s1[occ], s1[st]); ci2, b2 = boot_tau(s2[end], s2[st])
        P(f'  bootstrap 95% CI tau P1: [{ci1[0]:.3f}, {ci1[1]:.3f}] ({b1} valid resamples); P2: [{ci2[0]:.3f}, {ci2[1]:.3f}] ({b2})')
        P(f'  MDE (80% power, two-sided .05) for tau: P1 n={len(s1)}: {mde_tau(len(s1)):.3f}; P2 n={len(s2)}: {mde_tau(len(s2)):.3f}')
        n1 = int(t3[0].sum()); n0 = int(t3[1].sum()); p0 = max(t3[1, 0] / max(n0, 1), 0.02)
        P(f'  Fisher P3 power at OR=10 (n_exposed={n1}, n_unexposed={n0}, p0={p0:.3f}): {fisher_power(n1, n0, p0):.3f}')
        n1 = int(t4[0].sum()); n0 = int(t4[1].sum()); p0 = max(t4[1, 0] / max(n0, 1), 0.02)
        P(f'  Fisher P4 power at OR=10 (n_exposed={n1}, n_unexposed={n0}, p0={p0:.3f}): {fisher_power(n1, n0, p0):.3f}')
    return dict(r1=r1, r2=r2, p3=p3, p4=p4)

P('=== DATA'); P(f'text-level rows: {len(A)}; castes: {len(C)}; castes with occupation: {C.occupation_pathogen_contact.notna().sum()}; castes with primary parentage (end_index): {C.end_index.notna().sum()}')
P('status distribution (caste level):', C.status_rank.value_counts().sort_index().to_dict())
P('occupation contact distribution:', C.occupation_pathogen_contact.value_counts(dropna=False).sort_index().to_dict())
P('\n=== PRIMARY FAMILY (caste level)'); primary(C, 'Primary (pre-registered)', boot=True)

P('\n=== MODEL COMPARISON on common subset (status, occ and primary parentage all known)')
cs = C[C.occupation_pathogen_contact.notna() & C.union_type_modal.isin(['anuloma', 'pratiloma'])].copy()
cs['occ'] = cs.occupation_pathogen_contact; cs['prat'] = (cs.union_type_modal == 'pratiloma').astype(int); cs['gap'] = cs.varna_gap
P('subset:', cs[['caste_name_normalized', 'status_rank', 'occ', 'prat', 'gap']].to_string(index=False).replace('\n', '\n  '))
def ofit(df, cols):
    y = pd.Series(pd.Categorical(df.status_rank.astype(int), ordered=True)).reset_index(drop=True); X = df[cols].astype(float).reset_index(drop=True)
    try:
        mod = OrderedModel(y, X, distr='logit'); r = mod.fit(method='bfgs', disp=False, maxiter=5000)
        k = len(r.params); n = len(y); ll = r.llf; beta = r.params[:len(cols)]
        flag = bool(np.any(np.abs(beta) > 10) or (not r.mle_retvals.get('converged', True)) or np.any(~np.isfinite(r.bse)))
        return dict(ll=ll, k=k, n=n, aic=-2 * ll + 2 * k, bic=-2 * ll + k * np.log(n), llobs=mod.loglikeobs(r.params), beta=dict(zip(cols, np.round(beta.values, 3))), flag=flag)
    except Exception as e: return dict(err=repr(e)[:200])
def lfit(df, cols):
    r = smf.ols('status_rank ~ ' + ' + '.join(cols), data=df).fit(); n = len(df); s2 = r.ssr / n
    llobs = -0.5 * np.log(2 * np.pi * s2) - 0.5 * r.resid.values ** 2 / s2; k = len(r.params) + 1; ll = llobs.sum()
    return dict(ll=ll, k=k, n=n, aic=-2 * ll + 2 * k, bic=-2 * ll + k * np.log(n), llobs=llobs, beta=dict(zip(r.params.index, np.round(r.params.values, 3))), flag=False)
def vuong(m1, m2):
    d = m1['llobs'] - m2['llobs']; n = len(d); LR = d.sum(); w = d.std()
    if w == 0: return 'undefined (identical fits)'
    z = LR / (np.sqrt(n) * w); zc = (LR - (m1['k'] - m2['k']) / 2 * np.log(n)) / (np.sqrt(n) * w)
    return f'LR={LR:.3f}, z={z:.3f}, p={2 * stats.norm.sf(abs(z)):.4f}; Schwarz-corrected z={zc:.3f}, p={2 * stats.norm.sf(abs(zc)):.4f} (positive favours first model)'
for name, fit in [('ordinal logit', ofit), ('linear fallback (Gaussian ML)', lfit)]:
    ms = {'M_occ': fit(cs, ['occ']), 'M_end': fit(cs, ['prat', 'gap']), 'M_joint': fit(cs, ['occ', 'prat', 'gap'])}
    P(f'-- {name}')
    if any('err' in m for m in ms.values()): P('   error:', {k: m.get('err') for k, m in ms.items()}); continue
    aic = np.array([m['aic'] for m in ms.values()]); bic = np.array([m['bic'] for m in ms.values()])
    wa = np.exp(-0.5 * (aic - aic.min())); wa /= wa.sum(); wb = np.exp(-0.5 * (bic - bic.min())); wb /= wb.sum()
    for (k, m), a_, b_ in zip(ms.items(), wa, wb):
        P(f'   {k}: logLik={m["ll"]:.3f} k={m["k"]} AIC={m["aic"]:.2f} BIC={m["bic"]:.2f} AICw={a_:.3f} BICw={b_:.3f} beta={m["beta"]} separation/convergence flag={m["flag"]}')
    P('   Vuong M_occ vs M_end:', vuong(ms['M_occ'], ms['M_end']))

P('\n=== TEXT-LEVEL SENSITIVITY (cluster-robust SE by caste)')
T = A.copy(); T['status'] = T.status_rank_ordinal.astype(int); T['lowest'] = (T.status == 3).astype(int)
T['occ'] = pd.to_numeric(T.occupation_pathogen_contact, errors='coerce'); T['gap'] = pd.to_numeric(T.varna_gap, errors='coerce')
T['prat'] = (T.union_type == 'pratiloma').astype(int); T['caste'] = T.caste_name_normalized
TD = pd.get_dummies(T.text_key, prefix='tx', drop_first=True).astype(int); T = pd.concat([T, TD], axis=1); FE = ' + '.join(TD.columns)
for f, sub in [('status ~ occ', T[T.occ.notna()]), ('status ~ prat + gap', T[T.union_type.isin(['anuloma', 'pratiloma']) & T.gap.notna()]),
               ('status ~ occ + prat + gap', T[T.occ.notna() & T.union_type.isin(['anuloma', 'pratiloma']) & T.gap.notna()]),
               ('status ~ prat + gap + ' + FE, T[T.union_type.isin(['anuloma', 'pratiloma']) & T.gap.notna()]),
               ('lowest ~ prat + gap  [check for separation]', T[T.union_type.isin(['anuloma', 'pratiloma']) & T.gap.notna()])]:
    g = pd.factorize(sub.caste)[0]
    try:
        if f.startswith('lowest'): r = smf.logit(f.split('  [')[0], data=sub).fit(disp=0, cov_type='cluster', cov_kwds={'groups': g})
        else: r = smf.ols(f, data=sub).fit(cov_type='cluster', cov_kwds={'groups': g})
        keep = [i for i in r.params.index if not i.startswith('tx_')]
        P(f'  {f if not f.endswith(FE) else "status ~ prat + gap + text fixed effects"}: n={len(sub)}, clusters={len(set(g))}; ' + '; '.join(f'{i}={r.params[i]:.3f} (SE {r.bse[i]:.3f}, p={r.pvalues[i]:.4f})' for i in keep))
    except Exception as e: P(f'  {f}: failed ({repr(e)[:120]})')
P('  (logit lowest ~ occ not run at text level: all lowest rows with known occupation have occ=2 -> separation; see P3)')

P('\n=== PRE-REGISTERED SENSITIVITY ANALYSES (20,000 permutations each)')
C2 = C.copy(); C2['occ_med0'] = np.where(C2.occ_is_medicine == 1, 0, C2.occupation_pathogen_contact); C2['occ_med2'] = np.where(C2.occ_is_medicine == 1, 2, C2.occupation_pathogen_contact)
primary(C2, 'S1 status incl. generic class markers', st='status_with_generic', nperm=20000)
primary(C2, 'S2 secondary mixtures via pratiloma_lineage', end='end_index_S2', nperm=20000)
primary(C2, 'S3a medicine coded 0', occ='occ_med0', nperm=20000)
primary(C2, 'S3b medicine coded 2', occ='occ_med2', nperm=20000)
primary(C2, 'S4 minimum occupation code', occ='occ_contact_min', nperm=20000)
primary(C2, 'S5 inferred occupations set to NA', occ='occ_contact_noninferred', nperm=20000)
Mrows = A[A.text_key == 'M'].to_dict('records'); CM = pd.DataFrame(btd.collapse(Mrows))
primary(CM, 'S6 Manu only (own parentage, occupation, status)', nperm=20000)
Vrows = A[A.verification_status.str.startswith('VERIFIED')].to_dict('records'); CV = pd.DataFrame(btd.collapse(Vrows))
primary(CV, 'S7 VERIFIED rows only', nperm=20000)
primary(C2, 'S8 status from mixed-caste chapters only (post-plan addition: search effort was asymmetric)', st='status_chapter_only', nperm=20000)
for drop in [['Candala'], ['Candala', 'Svapaka'], ['Candala', 'Svapaka', 'Antyavasayin']]:
    primary(C2[~C2.caste_name_normalized.isin(drop)], 'Influence: drop ' + '+'.join(drop), nperm=20000)

P('\n=== STABILITY: parentage vs occupation across texts (descriptive)')
mult = C[C.n_rows >= 3]
P(f'castes with >=3 text rows: {len(mult)}; mean share of rows agreeing with modal parentage = {mult.parentage_agreement.mean():.3f}; castes with >1 parentage variant: {(mult.n_parentage_variants > 1).sum()}/{len(mult)}')
occrows = A[A.occupation_pathogen_contact != '']
oc = occrows.groupby('caste_name_normalized').filter(lambda g: g.text_key.nunique() >= 2)
P('castes with occupation in >=2 texts:', sorted(oc.caste_name_normalized.unique()))
for c, g in oc.groupby('caste_name_normalized'):
    pr = A[(A.caste_name_normalized == c) & A.text_key.isin(g.text_key.unique())]
    P(f'  {c}: occupation by text: ' + '; '.join(f'{r.text_key}={r.occupation_category}({r.occupation_pathogen_contact})' for r in g.itertuples()) +
      ' | parentage by same texts: ' + '; '.join(f'{r.text_key}={r.father_varna_or_group} x {r.mother_varna_or_group}' for r in pr.itertuples()))

P('\n=== CHRONOLOGY (candala_chronology.csv): earliest attestation of each kind of definition')
H = pd.read_csv(os.path.join(D, 'candala_chronology.csv'), dtype=str, keep_default_na=False)
H['lo'] = H.date_lower.astype(float); H['hi'] = H.date_upper.astype(float)
F = {'birth (any)': H.mentions_birth_or_parentage.str.startswith('Y'), 'birth: karmic/hereditary': H.birth_type.str.contains('karmic|hereditary'),
     'birth: mixed parentage': H.birth_type.str.startswith('parentage'), 'birth: pratiloma parentage': H.birth_type.str.contains('pratiloma'),
     'impurity/avoidance rule': H.mentions_impurity_or_avoidance.str.startswith('Y'), 'occupation (any)': H.mentions_occupation.str.startswith('Y'),
     'occupation: corpse/execution/burial': H.mentions_occupation.str.startswith('Y') & H.occupation_what.str.contains('corpse|execut|burial'), 'residence segregation': H.residence_segregation.str.startswith('Y')}
for scope, sm in [('all groups', H.lo.notna()), ('Candala rows only', H.group.str.contains('Candala'))]:
    for vs, vm in [('all rows', H.lo.notna()), ('excl. UNVERIFIED', ~H.verification_status.str.startswith('UNVERIFIED')), ('VERIFIED only', H.verification_status.str.startswith('VERIFIED'))]:
        P(f'-- {scope}; {vs}')
        for k, fm in F.items():
            s = H[sm & vm & fm]
            if len(s) == 0: P(f'   {k:38s}: none'); continue
            a = s.loc[s.lo.idxmin()]; b = s.loc[s.hi.idxmin()]
            P(f'   {k:38s}: earliest by lower-bound dates {int(a.lo)} ({a.attestation_id} {a.text} {a.passage}); by upper-bound dates {int(b.hi)} ({b.attestation_id} {b.text} {b.passage})')
open(os.path.join(D, 'textual_results_raw.txt'), 'w').write('\n'.join(L) + '\n')
