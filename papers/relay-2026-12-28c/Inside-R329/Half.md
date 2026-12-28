# A tighter prediction for one light

**R329 · A sharp residual estimate and a prospective test**

[General bound](Stability.md) · [Calculation](sharp.py) · [Numbers](sharp.txt) · [Selected polynomial steps](Stable.lean)

The light reads **off, off, on** at ticks 0, 1, 2. What chance does it have of being on halfway from 0 to 1? Use the same launch, fixed generator, fixed detector and separate unprobed trials as in the general result. Assume a simultaneous upper bound $V$ on the dimensionless energy variance. Neither exact return nor a frequency cutoff is required.

## Use the particular time being predicted

For $p=3$ the coefficients at half a tick are $(2,2,-1)/3$. Let $A_3(z)=v_3+a_1\cos z+a_2\cos 2z$ be the polynomial from [Stability](Stability.md), where

```math
 v_3=8\pi^2/27,\quad a_2=(8\pi/(3\sqrt3)-v_3)/3,\quad a_1=-v_3-a_2.
```

Set $y=1-\cos(z/2)$ and $t=e^{-iz/2}$. The squared interpolation residual is exactly

```math
 R(z)=\left|t-\frac23(1+t^2)+\frac13 t^4\right|^2
     =\frac29 y(1-2y)^2(9-4y).
```

Indeed the numerator before squaring factors as $(t-1)(t^2-t+1)(t+2)$. Put

```math
 b=8+4(a_1+4a_2),\qquad
 m=\frac43-2(a_1+4a_2)-32a_2+4b .
```

Then $b>0$ and $m+4b/9>0$ (even the rational bounds $3.1415<\pi<3.1416$ and $1.7320<\sqrt3<1.7321$ suffice). For all real $z$,

```math
 z^2-A_3(z)\ge y(1-2y)^2(b+my)\ge \frac b2 R(z).
```

To prove the first inequality, use $z^2\ge4g(y)$ where $g$ is the squared principal angle from the general proof. Interpolate $4g$ at 0 with multiplicity three and $1/2$ with multiplicity two. Its degree-four interpolant is a lower bound since the fifth derivative is positive and $y^3(y-1/2)^2\ge0$. Continuity covers the endpoint 2. Written in $y$, $A_3$ has degree four since $\cos z=1-4y+2y^2$. It agrees with the interpolant at 0 and to first order at $1/2$ by the original contacts at $z=0,2\pi/3$. Their difference is therefore $y(1-2y)^2$ times a linear factor. Matching coefficients at zero with $4g(y)=8y+4y^2/3+O(y^3)$ gives $b+my$. The second inequality uses $m+4b/9>0$.

Thus $C=2/b=0.5059992\ldots$ is sufficient in $R(z)\le C(z^2-A_3(z))$. It is the **least possible constant in this pointwise inequality** by the ratio as $z\to0$. No optimality of the final probability bound is implied.

## The testable interval

If each integer error is at most $e$, the moment errors are at most $2\sqrt e$. Take expectations, use the norm argument in [Stability](Stability.md) and note there is only one on position. With a nonnegative radicand,

```math
 \left|\sqrt{P_{\rm on}(1/2)}-\frac13\right|
 \le\sqrt{C\left(V-v_3+2\sqrt e (|a_1|+|a_2|)\right)}+\frac53\sqrt e.
```

A negative radicand excludes the joint premises. With $V=v_3+0.001$, rounded results are

| Each error cap | General interval | Specialized interval |
|---:|---:|---:|
| 0 | 0.0543 to 0.1881 | 0.0966 to 0.1266 |
| 0.000001 | 0.0006 to 0.4131 | 0.0690 to 0.1632 |
| 0.0001 | 0 to 1 | 0.0119 to 0.3107 |
| 0.001 | 0 to 1 | 0 to 0.5675 |

## Preliminary design, superseded by the [450-trial test](Witness.md)

Use a fixed plan. The joint null is a fixed generator, fixed launch and readout, independent fresh trials at the required delays, and the stated variance cap. Allow 1% failure probability for an independently valid energy upper confidence bound. Do not run the decision if that bound exceeds the cap. Timing and detector calibration must be justified by the model. Do not discard missed detections or rerun unsuccessful screens.

1. Require no errors in 50,000 trials at **each** of ticks 0, 1 and 2. At one position a true error above $e_0=1-0.01^{1/50000}$ passes this screen with probability below 1%. Allow 3% for all three by a union bound.
2. Under the cap and the three resulting error bounds, the half-tick on probability is below 0.3053. Use a separate fixed sample of 300 half-tick trials. Reject the joint account if at least 111 are on. The binomial upper tail at 0.3053 is 0.009702 or less.
3. The total error budget is at most 5% including the energy check. A failed screen makes the test inconclusive. A rejection could indicate an incorrect clock model, an instrument effect or a failed calibration. This does not identify a unique replacement.

For comparison, mix the centered clock with the alternative having one extra turn on its middle frequency. An unobserved control selects the alternative with weight $61/160$. The full tick is identical for the two components, every tested integer letter is certain, and the half-tick on probability is $0.45$. The last test by itself passes the rejection threshold with probability about 0.997902 under this alternative. **This is not overall power.** The alternative exceeds the assumed energy cap, so an accurate external energy measurement can already separate it. This design checks consistency if the cap is reported. It cannot establish the cap from the same word.

That 0.45 is deliberately below a simpler two-time bound. With initial off certain, realizing on at half a tick is at most as likely as leaving the purified initial ray. Removing the mean phase gives unit-sphere speed $\sqrt{\mathrm{Var}(B)}$. The angle to the initial ray is at most the length travelled, giving the bound $\sin^2(\sqrt V/2)\simeq0.56955$ here. The three-letter restriction adds information even though the first two display values coincide.

All trials above are hypothetical. The script verifies the polynomial comparison on 100,001 frequencies, tests 1,500 random mixtures and calculates binomial tails. The energy and time references are unresolved experimental inputs.
