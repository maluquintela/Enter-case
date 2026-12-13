import pandas as pd, numpy as np
s=pd.read_pickle('seats.pkl')
def auc(y,x):
    # P(x_pos > x_neg)
    p=x[y==1].dropna().values; n=x[y==0].dropna().values
    if len(p)==0 or len(n)==0: return np.nan
    r=pd.Series(np.concatenate([p,n])).rank().values
    return (r[:len(p)].sum()-len(p)*(len(p)+1)/2)/(len(p)*len(n))
def wilson(k,n,z=1.96):
    if n==0: return (np.nan,np.nan)
    p=k/n; d=1+z*z/n; c=p+z*z/(2*n); h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n)); return ((c-h)/d,(c+h)/d)
for seg in ['SMB','Mid-Market']:
    d=s[s.seg==seg]
    print(f'\n=========== {seg}: n={len(d)}, FV={d.first_value_by_day7.mean():.1%}')
    for fv in [True,False]:
        x=d[d.first_value_by_day7==fv]; lo,hi=wilson(x.act.sum(),len(x))
        print(f'  FV={fv}: n={len(x)} ativos={x.act.sum()} ({x.act.mean():.1%}, IC95 {lo:.0%}-{hi:.0%})')
    for label,sub in [('TODOS',d),('MADUROS (>=8 sem desde onboarding)',d[d.age_w>=8])]:
        x=sub[sub.first_value_by_day7==True]
        print(f'\n  --- FV=True, {label}: n={len(x)}, ativos={x.act.sum()} ({x.act.mean():.1%})')
        for col in ['avg_weekly_actions','features_used_count','weeks_active']:
            a=x[x.act][col]; c=x[~x.act][col]
            print(f'   {col}: ativos mediana {a.median():.1f} (media {a.mean():.1f}) | perdidos mediana {c.median():.1f} (media {c.mean():.1f}) | AUC={auc(x.act.astype(int),x[col]):.2f}')
        for col in ['uses_feature_x','reported_quality_issue','has_csm','exec_sponsor']:
            t=x.groupby(col).act.agg(['sum','count','mean']).round(3)
            print('   ',col, {k:(int(r['sum']),int(r['count']),f"{r['mean']:.0%}") for k,r in t.iterrows()})
        # faixas de avg_weekly_actions
        bins=[-.1,3,6,10,15,20,100]
        x=x.assign(b=pd.cut(x.avg_weekly_actions,bins))
        t=x.groupby('b',observed=True).act.agg(['sum','count','mean'])
        print('   % ativo por faixa de avg_weekly_actions:',{str(k):f"{int(r['sum'])}/{int(r['count'])}={r['mean']:.0%}" for k,r in t.iterrows()})
        x=x.assign(fb=pd.cut(x.features_used_count,[0,2,4,6,100]))
        t=x.groupby('fb',observed=True).act.agg(['sum','count','mean'])
        print('   % ativo por features_used:',{str(k):f"{int(r['sum'])}/{int(r['count'])}={r['mean']:.0%}" for k,r in t.iterrows()})
