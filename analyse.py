import pandas as pd
from pathlib import Path
import hashlib
p=Path('janampay_journeys.csv')
x=pd.read_csv(p,keep_default_na=False)
print('SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),'shape',x.shape,'people',x.customer_id.nunique())
x['ok']=x.outcome.eq('Successful')
y=x[x.journey_type!='Registration'].copy()
print('Preparation: all',len(x),'payment attempts',len(y),'registration',len(x)-len(y))
for keys in [['journey_type'],['outcome']]:
 print(x.groupby(keys).agg(n=('ok','size'),success=('ok','sum'),people=('customer_id','nunique')))
for keys in [['assistance_received'],['difficulty','assistance_received'],['service_target_minutes','assistance_received'],['digital_literacy','language_barrier'],['financial_literacy'],['income']]:
 print(y.groupby(keys).agg(n=('ok','size'),success=('ok','sum'),rate=('ok','mean'),people=('customer_id','nunique')))
h=y[y.assistance_received=='Human'].copy(); h['handling_minutes']=pd.to_numeric(h.handling_minutes)
print(h.groupby('service_target_minutes').handling_minutes.agg(['count','sum','mean']))
print('Manual slice',x.iloc[:20].outcome.value_counts())
# independent standard-library recomputation
import csv,collections
c=collections.Counter(); d=collections.Counter()
with p.open(newline='') as f:
 for r in csv.DictReader(f):
  c[r['outcome']]+=1
  if r['journey_type']!='Registration': d[(r['difficulty'],r['assistance_received'],r['outcome'])]+=1
assert c['Successful']==int(x.ok.sum()) and sum(c.values())==len(x)
assert d[('True','Human','Successful')]==int(y[(y.difficulty)&(y.assistance_received=='Human')].ok.sum())
assert sum(v for k,v in d.items() if k[:2]==('True','Human'))==len(y[(y.difficulty)&(y.assistance_received=='Human')])
print('Cross-checks standard library:',c, d)
import json
x['age_band']=x.age.ge(60).map({True:'60+',False:'Under 60'})
y=x[x.journey_type!='Registration'].copy()
summary={'synthetic':True,'period':'2025','source':p.name,'payment_journeys':len(y),'groups':{}}
for keys in [['digital_literacy'],['language_barrier'],['financial_literacy'],['english_proficiency'],['income'],['area'],['gender'],['age_band'],['education'],['digital_literacy','language_barrier'],['difficulty','assistance_received'],['service_target_minutes','assistance_received']]:
 g=y.groupby(keys).agg(n=('ok','size'),success=('ok','sum'),people=('customer_id','nunique'),need=('assistance_required','sum'))
 g['success_pct']=100*g.success/g.n; g['need_pct']=100*g.need/g.n
 print(keys,g.to_string()); summary['groups']['+'.join(keys)]=g[g.people>=3].reset_index().to_dict('records')
u=y.drop_duplicates('customer_id'); print('Safety proxy distinct payment users',u.groupby('financial_literacy').unsafe_payment_behaviour.agg(['size','sum','mean']))
print('Difficulty by prior success and target',y.assign(prior=y.previous_successful_payments.gt(0)).groupby(['service_target_minutes','prior']).difficulty.agg(['size','sum','mean']))
print('Need by difficulty',y.groupby('difficulty').assistance_required.agg(['size','sum','mean']))
Path('summary.json').write_text(json.dumps(summary,indent=2))
