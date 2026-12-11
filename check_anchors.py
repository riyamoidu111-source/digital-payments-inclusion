import pandas as pd
from pathlib import Path
import sys
p=Path(sys.argv[1] if len(sys.argv)>1 else 'janampay_journeys.csv')
d=pd.read_csv(p,keep_default_na=False)
c=d.drop_duplicates('customer_id')
for label, subset, col, ref in [('Women',c[c.gender=='Woman'],'prior_digital_payment_experience',36),('Men',c[c.gender=='Man'],'prior_digital_payment_experience',54),('Low income',c[c.income=='Low'],'prior_digital_payment_experience',43),('Middle/high income',c[c.income!='Low'],'prior_digital_payment_experience',56),('Non-registration journeys',d[d.journey_type!='Registration'],'difficulty',13.4),('Unsafe behaviour',c,'unsafe_payment_behaviour',8)]:
    n=int(subset[col].sum()); den=len(subset); rate=100*n/den
    print(f'{label}: {n}/{den} = {rate:.2f}%; reference {ref}%; difference {rate-ref:+.2f} pp')
