# Can a separate probe pick up the result in a finite time?

[Guide](README.md) · [Three-dimensional limit](Volume.md) · [Signal and memory](Writer.md) · [Numerics](Signal/results.txt)

The unrestricted readout theorem allows an ideal operation throughout the laboratory. Here is a way to move the record to a separate quantum field using a causal wave equation over a finite proper duration. The reader compares two small regions. A common probe offset, even one growing indefinitely, cancels exactly. What remains has a specified quantum noise floor.

## 1. A clocked, spatially local interaction

Let $M$ be the memory and $B$ an independent free probe of the same mass and normalization, launched in the centered Gaussian state of [Writer §4](Writer.md). In this chapter $B$ denotes a field. Take the final reading at area time $`t_*`$, and put $`H=\log(t_*/T)`$. Use a late local chart with coordinates

```math
 s=a_*(t-t_*),\qquad
 X=(a_*(x-x_*),\sqrt{t_*}(y-y_*),\sqrt{t_*}(z-z_*)),\qquad a_*=a(t_*).
```

On every fixed compact chart the metric tends in $C^1$ to the Minkowski metric. Indeed the factors are $`a(t)/a_*`$ and $`\sqrt{t/t_*}`$, and all their first derivatives in $s$ vanish in the limit by the polynomial bounds on $A'$ and exponential growth of $a$. This local approximation is a derived limit of the specified curved spacetime. The operation below is exact for sufficiently late finite times without dropping the metric factors.

Take two unit cubes centered at transverse separation four along the second axis of $X$, with identical longitudinal projection. Use a smooth spatial function $h(X)$ equal to $+1$ around one cube and $-1$ around the other, constant through distance $0.6$ of each and zero beyond distance one of the union. Choose a smooth pulse $p$ supported in $`-1/4<s<0`$ with integral one. For fixed gain $g>0$, set $\theta=g/H$.

On the two-component column $F=(M,B)^T$ replace the time derivative in the kinetic term by

```math
 D_s F=\partial_sF-\theta p(s)h(X)\,J F,\qquad
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
```

This is a specified external connection. The spatial derivatives are unchanged. The quadratic action is the usual real scalar action on this chart with that replacement, continued freely outside. Its principal part and light cones are unchanged. The covariant kinetic squares are positive in the normal energy. The time-dependent canonical generator has an additional angular momentum term. We do not assume it is positive or treat the switch as free.

On the backward cone from each cube the connection is spatially constant throughout the pulse. Indeed chart light speeds are below two for all sufficiently late trials. Substitute $`F=\exp(\pm\theta J\int_{-1/4}^s p)\,F_{\rm free}`$ on the corresponding cone. Both kinetic and spatial derivatives then rotate the free derivatives. Uniqueness in the domain of dependence gives the exact outgoing probe averages

```math
 B_+^{\rm out}=\cos\theta\,B_++\sin\theta\,M_+,\qquad
 B_-^{\rm out}=\cos\theta\,B_- -\sin\theta\,M_- .
```

Subscripts refer to the cubes and variables without superscripts are the free continuations. The equalities hold for smeared quantum fields by the same linear propagation. The fields outside these cones can have more complicated responses. A physical difference between the two rotations presupposes a probe species identified in the common region before and after switching. A single global relabeling does not eliminate the spatial transition, where $\partial_i h$ enters the field strength. This is a calibrated coupling, not a derivation of the required apparatus from the memory itself.

Measure just the outgoing probe difference. In terms of the incoming fields the normalized observable is

```math
 Z_*=\frac{B_+^{\rm out}-B_-^{\rm out}}{2H\sin\theta}
     =\frac{M_++M_-}{2H}+\frac{\cot\theta}{2H}(B_+-B_-).
```

If the pulse is removed the unnormalized difference is independent of the message. Using the same probe field in both cubes is essential. The second term cancels its entire transverse-constant sector, including its spatially uniform position and momentum. The choice of transverse separation uses the geometry directly.

## 2. The exact residual noise

On the linear background the first term tends in law to $P_M$ by the same norm estimate as [Volume §3](Volume.md). The probe difference is independent and Gaussian. For unit cubes let

```math
 \widehat D(p)=2i\sin(4\pi p_2)\prod_{j=1}^3\mathrm{sinc}(\pi p_j),\qquad
 I_D=\int_{\mathbb R^3}\frac{|\widehat D(p)|^2}{2\pi|p|}\,d^3p .
```

The sign and overall phase of this transform are immaterial. Then

```math
 \boxed{\quad Z_*\ \Longrightarrow\ \mu_M *\mathcal N(0,\eta I_D/(8g^2)).\quad}
```

Here $\mu_M$ is the law of $P_M$ in the state produced by the writer. This limit holds for the independent Gaussian probe specified above. The proof follows.

For transverse index $m\ne0$, the scaled transfer estimate of [Volume §2](Volume.md) gives a uniform bound on $`2\Omega\,\mathrm{Var}(\sqrt t B_{n,m})/\eta`$ in real modes. In fact this ratio tends uniformly in time to one as $|(n,m)|\to\infty$. The integral of the rotating perturbation and the two end shears tend to zero. For each fixed time the integrands are bounded by a polynomial divided by $\Omega$, tending to zero with index. The dominating polynomial divided by $2\pi b$ is integrable since $b=a/\sqrt t$ grows exponentially. The shear is bounded the same way, with uniform convergence by first removing a late tail. The launch frequency equals the one used for the initial Gaussian. Thus the scaled transfer is a rotation up to operator error tending to zero. In particular no assertion about a choice of final vacuum is needed.

At the read, take $`p=(n/a_*,m/\sqrt{t_*})`$. Then $`\Omega=2\pi a_* |p|`$. After removal of the sector $m=0$, the variance of the probe difference divided by $\eta/2$ is, up to vanishing error, the sum

```math
 \sum_{m\ne0,n}\frac{1}{a_* t_*}\frac{|\widehat D(p)|^2}{2\pi |p|}.
```

This is a Riemann sum even though the three coordinate spacings shrink at different rates. At zero the integrand extends continuously by zero since the sine vanishes linearly. Outside a unit ball it is bounded by a constant times $\prod_j(1+p_j^2)^{-1}$, whose product sums have uniformly small tails by one-dimensional comparison with integrals. The omitted line has integrand zero. The sums are uniformly bounded. Finitely many fixed-index terms vanish, so the high-mode transfer estimate controls the replacement error. This proves convergence to $I_D$. Since $\cot(g/H)/(2H)\to1/(2g)$, independence gives the claimed noise law.

### A fixed-gain guarantee

The transform is bounded by two and $\int |\widehat D|^2=2$ by Parseval for the difference of two disjoint unit cubes. Splitting the integral at radius $r$ gives $`0<I_D\le4r^2+1/(\pi r)<1.41`$ at $r=0.35$. At $g=1$ and $\eta=10^{-8}$ the total limiting variance is below $(2.4^2/2+1.41/8)\eta$. The [guaranteed mean](Writer.md) is at least $0.000854$ in magnitude. The normal upper tail bound $\exp(-z^2/2)/(z\sqrt{2\pi})$ therefore gives error below $10^{-6}$ for the zero threshold. This is an asymptotic guarantee on the specified pair of states. It is not a forecast of a particular trial date.

On the quadratic background the entire input to the probe from $M$ is localized to a box of fixed proper size. The two averages in the opposite-rotation protocol are one example. The upper bound of [Volume](Volume.md) forces the limiting success to **one half**. More generally a message-independent probe and a coupling whose causal input fits in such a box cannot increase the optimal contrast. For an independent product preparation, taking the expectation over the fixed probe state gives an effect on the local memory algebra. An earlier probe already correlated with the message would violate that premise.

## 3. What this costs

Fix $g$ and consider the coherent mean fields. Before the pulse the probe mean vanishes. In the chart the memory mean and its first derivatives are $O(H)$ on compact sets. Indeed the mean is transverse-constant, its uniform part is affine in $\log t$, and the smooth nonuniform data at $T$ give bounded rescaled waves and their first derivatives by the mode estimate. Converting to proper chart derivatives only decreases the latter bounds at late times.

Subtract the free means in the switched equations. The difference starts at zero. The additional first-order and zeroth-order coefficients are $O(\theta+\theta^2)$ on a fixed compact support, by expanding the covariant derivatives. The inhomogeneous term from the free means has spatial $L^2$ norm $O((|\theta|+\theta^2)H)=O(g)$ for sufficiently large $H$. To see the uniform energy bound, multiply the difference equation by its time derivative with the positive chart volume factors. Integrate by parts and add the squared difference to the energy. The bounded first derivatives of the metric and bounded lower-order terms give $E'\le C E+C g^2$ by Cauchy–Schwarz, with constants uniform once $|\theta|\le1$. No boundary term remains by finite propagation. On the quarter-unit interval $E=O(g^2)$. This controls the energy norm of the **change in classical means**, including at the edge of the switch. In the two inner regions the total stress built from the outgoing mean derivatives is unchanged by orthogonal rotation.

A different choice gives an exact transfer. Set $\theta=\pi/2$ for every trial, independent of $H$. The outgoing probe difference then equals $M_++M_-$ with no probe noise. Dividing by $2H$ attains the unrestricted linear limit on the probe. The same mean-field energy estimate now gives only $O(H^2)$. The noise floor calculated above is specific to the weak rotation at fixed $g$.

Neither mean-field bound includes the renormalized quantum work of the external connection, maintaining the spatial control or collecting the final averages. The decision can wait for ordinary communication between the cubes. It is a joint decision on probe observables, with no instantaneous signal between the sites. The [separate pointer calculation](Cost/README.md) counts a specified field disturbance for a different class of measurements. Its budget cannot be assigned to this pulse without a further calculation. In particular the flux and gravitational consequences of carrying out the read remain open. [Classical recoil](Recoil/README.md) explains why a small proper energy alone may fail to control the geometry in a plane-symmetric model.

The system-probe distinction and local field coupling approach have established precedents, for example [Fewster and Verch, *Quantum fields and local measurements*](https://arxiv.org/abs/1810.06512). The paired opposite rotations, noise calculation and chosen calibration are the construction considered here. They presuppose a local reference orientation and the two prepared probe regions.
