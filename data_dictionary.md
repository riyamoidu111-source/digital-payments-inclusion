# Data dictionary — synthetic JanamPay

Boolean values are True/False. Blank means not applicable, not zero. Customer attributes through registered_at_start are fixed within customer ID.

| Column | Meaning | Values / units |
|---|---|---|
| journey_id | Unique attempt ID | J000001 etc |
| customer_id | Stable synthetic person ID | C00001 etc |
| age | Age at cohort creation | 18–80 years |
| gender | Synthetic gender category | Woman; Man; Other/not stated |
| income | Income band proxy | Low; Middle; High |
| area | Residential area | Rural; Semi-urban; Urban |
| education | Education band | None/primary; Secondary; Higher |
| digital_literacy | Modelled digital skill | Low; Medium; High |
| financial_literacy | Modelled financial skill | Low; Medium; High |
| english_proficiency | Modelled English skill | Low; Medium; High |
| preferred_language | Language preference | English; Hindi; Regional |
| smartphone_access | Device access | Own; Shared; None |
| prior_digital_payment_experience | Experience before observation | Boolean |
| unsafe_payment_behaviour | Fixed safety behaviour proxy | Boolean |
| registered_at_start | Registration before observation | Boolean |
| journey_datetime | Attempt start, fictional local time | 2025 timestamp |
| registered_before | State before attempt | Boolean |
| registered_after | State after attempt | Boolean |
| journey_type | Attempt category | Registration; UPI transfer; QR payment; Account/IFSC transfer |
| amount_inr | Attempted amount | INR integer; blank registration |
| interface_language | Selected interface language | English; Hindi |
| preferred_language_supported | Preference available | Boolean |
| language_barrier | Modelled actual barrier | Boolean |
| technical_issue | Technical/connectivity issue | Boolean |
| difficulty | Any modelled difficulty | Boolean |
| assistance_required | Modelled need | Boolean |
| assistance_requested | Request made | Boolean |
| human_assistance_available | Human channel available | Boolean |
| assistance_received | Recorded support channel | None; Automated; Human |
| staff_id | Synthetic assigned human agent | S01–S30; blank otherwise |
| queue_proxy | Sampled demand proxy | Nonnegative integer; blank outside hours |
| service_target_minutes | Current management target | 10 or 5 minutes |
| waiting_minutes | Support wait | Minutes; blank without assistance |
| handling_minutes | Human handling time | Minutes; blank nonhuman |
| journey_duration_minutes | Total modelled duration | Minutes |
| previous_successful_payments | Earlier successful in-period payments | Nonnegative integer |
| outcome | Attempt result | Successful; Failed; Abandoned |
| failure_reason | Model attribution | No device access; Technical/connectivity; Language; Unmet assistance; Digital knowledge; Other/unknown; blank successful |
| independent_payment_success | Successful payment without recorded assistance | Boolean |
