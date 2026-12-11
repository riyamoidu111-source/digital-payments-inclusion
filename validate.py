"""Structural validation only, not insight analysis."""
from pathlib import Path
import pandas as pd
p=Path(__file__).resolve().parent/'janampay_journeys.csv'
d=pd.read_csv(p, keep_default_na=False, na_values=[""])
assert len(d)==100000 and d.customer_id.nunique()==20000 and d.journey_id.is_unique
static=['age','gender','income','area','education','digital_literacy','financial_literacy','english_proficiency','preferred_language','smartphone_access','prior_digital_payment_experience','unsafe_payment_behaviour','registered_at_start']
assert d.groupby('customer_id')[static].nunique().max().max()==1
reg=d.journey_type.eq('Registration'); human=d.assistance_received.eq('Human'); success=d.outcome.eq('Successful')
assert (reg==~d.registered_before).all()
assert (d.registered_after==(d.registered_before|(reg&success))).all()
prev=d.groupby('customer_id').registered_after.shift(); assert (d.loc[prev.notna(),'registered_before']==prev.dropna()).all()
assert d.loc[reg,'amount_inr'].isna().all() and d.loc[~reg,'amount_inr'].between(1,100000).all()
assert (d.staff_id.notna()==human).all() and (d.handling_minutes.notna()==human).all()
assert (d.failure_reason.isna()==success).all()
assert (~d.assistance_requested|d.assistance_required).all()
assert (~human|(d.human_assistance_available&d.assistance_requested)).all()
assert (d.independent_payment_success==(~reg&success&d.assistance_received.eq('None'))).all()
assert d.journey_duration_minutes.gt(0).all()
assert pd.to_datetime(d.journey_datetime).is_monotonic_increasing
assert d.shape[1]==38
assert d.customer_id.notna().all() and d.journey_id.notna().all()
assert d.assistance_received.isin(['None','Automated','Human']).all()
assert (d.waiting_minutes.notna()==d.assistance_received.ne('None')).all()
assert (d.assistance_received.ne('None')==d.assistance_requested).all()
assert (d.service_target_minutes==pd.to_datetime(d.journey_datetime).dt.month.map(lambda m: 10 if m<=6 else 5)).all()
assert (d.previous_successful_payments==((~reg&success).astype(int).groupby(d.customer_id).cumsum()-(~reg&success).astype(int))).all()
assert (d.loc[d.smartphone_access.eq('None'),'outcome']!='Successful').all()
print('Structural checks passed. No substantive findings calculated.')
