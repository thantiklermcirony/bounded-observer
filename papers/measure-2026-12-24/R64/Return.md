# Three equal loads, three different records

**R64 · Daniel John Murray · Nonlinear homogeneous model with a quantum readout**  
[Guide](README.md) · [Reduced equations](Clock/README.md) · [Old-pulse obstruction](Transfer/README.md) · [Packet estimate](Packet/README.md) · [Certified moments](Cycle/results.txt)

## The question

Can a memory learn a sign of curvature when its own different levels change the gravitational motion? The [earlier design](../R63/Echo/README.md) returned one quadratic mode on a prescribed expanding background. Restoring the nonlinear response creates a new problem. A level that does nothing and a level that moves the apparatus can disagree on how much time has elapsed even after an attempted return.

Give **every** level the same work to do, in different directions. Design the three histories as cyclic permutations of one closed path. In a symmetric reference universe this gives equal elapsed times and equal actions exactly. Match the spreads of the quantum packets as well. A field that singles out one physical axis can now write a phase on the memory without requiring a separate reference universe for the observer to consult.

## 1. Result and limits

Use the [expanding Hamiltonian](Clock/README.md) with $k=P(1)=\epsilon>0$, the three internal curvatures $K=-1,0,1$, and an unknown material bias $\beta\epsilon^4$ of the shape in [R63](../R63/Memory/README.md). We specify a family of three-level materials using the **known preparation strength** and the flat reference equations. The same material and read basis are used for all three laws and all $|\beta|\le1$.

Write $h=\hbar_{\rm eff}/\mathcal V$, where $\mathcal V$ is the initial coordinate volume in the dimensionless units of R63. Choose the fixed number $\gamma$ in §4, about $`6.26728\,10^{-8}`$, and take $h=\gamma\epsilon^4$. For the initial coherent packet and memory below, at doubled volume the joint quantum state satisfies

```math
 \left\|\Psi_K-e^{i\lambda_K}\left(\frac{1}{\sqrt3}
       \sum_{j=-1}^1 e^{2\pi iKj/3}|j\rangle\right)\otimes\Phi_\epsilon\right\|
          =O(\epsilon). \tag{1}
```

Here $\Phi_\epsilon$ is a normalized reference packet for the other three canonical degrees of freedom, independent of $K$ and $\beta$. An irrelevant common phase is allowed. Measuring only the memory in this Fourier basis therefore fails with probability $O(\epsilon^2)$, uniformly for the three laws and stated biases. This is an **asymptotic result**. It gives no numerical success guarantee at a particular finite $\epsilon$.

The [first error term](Leakage/README.md) shows that a curved row actually has error of order $\epsilon^2$ for this packet and read. Section 7 proves a converse. With this kind of initial localization, uniform compact symbol bounds, finite volume interval and no direct access to $K$, the alternatives coalesce if $h/\epsilon^4\to\infty$. Thus the power of the total volume cost is optimal within the stated class. No optimality of its coefficient is implied.

**Which design survives a physical check?** Sections 2–6 use the original example of the homogeneous construction. It fails the [longitudinal test](Stiffness/README.md) in a local elastic extension. Reducing the drive alone leaves an oblique instability. The [all-direction test](Sound/README.md) gives a revised profile and a small stiffness common to all three levels. It retains (1) with recalibrated constants, at about 834 times the illustrated volume cost. The old numerical error coefficients belong only to the original example.

**Physical scope.** The homogeneous space is a flat torus. The curvature belongs to the two internal controls, with hyperbolic, flat or spherical local metrics. We keep the nonlinear Hamiltonian for two shape variables and one matter variable, quantize after the volume clock choice and impose an explicit regularization. Spacetime inhomogeneities, data collection from a localized laboratory, a microscopic origin of the material, preparation of a common phase and a physical implementation of the final measurement remain outside this theorem. The proof assumes ordinary quantum mechanics. It is neither a quantization of all gravity nor a measurement of the geometry of our universe.

## 2. Geometry and dynamics

Write $s=V-1$, $F=(2-V)^3$, $L=1/16$, $M=15/16$ for $1\le V\le2$. Use the trace-free logarithmic stretches
$$
 x_i=\log a_i-\tfrac13\log V,\quad V=a_1a_2a_3,\quad
 x_1+x_2+x_3=0 .
$$
Use the inner product inherited from $\sum_i dx_i^2$ on this plane. This positive form comes from the shear part of the gravitational kinetic term. It is a physical input of this reduction. In R63 coordinates $x=(u/2-r/3,-u/2-r/3,2r/3)$, hence $|x|^2=u^2/2+2r^2/3$ and $Q=3|x|^2/2$. All derivatives in $x$ are on this plane. Use canonical coordinates $(x,\sigma;p,P)$, where $p$ is the two-component shear momentum.

Define the flat, unbiased potential
$$
 U_\epsilon(V,x)=V[M+LF(1+\tfrac32|x|^2)]
       +\tfrac12\epsilon^2 V^{4/3}\sum_i e^{-2x_i}.
$$
At memory level $j$ the reduced generator of volume evolution is
$$
 \mathcal H_j=\frac{2}{\sqrt3 V}\sqrt{\mathcal D_j},\qquad
 \mathcal D_j=\tfrac12(|p|^2+P^2)+U_\epsilon+C_j
      +\tfrac12\epsilon^2 V^{4/3}e^{-2x_1}(f_K(\sigma)^2-1)
      +\tfrac32\beta\epsilon^4 VF s^2 x_1 . \tag{2}
$$
Here $f_K=\cosh,1,\cos$ respectively. The scale factors evolve according to the Einstein reduction. $C_j(V,x)/V$ adds to the material energy per initial volume. Its arguments are material strains including the volume. It does not depend on momenta, $\sigma$, $K$ or $\beta$. The state evolves separately in three diagonal blocks. The square root acts on each classical **symbol** before Weyl quantization. We use a common smooth permutation-invariant compact cutoff equal to one on a fixed neighborhood of the trajectories. Use zero subprincipal symbol. See [Packet](Packet/README.md) for the exact unitary evolution, the role of ordering, and independence of distant changes of cutoff through any fixed algebraic order for these packets.

At $V=1$ the memory is $\sum_j |j\rangle/\sqrt3$. In orthonormal coordinates in the trace-free plane take the common packet
$$
 (\pi h)^{-3/4}\exp[-(|x|^2+\sigma^2)/(2h)+i\epsilon\sigma/h].
$$
It is centered at $x=p=0$, $\sigma=0$, $P=\epsilon$. The interactions in §3 and their first volume derivatives vanish at both endpoints. Initial centers and the prepared state agree exactly. The nonzero width of $\sigma$ means its stress need not agree as an operator across different $K$ even at launch. The theorem concerns the final read. It does not assume exact equality of every early gravitational measurement.

## 3. A closed path with the same nonlinear action on all levels

Put
$$
 D_\epsilon(V)=U_\epsilon(V,0)+\epsilon^2/2,\qquad
 R_\epsilon(V)=V\sqrt{3D_\epsilon(V)},\qquad
 d\tau_\epsilon=dV/R_\epsilon,\qquad \tau_\epsilon(1)=0 .
$$
Dots in the construction denote $d/d\tau_\epsilon$. This is the clock of a flat reference solution. The actual quantum evolution always uses $V$ and (2). Let

```math
 H_s=s^4(1-s)^4,\qquad z=H_s(s-c_*).
```

The constant $`c_*`$ is fixed in §4. Each level has a trace-free vector $n_j$ obtained by a cyclic permutation of the same vector. The reference path is

```math
 x_*=n_j z,\qquad p_*=n_j\dot z,\qquad
 \sigma_*=\epsilon\tau_\epsilon,\qquad P_*=\epsilon . \tag{3}
```

Prescribe the following value and gradient of the added potential on that path,

```math
 C_j^0=U_\epsilon(V,0)-U_\epsilon(V,x_*)-|p_*|^2/2,\qquad
 C_j^1=-\dot p_*-\nabla_x U_\epsilon(V,x_*).
```

The second derivative $C_j^2$ is specified in §5. Use the polynomial

```math
 C_j=C_j^0+C_j^1\cdot y+\tfrac12 y^\top C_j^2 y,\qquad y=x-x_*,
```

multiplied by a smooth radial cutoff in $y$ equal to one near zero. This is a recipe for engineering the material, not an inference from measured stresses.

At $K=\beta=0$, (2) has radicand $D_\epsilon$ along (3). Differentiating (2) with respect to phase space there divides the corresponding derivative of its radicand by $R_\epsilon$. The prescribed gradient therefore gives exactly the desired Hamilton equations. This keeps the nonlinear square root intact. The trajectory returns to zero shape and shear momentum, ending at the same $\sigma,P$ in all three blocks. Proper elapsed time $`\int V\,d\tau_\epsilon`$ is common too. The action $`\int(p\cdot dx+P\,d\sigma-\mathcal H_j dV)`$ is identical by permutation, including all powers of the imposed displacement.

The interaction is regular. The endpoint zeros of $z$ through its third derivative make $C_j^0,C_j^1$ and their first volume derivatives vanish there. The same holds for the Hessian below. For example $|n_j|<0.07$, $|z|\le1/256$, $|z_V|\le4/64+1/256$ and $R_\epsilon<9$ for $0\le\epsilon\le1$. Thus $`|x_*|<0.00028`$, $`|p_*|<0.043`$ and $|C_j^0|<0.01$ by direct substitution. By uniform continuity on the compact reference family choose a common positive radius so $|C_j|<1/4$ on the cutoff support. The material density is positive in the region used for small $\epsilon$. This argument does not show that every such constitutive law has a causal, stable completion for nonuniform strains.

## 4. Bias rejection and three equally spaced phases

Use $\tau=\tau_0$, $T=\tau_0(2)$ and integrate with measure $d\tau$ on $[0,T]$. Put

```math
 b=\tfrac32 V F s^2,\quad g=V^{4/3}\tau^2,\quad
 c_*=\frac{\int H_s s b}{\int H_s b},\qquad
 G(l)=\tfrac12\int g(e^{-2l z}-1) .
```

Thus $\int b z=0$. We keep the exponential response of each finite stretch. Replacing it by its linear term would leave a phase error even as $\epsilon\to0$.

Choose $a=1/32$ and solve

```math
 G(-a)+G(a+t)=2G(-t),\qquad 0<t<a/2.
```

Take
$$
 l_{-1}=a+t,\quad l_0=-t,\quad l_1=-a,\qquad
 \Delta=G(-a)-G(-t),\qquad \gamma=3\Delta/(2\pi) .
$$
The vectors $n_j$ are the three cyclic permutations of $(l_{-1},l_0,l_1)$ with first component $l_j$. They sum componentwise to zero. In particular $G(l_j)=G(l_0)+j\Delta$.

Let $R=\int g z$. The [interval calculation](Cycle/check.py) establishes $`R>4.20034\,10^{-6}`$ and $`\int gH_s<4.14\,10^{-5}`$. For $|l|\le1/16$,

```math
 |G'(l)+R|\le 2|l|e^{2|l|/256}\int gH_s/256 <2.1\,10^{-8}.
```

So $G$ is strictly decreasing. The equation's left side minus right side has negative derivative. It is positive at $t=0$ by strict convexity and negative at $a/2$ by direct enclosure. The theorem uses the unique exact root. The [bounds](Cycle/results.txt) give $`c_*\simeq0.4617925776876`$, $`t\simeq3.2397412\,10^{-7}`$, $`\Delta\simeq1.312615369716\,10^{-7}`$. The three leading angles are enclosed to within $10^{-10}$ radians. That tolerance checks arithmetic, not the finite-size experiment.

For reproducibility expand $e^{-2lz}$ through power five. The integrated remainder in $G$ is bounded by $(2r)^6e^{2r/256}\int gH_s/(2\cdot6!\cdot256^5)$ for $r=1/16$. The code encloses the moments by integrating Arb series in 128 volume boxes. It uses starting coefficients through order 16 and a box enclosure for order 17, including $\tau$ in its starting interval plus $[0,1/128]$ since $`0<d\tau/dV<1`$. Bisection uses certified signs.

## 5. How to return the packet spread

Equal trajectories at the end do not guarantee coherent interference. Branch-dependent focusing can still label the memory level. We control the full linearized return at zero strength, which determines the leading quantum width.

Along (3) in the flat unbiased system, the Hessian of the generator in $\tau_\epsilon$ time equals
$$
 \mathcal D_j''-\frac{\mathcal D_j'\otimes\mathcal D_j'}{2D_\epsilon} .
$$
Here primes mean phase-space derivatives. The denominator produces correlations even when the classical shear returns. Use the unit vector $e=n_j/|n_j|$, $v=|n_j|\dot z$, $d=\dot v$, and
$$
 A_\epsilon=3VLF+2\epsilon^2 V^{4/3},\quad
 B=1-\frac{v^2}{2D_\epsilon},\quad A=\frac{vd}{2D_\epsilon},\quad
 b_0=\sqrt B,\quad m=\dot b_0/b_0-A .
$$
$A_\epsilon$ is the isotropic shape Hessian of $U_\epsilon$ at zero. $B$ is positive by §3. Specify the total shape Hessian on the reference path by

```math
 C=\frac{A_\epsilon-\dot m+m^2}{B},\qquad
 C_j^2=A_\epsilon(I-ee^\top)
   +(C+d^2/(2D_\epsilon))ee^\top-\nabla_x^2 U_\epsilon(V,x_*).
 \tag{4}
```

The correction and its first volume derivative vanish at the endpoints. Indeed $v,d$ vanish to orders three and two, $B-1$ to order six, $m$ to order five, and $`x_*`$ to order four.

At $\epsilon=0$ the longitudinal linearized position and momentum $(y,p_y)$ obey
$$
 \dot y=Ay+B p_y,\qquad \dot p_y=-Cy-A p_y .
$$
Set $y=b_0 Y$, $p_y=(P_Y+mY)/b_0$. Substitution gives $\dot Y=P_Y$, $\dot P_Y=-A_0Y$. The change is symplectic and equals the identity at both ends. The perpendicular shape mode already obeys this same equation, while the scalar variation propagates freely. This proves equality of the **whole linearized endpoint map** at zero strength in all three branches. The corresponding quantum phase lifts agree as well. The extra triangular change is a positive dilation and a real quadratic phase throughout, returning continuously to identity, so there is no hidden sign.

For nonzero $\epsilon$, cross terms with the scalar momentum are of order $\epsilon$. Smooth dependence of the linearized flow and of the continuously transported Gaussian gives a difference of order $\epsilon$ in the scaled packet envelopes. These terms appear in the [error coefficient](Leakage/README.md).

## 6. From nonlinear dynamics to a readable phase

Here is the central estimate. Anchor the quantum approximation at the **flat and unbiased reference packet in the same block**, even for a nonzero $K$ or bias. This avoids subtracting enormous individually computed phases.

Let $\delta\mathcal H_j$ be the full generator minus the flat unbiased one and let a star mean evaluation on (3). Along the path,

```math
 \delta\mathcal H_{j,*}
 =\frac{\epsilon^4}{R_\epsilon}
 \left[-\tfrac{K}{2}V^{4/3}e^{-2l_j z}\tau_\epsilon^2
 +\beta b l_j z\right]+O(\epsilon^6). \tag{5}
```

Indeed $f_K(\sigma)^2=1-K\sigma^2+O(\sigma^4)$, with $`\sigma_*=\epsilon\tau_\epsilon`$. The square-root remainder is $O(\epsilon^8)$. The linear derivative of the symbol difference on the path is $O(\epsilon^3)$ in $\sigma$ and $O(\epsilon^4)$ in all other directions. All second and higher derivatives of the difference on the common compact support are $O(\epsilon^2)$. These are uniform estimates, including the preparation-dependent material, since the reference root stays uniformly away from zero.

Take the [quadratic packet about (3)](Packet/README.md) and multiply by $`\exp[-i\int_1^V\delta\mathcal H_{j,*}\,dV/h]`$. For the reference generator its unscaled equation residual, before this phase change, was $O(h^{3/2})$ in vector norm. The phase removes the constant difference. On a packet with bounded scaled Gaussian moments, the linear difference now costs $O(\epsilon^3\sqrt h)$ and the rest $O(\epsilon^2 h)$, by the Fourier remainder estimate of Packet §2. Applying unitarity and dividing by $h$ over the fixed volume interval yields total error

```math
 O\!\left(\sqrt h+\frac{\epsilon^3}{\sqrt h}+\epsilon^2\right)=O(\epsilon)
 \quad\text{when }h=\gamma\epsilon^4 .
```

In particular small trajectory errors cannot simply be discarded before division by the action scale. The above argument works with the nonlinear quantum evolution itself, using a quadratic packet only as an approximation with a residual bound.

The relative phase added by (5) at the final volume equals
$$
 \frac{1}{\gamma}\left[K\left(\tfrac12\int g+G(l_j)\right)
                -\beta l_j\int b z\right]+O(\epsilon^2).
$$
Replacing $\tau_\epsilon,R_\epsilon$ by their zero-strength values costs $O(\epsilon^2)$ here. The last integral vanishes. After removing a common phase, §4 gives $2\pi K j/3+O(\epsilon^2)$. The common endpoints and actions in §3 and the width result in §5 now give (1). The squared norm projected onto the wrong labels is bounded by the squared norm error. The read is possible in the model even when the observer has no access to the remaining variables. There is no other use of the unknown $K$ in the measurement.

## 7. A converse with the same resource power

Keep a finite diagonal memory with smooth, uniformly bounded branch symbols on fixed compact supports, a uniform positive radicand gap on the packet tube and the same initial packet. Use a common cutoff equal to one near all reference paths. Allow other momentum-independent material functions of $V,x$ independent of $K$, a common strain bias and a bounded volume interval. In the flat case the only dependence of the radicand on $P$ is $P^2/2$. Keep the coupling of $K$ restricted to the winding term of (2). In the flat comparison, conservation of $P=\epsilon$ gives $\sigma=O(\epsilon)$ along every reference trajectory, even with motion in the other coordinates. Assume uniform bounds on the trajectories and their linearizations as in [Packet §1](Packet/README.md). These hypotheses exclude unbounded gain hidden in derivatives, extra copies without budget, coupling directly to $K$ and a different source that drives $\sigma$ to order one.

Omit the extra phase in §6. The same residual bound now has the additional term $O(\epsilon^4/h)$. Therefore the full output for each law approaches the common flat output in norm whenever $h\to0$ and $\epsilon^4/h\to0$. For $h$ bounded below use the uniform $O(\epsilon^2)$ operator bound from Fourier inversion of the difference symbol. Subsequence extraction combines the regimes. Any measurement, even a joint one on the other variables, then has average success at most $1/3+o(1)$ for equiprobable laws. Indeed the sum of the three label probabilities on the common state is one and each probability changes by at most twice the norm difference.

Since $h=\hbar_{\rm eff}/\mathcal V$, a fixed advantage requires total initial volume per action unit at least of order $\epsilon^{-4}$ in this class. The construction attains this order with coefficient $`1/\gamma\simeq15\,955\,893.48`$. The initial matter energy per unit volume is bounded above and below, so this also sets an energy scale. This is the total homogeneous resource, with no claim that one small localized sensor can use it in the available proper time.

The discrete winding condition is important. On a cubic torus of period $2\pi m/\epsilon$ use integer $m$ and fixed $\hbar_{\rm eff}$. Exact scaling occurs on the sequence $\epsilon=\hbar_{\rm eff}/[(2\pi)^3\gamma m^3]$. Alternatively choose the physical scale as part of the family. For arbitrary $\epsilon$ rounding $m$ to the nearest admissible integer gives relative calibration error $O(\epsilon^{1/3})$, enough for success tending to one but not for the stated $O(\epsilon^2)$ failure rate without retuning. One fixed finite torus cannot supply this limit.

For the illustrative design, one can remove the rounding error by retuning the drive amplitude. At fixed $\epsilon$ choose $m$ as above and set $\gamma_m=\hbar_{\rm eff}/[(2\pi)^3 m^3\epsilon]$. Holding the profile and $`c_*`$ fixed, solve §4 for $t(a)$ near $a=1/32$. With $`d=2.1\,10^{-8}`$ the derivative bound and convexity give
$$
 0\le t'(a)=\frac{G'(a+t)-G'(-a)}{-G'(a+t)-2G'(-t)}
 \le \frac{2d}{3(R-d)},\qquad
 \Delta'(a)\ge R-d-(R+d)t'(a)>0 .
$$
The inverse function theorem gives a unique nearby $a_m=a+O(\epsilon^{1/3})$ with $3\Delta(a_m)/(2\pi)=\gamma_m$. Rebuild the three interactions with this $a_m$ and $t(a_m)$. The estimates in §§3–6 are uniform in a small closed neighborhood of the original amplitude, so (1) holds at each sufficiently small strength with this calibration. This uses known apparatus parameters only. It gives no improvement in the material's sound stability.

## 8. Which errors can masquerade as curvature?

* **The specified bias** is removed to leading order by the integral condition in §4. This does not reject every anisotropy.
* **A common change of material settings** that respects cyclic permutation still gives identical flat actions. Compare against the correctly programmed material at the same actual preparation, including the same initial scalar momentum. If the actual squared strength and the one used in designing the material differ by $\delta$, smooth dependence of the reference flow gives endpoint errors $O(|\delta|)$. An error $o(\epsilon^2)$ is sufficient for the packets to overlap asymptotically at the calibrated gain. The carrier phase arising from their terminal shear momenta is $O(\delta^2/h)$ because both final shear position and momentum were zero. The scalar endpoints are common by symmetry. A separate small relative gain error can be allowed if it tends to zero. These conditions suffice for convergence, without preserving the exact error coefficient.
* **A differential error** in the generators of operator norm $o(h)$ integrated over the interval changes the state by $o(1)$ by unitarity. Order $h$ is already dangerous. Add a smooth energy offset $`-h j\delta\,\rho(V)`$ to the reduced generator of each block, with $`\int\rho\,dV=1`$ and support away from the endpoints. This adds phase $j\delta$ exactly, leaving the classical forces unchanged. A compact phase-space cutoff equal to one near the trajectories has the same leading effect. At $\delta=-2\pi/3$ even the flat row gives the hyperbolic label in the limit. The same effect can be obtained to leading order within the material by adding $`-h j\delta\,R_\epsilon\rho(V)`$ to the radicand on the reference tube. This is outside the protected bias family. Thus absolute phase calibration to this scale is a substantive premise.

The construction uses ideas related to [inverse engineering of quantum transport](https://doi.org/10.1103/PhysRevA.84.043415) and [invariant-based control of harmonic oscillators](https://doi.org/10.1103/PhysRevA.83.062116). Those works do not establish the gravity model or its physical realization. The [calibration](Cycle/check.py), [orbit tests](Orbit/README.md), [phase proof steps](Cycle/Cycle.lean) and [error analysis](Leakage/README.md) describe what has been checked here.
