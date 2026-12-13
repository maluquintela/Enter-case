import pandas as pd, numpy as np, sys
f=sys.argv[1]
s=pd.read_excel(f,sheet_name='seats',header=3)
m={'enterprise':'Enterprise','ent':'Enterprise','mm':'Mid-Market','mid market':'Mid-Market','mid-market':'Mid-Market','smb':'SMB'}
s['seg']=s.segment.astype(str).str.strip().str.lower().map(m)
print('sem segmento:',s.seg.isna().sum(), '| total',len(s))
s['onb']=pd.to_datetime(s.onboarded_date); s['last']=pd.to_datetime(s.last_active_date)
ext=pd.Timestamp('2026-05-31')
s['age_w']=((ext-s.onb).dt.days/7)
s['dsl']=(ext-s.last).dt.days
s['act']=(s.status=='active')
print(s.status.value_counts().to_dict())
print('NaN por coluna:\n',s[['first_value_by_day7','avg_weekly_actions','features_used_count','last_active_date','weeks_active']].isna().groupby(s.seg).sum())
# A. cadencia
for seg in ['SMB','Mid-Market','Enterprise']:
    a=s[(s.seg==seg)&s.act]
    q=a.avg_weekly_actions.quantile([.1,.25,.5,.75,.9]).round(1).to_dict()
    d=a.dsl
    print(f'\n[{seg}] ativos n={len(a)} avg_weekly_actions quantis {q}  media={a.avg_weekly_actions.mean():.1f}')
    print('  dias desde ultimo uso: <=3d {:.0%} | 4-7d {:.0%} | 8-14d {:.0%} | 15-21d {:.0%} | >21d {:.0%} | mediana {}d'.format(
        (d<=3).mean(),((d>3)&(d<=7)).mean(),((d>7)&(d<=14)).mean(),((d>14)&(d<=21)).mean(),(d>21).mean(),d.median()))
    print('  ativos com avg_weekly_actions<=3: {:.0%}; <=5: {:.0%}'.format((a.avg_weekly_actions<=3).mean(),(a.avg_weekly_actions<=5).mean()))
    c=s[(s.seg==seg)&~s.act]
    print(f'  churned n={len(c)} avg_weekly_actions mediana {c.avg_weekly_actions.median():.1f} | dias desde ultimo uso mediana {c.dsl.median()}')
s.to_pickle('seats.pkl')
