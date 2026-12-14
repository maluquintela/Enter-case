import pandas as pd, numpy as np
s=pd.read_pickle('seats.pkl')
d=s[s.seg=='Mid-Market']
c=d[~d.act].copy()
c['faixa']=pd.cut(c.weeks_active,[0,1,3,8,1000],labels=['semana 1','semanas 2-3','semanas 4-8','9+'])
t=pd.crosstab(c.faixa,c.first_value_by_day7,margins=True); print(t); print((t/len(c)).round(3))
print('perdidos <=3sem',(c.weeks_active<=3).sum(),round((c.weeks_active<=3).mean(),3),'| <=4:',(c.weeks_active<=4).sum(),round((c.weeks_active<=4).mean(),3))
print('perdidos com media<=6 acoes:',(c.avg_weekly_actions<=6).sum(),len(c),round((c.avg_weekly_actions<=6).mean(),3))
# FV lost timing
for fv in [True,False]:
    x=c[c.first_value_by_day7==fv].weeks_active
    print(f'MM FV={fv} perdidos n={len(x)}: <=1 {(x<=1).mean():.0%} <=2 {(x<=2).mean():.0%} <=3 {(x<=3).mean():.0%} <=8 {(x<=8).mean():.0%} mediana {x.median()}')
# funil
fv=d.first_value_by_day7.mean(); pa=d[d.first_value_by_day7==True].act.mean(); pn=d[d.first_value_by_day7==False].act.mean()
print(f'FV {fv:.1%} p(active|FV) {pa:.1%} p(active|~FV) {pn:.1%} survival {d.act.mean():.1%}')
for x in [.55,.6,.65,.7]:
    print(f' p(active|FV)->{x:.0%}: survival {fv*x+(1-fv)*pn:.1%} (+{(fv*x+(1-fv)*pn-d.act.mean())*100:.1f}pp)')
print(' teto FV=100%:',f'{pa:.1%}', f'(+{(pa-d.act.mean())*100:.1f}pp)')
# qualidade / sponsor / csm / featureX em MM geral e com FV
print('\nMM: share com quality issue',f'{d.reported_quality_issue.mean():.0%}','| sponsor',f'{d.exec_sponsor.mean():.0%}','| csm',f'{d.has_csm.mean():.0%}')
for col in ['reported_quality_issue','exec_sponsor','has_csm','uses_feature_x']:
    t=d.groupby(col).act.agg(['sum','count','mean']); print(col,{k:(int(r['sum']),int(r['count']),f"{r['mean']:.0%}") for k,r in t.iterrows()})
# perdidos MM que reportaram qualidade
print('perdidos MM com quality issue:',int(c.reported_quality_issue.sum()),'de',len(c),f'{c.reported_quality_issue.mean():.0%}')
# SMB equivalente p/ comparacao
sm=s[s.seg=='SMB']; cs=sm[~sm.act]
print('SMB perdidos com quality issue:',int(cs.reported_quality_issue.sum()),'de',len(cs),f'{cs.reported_quality_issue.mean():.0%}')
# entrada MM
s['mo']=s.onb.dt.to_period('M'); e=pd.crosstab(s.mo,s.seg)['Mid-Market']; print('entrada MM ultimos 6 meses:',e.tail(6).tolist(),'media',round(e.tail(6).mean(),1),'-> 90d ~',round(e.tail(6).mean()*3))
