# JanamPay — synthetic evidence — analysis update 14 December 2026
All observations are outputs of fictional rules, not real customer behaviour. Source for every row: janampay_journeys.csv; period calendar 2025. Payment filter P = journey_type != Registration (88,904 retained of 100,000; 11,096 registration rows excluded only for payment questions). No missing-value imputation. Rates use journeys, not unique people. See analysis_results.txt for distinct-person counts and reproducible filters. Observations below are observed (synthetic); decision implications are inferred.

| Question | Numerical answer and filter | Check | Classification | Decision implication |
|---|---|---|---|---|
| How successful are journeys? | All rows: 87,704/100,000 = 87.70%; P: 79,068/88,904 = 88.94% | Standard-library outcome counts and sum of payment types; manual first 20 rows 17/20 (85%) checks slice only | Emergent aggregate of registration, device and difficulty rules | Separate registration from payment KPIs |
| Does human support look beneficial? | P: Human 1,916/3,122 = 61.37%; None 73,667/79,192 = 93.02%; restrict difficulty=True: Human 1,916/3,122 vs None 2,847/5,447 = 52.27% | Standard-library grouped counts | Emergent misleading aggregate: selection into support plus difficulty and handling rules; no causal inference | Compare comparable difficulty groups, not raw channel averages |
| Which overlapping barriers matter? | P: Low digital literacy + language_barrier=True 3,759/4,710 = 79.81% vs High + False 19,149/20,547 = 93.20% | Group totals reconcile to payment count | Planted directions P1/P3; joint magnitude emergent, not proof of interaction beyond model | Prioritise accessible language and training pilot |
| What scale of unmet support is visible? | P, difficulty=True, assistance_received=None: 5,447 journeys, 4,560 distinct people; 2,600 unsuccessful | Standard-library grouped outcomes | Emergent scale from sampling, need, request and availability rules; no assistance does not necessarily mean requested | Investigate access and escalation rather than assume staffing shortage |
| Did shorter targets coincide with worse human-assisted payment outcomes? | P, Human: target 10: 906/1,488 = 60.89%; target 5: 1,010/1,634 = 61.81%. Mean handling 7.93 vs 6.61 minutes | Counts and handling sums in output | Emergent interaction of target period, changing prior-payment composition and handling rules; no direct period-success rule; descriptive, not causal | Do not assume longer targets necessarily improve outcomes; pilot quality guardrails |
| Is financial literacy associated with payment completion? | P: Low 18,700/21,069 = 88.76%; High 25,396/28,510 = 89.08% | Group totals | Emergent association; no direct effect planted | Safety training merits separate validation; completion cannot establish its benefit |

## Claim tests
- Firm record (student-authored senior management): shorter target increases productivity and reduces operating costs. **Can't tell**. Human payment handling averages 7.93 vs 6.61 minutes, but no shift hours, repeat-contact linkage, cost or total productivity measure. Do not promise savings.
- Employee record: follow-up calls increase time rather than reduce it. **Can't tell**. Journey IDs and prior successful payment counts do not identify repeated calls about the same issue. Obtain linked case records.
- AI recommendation from conversation, 14 December: “additional assistance should be allocated primarily according to actual customer needs rather than demographic identity alone”. **Can’t tell** whether this allocation policy improves outcomes: no policy comparison was simulated. Descriptive support: need rates 31.89% (low digital literacy + language barrier) versus 4.74% (high digital literacy + no barrier); low/high income 13.84%/13.94%. Test allocation in a pilot; preserve chat provenance. 

## Checks and limits
1. Student manual count AK2:AK21: 17 successful, 3 failed, 0 abandoned; 85%; matches Python. Preserve original dated photo. Slice only.
2. Standard-library CSV recomputation: 87,704 successful, 7,383 failed, 4,913 abandoned; sum 100,000; matches pandas.
3. Standard-library CSV recomputation of difficult human-assisted payment group: 1,916 successful / 3,122; matches pandas.
No actual staffing capacity, costs, intervention outcomes, recurring deductions, fraud losses or causal effects. Obtain real consented longitudinal records, linked cases, staff shifts, queue and costs, and test a costed pilot before scaling. No final board verdict yet. The earlier constructed AI claim was replaced with a genuine recommendation; its effectiveness remains untested. 

## Additional subgroup evidence
See analysis_results.txt and summary.json for exact numerators, denominators, distinct-person counts and filters. P, 2025 throughout. Low digital literacy: 21,510/25,331 successful (84.92%); high: 23,214/25,204 (92.10%). Age 60+: 4,862/29,956 need assistance (16.23%); under 60: 7,233/58,948 (12.27%). Low literacy + language barrier: 1,502/4,710 need assistance (31.89%); high literacy without barrier: 974/20,547 (4.74%). These are descriptive consequences of planted difficulty and demographic mechanisms, not causal findings. Safety proxy among distinct payment users: low financial literacy 688/4,492 (15.32%), high 104/6,010 (1.73%); planted P2.

## Emergent composition finding
P, target=10: 16,719/40,507 (41.27%) journeys had no prior successful in-period payment; target=5: 4,451/48,397 (9.20%). Difficulty among those without prior success was 3,279/16,719 (19.61%) and 887/4,451 (19.93%), respectively; with prior success 3,971/23,788 (16.69%) and 7,022/43,946 (15.98%). The changing mix interacts with the planted learning and calendar target rules; it was not directly assigned as a period-specific mix. This is a reason not to attribute period comparisons to target changes alone. Check: counts sum to 88,904.

## Student decision, 14 December
Retain five minutes for routine enquiries, flexible handling for actual needs, targeted outreach to potentially disadvantaged groups; pilot before permanent implementation. No staffing or cost benefit established.
