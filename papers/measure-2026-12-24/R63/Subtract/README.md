# How much of gravity belongs to the reader?

**R63 · Exact local recovery and its limits**  
[Previous inverse theorem](../../R62/Inverse.md) · [Clocks at launch](../Sampling/README.md) · [Unknown flow direction](../Velocity/README.md) · [Lean steps](Subtract.lean) · [Log](Lean-log.txt) · [Checks](check.py) · [Results](results.txt)

## 1. Remove an unknown positive mass

Work in four-dimensional Einstein gravity with $8\pi G=1$, no cosmological constant, signature $(-+++)$, pressureless observer material of rest density $\rho$ and measured unit velocity $u$, and a wave map into a positive metric. Require that the derivative of the fields have rank **less than four**. The wave map need not be at rest. Write
$$
 R=\mathrm{Ric}(g),\qquad h_u=g+2u^\flat\otimes u^\flat,\qquad
 R=q+\tfrac{\rho}2 h_u .
$$
The last formula is the trace-reversed field equation, with $q$ the pullback of the wave-map metric. $h_u$ is positive definite, as is evident in the rest frame. It uses the observed motion and the Lorentzian metric. No preferred Euclidean space or universal state of rest is supplied.

Because $q$ is positive semidefinite and has a nonzero null vector,
$$
 \boxed{\rho=2\min_{v\ne0}\frac{R(v,v)}{h_u(v,v)},\qquad
 q=R-\tfrac\rho2 h_u .}
$$
The quotient is bounded below by $\rho/2$ and attains that value in every null direction of $q$. The minimum is over **all** vectors. Timelike samples may be used to reconstruct the bilinear form by polarization before taking the minimum. Restricting this minimization to physical four-velocities could miss the null direction. The formula needs calibrated $g$ and $u$, not coordinate components of $R$ without a standard for their size.

For fixed $h_u$, an error at most $\delta$ in the operator norm relative to $h_u$ changes the density estimate by at most $2\delta$ and the recovered form by at most $2\delta$. The bounds follow by taking the two minima separately, then subtracting. This needs no gap between the two smallest eigenvalues. Recovering a particular kernel direction may still require a gap. A negative estimate beyond uncertainty rejects the assumptions. The error for the form can be fed to the [earlier derivative bounds](../../R62/Meter/README.md) after conversion to the sampled basis. It does not itself bound curvature without control of variation across the region.

**What if the rank is unknown?** The formula returns the **largest** density leaving a positive semidefinite residual. Every smaller nonnegative density leaves a rank-four residual when that maximum is positive. The rank-four example in [Velocity §5](../Velocity/README.md) realizes an entire family even after imposing field evolution and conservation. Thus setting the answer equal to its maximum is an independent physical assumption.

## 2. How accurately must a reader know its motion?

Let $\widehat u$ differ from $u$ by rapidity magnitude $y$. In their plane of relative motion, the two eigenvalues of $h_{\widehat u}$ relative to $h_u$ are $\cosh(2y)\pm\sinh(2y)$. Transversely they are one. Thus $e^{-2y}h_u\le h_{\widehat u}\le e^{2y}h_u$. With exact $R$ but incorrect velocity the same minimization returns
$$
 \rho e^{-2y}\le\widehat\rho\le \rho e^{2y}.
$$
Both ends are attained at a point. Take $q$ zero on the relevant extreme boost eigenvector and large on its orthogonal complement. This construction is algebraic. The [dynamical examples](../Velocity/README.md) establish a distinct ambiguity on an entire spacetime region.

With an additional $R$ error at most $\delta$ in the true frame, the density error increases by at most $2e^{2y}\delta$. For the residual,

```math
 \|\widehat q-q\|_{h_u}\le (1+e^{4y})\delta+\tfrac\rho2(e^{4y}-1).
```

Indeed the unperturbed fitted source lies between $e^{-4y}$ and $e^{4y}$ times the true one. The perturbed minimum adds at most $e^{4y}\delta$ to the fitted source error. A change in velocity of order $\delta/\rho$ is therefore a sufficient small-error scale when loading is large compared with the signal. The exact same-velocity bound follows at $y=0$. In a trial demanding fourth-order absolute sensitivity, inserting a heavy untracked reader can defeat the test even when the raw gravitational readings are very accurate.

## 3. Pointwise recovery versus a matter law

On an open patch require the reconstructed fields to be smooth, the inferred $\rho$ positive, $u$ geodesic and $\nabla_\mu(\rho u^\mu)=0$. Require constant residual rank $m=1,2,3$ and $\mathcal L_V q=0$ for every local vector field in its kernel. These conditions, the positivity test and the calibrated equation give a local realization by this dust and a minimal $m$-dimensional wave map. Conversely an onto minimal representation requires them.

To see sufficiency, the kernel condition makes the local quotient metric well-defined by the [R62 argument](../../R62/Inverse.md). Subtract the conserved dust stress from the Einstein tensor. The remaining divergence is the inner product of the wave map tension with its differential. Surjectivity makes the tension zero. The quotient is unique up to local isometry. For $m=3$ a transverse spatial slice then carries this recovered metric. If it has a unit Killing field, compute its intrinsic Ricci operator and add its extreme eigenvalues as in [R62](../../R62/Median/README.md). In general the dust vector and the kernel of $q$ need not align. It is essential to check transversality before using the slice.

The following extension separates the algebra from the dust assumption. Suppose a reader's trace-reversed source $C(s)$ is calibrated by one scalar $s$ and satisfies
$$
 m_0(t-s)h\ \le C(t)-C(s)\ \le L_0(t-s)h,\qquad t\ge s,\quad m_0>0
$$
for a known positive reference form $h$. The minimum of $R-C(s)$ over $h$-unit vectors decreases at least at rate $m_0$. If a zero exists, its parameter is unique. Two observations within $\delta$ of one another, each with such a zero, have their parameters within $\delta/m_0$ and their recovered forms within $(1+L_0/m_0)\delta$. Two fits to one noisy observation at tolerance $\eta$ use $\delta=2\eta$. The [Lean proof](Subtract.lean) uses only attainment and inequalities, so the lower bound also works on arbitrary sets of sampled directions if each minimum really is attained there.

For instance a comoving perfect fluid with known pressure law $p(s)$ has time and spatial entries $(s+3p)/2$ and $(s-p)/2$ in the rest frame. Secant slopes of $p$ bounded strictly inside $(-1/3,1)$ give the two positive bounds above. At the endpoints a direction can have zero slope and the proof ceases to apply. One must separately check conservation of the fluid and the residual. This one-parameter result does not apply automatically to the anisotropic memory with unknown material coefficients or its four independent fields.
