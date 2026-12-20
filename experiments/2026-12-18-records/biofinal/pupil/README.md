# Can small light changes predict the pupil's response to a larger change on another day?

[Eight follow-ups](../README.md) · [Reproduction and data access](../SOURCES.md)

**On brightening, a simple positive delay was useful. The proposed variation in rate across light levels did not improve mean absolute error over a constant rate. On dimming, even the direction sometimes failed.** This is a test of one quantitative prediction in ten people. The two sessions come from the same study and the same people as the companion [shared timing analysis](../eye/README.md).

## Prediction and results

Each comparison takes two different starting brightnesses to one final brightness. Count the time until the pupil first reaches the **same diameter** in both responses. Subtract the arrival time from the nearer start from that from the farther start. A positive delay means the farther start took longer.

| Final input in cd/m² | Far versus near start | Delays measured | Scorable with rates | Positive among scorable | Median measured delay | Median primary prediction |
|---|---|---:|---:|---:|---:|---:|
| 43, brightening | 8 versus 22 | 8/10 | 7/10 | 7/7 | 50.41 ms | 35.24 ms |
| 1, dimming | 36 versus 22 | 10/10 | 9/10 | 6/9 | 74.86 ms | 24.81 ms |

The following errors use exactly the same people for every predictor within each direction. The primary comparison uses a halfway diameter mark and a rate estimated over 50% to 75% of the calibration response. MAE is the mean of individual absolute errors. MedAE is their median. Smaller is better.

| Predictor in scores.csv | Bright MAE, ms | Bright MedAE, ms | Dim MAE, ms | Dim MedAE, ms |
|---|---:|---:|---:|---:|
| Equal arrival times, zero | 78.04 | 50.41 | 405.75 | 221.44 |
| **Varying rate, linear** | **55.27** | **61.65** | **451.41** | **213.09** |
| Constant rate, linear_flat | 52.38 | 29.07 | 408.28 | 218.31 |
| Varying rate, log | 58.60 | 49.76 | 415.42 | 228.33 |
| Constant rate, log_flat | 48.96 | 61.29 | 405.56 | 229.90 |

* Brightening gave smaller individual errors than zero delay in 6/7 cases for the primary model and 7/7 for the constant linear rate. The primary model beat the constant linear rate in 3/7. Its MAE improved on zero while its MedAE worsened. One near response began beyond the mark, and another set of pooled baselines had the wrong order. A third case had a measured positive delay but no valid rate at 15.
* Dimming gave smaller individual errors than zero in 5/9 cases for the primary model. Three people had negative delays, impossible for this positive-rate prediction in the absence of error. One case lacked a rate at 36. One of the negative delays alone contributed 451.00 ms of excess absolute error over zero, exceeding the net excess across the nine people. Its slow rate at 36 came from a single usable direction. It predicted +451.00 ms against −221.44 ms observed. Two large positive delays also exceeded 1,200 ms against forecasts under 41 ms. All are retained.
* With marks at one third and two thirds, the primary rate still beat zero on brightening MAE and lost on dimming MAE. The earlier 25% to 62.5% calibration interval gave halfway-mark MAEs of 41.45 ms versus 86.54 ms for zero on brightening and 422.23 versus 405.75 ms on dimming. Eligibility changed to 6 and 9 people. These checks reuse responses and cannot establish a preferred coordinate or rate interval.

## Model

Let $L$ denote screen luminance, $g(L)=L$ for the primary model or $g(L)=\ln L$ for the alternative, using numerical values in cd/m². Suppose a scalar state $x$ starts at $g(L_{start})$, approaches $g(F)$ under fixed final input $F$, and satisfies

$$
\frac{dx}{dt}=r(x)[g(F)-x],\qquad r(x)>0.
$$

Assume both responses travel along the same branch, diameter identifies the same downstream state on both, and any onset lag is common. Set $s=-\ln |x-g(F)|$ using a fixed distance unit. Then $ds/dt=r(x)$. The time from the near state to the mark cancels, leaving just the far-to-near transit. In particular the prediction is positive and independent of the downstream mark.

Use luminance knots $(L_0,L_1,L_2)=(8,15,22)$ for 43 and $(36,29,22)$ for 1. Write $D_i=|g(L_i)-g(F)|$, $w_i=\ln(D_i/D_{i+1})$, and $r_i$ for the estimated rate at knot $i$. Linear interpolation of reciprocal rate in $s$ gives

```math
\widehat{\Delta t}=\sum_{i=0}^{1}\frac{w_i}{2}\left(\frac{1}{r_i}+\frac{1}{r_{i+1}}\right),\qquad
\widehat{\Delta t}_{flat}=\frac{\ln(D_0/D_2)}{\mathrm{median}(r_0,r_1,r_2)}.
```

Both models use log **distance**. The log alternative also transforms the input before taking the distance. No rate at either tested final input enters the estimates.

## How compare.py implements the test

1. Use a transition when at least one eye has positive finite diameter and gaze within 2° through the complete −250 to 5148 ms window. Average both valid eyes or use the one valid eye. Within person, session and light transition, take the pointwise median and apply a centred 25-sample moving average at 500 Hz with nearest-value edge padding. Require at least three usable repetitions per curve. This produced 839 nonempty groups from 5,669 usable transitions before the three-repeat threshold.
2. For session one, estimate each knot's rate from neighbouring inputs 7 cd/m² above and below it. On each smoothed curve take baseline $b$ over $[-200,0)$ ms and endpoint $z$ over $[4500,5100]$ ms, both medians. Require change in the expected direction. Let $C(q)$ be the first directed crossing of $b+q(z-b)$. Use
   $$
   r=\frac{\ln 2}{C((1+p)/2)-C(p)},\qquad p=0.5\ \text{or}\ 0.25.
   $$
   Require a positive finite interval. Use the median of the available rates at each knot, accepting one direction if necessary. Require all three knots. This estimates a half-time over a finite response. Treating it as a local rate in the model coordinate is an assumption.
3. For session two, pool raw valid pre-step diameter samples over $[-200,0)$ ms across all subsequent destinations at each prior level, requiring at least three transitions. Denote the medians by $B_L$. Set the mark $M=(1-f)B_{22}+fB_F$, primarily $f=1/2$. Require the expected baseline ordering and both smoothed response baselines strictly on the starting side of the mark. Day-two baselines therefore calibrate the mark. Day-two arrival times play no role in rate fitting.
4. For every crossing, take the first consecutive pair strictly before and at or beyond the mark in the expected direction whose second timestamp is at least 100 ms. Linearly interpolate within the pair. Compute delay as far minus near, retaining either sign. The interpolation does not establish sub-sample accuracy. A response may overshoot or recross.
5. In scores.csv, available counts measured contrasts, eligible counts measured contrasts with all rates, positive counts strictly positive eligible delays, and wins0 counts strictly smaller absolute error than predicting zero. The columns obs and pred are separate medians across eligible participants.

## Limits and replay

The model assumes stable rates between days and across response amplitudes. Directional differences, adaptation, stimulus-dependent onset latency, a nonlinear diameter readout, and incomplete settling can each affect the test. Every person saw the same schedule within a given session, with different schedules between sessions. Thus the ten people do not provide ten independent schedules. This exploratory analysis uses the local [plan](PLAN.md) and gives descriptive errors without calibrated uncertainty. It cannot identify a biological mechanism or rule out measurement error.

The data come from J. D. Coutinho, J. Huang, P. Lefèvre, G. Blohm and D. P. Munoz (2025), [Main Sequence of Human Luminance-evoked Pupil Dynamics](https://doi.org/10.1162/jocn_a_02296), [OSF data](https://osf.io/vrch6/). The transfer model and tests here are a secondary analysis.
