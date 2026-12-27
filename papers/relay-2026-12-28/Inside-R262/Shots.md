# A 24-tick test that discards the fastest arrival

**R262 · Prospective experiment · No observations collected**

[Guide](README.md) · [Replay](shots.py) · [Predictions and checks](shots.txt)

Can a receiver identify which of three fixed scattering rules is running from the **later** arrivals alone? The proposed test uses one fixed input, two sites of initial separation and a detector with five time gates. All three rules have a fastest path. Discarding it makes the result depend on the rest of the walk.

## Prepare and count

At the origin launch one excitation in $(R+L)/\sqrt2$, with $R,L$ here denoting right and left internal modes. On every tick apply the same coin at every site,

```math
C=\begin{pmatrix}c&s\\s&-c\end{pmatrix},
\qquad s=\sqrt{1-c^2},\qquad c\in\{0.4,0.5,0.6\}.
```

Shift the two components one site right and left respectively. After every shift swap all modes at $x\ge 2+\lceil t/2\rceil$ into fresh empty outputs. Remove them even if detection fails. Keep the interior free of reflections and start each trial afresh.

The boundary advances at odd ticks. At an even tick $2k$ a first crossing is possible only at $x=2+k$, which must be even by walk parity. Route the first possible arrival at tick 4 to a separate dump. Count at most one click per trial across ticks **8, 12, 16, 20 and 24**. A missed excitation must never return. No selection on the dump outcome is allowed.

## A decision rule fixed in advance

For **5,000 independent signal trials** with the same hidden setting, let $K$ count trials with a late click. Use the following rule only if the controls below pass.

| Setting | Ideal late probability | Allowed click probability | Report this setting for $K$ |
|---|---|---|---|
| 0.4 | 0.000918055 | 0 to 0.0022 | 0 through 21 |
| 0.5 | 0.010811317 | 0.0073 to 0.0121 | 22 through 99 |
| 0.6 | 0.064157238 | 0.0447 to 0.0655 | 160 through 399 |

Report **no verdict** for 100 through 159 or at least 400. A low count can also arise from a broken source. The test assumes a working source and one of the three specified settings.

Let $p$ be the ideal late probability and $p'$ its value before detection in the apparatus. Require a separately justified absolute tolerance $|p'-p|\le0.00025$. Assume stable detection diagonal in the arrival bins, with click probability at least 0.70 given any one occupied late bin and at most 0.001 across the whole gate given no late excitation. The observed rate then lies between $0.70p'$ and $p'+0.001$. The table rounds these envelopes outwards. Gate interference, drift, source errors beyond the tolerance or a detector that reflects the missed part invalidate this calculation.

## Audit the receiver

Interleave the signal trials with 10,000 blank trials and 200 trials for each of the five known single-excitation reference bins. Shuffle the labels before data collection. Use identical gates and ensure the controls reproduce the detector response to empty and occupied signal outputs, including any effect of the earlier dump. Reject the run if more than one blank clicks or if any reference bin yields fewer than 165 clicks. This gives **16,000 trials in total**. These controls alone cannot certify the assumed walk tolerance.

Under independent trials with stable probabilities, the chance of passing a bad blank rate is bounded by the probability of at most one click in 10,000 at rate 0.001. The corresponding bound per bad occupied bin is the probability of at least 165 clicks in 200 at rate 0.70. For each setting with valid detector rates, use the lower endpoint for the lower tail of $K$ and the upper endpoint for its upper tail. Binomial monotonicity follows by generating each click from a uniform draw below the rate.

The largest sum of signal tails is below 0.003799, counting a signal abstention as a miss. Adding the blank and five reference bounds gives **less than 0.004482** for the probability that one planned run passes calibration and reports a wrong setting, under the stated assumptions. This is an unconditional error bound. It gives neither a probability that calibration will pass nor a confidence level conditional on passing. Repeating until a desired verdict appears needs a new analysis.

## How the predictions were checked

The [replay](shots.py) propagates both input columns from the origin. Stack every removed row in a matrix $Y$ and let $S$ contain the survivors. For any complex unit polarization $v$, the cumulative probability is $v^\dagger Y^\dagger Yv$. The replay checks $Y^\dagger Y+S^\dagger S=I$ after every shift at starting separations 1 through 4. The late Gram excludes the tick of first possible contact while retaining its removal from the walk.

For $c=A/D$, put $B=D^2-A^2$. At tick $t$ the two rows per site have the form $(a,b\sqrt B)$ and $(d\sqrt B,e)$ divided by $D^t$, with integer coefficients. This gives integer Gram arithmetic after factoring $\sqrt B$ from the off-diagonal entries. Integer square-root bounds certify the late probabilities used in the detector envelopes. Binomial tails are summed as exact fractions. A separate complex launch checks the propagated matrices numerically.

The experiment discriminates three finite walk models. It cannot establish an infinite-time transition, recover an arbitrary unknown state or identify a gravitational horizon.
