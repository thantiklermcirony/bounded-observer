[All studies](../../ORDER.md) · [Original source](../../collection/Population/Pairs.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A feature at 0.992 ruler lengths, and why we reject it

[Guide](README.md) · [Interactive comparison](../../collection/Population/index.html) · [Two-point calculation](../../collection/Population/pair.py) · [Runs](../../collection/Population/patterns.py) · [Results](../../collection/Population/patterns.txt)

A sharp upper limit of 15 inverse ruler lengths on the input wavenumber gives a local maximum near the desired length today. It also gives other maxima. Move the upper limit to 14 and the third maximum moves to 1.066. Move it to 13 and the maximum moves to 1.150. Tapering the power smoothly at 15 removes the apparent feature in these calculations.

This is a numerical exploration of the cold approximation to the quadratic density covariance. It includes the sphere's discrete modes, both shear and marker velocity, and correlations at different times in the forcing. It does not model a galaxy catalog. The [all-frequency amplitude exclusion under a stated survey map](Uniform.md) is a separate argument that does not depend on locating peaks numerically.

## 1. Compute the same covariance two ways

We can sum over all allowed products as in [Spectrum](Spectrum.md). Alternatively, keep two points at geodesic separation $`\xi=\sqrt{w}\,d`$ and parallel transport one orthonormal tangent frame to the other. The first basis axis follows their geodesic. Write $c=\cos\xi$, $s=\sin\xi$, $f_n(c)=Z_n(\xi)$, $\ell=n(n+2)$. Derivatives below are with respect to $c$.

For a single degree use the three components of $\sqrt2 V$ and the five orthonormal components of $T$ from [Cost §2](Cost.md), stripping off the time coefficient $z_n$ and unit input variance. The two-point covariance matrix has seven types of entries up to sign. Their squared multiplicities here mean the number of entries contributing the corresponding square.

| Paired components | Entry $h_{an}$ | Multiplicity $m_a$ |
|---|---|---:|
| Two longitudinal gradients | $`2(cf'_n-s^2 f''_n)/\ell`$ | 1 |
| Two transverse gradients | $`2f'_n/\ell`$ | 2 |
| Gradient with axial shear | $`u\sqrt{2/3}(s^3 f'''_n-2cs f''_n)`$ | 2 |
| Gradient with mixed shear | $`-u\sqrt2 s f''_n`$ | 4 |
| Axial shears | $`v[2s^4 f''''_n-8cs^2 f'''_n+(4c^2+2)f''_n]/3`$ | 1 |
| Mixed shears | $`2v(cf''_n-s^2 f'''_n)`$ | 2 |
| Transverse shears | $`2v f''_n`$ | 2 |

Here $u=-3\sqrt2/[\ell(\ell-3)]$, $v=9/[\ell(\ell-3)^2]$. For a derivation embed the two unit points with inner product $c$. Its first derivatives are $(s,0,0)$ and $(-s,0,0)$ and the mixed derivative is $\mathrm{diag}(c,1,1)$. The pure second derivative at either point is a trace, which drops out of the trace-free Hessian. Differentiate $f_n$ on each side and project the Hessian onto the axial tensor $\mathrm{diag}(2,-1,-1)/\sqrt6$, the two symmetric off-diagonal tensors involving axis one, and two transverse trace-free tensors. This gives the table. In taking a sum across degrees the signs of the mixed components must be consistent.

In particular, for every pair $n,m$, the two evaluations of the variance of a contracted product give the identity
$$
 \sum_a m_a h_{an}h_{am}
 =\sum_{j\in\mathcal J_{nm}}w_{nmj}B_{nmj}^2 Z_j(\xi).
$$
To prove this, use two independent unit-variance harmonic fields, one in each slot even if the degrees agree. Compute the covariance of their contracted product by differentiating first or by projecting first. Both ways include the constant degree. The code tests eight different degree pairs including the largest allowed one at eleven separations. They agree to absolute error below $10^{-10}$. The implementation uses a local power series near coincidence to avoid subtracting nearly equal quantities.

## 2. Separate the history of the waves from the spatial pattern

Use $H_c^2=A+Cy^3$ for the expansion in the marker equation and the impulse response $G_f$ in [Cost §3](Cost.md) for the density equation. With $p$ the cold potential starting at 0.6 and $N=\log(Y/y)$,

```math
 G_f(t)=p(N_f)-p(t)e^{t-N_f}H_c(N_f)/H_c(t),\quad
 I_{nm}=\int_0^{N_f}G_f(t)z_n(t)z_m(t)\,dt .
```

Here $t$ in the integral denotes expansion time. The expression follows by subtracting two solutions of $p'=\rho-(1+\rho)p$ after the impulse, with $\rho=-(\log H_c)'$. Keeping both times in the covariance gives $I_{nm}^2$, even for distinct frequencies. Merely summing powers of isolated single waves would discard nearly all pairs.

In units of $1/(a_f^2e_f)^2$ the cold approximation to the variance as a function of separation is
$$
 C(d)=2\sum_{n,m} p_n p_m I_{nm}^2\sum_a m_a h_{an}h_{am}
 -2\sum_n\frac{p_n^2 I_{nn}^2}{(n+1)^2}\left(2+\frac6{\ell_n-3}\right)^2 .
$$
The subtraction removes the spatial mean in each realization. The plotted statistic is $C(d)/C(0)$. The squared impulse integral arises from an ordinary scalar product in time, so its matrix can be computed once and reused at every separation. There is no need to assume that points live in infinite flat space or to sample random skies.

The [approximation estimate](Errors.md) is conservative. The curves and reported maxima are numerical diagnostics for this cold propagation, not certified locations of extrema in the original oscillating equations.

## 3. Move the edge before interpreting the peak

Use a finite set of 678 active degrees $n=35,105,\ldots,47425$. Other degrees have zero variance. Define $k=\sqrt{w\ell_n}$, $\sum p_n=1$. The smooth cases take relative weights $k^{-1},1,k^2$ times $`[1-(k/K)^2]_+^2`$ with $K=15$, and $k^2$ times the same taper at 10. In the script these are called per log, per k, per state and smooth10. The names describe weights before tapering. $k^2$ approximates weighting by the multiplicity $(n+1)^2$. The hard cases use $k^2$ to the upper limit and zero above it. These are explicit priors. Neither the shape nor the end of the spectrum is predicted by the law.

| Upper limit with abrupt end | First three late local maxima on the sampled interval, when present |
|---:|---|
| 15 | 0.534, 0.768, 0.992 |
| 14 | 0.574, 0.826, 1.066 |
| 13 | 0.620, 0.890, 1.150 |
| 12 | 0.672, 0.966, 1.248 |
| 10 | 0.810, 1.166, 1.502 |
| 8 | 1.022, 1.470 |

The detection rule is a local maximum on the spacing 0.002 grid between 0.48 and 1.55 inclusive of neither boundary. There are no such maxima for the four tapered examples. The hard-edge products of the first three rows' third maximum and $K$ are 14.88, 14.92 and 14.95. The dependence on $K$ is expected from the oscillatory factor $(n+1)\xi\simeq k d$ and truncation of a sum of such terms. The temporal transfer also depends on $k$ so this is no exact scale symmetry. A second run with degree spacing 35 and tighter time integration gives 0.992, 1.064 and 1.148. Changing the density of populated modes is a change of model and a check of grid sensitivity. In particular the per-log example depends on its low-frequency cutoff.

## 4. Fit the whole shape

Use the [21-bin data](Survey.md) at each effective redshift separately. For every alternative evaluate the prediction at that epoch. Map each bin to the sphere by the volume-equivalent conversion of Survey §3, average with $s^2$ weights, and allow an unrestricted cubic in the bin centre plus a nonnegative multiple of the predicted correlation. Whiten by the full within-sample covariance and remove the cubic subspace by orthogonal projection. Fit the remaining one coefficient by least squares, truncating it at zero.

| Redshift | Cubic only, squared residual | Hard edge 15 plus cubic | Lowest among ten plus cubic |
|---:|---:|---:|---:|
| 0.38 | 104.20 | 104.20 | 73.32 |
| 0.51 | 92.05 | 91.23 | 65.49 |
| 0.61 | 82.26 | 81.10 | 60.41 |

All are above the tolerance 36 of [Floor](Floor.md). None of the hard cutoffs matches the neighbouring oscillations of the observed feature. At redshift 0.51 the hard-edge 15 template even puts the mean of the central three bins *below* the left triple. The [saved results](../../collection/Population/patterns.txt) include different polynomial degrees, a finer run and the Gaussian upper tail for a 17-dimensional noise norm. This is a conservative reference for a fixed correct template with adjustable height since the residual could always have used the true height. The ten alternatives were exploratory, the samples overlap and the mean and covariance model is simplified. These numbers are not a joint survey likelihood. An acceptable alternative outside these ten exists at the level of general positive spectra, as the explicit fits in Floor show.

The observation requiring explanation is a pattern across separations and epochs. A tuneable cutoff producing one nearby local maximum does not establish the origin of the acoustic ruler.
