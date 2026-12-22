[All studies](../../ORDER.md) · [Original source](../../collection/Departure/Accuracy.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Do the velocity predictions survive changes to the calculation?

[Guide](README.md) · [Evolution](../../collection/Departure/evolve.py) · [Survey test](Test.md) · [Checks](../../collection/Departure/accuracy.py) · [Output](../../collection/Departure/accuracy.txt)

**At six tested combinations of scale and start time the largest change in any of the four matter and velocity powers was below six parts per million** when replacing the published 48th-order damped angular calculation by a much longer undamped hierarchy with tighter time integration. The 64% shortfall in one cold velocity power for a start at $Y=10600$ relative to the [CAMB control](../Imprint/Plasma.md) survives this numerical check. Switching off the curvature terms in the local evolution produced much smaller shifts. The calculation cannot resolve those shifts as a physical signal.

## 1. Change the numerical method and angular extent

Use both extreme starts of [the table](../../collection/Departure/motion.txt) and $k=0.025,0.055,0.095$ in fiducial $`h\,{\rm Mpc}^{-1}`$. At each point compare the density, cold velocity, cross and baryon velocity powers. All entries below are maximum absolute fractional differences across the four powers.

* The archived calculation uses order 48, relative tolerance $10^{-8}$ and cubic damping above half the angular cutoff. We reproduce the endpoints with the supplied solver, vary the cutoff to 24 and 96, and tighten the tolerance to $10^{-10}$ at 48. Absolute tolerances are one thousandth of relative tolerances.
* The comparison independently integrates the same equations without damping, using order 80 down to $y=1500$ with LSODA and then zero-padding the three hierarchies before switching to DOP853. Use relative tolerance $10^{-10}$. The later cutoff is $\lceil b\int_{1.61}^{Y}dy/H(y)\rceil+120$, from 323 to 894, with $b=k s_V$ and $H^2=A+Cy^3+Ry^4$. This leaves room for angular propagation over the full travel time. The largest sampled absolute coefficient among the last eight orders in either stage was below $3\times10^{-20}$ in the unit-seed runs.
* At the highest wavenumber repeat without damping using 96 early orders, 60 more late orders and tolerance $6\times10^{-11}$. The comparison powers move by at most $4.7\times10^{-8}$. An exploratory run with 104 early orders and tolerance $2\times10^{-11}$ was stopped after a prolonged slowdown at the earliest start. It supplies no accuracy claim.

| $Y$ | $k$ | 24 vs long | 48 vs long | 96 vs long | Tighter vs nominal at 48 | Long with $w=0$ vs long |
|---:|---:|---:|---:|---:|---:|---:|
| 10,600 | .025 | 1.21e−9 | 3.23e−9 | 5.90e−9 | 3.55e−9 | 6.03e−10 |
| 10,600 | .055 | 1.75e−8 | 1.54e−10 | 2.90e−9 | 2.90e−10 | 2.15e−10 |
| 10,600 | .095 | 4.53e−8 | 1.56e−9 | 2.27e−9 | 4.13e−9 | 1.69e−10 |
| 1,000,000 | .025 | 5.69e−6 | 5.64e−6 | 7.47e−6 | 5.63e−6 | 2.48e−9 |
| 1,000,000 | .055 | 5.98e−6 | 4.56e−6 | 4.85e−6 | 4.51e−6 | 4.05e−8 |
| 1,000,000 | .095 | 4.76e−6 | 4.37e−6 | 3.54e−6 | 4.39e−6 | 3.45e−8 |

At the earlier start tightening time integration has about the same effect as changing both tolerance and angular cutoff together. Increasing cutoff alone does not monotonically improve the result. The $w=0$ test holds the supplied background, inputs, wavenumbers and distance conversion fixed and changes the local curvature and marker terms. It does not replace the full observational geometry.

**A limitation of the short hierarchy.** At the final epoch the photon monopole and dipole coefficients themselves change by as much as 0.00249 and 0.00372 in absolute unit-seed values. Truncation absorbs free-streaming radiation. The stable matter powers give no accuracy guarantee for the late radiation field or for projected microwave spectra. Those require their own checks.

## 2. Check the constraint during propagation

In the [transformed variables](../Imprint/Angular.md), let $D$ be the density source, $D_r$ its radiation part and $J$ the momentum source used in the solver. With $\mathcal H=H/y$, $L=3Cy/2+2Ry^2$, and primes denoting conformal time derivatives, the low moments imply

$$
 D'=-\mathcal H(D+D_r)-bJ+3L P',\qquad
 J'=-2\mathcal H J+b\left(LF+D_r/3-(b^2-3w)\pi_A/3\right).
$$

The photon drag and baryon reaction cancel in $J'$. The quadrupole coefficient follows from $d_1=b/\sqrt3$ and $d_2^2=4(b^2-3w)/15$ in the solver's normalization. Define $\mathcal C=b^2P+D+3\mathcal H J/b$. Using $\mathcal H'=\mathcal H^2-L$ and $P'=J/b-\mathcal H F$ gives

$$
 \mathcal C'+\mathcal H\mathcal C
 =\mathcal H\big[b^2(P-F)-(b^2-3w)\pi_A\big]=0 .
$$

The last equality uses the slip equation. Thus an initially zero constraint stays zero in these differential equations. The code differentiates the constraint separately using the actual state derivatives. At 65 points equally spaced in $x=-\ln y$ in each stage, it records $|\mathcal C|$ and $|d\mathcal C/dx+\mathcal C|$, both divided by $b^2+\mathcal H^2$.

The largest sampled normalized constraint in the standard order-48 run was $3.37\times10^{-6}$, larger than the terminal residuals, which were below $1.7\times10^{-9}$. In the longer, tighter run the sampled maximum was $9.26\times10^{-8}$. The normalized derivative identity held to within $1.7\times10^{-11}$ across the samples. This checks the summed low moments. Errors in higher moments can still satisfy that identity.

## 3. Discrete degrees and the external control

For a closed space the allowed frequencies are $b_j=\sqrt{w j(j+2)}$. The lower adjacent degrees are 7,964, 17,523 and 30,268. Recompute powers at both neighbours with order 48 and tolerance $10^{-10}$, including the change in input spectrum and volume factor at $k_j=b_j/s_V$. Taking the nearest degree changes the continuous evaluation by at most $5.48\times10^{-5}$. Linear interpolation of the two powers in $b$ gives differences below $4.0\times10^{-8}$ on the tested set. This checks the smooth interpolation of individual powers. A closed-space survey window and mode counting are separate issues.

Across **all eight** wavenumbers, the ratios of archived cold velocity power to the [case 1 table](../../collection/Imprint/plasma.txt) span 0.35821–0.91226 at $Y=10600$ and 0.99887–1.00074 at $Y=10^6$. For the latter start every one of the four powers agrees with its control to within 0.13%. The remaining discrepancy is larger than several of the sampled numerical shifts. The comparison shares the background calibration, primordial spectrum and imported opacity. It does not isolate curvature or test which initial history nature selected.

Run `python accuracy.py` with NumPy, SciPy and Numba. The script runs sequentially, using the archived opacity, motion and control tables. The results are sampled numerical differences, without a rigorous global integration error bound. The alternate integration shares the evolution equations and cannot catch every common modeling error.
