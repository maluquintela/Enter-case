import pandas as pd, numpy as np
s=pd.read_pickle('seats.pkl')
d=s[(s.seg=='SMB')&~s.act].copy()
d['faixa']=pd.cut(d.weeks_active,[0,1,3,8,1000],labels=['semana 1','semanas 2-3','semanas 4-8','9+'])
t=pd.crosstab(d.faixa,d.first_value_by_day7,margins=True)
print(t); print((t/len(d)).round(3))
print('perdidos com media <=6 acoes/sem:',(d.avg_weekly_actions<=6).sum(),len(d),round((d.avg_weekly_actions<=6).mean(),3))
print('perdidos <=3 semanas:',(d.weeks_active<=3).sum(), round((d.weeks_active<=3).mean(),3))
# seats por conta SMB
a=s[s.seg=='SMB'].groupby('account_id').agg(n=('seat_id','count'),ativos=('act','sum'))
print(a.n.describe().round(1).to_dict()); print('contas com 1 seat:',(a.n==1).sum(),'de',len(a))
