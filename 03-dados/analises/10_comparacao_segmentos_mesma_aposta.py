import pandas as pd, numpy as np
s=pd.read_pickle('seats.pkl')
s['alta']=s.avg_weekly_actions>10
s['ret8']=s.act | (s.weeks_active>8)
inflow={'Enterprise':100,'Mid-Market':64,'SMB':28}
price={'Enterprise':240,'Mid-Market':180,'SMB':140}
rows=[]
for seg in ['Mid-Market','SMB','Enterprise']:
    d=s[(s.seg==seg)&(s.age_w>=8)]
    r0=d.ret8.mean(); p0=d.alta.mean(); sh=d[d.alta].ret8.mean(); sl=d[~d.alta].ret8.mean()
    N=inflow[seg]; lost=N*(1-r0)
    dret=0.5*0.10*(sh-sl); saved=N*dret
    rows.append((seg,len(d),N,round(r0*100,1),round(p0*100,1),round(sh*100,1),round(sl*100,1),round(lost,1),round(lost*price[seg]*12/1000,1),round(saved,1),round(saved/lost*100,1)))
print(pd.DataFrame(rows,columns=['seg','n_obs','inflow90','ret8%','ritmo%','ret8|ritmo%','ret8|sem%','perdas_esperadas/90d','receita_anual_em_jogo_kR$','seats_salvos_base','%do_pool']).to_string(index=False))
# w8/Enterprise timing, FV, etc
e=s[s.seg=='Enterprise']; c=e[~e.act]
print('\nEnt: perdidos',len(c),'<=4sem',round((c.weeks_active<=4).sum()/len(e),3),'do onboarded; mediana semanas',c.weeks_active.median())
print('Ent FV',round(e.first_value_by_day7.mean(),3),'p(act|FV)',round(e[e.first_value_by_day7].act.mean(),3),'p(act|~FV)',round(e[~e.first_value_by_day7].act.mean(),3))
print('Ent ritmo>10 share todos',round(e.alta.mean(),3))
