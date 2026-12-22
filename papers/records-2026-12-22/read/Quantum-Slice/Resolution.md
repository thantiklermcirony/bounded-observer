[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/Resolution.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How precisely could four cosmic fields tell us where and when we are?

**Bounded Observer · Conditional bound from quantum noise and published distances · 21 December 2026**  
[Guide](README.md) · [Interactive comparison](../../collection/Quantum-Slice/index.html) · [Calculation](../../collection/Quantum-Slice/resolution.py) · [Results](../../collection/Quantum-Slice/resolution.txt) · [Lean inequalities](../../collection/Quantum-Slice/Readout.lean)

**A specific proposal can be put under pressure.** Suppose four free scalar fields fill the expanding universe and a device uses their raw, locally averaged amplitudes to assign space and time coordinates. Increasing the fields' slopes reduces the coordinate error from a given amplitude fluctuation. Those slopes also cost energy. The expansion history limits how large they can be. A field cannot be made arbitrarily quiet at all of several times by preparing a special quantum state.

For the instrument defined here, the root mean square width $\ell$ of its Gaussian sampling region in each direction and its required common coordinate tolerance $\sigma$ obey

```math
\boxed{\ell\,\sigma \ \gtrsim\ (76.65\ {\rm micrometres})^2
       \left(\frac{r_d}{147\ {\rm Mpc}}\right).}
```

The displayed lower endpoint is rounded down for the given constants. It uses a conservative simultaneous 95% construction on six radial distance summaries, conditional on the physical and statistical assumptions below. Time errors are expressed in light-travel length. At the example ruler scale a one-millimetre width requires allowing about 5.88 micrometres of common error. A demand for error no larger than a tenth of the width requires a width of at least about 242 micrometres.

**This is not a minimum length of space.** No such field or instrument has been observed here. The result concerns a direct coordinate estimator in an explicit cosmological and quantum field model. Atomic clocks, microscopes and ordinary rulers need not use these fields. More elaborate encodings, external calibrators, spatial correlations, new fields or locally amplified gradients may change the conclusion.

## 1. From the earlier four marks to one clock and three rulers

Use the [four-field expanding solution](../Joint-Geometry/Expansion.md) in its **free**, canonically normalized version. Work on a spatially flat infinite background, with scale factor $A=1$ today and $c=1$. Four scalar means each have time rate $P/A^3$ and comoving gradient $\kappa u_i$ with unit tetrahedral vectors $\sum u_i=0$ and $\sum u_i u_i^\top=4 I/3$. The transformation
$$
T=\tfrac12\sum_i\phi_i,\qquad R_j=\tfrac{\sqrt3}{2}\sum_i u_i^j\phi_i
$$
is orthogonal. It preserves the canonical free action. Today the absolute temporal slope is $t=2|P|$, and the physical gradient of each spatial coordinate has magnitude $b=2\kappa/\sqrt3$. At later times these become $t/A^3,b/A$. The total energy density in the **means** at $x=1/A$ is
$$
\rho_{\rm marks}=\tfrac12(t^2 x^6+3 b^2 x^2).
$$
The temporal and spatial contributions redshift differently. This is more restrictive than using only their product as in [the earlier distance bound](../Joint-Geometry/Distances.md).

Use the metric expansion equation $6\gamma H^2=\rho_{\rm marks}+\rho_{\rm rest}$ with $\gamma=1/(16\pi G)$. Require that $\rho_{\rm rest}$ be nondecreasing with redshift across the tested points. This includes any constant term. The assumption covers the **net** effect of all other matter, any renormalized fluctuation energy and backreaction. Arbitrary quantum stress need not satisfy it. Consequently, writing $x_i=1+z_i$, $\Delta_p=x_j^p-x_i^p$ and $D_{ij}=(H_j r_d)^2-(H_i r_d)^2$ for $j>i$,
$$
t^2\Delta_6+3 b^2\Delta_2 \le 12\gamma D_{ij}/r_d^2 . \tag{1}
$$

## 2. Define the reading precisely

Consider free, minimally coupled massless perturbations on this prescribed background during the reading. Neglect local gravitational perturbations and any direct clock interactions during that interval. Smear each field on a comoving slice with the normalized Gaussian of coordinate width $\ell$ per axis centred on the same comoving worldline. Divide its intrinsic standard deviation by the magnitude of its corresponding mean slope. Require each of these equivalent coordinate errors to be at most $\eta_T\ell$ in time or $\eta_R\ell$ in proper distance, at **each** of 16 conformal times starting today, separated by $\ell$.

These are fluctuations of the unmeasured Heisenberg observables in **one** state. They could be estimated in separate runs of the same preparation. A sequence of adaptive measurements, feedback, postselection, conditioning on an auxiliary system or an estimator constructed from an extended record is outside the definition. The Gaussian has infinite spatial tails. Its centre and the sampling times are supplied externally here. A causal detector that collects this average has yet to be constructed. The tolerance relates field noise to a local displacement using the slope. The calculation uses neither entanglement entropy nor a collapse premise.

Rescale each perturbation to $`\chi=A\,\delta\phi`$. At times with $A\ge1$ the requirements imply the smeared standard deviations

```math
s_{\chi,T}\le\eta_T\ell\,t/A^2\le\eta_T\ell\,t,
\qquad s_{\chi,R_j}\le\eta_R\ell\,b .
```

The Gaussian's physical width is $A\ell$. Tolerance is specified in fixed present-day length units throughout the observations.

## 3. The noise that one state cannot remove

For one of the rescaled fields let $X_i$ be its smeared observable at conformal time $u_i$, and use the dimensionless real commutator matrix $C_{ij}=\ell^2[X_i,X_j]/(i\hbar)$. The mode equation for $\chi$ is
$$
\chi_k''+(k^2-A''/A)\chi_k=0
$$
where primes denote conformal time. This follows by rescaling the free scalar action and integrating its cross term by parts. The equal-time canonical commutator gives the retarded solution for $u_j>u_i$ with position zero and velocity one. For $A''=0$ the solution is $\sin(k(u_j-u_i))/k$. With $w=(u_j-u_i)/\ell$ this yields

```math
C_{ij}^{0}=\frac1{2\pi^2}\int_0^\infty y e^{-y^2}\sin(wy)\,dy
=\frac{w e^{-w^2/4}}{8\pi^{3/2}} .
```

The two Gaussian factors give $e^{-y^2}$. This commutator is independent of the state. With just two times the uncertainty inequality already implies that at least one variance in units $\hbar/\ell^2$ is at least $|C_{12}|/2$. At $w=\sqrt2$ this is about 0.00963 in the zero-potential case.

For $n$ times let $V$ be the dimensionless symmetrized covariance matrix in the same units. Positivity gives $V\pm i C/2\succeq0$. Evaluate on an orthonormal eigenbasis of $iC$ and sum the stronger bound for each eigenvector. Then

```math
\max_i V_{ii} \ge \frac1n\mathrm{tr}\,V\ge\frac{\|iC\|_1}{2n} .
```

The last norm is the sum of absolute eigenvalues. Correlation between different fields cannot invalidate a constraint on a single field's observables.

**Control the short-interval approximation.** Assume $|A''/A|\le\mu^2$ over the interval with $\mu(u_n-u_1)\le0.01$, and $A\ge1$. This local curvature premise is independent of the distance fit. In the integral equation for the retarded solution, bound each free propagator by its time interval $\tau$. Iteration bounds the difference from the free propagator by $\sum_{m\ge1}\mu^{2m}\tau^{2m+1}/(2m+1)!$. Gaussian integration therefore bounds each entry difference by
$$
\delta=\frac{\max|w|}{8\pi^{3/2}}
\left(\frac{\sinh(0.01)}{0.01}-1\right) .
$$
The trace norm difference is at most $\sqrt n$ times the Frobenius norm, hence at most $n^{3/2}\delta$. For $n=16$, step $w=1$, the trace bound is $0.012172966$ before and $0.012161742$ after rounding the computed curvature allowance in the displayed figures. Denote the unrounded lower coefficient by $\nu$. As a check, the flat vacuum variance coefficient would be $1/(8\pi^2)=0.0126651$. No vacuum assumption is required.

Thus $t^2\ell^4\ge\hbar\nu/\eta_T^2$ and $b^2\ell^4\ge\hbar\nu/\eta_R^2$. The noisiest times can differ for each field. The requirement is that all times pass.

## 4. What the sky rules out under these premises

Combine (1) with the two noise inequalities and put $\ell_P^2=\hbar G$ in these units. Each pair with positive $D_{ij}$ gives

```math
\boxed{
\ell^4\ \ge\
(\ell_P r_d)^2\,\frac{4\pi\nu}{3D_{ij}}
 \left(\frac{\Delta_6}{\eta_T^2}+\frac{3\Delta_2}{\eta_R^2}\right) .}
```

A nonpositive true difference would already contradict a positive load. For common tolerance $\eta_T=\eta_R=\sigma/\ell$, divide through by $\ell^2$ to obtain a lower bound on $\ell\sigma$.

Use the [DESI DR2 analysis](https://arxiv.org/abs/2503.14738) via [the archived radial inputs and provenance](../Clock-Sky/Sources.md). Assume the six measured radial summaries have Gaussian marginal errors with the published variances and unbiased means $d_i=(H_i r_d)^{-1}$ for one acoustic ruler. This treats the effective redshifts and distance interpretation as given. As in [the previous analysis](../Joint-Geometry/Distances.md), take the six simultaneous intervals $\widehat d_i\pm k s_i$, $k=\Phi^{-1}(1-0.05/12)$. The union bound protects all 15 pairs with at least 95% coverage under these assumptions, without requiring independence. Replace $D_{ij}$ by the upper endpoint
$$
(\widehat d_j-k s_j)^{-2}-(\widehat d_i+k s_i)^{-2}
$$
on the positive box. Maximize the resulting lower limits. This treats measurement noise only. Neither the field model nor the coverage of additional astrophysical or calibration uncertainties has been assigned a probability.

For $\eta_T=\eta_R=1$ the largest limit comes from $z=1.321$ to $2.330$ with upper difference $0.009706559$. The bound on $\ell/\sqrt{\ell_P r_d}$ is about **8.953**. With only the clock requirement it is nearly as large. With just the three spatial requirements the strongest pair changes to $0.510$ and $0.934$. The [log](../../collection/Quantum-Slice/resolution.txt) lists every pair and the unequal-tolerance results. A numerical cross-check uses a rounded matrix from the polar factor of $C^0$, divided by a bound on its operator norm from the maximum absolute row sum of its Gram matrix. Its trace pairing with $C^0$ cannot exceed the trace norm. High-precision arithmetic, a slightly enlarged interval factor 2.63826 and a rounded-down noise coefficient 0.0121617 give the same lower endpoint to 0.01 micrometre.

The illustrative conversion uses [the NIST 2022 Planck length](https://physics.nist.gov/cgi-bin/cuu/Value?plkl%7Csearch_for=plank), $1.616255\times10^{-35}$ m and $1$ Mpc $=3.085677581491367\times10^{22}$ m. We **choose** $r_d=147$ Mpc for scale. The six ratios alone do not measure $r_d$ in metres. Retain the displayed dependence when changing the ruler.

## 5. A test that could fail

Independently identify the four fields, establish that their homogeneous mean slopes and free dynamics describe both the instrument and the sky, and verify the readout protocol. A reproducible violation would then reject at least one premise linking commutators, gradient energy, the expansion budget and readout. A passing apparatus alone would not establish that identification. A hidden negative contribution to the expansion difference could invalidate (1). Extra matter with nonnegative contribution only tightens the allowance. The time-sampling condition is substantive. A single instantaneous field quadrature can be squeezed, and a very broad spatial average tests a different width.

The calculation also clarifies a tension in the project. The [earlier charge proof](../Record-Law/Charge.md) asks for arbitrarily localized controlled preparations to identify a pointwise law. **If** these particular cosmological fields supplied every such local reading directly at fixed relative precision, that idealization would fail. This may force finite-scale statements or a different apparatus. [The common four-field solution](Common.md) extends the formal bracket calculation to this material. Its solved clock is a parameter. Identifying the fluctuations here with the readings of a physical detector in that reduced quantum theory remains open.

## 6. A stronger test if the same clock predates the acoustic ruler

The 95% result above treats $r_d$ as an input. There is a further **deterministic** consistency condition if we also specify how part of that ruler formed. It is a separate conditional calculation, with no inferred confidence level.

Take an epoch before baryon drag, $x_d\le x\le x_{\max}$ with $x_d=1+z_d$. Suppose the clock mean has the **same conserved normalization** as today throughout this epoch. Assume expanding flat Einstein dynamics there, nonnegative total density apart from the clock, and a sound speed bounded by $`c_*\le1`$. Suppose at least a fraction $f>0$ of today's comoving drag ruler accumulated in that interval by the [usual sound travel integral, Eq. A21](https://arxiv.org/pdf/1105.1870#page=8). This uses comoving distance travelled at speed $c_s$, with $|dt|/A=dx/H$. Then

```math
 H(x)\ge\frac{t x^3}{\sqrt{12\gamma}},\qquad
 f r_d\le\int_{x_d}^{x_{\max}}\frac{c_s}{H}\,dx
 \le\frac{c_*\sqrt{3\gamma}}{t x_d^2}\,[1-(x_d/x_{\max})^2] .
```

Eliminating $t$ against the temporal noise bound yields

```math
\boxed{\ell\sqrt{\eta_T}\ \ge\
 (16\pi\nu/3)^{1/4}\,x_d\sqrt{\ell_P r_d}
 \sqrt{\frac{f}{c_*[1-(x_d/x_{\max})^2]}} .}
```

Use **illustrative** inputs $x_d=1000$, $r_d=147$ Mpc, $`c_*=1`$. For the entire ruler and the most generous upper integration endpoint ($f=1$, $x_{\max}\to\infty$), this requires $\ell\sqrt{\eta_T}\ge 5.75$ mm. Even $f=0.1$ up to $10x_d$ gives 1.83 mm. Conversely a direct clock with $\ell=1$ mm and $\eta_T=1$ leaves room for **at most 3.03%** of that example ruler to form by sound propagation during any such pre-drag interval, even granting the largest integration range. If all of the ruler must form then, these particular assumptions cannot describe such a clock.

An infinite upper endpoint is only a relaxation of the bound. It is unnecessary to extend a model to a singularity to use a finite interval. An early phase change, a different reference material, a later origin for the clock, an altered expansion law or a different ruler calibration could avoid this result. The clock itself can change drag physics. A determination of $x_d$ and $r_d$ for a universe with these fields would require a self-consistent early history. The numerical illustration does not supply one.
