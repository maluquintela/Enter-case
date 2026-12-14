import pandas as pd, numpy as np
s=pd.read_pickle('seats.pkl'); d=s[s.seg=='Mid-Market'].copy()
d['alta']=d.avg_weekly_actions>10
d['ritmo15']=d.avg_weekly_actions>15
print('n',len(d),'survival',round(d.act.mean(),3))
print('\nFV x ritmo(>10 acoes/sem): n, share alta, %ativo')
for fv in [True,False]:
    x=d[d.first_value_by_day7==fv]
    print(f' FV={fv}: n={len(x)}  alta {x.alta.mean():.0%} ({int(x.alta.sum())})  ativo|alta {x[x.alta].act.mean():.0%} (n={int(x.alta.sum())})  ativo|baixa {x[~x.alta].act.mean():.0%} (n={int((~x.alta).sum())})')
print('\nativos totais por grupo:'); 
print(d.groupby(['first_value_by_day7','alta']).act.agg(['sum','count','mean']).round(2))
print('\nIntensidade media FV vs nao:',d.groupby('first_value_by_day7').avg_weekly_actions.mean().round(1).to_dict())
# caminhos: seats sem FV que alcancam ritmo
x=d[(d.first_value_by_day7==False)&d.alta]; print('sem FV mas ritmo>10:',len(x),'ativos',int(x.act.sum()))
x=d[(d.first_value_by_day7==True)&~d.alta]; print('com FV mas sem ritmo:',len(x),'ativos',int(x.act.sum()),'perdidos',int((~x.act).sum()))
# perdas por grupo
c=d[~d.act]; print('\nperdidos MM:',len(c),'| sem FV',int((~c.first_value_by_day7).sum()),'| com FV',int(c.first_value_by_day7.sum()),'| sem ritmo(<=10):',int((~c.alta).sum()))
# cenarios
fv=d.first_value_by_day7.mean(); pa=d[d.first_value_by_day7].act.mean(); pn=d[~d.first_value_by_day7].act.mean(); base=d.act.mean(); N=len(d)
print('\nHipotese A (FV): ')
for t in [.6,.7,.8,1.0]:
    g=(t*pa+(1-t)*pn)-base; print(f'  FV {fv:.0%}->{t:.0%}: +{g*100:.1f}pp = {g*N:.0f} seats no estoque; por 64 seats/90d: {g*64:.1f}')
print('Hipotese B (p(active|FV)):')
for t in [.55,.6,.7,.8]:
    g=(fv*t+(1-fv)*pn)-base; print(f'  p(active|FV) {pa:.1%}->{t:.0%}: +{g*100:.1f}pp = {g*N:.0f} seats; por 64 seats/90d: {g*64:.1f}')
# B aplicada a todos: elevar fracao com ritmo
print('\nshare de seats com ritmo>10: ',round(d.alta.mean(),3),' ativo|alta',round(d[d.alta].act.mean(),3),' ativo|baixa',round(d[~d.alta].act.mean(),3))
for t in [.40,.50,.60]:
    cur=d.alta.mean(); g=(t-cur)*(d[d.alta].act.mean()-d[~d.alta].act.mean()); print(f'  share ritmo {cur:.0%}->{t:.0%}: +{g*100:.1f}pp = {g*N:.0f} seats no estoque; por 64/90d: {g*64:.1f}')
