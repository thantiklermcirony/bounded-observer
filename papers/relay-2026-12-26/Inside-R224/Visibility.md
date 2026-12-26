# A sharp particle in a continuous spectrum

[Guide](README.md) · [Main theorem](Matter.md) · [One-sided uniqueness](Signal.md)

This step starts **after** the Lorentz cone has been obtained. Use Lorentz coordinates in both spaces with the ordinary dual pairing, so both cones are standard future cones. Suppose $\mu$ is positive tempered, supported in the future cone and $W(x)=\int e^{iy\cdot x}d\mu(y)$ satisfies $W(x)=W(-x)$ at spacelike separations as distributions.

This subject has strong precedents. [Bros and Epstein, section 2, Property C](https://arxiv.org/abs/hep-th/0204118) treats the invariant shape of spectral gaps. [Gaier and Yngvason, section 2, equations 1–3](https://arxiv.org/abs/math-ph/9910032) give the polynomial mass decomposition for a local Hermitian two-point function via the Jost–Lehmann–Dyson representation. That decomposition directly suffices here. A positive measure on a graph requires positive surface measure of intersection for some mass, and analytic continuation on the graph then fixes the mass. The following shorter route to the needed regularity spells out why an embedded line is enough. No priority for the two-point result is claimed.

## 1 · An entire periodic function

Fix a spatial axis and coordinates on a spacelike wedge

$$
 x(\theta,r,u)=(r\sinh\theta,r\cosh\theta,u),\qquad r>0,\quad u\in\mathbb R^{d-1}.
$$

For $0<\Im z<\pi$ replace $\theta$ by $\theta+z$ in $W$. For $\pi<\Im z<2\pi$ use $W(-x(\theta+z,r,u))$ instead. In each strip the imaginary displacement in the argument of $W$ lies in the future interior. Repeat periodically with period $2\pi i$. Smear these expressions against any fixed $\psi\in C_c^\infty(\theta,r,u)$ using coordinate volume. This gives holomorphic functions of $z$ in the strips.

Choose a positive integer $N$ with $\int(1+|y|)^{-N}d\mu(y)<\infty$. We show that the smeared functions extend continuously to each edge with a common bound $C_\psi e^{N|\Re z|}$, uniform over a period. For $|y|\le1$ the absolute value of the exponential is at most one. For $|y|>1$ away from the edges there is damping at least $\exp(-c |y|e^{-|\Re z|})$. This is bounded by $C|y|^{-N}e^{N|\Re z|}$.

Near an edge integrate by parts $N$ times in $\theta$ inside the smearing. To check uniformity set $h=\theta+\Re z$, $s=\Im z$ and

$$
 A=y_0\cosh h+y_1\sinh h,\qquad B=y_0\sinh h+y_1\cosh h .
$$

Then $A\ge y_0 e^{-|h|}$ and $|B|\le A$. The derivative of the phase up to sign is $r(A\cos s+i B\sin s)$. For $|\cos s|\ge1/2$ its magnitude is at least $rA/2$. Every higher derivative has magnitude at most $2rA$. Each integration by parts therefore gains a factor bounded by $C/(rA)$, including derivatives of the inverse phase derivative. Since $r$ stays away from zero, the same integrable estimate follows. The argument also bounds the integrals at the edge after integration by parts.

For clarity, truncate the measure to a large ball first. The estimates control the truncation error uniformly on compact sets of the closed strips. At the real edges the limits are precisely the distributional pairings in the real wedge coordinates, including the reflected wedge at odd multiples of $\pi$. The coordinate Jacobian is smooth and nonzero on the test support. Locality identifies the two limits. By Morera's theorem the glued function is entire.

## 2 · What this implies about a boost

The entire periodic function descends under $w=e^z$ to a holomorphic function on the punctured plane. The bound in section 1 allows poles of order at most $N$ at zero and infinity. Thus it is a Laurent polynomial with exponents $-N,\ldots,N$. On the real axis, translation of $\theta$ is the flow of the boost vector field $B_j=x_j\partial_0+x_0\partial_j$. Differentiate the polynomial identity against arbitrary $\psi$. It gives

$$
 P(B_j)W=0,\qquad P(\lambda)=\prod_{\ell=-N}^N(\lambda-\ell)
$$

on this wedge. To extend it globally we need the distribution version of one-sided uniqueness. The Fourier transform of $P(B_j)W$ is supported in the future cone, but may contain derivatives of measures. Convolve in real space with a compact smooth approximate identity. In the frequency variables this multiplies by a Schwartz function and gives a finite sum of derivatives of finite measures with all absolute polynomial moments finite, still in the future cone. The smoothed function is a sum of polynomials times continuous one-sided transforms. The line-reflection proof of [Signal](Signal.md) still applies, since polynomial factors preserve holomorphy and continuity. Pass to the limit. Thus $P(B_j)W=0$ everywhere.

Fourier transformation interchanges $B_j$ with the negative transpose boost generator in $y$ (trace zero). The root set is symmetric, so $P(B_j^{(y)})\mu=0$ on the frequency side. Repeat for every axis.

## 3 · A measure cannot charge a transverse graph

Inside the timelike future, use a flow box $(t,\xi)$ for one such boost. The flow preserves volume and $B_j^{(y)}=\partial_t$. The distributional ODE in $t$ has the general form

```math
 d\mu=\sum_{\ell=-N}^N e^{\ell t}dt\, d\nu_\ell(\xi).
```

Indeed the Lagrange projectors for the distinct roots reduce to first-order equations. The coefficient distributions are signed measures locally. Integrate against $2N+1$ compact smooth functions of $t$ dual to the linearly independent exponentials. Such tests exist by inverting their Gram matrix with a positive bump on an interval. Each resulting coefficient is a bounded weighting and projection of the original locally finite measure on compact subsets. Absolute continuity in $t$ now gives zero measure to a graph $t=g(\xi)$, including any subset covered by such graphs. This proves the transverse test used in [Matter](Matter.md).

Also a whole open flow segment vanishing over an open transverse set forces all coefficients there to vanish. Propagate in overlapping flow boxes. Support and its complement are invariant under every boost in the timelike region. The axial boosts span the tangent space to a future mass hyperboloid there, so each joint orbit is open on it. Connectedness gives the entire sheet. This proves the boundary version of visibility. The polynomial may be nonconstant, so equal support does not imply equal intensities.

For example, a derivative of a free massive scalar can have weight $y_1^2$ on a mass hyperboloid, undetectable exactly in some directions. In the $(0,1)$ boost parameter this is a combination of exponents $-2,0,2$. The support nonetheless includes the entire sheet.
