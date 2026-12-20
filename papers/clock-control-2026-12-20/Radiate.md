# What escapes when the source returns to rest?

[Illustrated guide](Two-Meters.pdf) · [Joint test](Pair.md) · [Material pulse](Actuator.md) · [Tidal coupling](Tides.md) · [Time filters](Curl.md) · [Checks](Radiate.py) · [Transcript](Radiate.txt)

A switch can restore every local mass and current while a wave carries away energy and a record of the choice. How much can that record cost? **For the axial switch in Actuator the leading radiated energy is positive and calculable.** There is also a counterexample. An allowed change to the internal stress erases the entire outgoing wave while preserving the same mass and current history. One has to identify which stresses a machine can make.

**[P] Conditional on a radiation law.** Use the retarded continuum equations of linearized general relativity on flat spacetime, no incoming wave and the leading quadratic energy flux at infinity. Sections 5–7 additionally assume a vacuum field driven to coherent states by prescribed classical sources. These are physical inputs. The argument neither derives Newton's constant nor transfers the continuum flux law to a finite periodic grid.

## 1. The comparison and its duration

Let $S=T_1-T_0$ be the symmetric conserved difference between two source histories. Assume compact support in space and time, sufficient smoothness for the operations below and $x^0=ct$. Allow compact distributions if the projected wave profiles have the stated regularity. In direction $n$ on the unit sphere define

```math
 P=I-nn^t,\qquad \Pi_n M=PMP-\tfrac12P\,\mathrm{tr}(PM).
```

Use the ordered Frobenius norm on symmetric tensors. With retarded time $u=t-r/c$, the outgoing transverse traceless strain difference multiplied by radius at infinity is

```math
 H_n(u)=\frac{4G}{c^4}\Pi_n\int S_{\rm sp}(u+n\cdot x/c,x)\,d^3x,
 \qquad
 E_\Delta=K\int d\Omega\,du\,\|H'_n\|^2,\quad K=\frac{c^3}{32\pi G}.
```

These follow from the retarded integral and integrated flux in [Flanagan and Hughes, equations 4.6–4.7](https://arxiv.org/pdf/gr-qc/0501041#page=17) and [5.38](https://arxiv.org/pdf/gr-qc/0501041#page=29), retaining the directional delay across the source. No assumption that the wavelength exceeds the source size is needed in this far field limit.

For each direction let an interval of length $D$ contain the retarded times of the source difference. Its centre can depend on $n$. For duration $\tau$ in a ball of radius $R$, $D=\tau+2R/c$ works. On a causal path out and back to the centre the launch and final return can give a shorter bound.

$E_\Delta$ is the energy of the **difference wave**. If history zero is quiet, it is the emitted energy of history one. With equally likely choices, the mean emitted energy $\bar E=(E_0+E_1)/2$ obeys
$$
 \bar E= E_\Delta/4 + E[(H_0+H_1)/2] \ \ge E_\Delta/4
$$
by the parallelogram identity, writing $H_0,H_1$ for the separate profiles and $E[\cdot]$ for the flux functional.

**Two missing moments.** For every such contrast $`\int H_n\,du=\int uH_n\,du=0`$. Integrate the divergence of $x^\alpha S^{\mu\nu}$ over spacetime, contracting the derivative with $\mu$. This gives $\int S^{\alpha\nu}=0$. Using $x^\alpha x^\beta$ instead shows that $B^{\alpha\beta\nu}=\int x^\alpha S^{\beta\nu}$ is antisymmetric in its first two indices. It is symmetric in its last two. Interchanging adjacent indices in the two possible orders for reversing the triple gives opposite signs, so $B=0$. The directional delay is linear in $x$, which proves the claim. Compactness refers to the entire stress difference, including any moving supports.

## 2. A bound that keeps finite flight times

Take the continuum [tidal source](Tides.md) with symmetric $f$ and
$$
 S^{ij}=\partial_t^2 f_{ij},\qquad S^{0i}=-c\partial_t\partial_j f_{ij},
 \qquad S^{00}=c^2\partial_i\partial_j f_{ij}.
$$
Its raw second mass moment is $Q(t)=\int xx^t S^{00}d^3x/c^2=2\int f(t,x)d^3x$. Define

```math
 q_n(u)=2\Pi_n\int f(u+n\cdot x/c,x)d^3x,\quad
 A_j=\mathrm{STF}\int t^jQ(t)\,dt,\qquad H_n=(2G/c^4)q_n''.
```

STF removes the spatial trace. Take $D$ to cover $f$ in retarded time. Suppose $\int t^\ell f(t,x)dt=0$ at each position for every $`0\le\ell<j`$. This condition is empty for $j=0$. Expanding $(t-n\cdot x/c)^\ell$ shows that the first $j$ moments of $q_n$ vanish and its order $j$ moment is $\Pi_n A_j$. Global cancellation alone need not eliminate the mixed moments with $x$.

**Result.** With $m=j+3$ one has

```math
 E_\Delta \ \ge\ \frac{G}{5c^5}
 \left(\frac{m!}{j!}\right)^2(2m+1)\binom{2m}{m}^2
 \frac{\|A_j\|^2}{D^{2j+7}} .
```

The coefficients multiplying $G/(5c^5)$ for orders 0, 1 and 2 are 100800, 25401600 and 2514758400, respectively, before inserting the moment and duration.

To prove it, integrate by parts three times. All moments of $q_n'''$ below $m$ vanish. Moment $m$ is $-(m!/j!)\Pi_n A_j$. On the containing interval the shifted Legendre polynomial of order $m$ has leading coefficient $\binom{2m}{m}/D^m$ and squared norm $D/(2m+1)$. Apply Cauchy–Schwarz to its pairing with $q_n'''$. The scalar factor is sharp for this one-dimensional inequality. For example $140s^3(1-s)^3$ on $[0,1]$ with zero extension has unit area and squared third derivative integral 100800. A physical source need not attain equality in every direction. Finally

```math
 \int \|\Pi_n A\|^2d\Omega=\frac{8\pi}{5}\|A\|^2
```

for traceless symmetric $A$. Expand the integrand as $`\|A\|^2-2\|An\|^2+(n^tAn)^2/2`$ and use the sphere averages of the last two squared quantities, $`\|A\|^2/3`$ and $`2\|A\|^2/15`$.

**Connection to [Curl](Curl.md).** For translates $f=\sum_i s_i f_0(t-i b,x)$ with tick spacing $b$, let $j$ be the first order with $\sum_i i^j s_i\ne0$. The pointwise cancellations then hold and
$$
 A_j=b^j\Big(\sum_i i^j s_i\Big)A_0^{\rm seed}.
$$
Include all shifts in $D$. A second difference $(1,-2,1)$ admits the effective register imitation in Curl. Applied to a tidal source with nonzero seed area, it still emits a wave. The register result concerns the matched response at two ends. This energy calculation concerns the sender.

## 3. Why the stress assumption matters

Write $C(k)v=k\times v$. Define a pure stress $J$ with vanishing time entries and spatial Fourier multiplier $c^2 C(k)\hat f C(k)^t$. We subtract it from the source. This is the conserved spatial double curl in Tides. In the plane perpendicular to $k$, conjugation by a quarter turn reverses the traceless part of a symmetric matrix. On the outgoing wave cone $k=\omega n/c$,
$$
 \Pi_n\hat J_{\rm sp}=-\omega^2\Pi_n\hat f=\Pi_n\hat S_{\rm sp}.
$$
The Fourier transform in $u$ of the retarded integral samples precisely this cone with consistent Fourier signs. Thus $S-J$ has the same mass and current as $S$ and **zero outgoing wave**. This is the radiation counterpart of the contact identity in Tides.

Positive energy does not cure this ambiguity. For smooth compact $f$, put a common stationary rest density on a slightly larger region and scale the perturbations down. Both total stresses can satisfy $`T^{00}>2\|T^{0i}\|+\|T_{\rm sp}\|_{\rm op}`$ on the perturbed region, sufficient for the dominant energy condition by testing any future timelike vector. The unperturbed density alone is conserved. This gives permissible stress tensors. Realizing the cancelling stress with particular carriers and supports is a further material question. Using only the usual slow-motion mass formula here would discard the very stresses allowed to cancel the signal.

## 4. Checking the actual axial switch

Use the [Actuator](Actuator.md) reference history and its single axial command in the numerical units of that calculation, $c=1$. Let the line have unit direction $w$ with coordinate $s$, and put

```math
 \tau=\tfrac12,\quad T=\tfrac14,\quad v=\tfrac12,\quad a=vT,\qquad
 q(t)=(t/\tau)^2(1-t/\tau)^2\quad(0<t<\tau)
```

with zero extension. Here $q$ is the energy command. The potential per unit $s$ multiplying $ww^t$ is
$$
 v\int_{|s|/v}^{2T-|s|/v}q(t-y)dy,\qquad |s|\le a .
$$
Its support is inside the outgoing and returning causal paths. Thus $D=\tau+2T=1$. Integrating in $s,t$ gives

```math
 A_0=4a^2(\tau/30)\,\mathrm{STF}(ww^t),\qquad
 \|A_0\|^2=1/1382400,\qquad E_\Delta/G\ge 7/480.
```

An independent integral of the whole pulse tests the bound. Put $\mu=n\cdot w$, $d_\pm=T\pm a\mu$, and $\Delta_b q(u)=q(u)-q(u-b)$. Change variables in the potential to $s=a(z_1-z_2)$, $y=T(z_1+z_2)$, with $z_1,z_2$ independently ranging from 0 to 1. This makes the delay the sum of two uniform delays. Differentiating the two box averages gives
$$
 q_n''(u)=\frac{4a^2}{d_+d_-}\Pi_n(ww^t)\Delta_{d_+}\Delta_{d_-}q(u).
$$
Let $C(s)=\int q'(t)q'(t+s)dt$. Expanding the four delayed terms in the squared derivative and using $`\|\Pi_n(ww^t)\|^2=(1-\mu^2)^2/2`$ yields
$$
 W(\mu)=4C(0)-4C(d_+)-4C(d_-)+2C(2T)+2C(2a\mu),
$$
$$
 \frac{E_\Delta}{G}
 =\int_0^1\frac{(1-\mu^2)^2 W(\mu)}{4(1-\mu^2/4)^2}d\mu
 \simeq 0.04542562265246 .
$$
The checker integrates the rational polynomials for $C$ exactly. It expands $(1-\mu^2/4)^{-2}$ through 36 terms and bounds the remaining positive tail with $W\le16C(0)$. The enclosure width is below $10^{-19}$. These numbers apply to a unit command on the ideal continuum line with its support. Multiplying the perturbation by $\lambda$ multiplies the energy by $\lambda^2$. They are neither SI estimates nor the energy of a sampled lattice update.

**What would have to be replenished?** At prescribed-source order the stores and streams return. At the order where the outgoing wave carries energy, a closed system must lose that energy or be resupplied, assuming no incoming energy and restoration of the remaining near field. See [Balbus, equation 37](https://arxiv.org/pdf/1604.05974#page=8) on the source and wave energy balance. The result constrains the total work for a cycle. It does not calculate a local radiation reaction force, prove an exact solution for a self-gravitating line, or locate the controller's energy supply.

For example, suppose the only expendable reserve is $B$ in the same energy units. Use $L$ identical nonzero axial pulses of amplitude $\lambda$ with disjoint outgoing intervals. The fluxes then add exactly in this approximation. Restoring all the other degrees of freedom requires
$$
 L\lambda^2 G (0.04542562265245) \le B .
$$
This conservative bound presumes that the replenishment process leaves the computed outgoing profiles intact. A change of the total stress calls for recomputing the flux.

## 5. How much energy for a readable record?

Now use a free quantized radiative field in vacuum with prescribed classical drives. Require each outgoing displacement to have finite norm and energy. The relative displacement alone cannot ensure this. This coherent-state approximation is discussed in [Laga and Suyama, appendix A](https://arxiv.org/pdf/2604.20228#page=11). For earlier quadrupole estimates in an interference setting see [Belenchia et al., equations 16–17](https://arxiv.org/pdf/1807.07015#page=7). Use $`\hat H(\omega)=\int e^{-i\omega u}H(u)\,du`$. Divide the energy spectrum by $\hbar|\omega|$, counting both frequency signs in Parseval's convention. The squared distance of the two coherent displacements is

```math
 N_\Delta=\frac{K}{\hbar}\int d\Omega\int\frac{d\omega}{2\pi}
 |\omega|\,\|\hat H_n(\omega)\|^2 .
```

It equals the mean occupation of the difference displacement. The coherent state overlap squared is $e^{-N_\Delta}$ by the exponential series for number states. For equal prior probabilities the optimum error from the full outgoing radiation is

```math
 p_*=\tfrac12\big(1-\sqrt{1-e^{-N_\Delta}}\big).
```

Indeed the difference of the two rank-one projectors has eigenvalues $\pm\sqrt{1-e^{-N_\Delta}}$ in their span. Measuring its positive part maximizes the probability advantage. A detector restricted to some modes cannot improve on this optimum without side information.

**A duration bound for all the compact conserved contrasts of section 1.** Let $`k_*`$ be the first positive root of $\sin k-k\cos k=0$, and $`\beta=2k_*\simeq8.986818916`$. Then
$$
 \hbar N_\Delta\le D E_\Delta/\beta,\qquad
 \boxed{\ \bar E\ge \frac{\beta\hbar}{4D}\log\frac1{4p(1-p)}\ }
$$
if the attainable error is at most $p$ with $0 < p < 1/2$. At one percent error this requires at least $`7.25444\,\hbar/D`$ in mean emitted energy. If one choice is silent the bound on the mean doubles.

For the proof, a profile $h$ with zero endpoint values and both moments zero satisfies $`\|h'\|_2\ge(\beta/D)\|h\|_2`$. Rescale to $[-1/2,1/2]$. The minimum squared derivative at fixed unit norm exists by compactness of bounded sets of $H^1_0$ in $L^2$. Split into even and odd parts, which have separate constraints and orthogonal derivatives. The multiplier equation is $-h''=4k^2h+a+bx$, with positive eigenvalue by the endpoints. An even solution is proportional to $\cos(2kx)-\cos k$. Zero area requires $\sin k-k\cos k=0$. Its first positive root lies in $(\pi,3\pi/2)$ by differentiation. An odd solution is proportional to $\sin(2kx)-2x\sin k$. Vanishing first moment requires $(3-k^2)\sin k-3k\cos k=0$. The last expression starts at zero and has derivative $k(\sin k-k\cos k)>0$ up to $`k_*`$. Thus the even mode wins. Apply Parseval and Cauchy–Schwarz to bound $\hbar N_\Delta$ by $`K\|H\|_2\|H'\|_2`$, then apply this inequality componentwise. The final energy inequality need not be sharp.

For independent outgoing copies, the overlap exponents add. With the same duration bound on each copy the total energy obeys the same lower bound for the combined decision. Making each command weaker by a factor $\lambda$ requires order $1/\lambda^2$ copies for fixed nontrivial accuracy, if each unscaled copy has a fixed nonzero exponent. Disjoint pulse times alone do not prove independent quantum modes.

## 6. Does a nonzero source moment actually leave information?

For the tidal contrast and pointwise moment conditions of section 2 the answer in this model is yes. Set $m=j+2$. Then

```math
 N_\Delta\ \ge\ \frac{G}{5\hbar c^5}
 \frac{2^{4m+3}(m+1)m^2(m-1)^2}{\pi}
 \frac{\|A_j\|^2}{D^{2j+6}} .
```

For the unit axial contrast of section 4 the two bounds give
$$
 \frac{4}{1125\pi}\ \le\ \frac{\hbar N_\Delta}{G}
 \ \le\ 0.005054695 .
$$
The positive lower bound means some distinguishability in the complete outgoing field. A particular finite receiver need not capture it.

**Proof.** Write $`J(h)=\int|\omega|\,|\hat h(\omega)|^2d\omega/(2\pi)`$ for one scalar component. Take $h=q_n''$. Its first $m$ moments vanish and moment $m$ is the corresponding component of $M=m(m-1)\Pi_n A_j$. Set $g(x)=h(u_c+Dx/2)$ for the centre $u_c$ of the containing interval. Then $J(g)=J(h)$ and $\int x^m g(x)dx=(2/D)^{m+1}M$ componentwise.

For Chebyshev polynomials $T_k,U_k$ of first and second kind, let $`w_m(x)=\sqrt{(1-x^2)_+}\,U_m(x)`$. On the open interval $(-1,1)$ the Fourier multiplier $|\partial|$ with symbol $|\omega|$ gives

```math
 |\partial|w_m=T'_{m+1}=(m+1)U_m .
```

This is a one-dimensional case of the weighted polynomial identities in [Dyda, Kuznetsov and Kwaśnicki, theorem 3](https://arxiv.org/pdf/1509.08529#page=12). To see it directly, first take the Hilbert transform $`\pi^{-1}\mathrm{pv}\int w_m(y)/(x-y)\,dy`$. For $m=0$, substituting $y=\cos\theta$ gives $x$, using $\mathrm{pv}\int_0^\pi d\theta/(x-\cos\theta)=0$ by the tangent half-angle substitution. The recurrence for $U_m$ and the integrals $\int w_0=\pi/2$, $\int w_m=0$ for $m>0$ then give $T_{m+1}$. Differentiate to obtain the multiplier identity.

The quadratic form $J$ also equals

```math
 (2\pi)^{-1}\iint\frac{|h(x)-h(y)|^2}{(x-y)^2}\,dx\,dy
```

by Parseval applied to translates. The square-root endpoints of $w_m$ give finite form norm. Cutting off within $\epsilon$ of each end with a smooth rescaled cutoff costs $O(\epsilon)$ in squared form norm by scaling, since the local divided difference of two square roots is $1/(\sqrt{x}+\sqrt{y})$ in endpoint coordinates. Hence we may pair the interior identity with $w_m$ by approximation. Orthogonality gives $J(w_m)=(m+1)\pi/2$. Pairing with $g$ uses only the leading term $2^m x^m$ of $U_m$. Cauchy–Schwarz for $J$ gives
$$
 J(g)\ge \frac{[(m+1)2^m(2/D)^{m+1} M]^2}{(m+1)\pi/2}
$$
for each component. Sum, apply the sphere integral in section 2 and restore the normalization of $H_n$. This proves the bound.

## 7. Can the sender forget the choice?

Suppose a closed machine begins with orthogonal states labelling the two commands, and all other inputs agree. Unitary evolution keeps the two full outputs orthogonal. If the sender, controller, supply and every other degree of freedom end in the same pure reset state, the two outgoing fields would have to be orthogonal. Finite coherent displacements have strictly positive overlap. **That exact reset with only these coherent outputs is impossible.**

There is a quantitative version. If each actual pure output has squared overlap at least $1-\delta$ with its ideal product of common reset and coherent field, measure the projector onto the first actual output. It accepts the first ideal product with probability at least $1-\delta$ and the second with probability at most $\delta$, by orthogonality. Thus $`\delta\ge p_*`$. With exactly pure coherent outgoing fields, the remaining systems together must retain orthogonal records. A small change in a reservoir does not suffice. Correlations with the field require relaxing purity of its marginal. An external scheduler or noncoherent radiation can change the premises.

This bound is specific to sending a choice through outgoing radiation. A local tidal measurement, a reversible comparison with a retained record and a thermal memory erasure have different resource accounts. No universal heat per observation follows. The unresolved physical task is to model the actual controller and reservoir through the energy loss, specify what the receiver collects and test whether the chosen stress history survives that coupling.

[The checker](Radiate.py) uses rational arithmetic for moment extrema, fractional inequalities on polynomial examples, null-direction cancellation, the root bracket, a logarithm enclosure and the axial pulse integral. The continuum proofs and coherent-state assumptions are separate from those finite checks.

**Following the record through a cycle.** Compare the [real spin readouts](Observed.md), [reversible source](Stores.md), [autonomous clock](EchoClock.md), [tidal time threshold](Window.md) and [reserve test](Reserve.md). The measured data concern the control relation in silicon.
