import pandas as pd, numpy as np
s=pd.read_pickle('seats.pkl'); d=s[s.seg=='Mid-Market'].copy()
d['alta']=d.avg_weekly_actions>10; d['ret8']=d.act|(d.weeks_active>8)
q='reported_quality_issue'
print('MM seats:',len(d),'| com problema',int(d[q].sum()),f'({d[q].mean():.0%})')
print('\nShare que reportou problema por grupo:')
print(' ritmo:',round(d[d.alta][q].mean(),3),'(n=%d)'%d.alta.sum(),'| sem ritmo:',round(d[~d.alta][q].mean(),3))
print(' com FV:',round(d[d.first_value_by_day7][q].mean(),3),'| sem FV:',round(d[~d.first_value_by_day7][q].mean(),3))
do=d[d.age_w>=8]
print('\nRetencao w8 (>=8 sem) por ritmo x qualidade:'); print(do.groupby(['alta',q]).ret8.agg(['count','mean']).round(3))
print('\nAtivo hoje por ritmo x qualidade (todos):'); print(d.groupby(['alta',q]).act.agg(['count','mean']).round(3))
# faixa de intensidade x reclamacao
print('\nShare de reclamacao por faixa de acoes/sem:'); print(d.groupby(pd.cut(d.avg_weekly_actions,[-.1,3,6,10,15,100]))[q].agg(['count','mean']).round(2))
# persona x qualidade
print('\nReclamacao por persona:',d.groupby('persona')[q].mean().round(2).to_dict())
# perdidos com qualidade: por faixa de semanas
c=d[~d.act]
print('\nPerdidos com problema:',int(c[q].sum()),'de',len(c))
print(c.groupby(q).weeks_active.describe()[['count','50%']])
# tamanho: seats que reportaram por conta (concentracao)
g=d.groupby('account_id')[q].agg(['sum','count']); g['r']=g['sum']/g['count']
print('\nContas MM: share de reclamacao por conta quartis',g.r.quantile([.25,.5,.75]).round(2).to_dict())
q='reported_quality_issue'
print('MM >=8sem n',len(d))
print('ret8 por qualidade:',d.groupby(q).ret8.agg(['count','mean']).round(3).to_dict('index'))
print('ret8 por FV x qualidade:'); print(d.groupby(['first_value_by_day7',q]).ret8.agg(['count','mean']).round(3))
print('ativo hoje por qualidade (todos MM):',s[s.seg=='Mid-Market'].groupby(q).act.mean().round(3).to_dict())
# ritmo por qualidade (chega ao ritmo?)
print('share ritmo por qualidade (>=8sem):',d.groupby(q).alta.mean().round(3).to_dict())
# diferenca ajustada: logit simples via tabela estratificada FV x ritmo
t=d.groupby(['first_value_by_day7','alta',q]).ret8.agg(['count','mean']).round(2); print(t)
# periodo da perda: ret8 vs ativo hoje - quem reclama sai entre sem 4-8?
c=d[~d.act]; print('perdidos(>=8sem obs) com weeks_active 4-8 por qualidade:',c.groupby(q).apply(lambda x: ((x.weeks_active>3)&(x.weeks_active<=8)).mean()).round(2).to_dict())
