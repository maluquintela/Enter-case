import pandas as pd, numpy as np
s=pd.read_pickle('seats.pkl'); d=s[s.seg=='Mid-Market'].copy()
d['alta']=d.avg_weekly_actions>10
N=len(d)
# A) pools de perda por grupo
c=d[~d.act]
print('Perdidos MM:',len(c),'| sem FV&sem ritmo',int(((~c.first_value_by_day7)&(~c.alta)).sum()),'| FV&sem ritmo',int(((c.first_value_by_day7)&(~c.alta)).sum()),'| com ritmo',int(c.alta.sum()))
# B) efeito de pares (leave-one-out) na conta
g=d.groupby('account_id')
d['n_acc']=g.seat_id.transform('count')
d['peer_fv']=(g.first_value_by_day7.transform('sum')-d.first_value_by_day7.astype(int))/(d.n_acc-1)
d['peer_alta']=(g.alta.transform('sum')-d.alta.astype(int))/(d.n_acc-1)
d['peer_act']=(g.act.transform('sum')-d.act.astype(int))/(d.n_acc-1)
print('\n[Pares] % ativo do seat por tercil de FV dos colegas (exposicao precoce), separando FV proprio')
d['t_fv']=pd.qcut(d.peer_fv,3,labels=['baixo','medio','alto'],duplicates='drop')
print(d.groupby(['first_value_by_day7','t_fv'],observed=True).act.agg(['count','mean']).round(2))
print('\n[Pares] seats SEM ritmo: % ativo por tercil de ritmo dos colegas (contaminado pelo desfecho)')
x=d[~d.alta].copy(); x['t']=pd.qcut(x.peer_alta,3,labels=['baixo','medio','alto'],duplicates='drop')
print(x.groupby('t',observed=True).act.agg(['count','mean']).round(2))
print('corr(peer_fv, act):',round(d.peer_fv.corr(d.act.astype(float)),2),'| corr(peer_alta, alta):',round(d.peer_alta.corr(d.alta.astype(float)),2))
# C) tamanho de conta
d['tam']=pd.qcut(d.n_acc,3,duplicates='drop'); print('\n[Tamanho da conta] ativo% e ritmo%'); print(d.groupby('tam',observed=True).agg(n=('act','count'),ativo=('act','mean'),ritmo=('alta','mean')).round(2))
# D) amplitude de features, controlando ritmo
d['amp']=d.features_used_count>=6
print('\n[Amplitude >=6 features] x ritmo: % ativo'); print(d.groupby(['alta','amp']).act.agg(['count','mean']).round(2))
print('ritmo% por amplitude:',d.groupby('amp').alta.mean().round(2).to_dict())
# E) Feature X x ritmo
print('\n[Feature X] ritmo% e ativo% por uso'); print(d.groupby('uses_feature_x').agg(n=('act','count'),ritmo=('alta','mean'),ativo=('act','mean')).round(2))
# F) persona: FV e ritmo
print('\n[Persona] FV%, ritmo%, ativo%'); print(d.groupby('persona').agg(n=('act','count'),fv=('first_value_by_day7','mean'),ritmo=('alta','mean'),ativo=('act','mean')).round(2).sort_values('ativo'))
# G) qualidade x ritmo
print('\n[Qualidade] ritmo% por quality issue:',d.groupby('reported_quality_issue').alta.mean().round(2).to_dict())
# H) quando saem os seats FV sem ritmo (alvo de gatilho de retorno)
t=c[(c.first_value_by_day7)&(~c.alta)].weeks_active
print('\nFV & sem ritmo perdidos n',len(t),': <=1sem',round((t<=1).mean(),2),'<=2',round((t<=2).mean(),2),'<=3',round((t<=3).mean(),2),'<=4',round((t<=4).mean(),2),'mediana',t.median())
t=c[(~c.first_value_by_day7)&(~c.alta)].weeks_active
print('sem FV & sem ritmo perdidos n',len(t),': <=1sem',round((t<=1).mean(),2),'<=2',round((t<=2).mean(),2),'<=3',round((t<=3).mean(),2),'mediana',t.median())
# I) coortes de onboarding: seats entrados nos ultimos 8 sem com ritmo hoje
print('\nIdade em semanas: ritmo% por faixa de idade (seats ativos e perdidos)')
print(d.groupby(pd.cut(d.age_w,[0,4,8,16,30,80])).agg(n=('act','count'),ritmo=('alta','mean'),ativo=('act','mean')).round(2))
