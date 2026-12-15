# Kalman filtering my own weight loss during National Service

I enlisted in 2024 as a PES BP recruit (BMI > 27.0) and went through an extended physical training programme (Obese BMT) before my posting. I weighed myself twice a week for 26 weeks and went from 100.2 kg to 82.6 kg (17.6 kg loss).

I decided to create this project to determine: given noisy, twice-weekly readings with gaps, what was my true weight and true rate of weight loss on any given day, and when did the rate actually change?

![Raw weigh-ins](figures/raw.png)

---

## Background
Enlistees graded PES BP go through a longer basic training programme built around progressive physical conditioning, with BMI reviewed at the end. I did Obese BMT in the SAF, then was posted to the SCDF for the Rota Commander Course.

| Period | Phase |
| --- | --- |
| 24 Jan 2024 - 8 Jun 2024| Obese BMT |
|9 Jun 2024 - 16 Jun 2024 | Break between postings|
| 17 Jun 2024 onwards | Rota Commander Course |

## Data
- 52 scheduled weigh-ins, every Wednesday and Sunday, from 24 Jan to 21 Jul 2024
- 49 recorded, weigh-ins 17, 32 and 50 were missed
- Missed weigh-ins are left as gaps and excluded from the analysis, not filled in.


## Questions
1. What was my underlying weight on each day, once noise (water, time of day, etc.) is separated out?
2. Did the rate of loss slow as weight fell?
3. Where did the rate of loss genuinely change, and do those points line up with any known pre-registered events, or change of training regimen?


## Method
A local linear trend model, estimated with a Kalman filter written from scratch in **NumPy**, checked against **statsmodels**.


## Results

In progress.


## Limitations
- One person, one period.
- Scale weight is measured, without consideration of body fat percentage.
- No intake data, so maintenance calories cannot be estimated.
- Training load, routine and organisation all changed between phases (SAF to SCDF), so a change in the rate of loss can't be attributed to a single cause.
- The Rota Commander Course phase covers only about 10 readings, so its rate estimate will be uncertain.


