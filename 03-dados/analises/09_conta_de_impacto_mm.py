import pandas as pd, numpy as np, sys
f=sys.argv[1]
s=pd.read_pickle('seats.pkl')
s['alta']=s.avg_weekly_actions>10
s['ret8']=s.act | (s.weeks_active>8)
obs=s[s.age_w>=8]
print('Retencao w8 (seats com >=8 sem observadas) por segmento:')
print(obs.groupby('seg').agg(n=('ret8','count'),ret8=('ret8','mean')).round(3))
print('total',round(obs.ret8.mean(),3),len(obs))
# cross-check cohort_retention
c=pd.read_excel(f,sheet_name='cohort_retention',header=3)
for seg in ['Mid-Market','SMB']:
    x=c[(c.segment==seg)&c.ret_w8.notna()]
    print(seg,'cohort_retention w8 ponderada por cohort_size:',round((x.ret_w8*x.cohort_size).sum()/x.cohort_size.sum(),3),'| n coortes',len(x),'seats',int(x.cohort_size.sum()),'| media simples',round(x.ret_w8.mean(),3))
d=s[(s.seg=='Mid-Market')]; do=d[d.age_w>=8]
print('\nMM obs>=8sem n',len(do),'ret8',round(do.ret8.mean(),3))
g=do.groupby('alta').ret8.agg(['count','mean']).round(3); print(g)
p0=do.alta.mean(); print('share ritmo (>10) entre seats MM com >=8 sem:',round(p0,3))
sh=g.loc[True,'mean']; sl=g.loc[False,'mean']
r0=do.ret8.mean()
# indicador: ritmo entre seats com >=3 semanas
d3=d[d.age_w>=3]; print('share ritmo entre MM com >=3 sem observadas:',round(d3.alta.mean(),3),len(d3))
print('FV@D7 MM',round(d.first_value_by_day7.mean(),3),'| ret8 por FV:',do.groupby('first_value_by_day7').ret8.mean().round(3).to_dict())
# guardrails hoje
print('MM quality issue share:',round(d.reported_quality_issue.mean(),3))
print('MM ritmo: ret8 do grupo com ritmo (nao piorar):',round(sh,3))
# cenarios
N=64
print('\nCenarios (N=%d novos seats MM em 90d, r0=%.3f, p0=%.3f, s_hi=%.3f, s_lo=%.3f)'%(N,r0,p0,sh,sl))
for lab,dp,cz in [('conservador',0.05,0.5),('base',0.10,0.5),('ambicioso',0.15,0.5),('base sem haircut',0.10,1.0)]:
    dret=cz*dp*(sh-sl); saved=N*dret
    print(f' {lab}: ritmo +{dp*100:.0f}pp, causal {cz:.0%} -> ret8 +{dret*100:.1f}pp ({r0*100:.1f}% -> {(r0+dret)*100:.1f}%), seats +{saved:.1f}')
# agregado
inflow={'Enterprise':33.2,'Mid-Market':21.5,'SMB':9.2}; tot=sum(inflow.values())*3
rb=sum(obs[obs.seg==k].ret8.mean()*v*3 for k,v in inflow.items())/tot
print('\nEntrada total 90d ~',round(tot),'| ret8 blended baseline',round(rb,3))
for lab,dp,cz in [('conservador',0.05,0.5),('base',0.10,0.5),('ambicioso',0.15,0.5)]:
    saved=N*cz*dp*(sh-sl); print(f' {lab}: blended ret8 +{saved/tot*100:.1f}pp; seats {saved:.1f}; receita anual lista R$ {saved*180*12:,.0f}; com persistencia 0.84: R$ {saved*180*12*0.84:,.0f}')
