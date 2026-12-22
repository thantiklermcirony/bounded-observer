[All studies](../../ORDER.md) · [Original source](../../collection/Local-Clock/Angular.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Three wave responses that agree at the centre

[Chapter guide](README.md) · [Pulse construction](Curvature.md) · [Calculation](../../collection/Local-Clock/angular.py) · [Replay](../../collection/Local-Clock/angular.txt)

Two laboratories can recover a quantum correlation from a wave. Yet the entire timing trace, measured at one centre, can be identical for a scalar field and a gravitational wave. What information about the carrier did the observer throw away?

Moving one coupling samples the directions contributing to the response. Here three offsets recover the fractions of three angular patterns at one frequency. A fourth offset tests those assumptions. We assume wave propagation, calibrated spatial control and an angular family. The data below are calculated for these models.

## 1. The missing angular moments

Use [the three-dimensional experiment](Curvature.md) with displacement $\lambda\ell$ along the quadrupole axis $z$, dimensionless delay $d$ and no rotation. Write $x=\hat k\cdot\hat z$ and $`\langle g\rangle=\int_{-1}^1 g(x)\,dx/2`$. Each weight has mean one.

| Response | $w(x)$ | $\langle x^2w\rangle$ | $\langle x^4w\rangle$ |
|---|---|---:|---:|
| Transverse traceless tensor T | $5(1+6x^2+x^4)/16$ | $11/21$ | $23/63$ |
| Vector pattern V | $5(1-x^4)/4$ | $5/21$ | $1/9$ |
| Scalar S | $15(1-x^2)^2/8$ | $1/7$ | $1/21$ |

For a unit traceless quadrupole $e=\mathrm{diag}(1,-1,0)/\sqrt2$ project it at each $\hat k$ onto transverse traceless, mixed longitudinal-transverse and traceless longitudinal subspaces. Before azimuthal averaging the latter two squared projections are $2(|e\hat k|^2-(\hat k^T e\hat k)^2)$ and $3(\hat k^T e\hat k)^2/2$. The three squared norms sum to one. Averaging around $z$ and normalizing gives the table. V describes the mixed projection. No vector gravitational mode is being added to Einstein theory.

For one such response with even angular weight and sufficiently regular radial profile the half-angle of Curvature §5 obeys
$$
 \theta(d,\lambda)=\langle w(x)F(d+\lambda x)\rangle,\qquad F(d)=\theta(d,0).
$$
Differentiation gives

```math
 \partial_\lambda^{2j}\theta(d,0)=\langle x^{2j}w\rangle\,F^{(2j)}(d).
```

The ratio of spatial to temporal second derivatives, where defined, is a rational number independent of gain, pulse shape and frequency weighting for each pure column. In physical units multiply that ratio by the squared propagation speed. For a positive mixture **with a shared profile**, the ratio can reach $11/21$ only for pure T. If it lies within $\epsilon$ of the top, the non-T weight is at most $7\epsilon/2$. Different profiles can invalidate this local test.

## 2. A finite-displacement version

For real odd integrable $F$ use its full-line sine transform. At positive dimensionless frequency $u$ write $`D_\lambda=\int_{\mathbb R}\theta(d,\lambda)\sin(ud)\,dd`$. With independent additive responses let $a_j$ be the centered transforms, allowing each column its own radial profile. Evenness of the angular weights gives
$$
 D_\lambda=\sum_{j=T,V,S} a_j \langle w_j(x)\cos(u\lambda x)\rangle .
$$
A common gain cancels on division by $D_0$. Assume $a_j\ge0$ and $D_0>0$ to interpret the answer as weights. These are shares of the measured spectral response. Directional apparatus errors, different propagation speeds, signed relative gains or coherent cross terms can invalidate that interpretation. Opposite helicity signs cannot be distinguished.

Use $u=\pi/3$ and $\lambda=0,3,6$. With $p_j=a_j/D_0$,

```math
 (1,D_3/D_0,D_6/D_0)^T=M p,\qquad
 M\simeq\begin{pmatrix}
 1&1&1\\
 -0.42961105&0.19862645&0.46196920\\
 0.12183930&-0.10740276&-0.02887308
 \end{pmatrix}.
```

For exact entries use §1. Integration against $1,x^2,x^4$ at $n\pi$, $n=1,2$, gives
$$
 (-1)^n(0,2q_n,4q_n-24q_n^2),\qquad q_n=(n\pi)^{-2}.
$$
The two displaced rows distinguish the two nonconstant coefficients since $q_1\ne q_2$. The mean fixes the constant. The three polynomials are independent, hence the inversion is unique. The maximum row sum of absolute values of the last two columns of $M^{-1}$ is about 9.501. An error of 0.001 in each **normalized transform** can shift an inferred weight by about 0.0095.

**Prediction without refitting.** For $n\ge1$, $(-1)^n n^2D_{3n}$ is affine in $1/n^2$. Extrapolating the line through $n=1,2$ gives
$$
 \boxed{243D_9+128D_6+5D_3=0}.
$$
This holds for every mixture in the family, even with different radial spectra. A fourth measurement can reject the whole family under the stated calibration. The relation also holds for other even polynomial weights of degree at most four. Agreement alone cannot establish which field is present. Compare this to the stronger requirement that the two normalized transforms lie in the triangle spanned by the columns of $M$.

## 3. The same null test is exact with finitely many delays

This is the useful shortcut. Sampling can bias the inferred fractions slightly. **It need not bias the null relation at all.** Use a delay step of $1/2$. Define
$$
 S_\lambda=\sum_{j=1}^{52}\theta(j/2,\lambda)\sin(\pi j/6).
$$
Assume the centered traces are odd, supported on $[-17,17]$ and sufficiently regular for absolute Fourier summation, for instance compact $C^2$. Then the displaced traces vanish for $|d|>17+\lambda$. Oddness makes the displayed sum equal to the whole two-sided sampled sine transform including its factor $1/2$.

By Fourier series of the periodized modulated trace (period $1/2$), this transform is the sum of the continuous transforms at $u_m=\pi(1+12m)/3$ for every integer $m$. Each alias at offset $3n$ therefore has cosine argument $(1+12m)n\pi x$. The endpoint cosine remains $(-1)^n$ for **every** alias. The powers of $(1+12m)^{-2}$ and $(1+12m)^{-4}$ only change the two coefficients of the affine law. Summing preserves it exactly:
$$
 \boxed{243 S_9+128 S_6+5 S_3=0}.
$$
This cancellation needs the lattice of offsets, delays and speeds to match. Exact truncation needs a support bound. If it is violated, omitted tails must be bounded. An unknown spectrum with slow tails can also bias the inversion in §2 even if this null test passes. The same proof applies to any sufficiently smooth real odd superposition with angular degree at most four and the specified support. It needs neither a vacuum nor an absolute signal normalization once the phase response has that form.

For the specific profile in Curvature write $B=B_{16,8}$, $F=-80B^{(5)}$. The centered transform is $80u^5\mathrm{sinc}^{16}(u)\mathrm{sinc}^8(u/8)$ with $\mathrm{sinc}(x)=\sin(x)/x$, about 4.71344 at $u=\pi/3$. At each offset the alias error is at most
$$
 80\sum_{m\ne0}|u_m|^{-11}\le160(1+1/10)11^{-11}<7\cdot10^{-10},
$$
using $|u_m|\ge11|m|$ and positive normalized angular weights. The code integrates the truncated powers directly at each delay. Every phase is rational. Each sine weight belongs to $\mathbb Q(\sqrt3)$, so it tests **both coefficients** of the null relation by exact arithmetic. The three residuals vanish. For a positive rival weight $7x^6$ with exactly the same centered pulse the residual is below $-82$ (approximately $-82.36594$). This is a response counterexample, with no claim of a new physical particle. For the continuous transform the corresponding normalized residual is $-16800/\pi^6$, from the extra inverse sixth power.

## 4. From two registers to the phase

The input to the null test is an angle. Applying the linear test directly to a probability containing its sine would generally fail. Condition on the sender sign $\sigma=\pm1$ and estimate the two quadratures $X_{01},Y_{01}$ of the receiver, extended by zero on level 2. In the conventions of Curvature, with a common unknown phase $\phi$,

```math
 z_\sigma=\langle X_{01}+iY_{01}\rangle_\sigma
   =\tfrac{2r}{3}\exp(i(\phi-\sigma\theta)),\qquad
 \theta=\tfrac12\arg(z_-\,\overline{z_+})\pmod\pi .
```

Both sign groups are used. The product removes a sign-independent phase. For the normalized vacuum example Cauchy–Schwarz gives $|\theta|\le\nu<1.131<\pi/2$, which fixes the branch. In other cases one needs independent unwrapping and nonzero contrast. A known upper error $\delta$ on each real quadrature limits each phase error to $`\arcsin(3\sqrt2\,\delta/(2r))`$ when the argument is below one and the branch is unambiguous. This follows by drawing the tangent to the complex error disk. A phase error $\varepsilon$ per entry changes each $S_\lambda$ by less than $34\varepsilon$ (sum the absolute sine weights). Thus the absolute null residual can change by at most $376\cdot34\varepsilon$. At a uniform error of 0.003 radians this is below 39, separating the two noiseless predictions 0 and $-82.36594$ even if each has this allowance. Simultaneous confidence across all settings and control of systematic errors are required. This is a tolerance calculation, with no observed data.

The longer scan needs a larger apparatus. Use the precursor of Curvature §3 with its transition centred at $-36$ instead of $-26$. Its support then starts at radius at least 25 and ends by radius 50. The displaced receiver fits inside radius 17, starts no earlier than $-26.5$ and follows the end of precursor switching at $-32$. Extend any classical supports and their tapers accordingly. The compact wave-operator subtraction leaves the transmitted on-shell pulse unchanged. Overlap of two alternative receiver controls at short delays is permitted because their internal projectors are orthogonal. The numerical support budgets of Curvature §6 apply to its original geometry only.

The phase alone can be measured with classical sender labels. It probes propagation. A claim about quantum transmission additionally requires the coherent test in [Curvature §4](Curvature.md). Both questions are separate from deriving the underlying laws of nature.

## Relation to earlier work

Angular separation of tensor, vector and scalar sensitivities has a substantial literature. [Nishizawa et al., sections III–IV and appendix A](https://arxiv.org/pdf/0903.0528#page=7) derive detector-pair response functions for isotropic stochastic backgrounds using the same orders 0, 2 and 4 in the angular integrals. Here the measured quantity is a calibrated controlled-wave phase. The matched half-step sampling, integer weights and polynomial counterexample above are derived for this geometry. No claim of historical priority is required for the argument.
