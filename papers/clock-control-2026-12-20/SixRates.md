# Can six published expansion rates establish a pause?

[The theorem](SkyPause.md) · [Data and exact check](SixRates.py) · [Replay](SixRates.txt)

**The central values turn. The errors leave room for a smooth decline.** This is a retrospective test of a geometric signal.

## A shared ruler

Use all six radial acoustic distances from [DESI DR2 Results II](https://arxiv.org/abs/2503.14738), as distributed in the [Cobaya likelihood data](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2). We read the [combined vector](https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt) and the [covariance matrix](https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt). Keep every row labelled DH_over_rs. The last pair has a different order. The remaining low-redshift bin supplies only a volume distance. The six radial variances come from the diagonal, and the off-diagonal terms within that selected block vanish in those files.

Let $d_i=D_H/r_d=1/(H_i r_d)$ in light-speed units, $r_d$ the sound horizon. Set $a_i=1/(1+z_i)$, $x_i=a_i^4$, $k=K r_d^2$ and

$$
 X_i=x_i/d_i^2+k a_i^2 .
$$

We treat effective redshifts as exact and the summaries as point estimates. Their extraction uses a fiducial model, tracer templates and redshift bins. Transferring this exercise to an alternative evolution requires checking those approximations and the acoustic ruler. We do not set that ruler in megaparsecs.

| Redshift in time order | Reported radial ratio, rounded | Marginal standard error | Next chord, times twelve at zero spatial curvature |
|---:|---:|---:|---:|
| 2.330 | 8.632 | 0.101 | 0.03357 |
| 1.484 | 12.817 | 0.518 | 0.01696 |
| 1.321 | 14.176 | 0.225 | 0.01887 |
| 0.934 | 17.641 | 0.201 | 0.02118 |
| 0.706 | 19.455 | 0.334 | 0.01462 |
| 0.510 | 21.863 | 0.429 | — |

Each last-column entry is a mean of $r_d^2 R$ over an interval of $a^4$. If the central values and $k=0$ were exact, the rise and fall would imply a stationary curvature. We now vary the inputs.

## How far must a reading move?

Give each radial ratio a box $[d_i-t\sigma_i,d_i+t\sigma_i]$. This worst-coordinate distance has no confidence level attached. For nonincreasing curvature the graph of $X$ must be concave. Write $L_i,U_i$ for the transformed lower and upper endpoints in $X$. Check every $`i<j<m`$ for

$$
 U_j\ge \frac{(x_m-x_j)L_i+(x_j-x_i)L_m}{x_m-x_i}.
$$

**[P]** These inequalities are necessary and sufficient for a concave interpolant inside all the boxes. Necessity follows from the chord inequality. For sufficiency take the upper boundary of the convex hull of the lower points. Each boundary segment joins two lower points. The inequalities put the boundary within the boxes at every node. Negate $X$ and interchange the endpoints to check the other direction. With strict slack one may raise the lower points a little, then smooth the piecewise linear graph and add an arbitrarily small strictly concave quadratic while staying inside the boxes. For nonzero $k$ a physical interpolation must also retain $X-k\sqrt{x}>0$. At the displayed thresholds this holds even after subtracting twice the largest $|k|$ from the smallest possible $x_i/d_i^2$, which exceeds $0.00009$. This construction is kinematic.

| Assumed $K r_d^2$ | Least box size for a nonincreasing trend | Least box size for a nondecreasing trend |
|---:|---:|---:|
| −0.00001 | 0.31640 | 2.02511 |
| 0 | 0.30730 | 2.07150 |
| +0.00001 | 0.29820 | 2.11788 |

The alternative curvatures illustrate sensitivity. Neither is supplied by a measurement here. Since $\sqrt x$ is concave, increasing $k$ can only ease the concavity test and tighten the convexity test. The endpoints therefore also bound intermediate choices. [SixRates.py](SixRates.py) tests all twenty triples for both signs with rational arithmetic and square roots enclosed to $10^{-15}$. It brackets each threshold to $10^{-6}$ in units of the marginal error. The limiting decline test uses redshifts 1.321, 0.934 and 0.706.

At $k=0$ shifting the six estimates by **at most 0.308 of their respective errors** already permits strictly decreasing curvature. The pattern does not secure the stationary point in [the theorem](SkyPause.md). Even an exact detection would still require testing the matter and gravity assumptions separately.

Run `python -B SixRates.py` offline. Supplying a directory containing both original text files checks their hashes and all six row selections before replaying the same calculation. Both paths were checked. No survey likelihood was rerun.
