"""Pre-registered analysis (see occupation_status_plan.md). Run: python3 -I occupation_status_analysis.py"""
import os, json, time, warnings, numpy as np, pandas as pd
from scipy import stats
from scipy.stats.contingency import odds_ratio
import statsmodels.api as sm, statsmodels.formula.api as smf
from statsmodels.stats.contingency_tables import StratifiedTable
from statsmodels.stats.multitest import multipletests
warnings.filterwarnings('ignore'); rng=np.random.default_rng(20261230)
D=os.path.dirname(os.path.abspath(__file__)); FIG=os.path.join(D,'figures'); os.makedirs(FIG,exist_ok=True)
df0=pd.read_csv(os.path.join(D,'caste_occupation_status.csv'),dtype=str).fillna('NA')
R={}; log=[]
def P(*a):
    s=' '.join(str(x) for x in a); print(s); log.append(s)
def prep(df):
    d=df[(df.untouchable.isin(['0','1']))].copy(); d['u']=d.untouchable.astype(int)
    d['c']=pd.to_numeric(d.pathogen_contact,errors='coerce'); return d
def firth(X,y,maxit=300):
    X=np.asarray(X,float); y=np.asarray(y,float); b=np.zeros(X.shape[1])
    def pll(b):
        p=1/(1+np.exp(-X@b)); p=np.clip(p,1e-12,1-1e-12); W=p*(1-p)
        s,ld=np.linalg.slogdet(X.T@(X*W[:,None])); return np.sum(y*np.log(p)+(1-y)*np.log(1-p))+0.5*ld
    cur=pll(b)
    for _ in range(maxit):
        p=1/(1+np.exp(-X@b)); W=p*(1-p); I=X.T@(X*W[:,None]); Ii=np.linalg.pinv(I)
        h=W*np.einsum('ij,jk,ik->i',X,Ii,X); U=X.T@(y-p+h*(0.5-p)); st=Ii@U; t=1.0
        while t>1e-6:
            nb=b+t*st; nv=pll(nb)
            if nv>=cur-1e-10: break
            t/=2
        b=nb; 
        if abs(nv-cur)<1e-10 and np.max(np.abs(t*st))<1e-8: cur=nv; break
        cur=nv
    p=1/(1+np.exp(-X@b)); W=p*(1-p); se=np.sqrt(np.diag(np.linalg.pinv(X.T@(X*W[:,None]))))
    return b,se,cur
def design(d,terms,region=True):
    X=pd.DataFrame({'const':1.0},index=d.index)
    for t in terms: X[t]=d[t].astype(float)
    if region:
        for r in sorted(d.region.unique()):
            if r!='CP': X['reg_'+r]=(d.region==r).astype(float)
    X=X.loc[:,X.std()>0].assign(const=1.0) if True else X
    return X
def firth_test(d,term,others,region=True):
    X1=design(d,[term]+others,region); X0=X1.drop(columns=[term])
    b,se,l1=firth(X1.values,d.u.values); _,_,l0=firth(X0.values,d.u.values)
    j=list(X1.columns).index(term); lr=2*(l1-l0); p=stats.chi2.sf(max(lr,0),1)
    return dict(logOR=b[j],OR=float(np.exp(b[j])),wald_lo=float(np.exp(b[j]-1.96*se[j])),wald_hi=float(np.exp(b[j]+1.96*se[j])),pen_LR=lr,p=p,n=len(d))
def bic_bf(d,term,others,region=True):
    X1=design(d,[term]+others,region); X0=X1.drop(columns=[term]); n=len(d)
    out={}
    for nm,X in (('1',X1),('0',X0)):
        try:
            m=sm.Logit(d.u.values,X.values).fit(disp=0,maxiter=200); ll=m.llf; ok=m.mle_retvals.get('converged',True)
        except Exception as e: ll=firth(X.values,d.u.values)[2]; ok=False
        out[nm]=(-2*ll+X.shape[1]*np.log(n),ok)
    return float(np.exp((out['0'][0]-out['1'][0])/2)), out['1'][1] and out['0'][1]
def within_region_perm(d,col,stat_fn,B=10000):
    obs=stat_fn(d[col].values,d); reg=d.region.values; vals=d[col].values.copy(); cnt=0; sims=np.empty(B)
    idx={r:np.where(reg==r)[0] for r in np.unique(reg)}
    for b in range(B):
        v=vals.copy()
        for r,ix in idx.items(): v[ix]=rng.permutation(vals[ix])
        sims[b]=stat_fn(v,d)
    return obs,sims
# ---------------- primary sample
base=df0[df0.verification=='VERIFIED']
d=prep(base); d=d[d.c.notna()].copy(); d['c2']=(d.c==2).astype(int); d['c1']=(d.c==1).astype(int)
P('N confirmatory rows (VERIFIED, untouchable coded, occupation coded):',len(d)); P(d.groupby('region').u.agg(['count','sum']).to_string())
# H_occ1
t=pd.crosstab(d.c2,d.u).reindex(index=[1,0],columns=[1,0],fill_value=0).values
orr=odds_ratio(t,kind='conditional'); ci=orr.confidence_interval(0.95)
p2=stats.fisher_exact(t)[1]; p1=stats.fisher_exact(t,alternative='greater')[1]
sens=t[0,0]/t[:,0].sum(); spec=t[1,1]/t[:,1].sum(); ppv=t[0,0]/t[0].sum(); npv=t[1,1]/t[1].sum()
R['H_occ1_table[[c2&U,c2&notU],[notc2&U,notc2&notU]]']=t.tolist()
R['H_occ1']=dict(OR_cond=float(orr.statistic),CI=[float(ci.low),float(ci.high)],p_two=p2,p_one=p1,sensitivity=sens,specificity=spec,PPV=ppv,NPV=npv)
P('H_occ1 2x2',t.tolist(),R['H_occ1'])
# dose-response by level
lv=d.groupby('c').u.agg(['count','sum']); lv['rate']=lv['sum']/lv['count']
lv['cp_lo']=[stats.beta.ppf(.025,s,n-s+1) if s>0 else 0 for s,n in zip(lv['sum'],lv['count'])]
lv['cp_hi']=[stats.beta.ppf(.975,s+1,n-s) if s<n else 1 for s,n in zip(lv['sum'],lv['count'])]
P(lv.to_string()); R['by_contact_level']=lv.reset_index().to_dict('records')
obs,s=within_region_perm(d,'c',lambda v,dd: np.corrcoef(v,dd.u.values)[0,1])
R['trend_perm_within_region']=dict(r=obs,p_one=float((s>=obs).mean()))
obs,s=within_region_perm(d,'c2',lambda v,dd: float((v*dd.u.values).sum()))
R['H_occ1_perm_within_region']=dict(T_obs=obs,E_null=float(s.mean()),p_one=float((s>=obs).mean()),p_two=float((np.abs(s-s.mean())>=abs(obs-s.mean())).mean()))
P('perm',R['trend_perm_within_region'],R['H_occ1_perm_within_region'])
tabs=[]
for r,g in d.groupby('region'):
    tt=pd.crosstab(g.c2,g.u).reindex(index=[1,0],columns=[1,0],fill_value=0).values
    if tt.sum(0).min()>0 and tt.sum(1).min()>0: tabs.append(tt)
if tabs:
    st=StratifiedTable(tabs); R['H_occ1_MH']=dict(n_strata=len(tabs),OR=float(st.oddsratio_pooled),CI=[float(x) for x in st.oddsratio_pooled_confint()],p=float(st.test_null_odds(correction=True).pvalue))
R['H_occ1_firth_regionFE']=firth_test(d,'c2',[]); R['H_occ1_firth_regionFE_3level']=firth_test(d,'c2',['c1'])
R['H_occ1_BF10_BIC'],conv=bic_bf(d,'c2',[]); R['H_occ1_BF_MLE_converged']=conv
try:
    g=smf.gee('u ~ c2',groups='region',data=d,family=sm.families.Binomial(),cov_struct=sm.cov_struct.Exchangeable()).fit()
    R['H_occ1_GEE']=dict(OR=float(np.exp(g.params['c2'])),CI=[float(np.exp(x)) for x in g.conf_int().loc['c2']],p=float(g.pvalues['c2']),n_clusters=d.region.nunique())
except Exception as e: R['H_occ1_GEE']=str(e)
loro={}
for r in d.region.unique():
    dd=d[d.region!=r]; tt=pd.crosstab(dd.c2,dd.u).reindex(index=[1,0],columns=[1,0],fill_value=0).values
    o=odds_ratio(tt,kind='conditional'); loro[r]=[float(o.statistic)]+[float(x) for x in o.confidence_interval()]
R['H_occ1_leave_one_region_out']=loro
P('MH/Firth/GEE/LORO',R.get('H_occ1_MH'),R['H_occ1_firth_regionFE'],R['H_occ1_GEE'],loro)
# ---------------- H_occ2
ds=d.copy()
ident=(ds.groupby('occupation_category').region.nunique()>=2)
sets=ident[ident].index.tolist(); tab=[]
for oc in sets:
    g=ds[ds.occupation_category==oc]
    per=g.groupby('region').agg(n=('u','size'),n_untouchable=('u','sum'),ords=('status_ord',lambda x: ','.join(sorted(set(x)))))
    per['frac_U']=per.n_untouchable/per.n; disc_bin=(per.frac_U.max()-per.frac_U.min())>0
    within=any((0<f<1) for f in per.frac_U)
    tab.append(dict(occupation=oc,regions=';'.join(f"{r}:{int(a)}/{int(b)}[{o}]" for r,a,b,o in zip(per.index,per.n_untouchable,per.n,per.ords)),cross_region_discordant_U=bool(disc_bin),within_region_mixed=bool(within)))
H2=pd.DataFrame(tab); P(H2.to_string()); R['H_occ2_sets']=tab
R['H_occ2_n_sets']=len(tab); R['H_occ2_n_discordant']=int(H2.cross_region_discordant_U.sum()); R['H_occ2_n_within_mixed']=int(H2.within_region_mixed.sum())
def wss(v,dd):
    y=dd.yo.values; s=0.0
    for k in np.unique(v):
        m=v==k; s+=((y[m]-y[m].mean())**2).sum()
    return s
do=ds[ds.status_ord!='NA'].copy(); do['yo']=do.status_ord.astype(float)
obs,s=within_region_perm(do,'occupation_category',wss,B=5000)
R['H_occ2_perm']=dict(n=len(do),WSS_obs=obs,WSS_null_mean=float(s.mean()),p_occ_more_homogeneous=float((s<=obs).mean()))
def vc_fit(dd,y='yo'):
    m=smf.mixedlm(f'{y} ~ 1',dd,groups=np.ones(len(dd)),re_formula='0',vc_formula={'occ':'0+C(occupation_category)','reg':'0+C(region)'})
    f=m.fit(reml=True,method=['lbfgs','powell']); v=dict(zip(m.exog_vc.names,f.vcomp)); return v['occ'],v['reg'],f.scale
vo,vr,ve=vc_fit(do); tot=vo+vr+ve; R['H_occ2_LMM_ordinal']=dict(n=len(do),var_occ=vo,var_region=vr,var_resid=ve,ICC_occ=vo/tot,ICC_region=vr/tot)
boots=[];t0=time.time()
for b in range(1000):
    idx=np.concatenate([rng.choice(np.where(do.region.values==r)[0],size=(do.region.values==r).sum(),replace=True) for r in do.region.unique()])
    try:
        a,bb,c=vc_fit(do.iloc[idx].reset_index(drop=True)); tt=a+bb+c; boots.append((a/tt,bb/tt))
    except Exception: pass
    if time.time()-t0>300: break
bo=np.array(boots).reshape(-1,2); R['H_occ2_LMM_boot']=dict(reps=len(bo),ICC_occ_CI=np.percentile(bo[:,0],[2.5,97.5]).tolist() if len(bo) else 'NA',ICC_region_CI=np.percentile(bo[:,1],[2.5,97.5]).tolist() if len(bo) else 'NA')
try:
    from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
    gm=BinomialBayesMixedGLM.from_formula('u ~ 1',{'occ':'0+C(occupation_category)','reg':'0+C(region)'},ds).fit_vb()
    sd=dict(zip(gm.model.vcp_names,np.exp(gm.vcp_mean))); vo2,vr2=sd['occ']**2,sd['reg']**2
    R['H_occ2_GLMM_binary_latent']=dict(var_occ=vo2,var_region=vr2,ICC_occ=vo2/(vo2+vr2+np.pi**2/3),ICC_region=vr2/(vo2+vr2+np.pi**2/3))
except Exception as e: R['H_occ2_GLMM_binary_latent']=str(e)
P('H_occ2',R['H_occ2_perm'],R['H_occ2_LMM_ordinal'],R['H_occ2_LMM_boot'],R['H_occ2_GLMM_binary_latent'])
# ---------------- H_beef
db=d[d.beef_carrion.isin(['Y','N'])].copy(); db['beef']=(db.beef_carrion=='Y').astype(int)
P('H_beef complete-case n',len(db),pd.crosstab([db.c],[db.beef,db.u]).to_string())
R['H_beef_n']=len(db); R['H_beef_firth']=firth_test(db,'beef',['c1','c2']); R['H_beef_firth_noRegion']=firth_test(db,'beef',['c1','c2'],region=False)
R['H_beef_BF10_BIC'],R['H_beef_BF_MLE_converged']=bic_bf(db,'beef',['c1','c2'])
tabs=[]
for lvl,g in db.groupby('c'):
    tt=pd.crosstab(g.beef,g.u).reindex(index=[1,0],columns=[1,0],fill_value=0).values
    if tt.sum(0).min()>0 and tt.sum(1).min()>0: tabs.append(tt)
if tabs:
    st=StratifiedTable(tabs); R['H_beef_MH_by_contact']=dict(n_strata=len(tabs),OR=float(st.oddsratio_pooled),p=float(st.test_null_odds(correction=True).pvalue))
obs,s=within_region_perm(db,'beef',lambda v,dd: float((v*dd.u.values).sum()))
R['H_beef_perm_within_region']=dict(T_obs=obs,E_null=float(s.mean()),p_one=float((s>=obs).mean()),p_two=float((np.abs(s-s.mean())>=abs(obs-s.mean())).mean()))
for lab,fill in (('NA->N','N'),('NA->Y','Y')):
    dx=d.copy(); dx['beef']=(dx.beef_carrion.replace('NA',fill)=='Y').astype(int); R[f'H_beef_bound_{lab}']=firth_test(dx,'beef',['c1','c2'])
dt=prep(base); dt=dt[dt.beef_carrion.isin(['Y','N'])].copy(); dt['beef']=(dt.beef_carrion=='Y').astype(int)
R['H_beef_incl_tribes_no_occ_control']=dict(table=pd.crosstab(dt.beef,dt.u).to_dict(),**firth_test(dt,'beef',[]))
P('H_beef',R['H_beef_firth'],R.get('H_beef_MH_by_contact'),R['H_beef_perm_within_region'],R['H_beef_bound_NA->N'],R['H_beef_bound_NA->Y'],R['H_beef_incl_tribes_no_occ_control'])
# ---------------- H_tribe (exploratory)
dtr=prep(base); dtr['tribe']=(dtr.tribal_origin_claim=='Y').astype(int)
R['H_tribe_table']=pd.crosstab(dtr.tribe,dtr.u).to_dict(); R['H_tribe_firth_region']=firth_test(dtr,'tribe',[])
# ---------------- Holm
ps=[R['H_occ1_perm_within_region']['p_two'],R['H_occ2_perm']['p_occ_more_homogeneous'],R['H_beef_firth']['p']]
rej,adj,_,_=multipletests(ps,method='holm'); R['Holm']=dict(raw=ps,adjusted=adj.tolist(),reject=rej.tolist(),labels=['H_occ1 within-region perm','H_occ2 perm','H_beef Firth LR'])
P('Holm',R['Holm'])
# ---------------- sensitivity for H_occ1
def occ1(dd,label):
    dd=dd[dd.c.notna()].copy(); dd['c2']=(dd.c==2).astype(int)
    tt=pd.crosstab(dd.c2,dd.u).reindex(index=[1,0],columns=[1,0],fill_value=0).values
    o=odds_ratio(tt,kind='conditional'); ci=o.confidence_interval()
    return dict(label=label,n=len(dd),table=tt.tolist(),OR=float(o.statistic),CI=[float(ci.low),float(ci.high)],p=float(stats.fisher_exact(tt)[1]),sens=float(tt[0,0]/tt[:,0].sum()),spec=float(tt[1,1]/tt[:,1].sum()))
S=[]
a=prep(base); m=(a.region=='CP')&a.caste.isin(['Dhobi','Kumhar']); a.loc[m,'u']=1; a.loc[(a.region=='CP')&(a.caste=='Basor'),'u']=0; S.append(occ1(a,'(a) CP Dhobi/Kumhar=untouchable, Basor=not'))
a=prep(base); a.loc[a.occupation_category=='hunting_fowling','c']=1; S.append(occ1(a,'(b) hunting=contact 1'))
a=prep(base); S.append(occ1(a[a.tribal_origin_claim!='Y'],'(c) tribal-origin castes excluded'))
a=prep(df0); S.append(occ1(a,'(d) SECONDARY rows included'))
a=prep(base); S.append(occ1(a[a.status_inferred!='Y'],'(e) inferred statuses excluded'))
a=prep(base); S.append(occ1(a[a.region=='CP'],'(f) CP only (Russell precedence table)'))
a=prep(base); S.append(occ1(a[a.cross_regional_report!='Y'],'(g) cross-regional reports excluded'))
a=prep(base); a['c']=pd.to_numeric(a.pathogen_contact,errors='coerce'); a.loc[a.occupation_secondary.str.contains('night_soil|carcass|corpse'),'c']=2; S.append(occ1(a,'(h) secondary occupation with contact 2 counts'))
R['H_occ1_sensitivity']=S
for x in S: P(x)
# ---------------- power on realised margins
n=len(d); n2=int(d.c2.sum()); n0=n-n2; base_rate=d[d.c2==0].u.mean(); pw={}
for ORt in (2,4,7,15):
    o0=base_rate/(1-base_rate); p_exp=ORt*o0/(1+ORt*o0); hits=0
    for _ in range(2000):
        a1=rng.binomial(n2,p_exp); a0=rng.binomial(n0,base_rate)
        hits+=stats.fisher_exact([[a1,n2-a1],[a0,n0-a0]])[1]<0.05
    pw[ORt]=hits/2000
R['power_fisher_realised_margins']=dict(n=n,n_contact2=n2,base_rate_nonc2=float(base_rate),power=pw); P('power',R['power_fisher_realised_margins'])
# ---------------- ordinal model (exploratory)
try:
    from statsmodels.miscmodels.ordinal_model import OrderedModel
    X=design(do.assign(c1=(do.c==1).astype(int),c2=(do.c==2).astype(int)),['c1','c2']).drop(columns='const')
    om=OrderedModel(do.yo.values,X.values,distr='logit').fit(method='bfgs',disp=0,maxiter=2000)
    R['ordinal_logit']={k:dict(coef=float(om.params[i]),p=float(om.pvalues[i])) for i,k in enumerate(X.columns)}
except Exception as e: R['ordinal_logit']=str(e)
# ---------------- figures
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(7,4.2)); labs={0:'0: no contact',1:'1: laundry/barber/\nmidwife/butcher/fish',2:'2: faeces/corpse/\ncarcass/hide'}
for i,(lvl,rw) in enumerate(lv.iterrows()):
    ax.bar(i,rw.rate,color=['#9aa5b1','#5b8db8','#1f4e79'][i],width=0.6)
    ax.errorbar(i,rw.rate,yerr=[[rw.rate-rw.cp_lo],[rw.cp_hi-rw.rate]],color='black',capsize=4,lw=1)
    ax.text(i,min(rw.cp_hi+0.04,1.02),f"{int(rw['sum'])}/{int(rw['count'])}",ha='center',fontsize=9)
ax.set_xticks(range(len(lv))); ax.set_xticklabels([labs[int(k)] for k in lv.index],fontsize=9); ax.set_ylim(0,1.1)
ax.set_ylabel('Share coded untouchable'); ax.set_title('Untouchable status by pathogen-contact level of traditional occupation\n(VERIFIED caste-region rows; 95% Clopper–Pearson CI)',fontsize=10)
for sp in ('top','right'): ax.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(FIG,'fig1_untouchable_by_contact.png'),dpi=150); plt.close(fig)
regs=['CP','NWP','BENGAL','BOMBAY','MADRAS','KERALA']; occs=sorted(ds.occupation_category.unique())
M=np.full((len(occs),len(regs)),np.nan); N=np.zeros_like(M)
for i,o in enumerate(occs):
    for j,r in enumerate(regs):
        g=ds[(ds.occupation_category==o)&(ds.region==r)]
        if len(g): M[i,j]=g.u.mean(); N[i,j]=len(g)
fig,ax=plt.subplots(figsize=(7.5,7)); im=ax.imshow(M,cmap='Blues',vmin=0,vmax=1,aspect='auto')
for i in range(len(occs)):
    for j in range(len(regs)):
        if N[i,j]>0: ax.text(j,i,f"{int(round(M[i,j]*N[i,j]))}/{int(N[i,j])}",ha='center',va='center',fontsize=8,color='white' if M[i,j]>0.6 else 'black')
ax.set_xticks(range(len(regs))); ax.set_xticklabels(regs,fontsize=9); ax.set_yticks(range(len(occs))); ax.set_yticklabels(occs,fontsize=9)
ax.set_title('Same occupation, different region: untouchable / coded rows\n(blank = no coded row)',fontsize=10); fig.colorbar(im,ax=ax,label='share untouchable',shrink=0.7)
fig.tight_layout(); fig.savefig(os.path.join(FIG,'fig2_occupation_by_region.png'),dpi=150); plt.close(fig)
json.dump(R,open(os.path.join(D,'occupation_status_results.json'),'w'),indent=1,default=lambda o: o.item() if hasattr(o,'item') else str(o))
open(os.path.join(D,'occupation_status_results_raw.txt'),'w').write('\n'.join(log))
