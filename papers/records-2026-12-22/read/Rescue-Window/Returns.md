[All studies](../../ORDER.md) · [Original source](../../collection/Rescue-Window/Returns.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Predicting a switch from four pulses that all return

**Local research note · 21 December 2026 · [D] Derivation with [P] checked identities**

[Overview](README.md) · [Why three rates can fail](OneRecord.md) · [Lean](../../collection/Rescue-Window/FourReturns.lean) · [Calculator](../../collection/Rescue-Window/forecast.py) · [Numerical tests](../../collection/Rescue-Window/results.txt)

A bistable device is prepared the same way each time. A constant pulse pushes it toward a switch. When the pulse ends, restore the same rescue setting and time the return to a fixed marker. The question is how long a pulse would put it exactly on the boundary between returning and switching. The marker can be at an unknown physical state. The same crossing must be identifiable in every trial.

**The observable is the time from the end of a pulse to the return crossing.** Total delay to a fully switched state is a different quantity. All four pulses here enter the pulse regime while still ending on the returning side. No measured failure time enters the calculation. The pulse width must be short enough to return and long enough to finish beyond the marker in the direction of the switch.

## 1 · From a return trace to a position on the clock

Assume deterministic scalar flow. During a pulse it is $\dot x=-M(s^2+x^2)$, with $s=\sqrt a>0$ and $\omega=Ms$. During recovery it is $\dot x=N(B^2-x^2)$ with stable rate $\lambda_R=2NB$. The mobility $N$ need not equal $M$. The sign convention uses a falling pulse and rising return. For pulse duration $`t<T_c`$, write $\phi=\omega(T_c-t)$, with $0<\omega T_c<\pi$. At the end of the pulse the state is

$$x_t=s\tan(\phi-\arctan(B/s)).$$

Choose a fixed detector level $r$ with $`-B<x_t<r<B`$. In recovery the quantity $(B-x)/(B+x)$ decays exponentially with rate $\lambda_R$. If $L(t)$ is the time back to $r$, then

$$Y(t)=e^{\lambda_R L(t)}
=\frac{B+r}{B-r}\frac{B-x_t}{B+x_t}
=\frac{B+r}{B-r}\left(\frac{B^2-s^2}{B^2+s^2}+\frac{2Bs}{B^2+s^2}\cot\phi\right).$$

The detector, threshold and units enter only through two constants in $Y(t)=a_0+b_0\cot\phi$. An unknown constant latency added to every $L$ also cancels. Even different fixed coordinate origins for the two flows preserve this form. If the pulse-coordinate boundary is $`z_*`$, the pulse state is a fractional-linear function of $\cot\phi$, with its limiting value as $\phi\to0$ equal to $`z_*`$. The recovery expression is fractional-linear too and its denominator vanishes at precisely $`z_*`$. The composite therefore sends infinity to infinity and is affine in $\cot\phi$. This requires a fixed fractional-linear change of chart between the two stages.

## 2 · Four returns for an unknown clock, three for a known clock

Let $t_j=t_0+j\Delta$ for $j=0,1,2,3$ and observe $Y_j=Y(t_j)$. Use one independently measured $\lambda_R$ in the exponential. Put $h=\omega\Delta$.

$$C=\frac{(Y_0-Y_2)(Y_1-Y_3)}{(Y_0-Y_3)(Y_1-Y_2)}
=\frac{\sin^2(2h)}{\sin(3h)\sin h}
=\frac{4\cos^2 h}{4\cos^2 h-1}.$$

This follows by subtracting cotangents. The common amplitude and every phase denominator cancel. The first passage assumption gives $`0<h<\pi/3`$, hence $C>4/3$. Recover the positive angle

$$h=\arccos\sqrt{\frac{C}{4(C-1)}},\qquad \omega=h/\Delta.$$

The last three points then give the remaining phase $p=\omega(T_c-t_3)$.

$$q=\frac{Y_3-Y_2}{Y_2-Y_1},\qquad
p=\mathrm{atan2}(\sin(2h),q-\cos(2h)),\qquad
\boxed{T_c=t_3+\frac p\omega}.$$

Indeed $q=\sin(p+2h)/\sin p$. Use the branch $`0<p<\pi`$ and verify $\omega T_c<\pi$. If $\omega$ is known independently, only the last three delays are needed. If the three-rate hypothesis holds, $2\omega=\lambda_m$. Four delays test this relation independently of the section alignment.

The observable, cross-ratio, inverse identity and recovery of $p$ from the cotangent have Lean checks. The endpoint relation, branch selection, physical conditions, detector model and extension to other coordinate origins are written arguments. The Lean observable lemma assumes the nonsingular recovery solution on the whole real line, as furnished by an interior trajectory. The finite-interval derivation requires it only over the measured delay.

## 3 · Numerical checks

All rows are synthetic. Pulse endpoints come from numerical integration and return times from independent quadrature. The boundary is calculated separately. No point on the switching side is supplied to the estimator.

| System | Three-rate deadline | Four-return deadline | Integrated deadline |
|---|---:|---:|---:|
| Matched unit fold | 1.570796 | 1.570796 | 1.570796 |
| Same rates and shifted origins | 1.570796 | 1.261093 | 1.261093 |
| Affine control with $\beta=0.45$ | 1.489013 | 1.661910 | 1.661910 |
| Unseen slower interval | 1.570796 | 1.570796 | 12.095410 |

In the unit example the four durations are 0.3, 0.6, 0.9 and 1.2. The return marker is 0.75 and the measured rate is 2. The delays are approximately 0.386292, 0.783156, 1.088574 and 1.445326. The result $C=1.377263$ gives $\omega=1$. The separately withheld duration 1.5 has a predicted return delay of 2.2960928. Independent integration yields 2.2960928 in the unit fold and 2.1718532 under the hidden slowdown below.

**Noise stress test.** In 20,000 seeded trials per row we added independent Gaussian errors to those delays. This excludes uncertainty in the rate, pulse clock, actuator timing, initial state and process noise. Invalid forecasts count as failures in the last column.

| Delay standard deviation | Inputs | Invalid | Within 5% of deadline |
|---:|---|---:|---:|
| 0.005 | Three delays, known clock | 0% | 99.970% |
| 0.005 | Four delays | 0.245% | 90.260% |
| 0.010 | Three delays, known clock | 0% | 93.970% |
| 0.010 | Four delays | 8.335% | 60.880% |

As $\Delta$ shrinks, $C$ approaches $4/3$ quadratically and clock estimation becomes ill-conditioned. A measured $C\le4/3$ must be reported, without clipping the input to obtain an answer.

## 4 · [F] The observation no finite test supplies

The unit fold follows $\dot x=f-x^2$. Leave its entire dynamics unchanged outside $(-1,-0.7)$ and multiply its drift inside by $1/(1+q\psi(x))$. Here $q\ge0$, $z=(x+0.85)/0.15$, and $\psi=\exp(1-1/(1-z^2))$ for $|z|<1$, zero elsewhere. This smooth multiplier preserves all positive equilibria and their return rates, the fold neighbourhood, and all four measured pulse and recovery trajectories. The deepest observed endpoint is about $-0.440$.

The actual deadline becomes

```math
T(q)=\frac\pi2+q\int_{-1}^{-0.7}\frac{\psi(x)}{1+x^2}\,dx.
```

The coefficient is strictly positive. There is **no finite upper bound** from these observations alone in this smooth class. With $q=100$ the numerical deadline is 12.09541 and the product is 24.19082, well above $2\pi$. This rejects unrestricted extrapolation. It leaves the theorem for the stipulated equation intact. The construction extends the idea behind the public smooth counterexample by preserving the actual subcritical pulse records as well.

## 5 · A test that could fail in public

Use a non-biological bistable optical or electronic device with independent control of pulse height and duration. A circuit programmed to integrate the assumed equation is useful for testing the estimator alone. For an empirical test choose a device whose response law is unknown.

1. Fix the fold estimate, control mapping, preparation, detector, minimum timing resolution, exclusion rules and recovery-rate estimates independently. Measure the three rates with small perturbations around the stable equilibria. A mirror level requires calibrated control distance from the fold.
2. In a separate pilot, choose a duration grid with at least five returning pulses crossing the same marker. Freeze this grid before confirmation. Do not claim that a new pulse is safe merely because this estimator suggests it will return.
3. Collect new interleaved repeats and retain every failed return and censored trace. A missing return invalidates the all-return analysis for that block. Report this outcome. Use the first four durations for the clock and deadline. Keep the fifth for prediction. The cotangent form fixes the two remaining constants from the first two points once the clock and deadline are known.
4. Compare the original three-rate deadline with the delay forecast, and the recovered $2\omega$ with the mirror rate. Test the fifth delay and repeat at a second marker. A marker-dependent result challenges scalar recovery or measurement consistency. Equal clocks with different deadlines suggests checking the registration of the sections. Unequal clocks challenge the mirrored speed assumption.
5. On a separate series bracket the actual switch from both sides. Record the pulse width separating return from switching. Use predeclared joint uncertainty limits for rates, onset timing, repeatability and the measured bracket. For a noisy switching distribution define its quantile and noise model in advance. A median switching time need not equal a deterministic passage time.
6. Compare to the same normal form expressed in ordinary dynamics, a leading inverse-square-root approximation and a local logarithmic return-delay fit. Count the observations and adjustable quantities used by each. A successful test supports the physical identification and the observation strategy. Equivalent equations share the same success.

This is a proposed test design. The timing examples do not establish a performance specification for any device.
