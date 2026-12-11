"""JanamPay fictional synthetic world. Generate only; no substantive analysis."""
import numpy as np
import pandas as pd
from pathlib import Path
import hashlib
SEED=20261211
N=20000
M=100000
OUT=Path(__file__).resolve().parent
rng=np.random.default_rng(SEED)
def pick(values, probs): return str(rng.choice(values,p=probs))
def chance(p): return rng.random()<np.clip(p,0,1)
def generate():
    people=[]
    for i in range(N):
        gender=pick(['Woman','Man','Other/not stated'],[.49,.49,.02])
        income=pick(['Low','Middle','High'],[.4,.4,.2])
        area=pick(['Rural','Semi-urban','Urban'],[.45,.25,.30])
        age=int(rng.integers(18,81))
        education=pick(['None/primary','Secondary','Higher'],[.25,.45,.30] if income=='Low' else [.10,.45,.45])
        digital=pick(['Low','Medium','High'],[.45,.40,.15] if age>=60 or education=='None/primary' else [.15,.45,.40])
        financial=pick(['Low','Medium','High'],[.45,.40,.15] if education=='None/primary' else [.20,.45,.35])
        english=pick(['Low','Medium','High'],[.55,.35,.10] if area=='Rural' else [.25,.45,.30])
        language=pick(['English','Hindi','Regional'],[.10,.35,.55] if english=='Low' else [.45,.30,.25])
        phone=pick(['Own','Shared','None'],[.78,.17,.05] if income=='Low' else [.94,.05,.01])
        # Marginal reference rates have different denominators; additive centered approximation.
        prior=chance(.45+{'Woman':-.09,'Man':.09,'Other/not stated':0}[gender]+(-.078 if income=='Low' else .052))
        unsafe=chance({'Low':.15,'Medium':.07,'High':.02}[financial])
        registered=phone!='None' and chance(.80 if prior else .35)
        people.append(dict(customer_id=f'C{i+1:05}',age=age,gender=gender,income=income,area=area,education=education,digital_literacy=digital,financial_literacy=financial,english_proficiency=english,preferred_language=language,smartphone_access=phone,prior_digital_payment_experience=prior,unsafe_payment_behaviour=unsafe,registered_at_start=registered))
    # Every person has at least one journey; additional journeys weighted by initial experience/access.
    weights=np.array([(2 if p['prior_digital_payment_experience'] else 1)*(.35 if p['smartphone_access']=='None' else 1) for p in people]); weights/=weights.sum()
    ids=np.concatenate([np.arange(N),rng.choice(N,M-N,p=weights)])
    minutes=rng.integers(0,365*1440,size=M)
    order=np.argsort(minutes,kind='stable')
    registered=[p['registered_at_start'] for p in people]; successes=np.zeros(N,dtype=int)
    rows=[]
    for j,k in enumerate(order):
        i=int(ids[k]); p=people[i]; dt=pd.Timestamp('2025-01-01')+pd.Timedelta(minutes=int(minutes[k])); hour=dt.hour
        target=10 if dt.month<=6 else 5
        before=registered[i]; previous=int(successes[i]); access=p['smartphone_access']!='None'
        kind=pick(['UPI transfer','QR payment','Account/IFSC transfer'],[.40,.45,.15]) if before else 'Registration'
        amount=None if kind=='Registration' else int(np.clip(round(rng.lognormal(6.5 if kind!='Account/IFSC transfer' else 8,1)),1,100000))
        supported=p['preferred_language']!='Regional'; selected=p['preferred_language'] if supported else ('Hindi' if p['english_proficiency']=='Low' else 'English')
        barrier=not supported and chance(.65 if p['english_proficiency']=='Low' else .35)
        technical=chance(.03); difficulty=chance({'Low':.25,'Medium':.12,'High':.05}[p['digital_literacy']]+(.15 if barrier else 0)-min(.04,.01*previous)) or technical or not access
        required=difficulty and chance(.80); requested=required and chance(.80)
        open_hours=8<=hour<22
        workload=int(rng.poisson(12 if 17<=hour<21 else 5)) if open_hours else None
        high=open_hours and workload>=10
        available=bool(open_hours and chance(.70 if high else .90))
        assistance='None'; staff=None; wait=None; handling=None
        if requested:
            if available and chance(.65):
                assistance='Human'; staff=f'S{int(rng.integers(1,31)):02}'
                wait=round(float(rng.uniform(1,5)+.7*workload),2)
                handling=round(float(min(target+2,max(1,rng.normal(8 if difficulty else 4,2)))),2)
            else: assistance='Automated'; wait=round(float(rng.uniform(.1,1)),2)
        # Unsuccessful outcome probabilities; assistance is beneficial but capped by actual time.
        failprob=.04 if not difficulty else .45
        if assistance=='Human': failprob*=.70 if handling>=6 else .90
        if technical: failprob=max(failprob,.65)
        if not access: failprob=1
        abandonprob=.35+(.15 if wait is not None and wait>10 else 0)
        if not access: abandonprob=.75
        outcome='Successful' if not chance(failprob) else ('Abandoned' if chance(abandonprob) else 'Failed')
        reason=None
        if outcome!='Successful':
            reason='No device access' if not access else 'Technical/connectivity' if technical else 'Language' if barrier else 'Unmet assistance' if required and assistance!='Human' else 'Digital knowledge' if difficulty else 'Other/unknown'
        if outcome=='Successful':
            if kind=='Registration': registered[i]=True
            else: successes[i]+=1
        duration=round(float(rng.uniform(1,4)+(3 if difficulty else 0)+(wait or 0)+(handling or 0)),2)
        rows.append(dict(journey_id=f'J{j+1:06}',**p,journey_datetime=dt,registered_before=before,registered_after=registered[i],journey_type=kind,amount_inr=amount,interface_language=selected,preferred_language_supported=supported,language_barrier=barrier,technical_issue=technical,difficulty=difficulty,assistance_required=required,assistance_requested=requested,human_assistance_available=available,assistance_received=assistance,staff_id=staff,queue_proxy=workload,service_target_minutes=target,waiting_minutes=wait,handling_minutes=handling,journey_duration_minutes=duration,previous_successful_payments=previous,outcome=outcome,failure_reason=reason,independent_payment_success=kind!='Registration' and outcome=='Successful' and assistance=='None'))
    df=pd.DataFrame(rows)
    df['amount_inr']=df.amount_inr.astype('Int64'); df['queue_proxy']=df.queue_proxy.astype('Int64')
    path=OUT/'janampay_journeys.csv'; df.to_csv(path,index=False,lineterminator='\n')
    print(f'Generated {path.name}; SHA256 {hashlib.sha256(path.read_bytes()).hexdigest()}')
if __name__=='__main__': generate()
