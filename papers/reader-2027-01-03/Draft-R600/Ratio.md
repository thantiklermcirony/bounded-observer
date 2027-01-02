# Identify the six gases without an absolute gain

**R600 · A proposed test of the projected model · No experimental data**

[Oblique calculation](Transverse.md) · [Interval arithmetic](ratio.py) · [Decision thresholds](ratio.txt) · [Supporting Lean](Ratio.lean)

## 1. A prediction with a null control

Take the longitudinal reader momentum experiment of [Transverse, section 1](Transverse.md). Measure complex Fourier coefficients of the material action perturbation at the input wave vector and at its shifts by plus and minus four along the twist axis. Call these $P,S_+,S_-$. Use a common gain after correcting any known spatial window functions. For example, dividing an axial cell average by its known sinc factor matters when the required relative precision is of order one part per thousand.

For the linear first variation in the long-wavelength limit, put $t=\cos^2\theta$ with $\theta$ measured from the twist axis. For $0\le t<1/3$ the ratio and the phase control are
$$
 R=\frac{\sqrt{|S_+S_-|}}{|P|}
   =\frac{B_\beta}{|A_\beta|}\frac{1-t}{1-3t},
 \qquad
 \frac{S_+S_-}{P^2}=R^2>0,\qquad |S_+|=|S_-|.
$$
A spatial translation multiplies the three amplitudes by phases whose exponents cancel in the quotient. The two azimuthal phases cancel as well. A common unknown complex gain and a common drive amplitude drop out. The equality of the sideband magnitudes and the positive real quotient provide checks separate from the ratio classification. The formula is singular at the angle where the original line vanishes. The decision experiment deliberately uses the transverse direction instead.

Use the [integer enclosures](transverse.txt) for $A,B$. For exact transverse alignment and negligible errors the predictions are

| Hidden bias | Ratio interval rounded outward |
|---|---|
| −1 | 234.463212 to 234.463265 |
| −1/2 | 231.045797 to 231.045849 |
| −1/3 | 229.925384 to 229.925447 |
| 0 | 227.711976 to 227.712026 |
| 1/2 | 224.458729 to 224.458790 |
| 1 | 221.283202 to 221.283261 |

These are ratios of linear-response Fourier coefficients in one model. They are unrelated to the reference fidelity of [Room](Room.md). The measurement requires spatially resolved phase or action data. Recovering a single total does not supply this data.

## 2. How precise must the measurement be?

Suppose each magnitude differs from its ideal value by at most a fraction $\epsilon$ after removing the known transfer factors. This multiplies $R$ by at worst $(1+\epsilon)/(1-\epsilon)$ or its reciprocal. If $`t\in[0,t_*]`$ the tilt multiplier increases from one to $`d=(1-t_*)/(1-3t_*)`$. For neighboring ideal intervals with higher lower endpoint $a$ and lower upper endpoint $b$, a sufficient separation test is

```math
 b d(1+\epsilon)^2<a(1-\epsilon)^2 .
```

The [rational checks](ratio.py) locate the closest pair at biases $-1/2,-1/3$. With exact alignment the worst-case **independent magnitude** error threshold for separation by ratio alone lies between 1,215 and 1,216 parts per million. At 1,216 the two ranges overlap even using the most favorable ends of the outward intervals. A common unknown gain precludes using the absolute magnitude to resolve the ambiguity. This is a deterministic tolerance, not a confidence interval.

A jointly sufficient budget is $`t_*=1/2500`$ and $\epsilon=1/1000$. The narrowest remaining gap exceeds .013879. Use the outward error intervals from [ratio.txt](ratio.txt), including the factor of one million on the printed endpoints. Report a label only inside a single allowed interval. Outside all of them report a failed model or calibration check. The five intermediate cuts in the transcript merely show separation. [Lean](Ratio.lean) checks gain and origin cancellation, tilt monotonicity and the closest-pair arithmetic.

## 3. What would constitute a test?

First verify that the independent wave propagation reproduces the shifted frequencies as the input wave number decreases. Reverse the drive, take the odd response and repeat at smaller amplitudes to test linearity. Correct for each calibrated sensor gain. A uniform change of gain or spatial origin must leave the quotient invariant. If using the positive filter in [Room](Room.md), deconvolve its known passband factors for the measured Fourier coefficients. This experiment assumes access to the three **separate** coefficients. Decimating the readout to one sample per twist aliases them and invalidates the test.

The budget must include finite-wavelength bias, drive error, mode mixing, resolution and any residual detector error. The analytical convergence result gives no finite wave number that meets this budget. The [324 complex examples](ratio.txt) check the invariances algebraically on the leading expression. They do not establish convergence of a finite experiment. Failure inside a verified budget would challenge this launch and material model. The result is internal to the stated Einstein and matter dynamics and supplies no comparison against standard gravity with identical inputs.
