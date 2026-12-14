import pandas as pd, numpy as np, sys
f=sys.argv[1]
s=pd.read_pickle('seats.pkl'); d=s[s.seg=='Mid-Market'].copy()
print('MM n',len(d),'survival',round(d.act.mean(),3))
# 1 qualidade x FV x timing
print('\n[Qualidade] ativos por FV x quality')
t=d.groupby(['first_value_by_day7','reported_quality_issue']).act.agg(['sum','count','mean']).round(2); print(t)
c=d[~d.act]
for q in [True,False]:
    x=c[c.reported_quality_issue==q].weeks_active
    print(f' perdidos quality={q}: n={len(x)} <=3sem {(x<=3).mean():.0%} 4-8 {((x>3)&(x<=8)).mean():.0%} 9+ {(x>8).mean():.0%} mediana {x.median()}')
# qualidade: so entre seats com intensidade alta?
d['alta']=d.avg_weekly_actions>10
print(d.groupby(['alta','reported_quality_issue']).act.agg(['sum','count','mean']).round(2))
# 2 persona
print('\n[Persona]'); print(d.groupby('persona').act.agg(['sum','count','mean']).round(2).sort_values('mean'))
print(d.groupby('persona').first_value_by_day7.mean().round(2).to_dict())
# 3 feature X
print('\n[Feature X] FV x featX'); print(d.groupby(['first_value_by_day7','uses_feature_x']).act.agg(['sum','count','mean']).round(2))
# 4 sponsor x FV x intensidade
print('\n[Sponsor] FV rate:',d.groupby('exec_sponsor').first_value_by_day7.mean().round(2).to_dict(),'| intens media',d.groupby('exec_sponsor').avg_weekly_actions.mean().round(1).to_dict())
# 5 efeito de conta
g=d.groupby('account_id').agg(n=('seat_id','count'),ativos=('act','sum'),fv=('first_value_by_day7','mean'))
g['surv']=g.ativos/g.n
print('\n[Conta] n contas',len(g),'seats/conta mediana',g.n.median())
p=d.act.mean(); exp_var=(p*(1-p)/g.n).mean(); print('var observada de survival por conta',round(g.surv.var(),3),'vs esperada se independente',round(exp_var,3))
print('contas com 0 ativos:',(g.ativos==0).sum(),'de',len(g),'| seats nessas contas',int(g[g.ativos==0].n.sum()))
print('survival por conta (quartis):',g.surv.quantile([.25,.5,.75]).round(2).to_dict())
print('corr(fv da conta, surv da conta)',round(g.fv.corr(g.surv),2))
# 6 coorte
d['mo']=d.onb.dt.to_period('Q'); print('\n[Trimestre onboarding] survival', d.groupby('mo').act.agg(['count','mean']).round(2).to_dict())
# 7 features_used
print(d.groupby(pd.cut(d.features_used_count,[0,2,4,6,20])).act.agg(['count','mean']).round(2))
