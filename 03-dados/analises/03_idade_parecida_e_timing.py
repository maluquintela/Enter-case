import pandas as pd, numpy as np
s=pd.read_pickle('seats.pkl')
def auc(y,x):
    p=x[y==1].dropna().values; n=x[y==0].dropna().values
    r=pd.Series(np.concatenate([p,n])).rank().values
    return (r[:len(p)].sum()-len(p)*(len(p)+1)/2)/(len(p)*len(n))
# 1) timing da perda entre SMB com FV
d=s[(s.seg=='SMB')]
for fv in [True,False]:
    c=d[(d.first_value_by_day7==fv)&~d.act]
    w=c.weeks_active
    print(f'SMB FV={fv} perdidos n={len(c)}: semanas ativas <=1: {(w<=1).mean():.0%} | <=2: {(w<=2).mean():.0%} | <=3: {(w<=3).mean():.0%} | <=4: {(w<=4).mean():.0%} | <=8: {(w<=8).mean():.0%} | mediana {w.median()}')
# 2) comparacao em idade parecida (3-8 semanas): ativos jovens x perdidos com 3-8 semanas ativas
print('\nComparacao com janela de observacao parecida (3 a 8 semanas), FV=True')
for lab,segs in [('SMB',['SMB']),('MM',['Mid-Market']),('SMB+MM',['SMB','Mid-Market'])]:
    x=s[s.seg.isin(segs)&(s.first_value_by_day7==True)]
    a=x[x.act&(x.age_w>=3)&(x.age_w<=8)]
    c=x[~x.act&(x.weeks_active>=3)&(x.weeks_active<=8)]
    y=pd.concat([a.assign(y=1),c.assign(y=0)])
    print(f' {lab}: ativos jovens n={len(a)} mediana acoes {a.avg_weekly_actions.median():.1f} | perdidos(3-8 sem) n={len(c)} mediana {c.avg_weekly_actions.median():.1f} | AUC={auc(y.y,y.avg_weekly_actions):.2f}')
    for lo,hi in [(0,6),(6,10),(10,15),(15,99)]:
        z=y[(y.avg_weekly_actions>lo)&(y.avg_weekly_actions<=hi)]
        print(f'    acoes/sem ({lo},{hi}]: n={len(z)} ativos={int(z.y.sum())} ({z.y.mean():.0%})' if len(z) else f'    ({lo},{hi}] vazio')
# 3) churned: avg acoes vs semanas ativas (SMB+MM)
x=s[s.seg.isin(['SMB','Mid-Market'])&~s.act]
print('\nPerdidos SMB+MM: mediana de acoes/sem por semanas ativas:', x.groupby(pd.cut(x.weeks_active,[0,1,2,4,8,100])).avg_weekly_actions.median().round(1).to_dict())
# 4) distribuicao bimodal?
a=s[(s.seg=='SMB')]
print('\nSMB todos: hist avg_weekly_actions por status')
print(pd.crosstab(pd.cut(a.avg_weekly_actions,[-.1,3,6,10,15,20,100]),a.status))
