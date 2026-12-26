# A dispersed gas sets the ruler without tracking a particle

**Daniel John Murray · The Bounded Observer · R227 · Analytical draft for independent review**

[Guide](README.md) · [Prior counted stream](Carrier.md) · [Replay](gas.py)

Imagine counting traffic and measuring the spread of speeds. No observer can tell which particle at the next crossing was which. Can the population still tell us how much clocks and lengths change from place to place?

**Yes, under a specific transport law.** For freely falling massive particles, bounded velocity moments through degree four and first derivatives of moments through degree three suffice. The exact local test for recovering every component of the gradient is whether the population has more than one velocity. Even two velocities along the same spatial axis suffice. The smallest eigenvalue matters when measurements are imperfect.

* With additional gravitational assumptions, **one event with dispersion** fixes the relative metric on a connected region, even through cold or empty patches. This removes the five-dimensional exception of R226 under the strengthened records below. The proof uses no wave mass table.
* In an expanding or contracting flat cosmological model, two complete speed histograms give a sharp interval for the scale ratio.
* With an unknown electromagnetic force, one dispersed gas still measures a timelike derivative. This can resolve the entire rank-two wave ambiguity at one event. For a spacelike variation we exhibit **identical waves and identical velocity distributions** in two different geometries.

These are identifiability results given a smooth conformal class, a common registration of events and a specified matter law. No observation of the sky or derivation of that law is asserted.

## 1 · What gets counted

Choose a smooth representative $h$ of signature $(+,-,\ldots,-)$ in $n\ge3$ spacetime dimensions. Write the physical metric $g=e^{2\phi}h$ and $\beta=d\phi$. In a smooth local $h$-orthonormal frame $e_A$ write a future timelike direction as

$$
 V=e_0+v^i e_i,\qquad w=1-|v|^2>0,\qquad
 \gamma=w^{-1/2},\qquad u=\gamma V .
$$

The components $v$ are direction ratios. A conformal rescaling with the frame rescaled accordingly leaves them unchanged. Write $`\langle f\rangle=\int f(v)\,d\nu_x(v)`$. The nonnegative measure $\nu_x$ counts velocities crossing a surface normal to $e_0$ per unit **reference** spatial volume. Equivalently the crossing form in a velocity bin is $`\iota_V\mathrm{vol}_h\,d\nu_x`$. This specifies the oblique surface factors too. For a beam of proper number density $n_0$ the weight is $e^{(n-1)\phi}n_0\gamma$, since its physical unit tangent is $e^{-\phi}u$. The count form is fixed across fits while $n_0$ can vary.

Assume particles are conserved and follow timelike geodesics of $g$. Use a collisionless ensemble, which may be a superposition of streams, with finite local counts and smooth moment fields where differentiated. We require the transport identities below, including no missing boundary flux in velocity space. Compact velocity support inside the ball locally suffices for the velocity cutoffs. For the general phase space and flux formalism see [Sarbach and Zannias](https://arxiv.org/abs/1309.2036). We derive the particular inverse test here.

Use the path parameter with tangent $V$. Let $`\omega^A{}_B`$ denote the connection forms of $h$ in the chosen frame, so $`\nabla^h e_B=e_A\omega^A{}_B`$. Set

```math
 c^i=-\omega^i{}_B(V)V^B+v^i\omega^0{}_B(V)V^B,\qquad
 \dot v=c-w(\beta_{\rm sp}+\beta_0 v). \tag{1}
```

Here $\beta_A=\beta(e_A)$ are covector components. Indeed the conformal correction to $\nabla^h_V V$ is $2\beta(V)V-w\beta^\sharp_h$. Eliminating the unknown multiple of $V$ in the nonaffine geodesic equation gives (1). Spatial dot products use the axes of this frame.

For any velocity test $f$ independent of position in these frame coordinates,

```math
 \mathrm{div}_h\langle V f\rangle=\langle \partial_v f\cdot \dot v\rangle. \tag{2}
```

For each trajectory this follows by integrating the derivative of $\chi(x)f(v)$ against the path parameter, with $\chi$ a compactly supported test. Summing over conserved trajectories gives (2) in weak form. The derivatives on the left act on the whole flux including the frame. This is the place where interactions changing the velocity distribution would matter.

## 2 · The algebraic test with bounded observables

Choose the column $F=(|v|^2/2,v)^T$ and put $C=(v\cdot c,c)^T$. Form the column $b$ and symmetric matrix $D$ from the records,

```math
 b=\langle C\rangle-\mathrm{div}_h\langle V F^T\rangle
 \quad\text{(one divergence per component)},\qquad
 D=\left\langle w
 \begin{pmatrix}|v|^2&v^T\\v&I\end{pmatrix}\right\rangle .
```

Equations (1) and (2) give $D\beta=b$ in frame components. All velocity weights here are bounded polynomials of degree at most four. In the flux the maximum degree is three. No high energy moment or particle mass is used. An overall constant count calibration cancels. A varying detection efficiency can bias the divergence.

Write $W=\langle w\rangle>0$, $\mu=\langle w v\rangle/W$, $Q=\langle w|v-\mu|^2\rangle$. For every scalar $a$ and spatial column $z$,

$$
 (a,z)^T D(a,z)=\langle w|z+av|^2\rangle
 = W|z+a\mu|^2+Q a^2.
$$

Thus $D$ is invertible **if and only if** the nonempty massive population is dispersed. When it is,

$$
 \boxed{\displaystyle
 \beta_0=\frac{b_0-\mu\cdot b_{\rm sp}}{Q},\qquad
 \beta_{\rm sp}=\frac{b_{\rm sp}}{W}-\mu\beta_0.} \tag{3}
$$

This rank test is exact for the local transport equations. With one velocity the kernel is spanned by $(1,-v)$ and (1) itself cannot see that component. Neighbouring events or other equations may still resolve it. With strictly null trajectories the conformal acceleration term vanishes.

Where recovered throughout a connected patch, $\beta$ must be exact including zero periods on loops. Integration fixes the metric up to one constant there. A change $h\mapsto e^{2\chi}h$ changes the recovered one-form by $-d\chi$ for consistent data. Failure of (2) for other tests or of ordinary number conservation rejects the fit even when (3) integrates. This reconstruction by itself gives no guarantee that a proposed moment table comes from a positive freely moving ensemble.

### How weak can the signal get?

The exact identity $`WQ=\tfrac12\iint ww'|v-v'|^2\,d\nu\,d\nu'`$ gives a lower bound from two disjoint velocity bins. If their respective counts are at least $p_i$, their values of $w$ at least $w_i$, and their separation at least $\Delta$, then $Q\ge p_1p_2 w_1w_2\Delta^2/\langle1\rangle$. In the component norm of this frame $\lambda_{\min}(D)\ge Q/3$, since $Q\le W$ and $a^2+|z|^2\le3a^2+2|z+a\mu|^2$. A cold population, a dilute population and one concentrated very near light speed can all be poorly conditioned.

For a finite region use a nonnegative compactly supported smooth function $\chi$ and integrate with $`d\mathrm{vol}_h`$. Component by component,

$$
 D_\chi=\int\chi D,\qquad
 b_\chi=\int\langle\chi C+F V(\chi)\rangle
 =\int\chi D\beta .
$$

This uses counts integrated through the region, without differentiating observed densities. Suppose $`|\beta(x)-\beta_*|\le\delta`$ in the chosen frame on the window, $N_\chi=\int\chi\langle1\rangle$, and the measured symmetric matrix and column have norm errors bounded by $\epsilon_D,\epsilon_b$. For $\hat\beta=\hat D_\chi^{-1}\hat b_\chi$,

```math
 |\hat\beta-\beta_*|
 \le\frac{\epsilon_b+\epsilon_D|\hat\beta|+\delta N_\chi}
 {\lambda_{\min}(\hat D_\chi)-\epsilon_D}
```

when the denominator is positive. Indeed $`\|D\|\le\langle1\rangle`$ since $w(1+|v|^2)\le1$. Apply the inverse of $D_\chi$ to the measured residual and the variation term.

In an inertial frame for flat $h$, if only velocities are binned to radius $\epsilon$ inside the unit ball with exact event weights, one can take $\epsilon_D=7\epsilon N_\chi$ and $\epsilon_b=4\epsilon\int\langle1\rangle|d\chi|$. To see this, write the matrix weight as $wP^TP$ with $P=(v,I)$ of norm at most $\sqrt2$. The product rule bounds its Lipschitz constant by $4+2\sqrt2$. The weight $F V(\chi)$ has constant at most $(2+\sqrt5/2)|d\chi|$. Other counting, sampling, frame and position errors require their own bounds. Without a variation budget this window need not identify a point value.

## 3 · A single dispersed event and the global gravitational fit

Here add substantially stronger assumptions. Let two smooth fits on a connected region have $g$ and $\tilde g=u^{-2}g$, where in this section $u>0$ denotes a scalar. Require the same **stress moment** $M=\langle\gamma V\otimes V\rangle$ in a common reference frame throughout the region. This generally unbounded weight is extra data. A shared full distribution with finite stress suffices. The gas can have cold patches and vacuum elsewhere. Require separately conserved gas stress in each fit. This allows even local collisions conserving four-momentum.

Assume a single mass per fit with ratio $\tilde m/m=\lambda>0$. Use Einstein's equation in both fits with a common nonzero coupling $\kappa$, possibly different cosmological constants and no other matter except a shared covariant trace-free source contribution. This includes the trace-free part of the kinetic map in [the prior stream model](Carrier.md). Here and below trace-free parts are taken with the respective metrics, which give the same projection on covariant tensors under a conformal change.

**Claim.** If the population has at least two distinct velocities in its support at one event, the two metrics are proportional everywhere. This works also in five spacetime dimensions, without assuming rank-two scalar wave data or a dust law.

**Proof.** Choose $h=g$. The physical covariant gas stress is $T=m\langle\gamma V^\flat\otimes V^\flat\rangle$, with indices lowered by $g$. Indeed, for each beam its number density is its count divided by $\gamma$ and each velocity contributes $\gamma V$. On rescaling, proper number densities acquire the factor $u^{n-1}$ and each physical velocity covector the factor $u^{-1}$. Thus $\tilde T=\lambda u^{n-3}T$. Put $S=T^\circ$. It cannot vanish where the gas is present. In a local orthonormal basis $T_{00}>0$ and all spatial diagonal entries are nonnegative, excluding proportionality to the metric.

For shared collisionless velocity data, (3) forces $du=0$ on a neighbourhood of the dispersed event. To see this with just $M$ shared and momentum conserved, apply (6) below with zero force to both fits. The same $M$ has $`\mathrm{div}_g M=0`$ in the reference fit and $`(M-g^{-1}\mathrm{tr}_g M)d\log u=0`$ by subtraction. This matrix is invertible at the dispersed event by the rest-frame argument in §5 and remains so on a neighbourhood. Write $`u=u_*`$ there. The trace-free Einstein equations for the two fits and the conformal Ricci formula give

$$
 \nabla^2u=\psi g+A(u)S,\qquad
 \psi=\Box_g u/n,\qquad
 A(u)=\frac{\kappa u}{n-2}(\lambda u^{n-3}-1). \tag{4}
$$

Indeed the trace-free part of the Ricci change is $(n-2)(\nabla^2u)^\circ/u$. On the constant patch $\psi=0$ and $`A(u_*)=0`$. Taking the divergence of (4) and commuting derivatives gives

```math
 (n-1)d\psi=A'(u)S(\nabla u,\cdot)
   +A(u)\,\mathrm{div}_g S-\mathrm{Ric}_g(\nabla u,\cdot).
```

Along any smooth path this and (4) form a first-order system for $(u,du,\psi)$ with smooth coefficients from the reference fit. The constant triple $`(u_*,0,0)`$ solves the system **even where the gas changes**. Ordinary differential equation uniqueness propagates it throughout the connected region. This proves the claim.

For $n\ne3$ the remaining conversion obeys $`\lambda u_*^{n-3}=1`$. In three dimensions it requires $\lambda=1$. If only the gas contributes to the trace-free equations one can absorb the ratio of constant nonzero gravitational couplings into $\lambda$.

The five-dimensional expansion versus contraction example in R226 has exactly one velocity, hence $Q=0$. The argument does not permit adding a warm gas to that spacetime without re-solving the coupled equations. What it excludes is any second fit satisfying these assumptions **once dispersion is present**.

## 4 · Two histograms, no moment derivatives

A smaller experiment is possible in a restricted geometry. Let $g=a(\eta)^2(d\eta^2-d\mathbf x^2)$ on a spatial torus. Count the whole conserved population on two slices. Homogeneity of the population and tracking individual particles are unnecessary. Spatial translation symmetry conserves each geodesic's spatial momentum per unit mass $a\gamma v$ up to the conventional sign. Thus the dimensionless speed reading $p=|v|/\sqrt{1-|v|^2}$ changes as $p_2=p_1/r$ with $r=a_2/a_1$.

For clarity take moving particles only. Rest counts must match separately. Let each histogram consist of sorted, nonoverlapping positive closed bins with exact counts. Repeat each bin according to its count, giving intervals $[l_j,h_j]$ at the first time and $[L_j,H_j]$ at the second in increasing rank. Then the **exact feasible set** for the ratio using only these two histograms is

$$
 \boxed{\max_j l_j/H_j\ \le r\le\ \min_j h_j/L_j.} \tag{5}
$$

Scaling preserves order, so each rank requires intersecting intervals $[l_j,h_j]\cap r[L_j,H_j]$. Conversely the left endpoints of all nonempty intersections are nondecreasing. Choose them as initial readings. Freely moving particles on the torus realize the second histogram for any smooth positive scale function with the given ratio. This proves sharpness as a kinematic experiment. No constraint from the gravitational equations is included.

| Slice | Bins of $p$ with multiplicity |
| --- | --- |
| First | $[4,5]$ twice, $[8,10]$ twice |
| Second | $[1,2]$ once, $[9/4,4]$ twice, $[9/2,5]$ once |

Here $2\le r\le20/9$. The sign of the net scale change is settled without measuring a length. Changing the last bin to $[21/4,6]$ makes the intersection empty. Either geometry, transport law, population matching or measurement assumptions would have to change.

By contrast an exactly homogeneous population of opposite equal beams has the same **net number current form** for every $a(\eta)$ with equal comoving counts, since their spatial currents cancel. It is dispersed and freely falling in each trial geometry. Current alone cannot recover the ruler for general free gases.

## 5 · What changes under a Lorentz force?

Here drop the Einstein assumptions. Let the physical acceleration be $(q/m)g^{-1}\mathcal F$ applied to the physical unit velocity for an external closed two-form $\mathcal F$. The standard charged gas formalism is described by [Sarbach and Zannias](https://arxiv.org/abs/1311.3532).

### Opposite charges can remove the force without matching distributions

For species $i$ use $\alpha_i=q_i/m_i$, $J_i=\langle V\rangle_i$, $M_i=\langle\gamma V\otimes V\rangle_i$, and $`L_i=M_i-h^{-1}\mathrm{tr}_h M_i`$. Assume finite differentiable moments. Then

```math
 \mathrm{div}_h M_i+L_i\beta
 =\alpha_i e^{-\phi}h^{-1}\mathcal F J_i. \tag{6}
```

Indeed each physical contravariant stress divided by mass is $e^{-(n+1)\phi}M_i$ and the physical number current is $e^{-n\phi}J_i$. For a symmetric tensor $M$, changing the connection in its divergence adds $`(n+2)M\beta-(\mathrm{tr}_h M)\beta^\sharp_h`$. The derivative of the prefactor leaves exactly $L_i\beta$. The force term follows by summing charged particle accelerations.

If measured currents and known charge-to-mass ratios allow nonnegative weights $t_i$ with $\sum_i t_i\alpha_i J_i=0$, sum (6) with these weights **after** taking each divergence. Opposite charges with proportional number currents suffice, even for different spreads. The matrix $\sum_i t_i L_i$ is positive definite exactly when the contributing population has more than one velocity. Indeed

$$
 L_i=\left\langle\gamma^{-1}
 (u\otimes u-h^{-1})\right\rangle_i,\qquad u=\gamma V.
$$

Each term is positive semidefinite on covectors with kernel along $u^\flat$, as seen in its rest frame. The intersection of two distinct such lines is zero. Thus relative scale can be recovered even with electromagnetic acceleration under this cancellation test. It costs a stress moment whose near-light-speed errors need control. For a neutral single-mass gas the same equation still works under internal collisions conserving total four-momentum locally, though (2) for arbitrary tests need no longer hold.

### One charged gas gives a timelike derivative even if its field is unknown

Keep one species, possibly with unknown constant charge-to-mass ratio. In (6) contracting with $J^\flat$ eliminates the field by antisymmetry. At a dispersed event $LJ^\flat$ is future timelike. In the rest frame of $J$, $\langle v\rangle=0$ and the temporal and spatial parts of $LJ^\flat/J^0$ are $\langle\gamma|v|^2\rangle$ and $\langle(\gamma-1)v\rangle$. The latter has norm strictly smaller than the former since $\gamma-1=\gamma^2|v|^2/(\gamma+1)$.

There is a version with **bounded weights alone**, using the distribution to choose the frame. At the event, $d\lambda=d\nu/\gamma$ on unit directions $u$ is frame independent, since $`\iota_u\mathrm{vol}_h\,d\lambda`$ is the crossing form. Choose a future unit time axis $T$ maximizing

```math
 P(T)=\int h(u,T)^{-2}\,d\lambda(u).
```

The integrand is bounded by one and tends to zero for each $u$ as $T$ escapes to infinity. Thus by dominated convergence a nonempty finite population has a maximum. In a maximizing frame, differentiating in the spatial boost directions gives $\langle w^{3/2}v\rangle=0$. Indeed the derivative of the integrand is $2\gamma^{-2}v$ in those directions and is locally uniformly bounded. Extend that frame smoothly in any way near this event for taking the flux divergence. It need only maximize at the event.

The Lorentz contribution to (1) is $\sqrt w[E+Hv-v(E\cdot v)]$ in this frame, with $H$ spatially skew and $E$ the electric part including its coupling and scale. In the $|v|^2/2$ equation the extra term averages to $E\cdot\langle w^{3/2}v\rangle=0$. Consequently the first measured row from §2 is still valid,

$$
 Y(\phi)=b_0,\qquad
 Y=\langle w|v|^2\rangle e_0+\langle wv^i\rangle e_i . \tag{7}
$$

It is future timelike since
$$
 |\langle wv\rangle|=|\langle w(1-\sqrt w)v\rangle|
 \le\langle w|v|^3/(1+\sqrt w)\rangle<\langle w|v|^2\rangle
$$
for a dispersed gas. This version may require the full distribution to select the frame. The estimate does not promise that a maximizing frame is unique or that a noisy maximizer cancels an arbitrarily large electric field.

### One wave comparison then settles the relative scale

In the four-dimensional rank-two scalar model of [Carrier](Carrier.md), the two independent reduced wave records span the functions $s=e^{2\phi}$ and $sR_g$ over constants. Indeed each row is $m_i^2s+c_i sR_g$ in reference $h$. Choose any measured basis $f_1,f_2$. Every candidate $s=A f_1+B f_2$ must satisfy

$$
 A[Y(f_1)-2b_0 f_1]+B[Y(f_2)-2b_0 f_2]=0 .
$$

If $(f_1 df_2-f_2 df_1)(Y)\ne0$ at one dispersed event, this fixes $[A:B]$ across the entire region. A nonzero causal covector $f_1 df_2-f_2 df_1$ guarantees this test because $Y$ is timelike. In particular, in a candidate's own representative, a nonzero causal curvature gradient suffices. No Einstein equation or measurement of the electromagnetic field enters this comparison. The remaining wave and gas equations still have to hold.

### A spacelike variation really can hide from both waves and a whole gas

Here is a four-dimensional counterexample with two independent wave rows and two external fields satisfying the source-free Maxwell equations. Let $`0<x<\pi/2`$, $a=\tan x$, $d=\cos^2 x$, $k>0$ and $\alpha=1$. Compare

```math
 h=dt^2-dx^2-dy^2-d^2 dz^2,\qquad
 (g_1,\mathcal F_1)=(h,0),\qquad
 (g_2,\mathcal F_2)=(a^2h,-k a'\,dx\wedge dy).
```

Both fields are closed. For the second, the volume density times the raised $xy$ component is $-k d a'=-k$, so its divergence vanishes.

**The wave data coincide.** The varying spatial coefficient gives $\Gamma^x_{zz}=-dd'$ and $\Gamma^z_{xz}=d'/d$, hence $R_h=2d''/d=4(a^2-1)$. Also $\Box_h a=-(d a')'/d=0$, so the conformal curvature formula gives $a^2R_{g_2}=R_h$. Use the two reduced rows $1+cR_h$ with $c=1/4,1/2$. For each,

$$
 1+cR_h=a^2+(c-1/4)a^2R_{g_2}.
$$

Both mass squares stay positive. For the wave operators $\Box_g-R_g/6+m^2+cR_g$, the identity $(\Box_{a^2h}-R_{a^2h}/6)(a^{-1}f)=a^{-3}(\Box_h-R_h/6)f$ shows that detector gain $a$ in the second fit restores the entire free equation data. The two rows are independent and their alternating derivative is a nonzero multiple of $dx$, a spacelike covector.

**The velocity records coincide.** Use the $h$ frame $(\partial_t,\partial_x,\partial_y,d^{-1}\partial_z)$ and put $r=\sqrt{1-|v|^2}$. In coordinate time the geodesic velocity drift in $h$ is

$$
 c=(d'/d)(v_z^2,0,-v_xv_z).
$$

It preserves $r$ and $v_y$. Its velocity divergence $-(d'/d)v_x$ cancels the spatial divergence of $V$ in reference volume. For the second fit, the change in the flow of $(v_x,v_y,v_z,r)$ relative to this drift is

```math
 \frac{a'}{a}\,r\,(-r+kv_y,-kv_x,0,v_x).
```

This follows from (1) and the Lorentz term above with zero electric component. The vector in parentheses generates a rotation on the unit three-sphere. It preserves sphere area $d\Omega$ and $I=(kr+v_y)/\sqrt{k^2+1}$. Choose a smooth nonnegative function $f$ positive on an interval and supported inside $(1/\sqrt{k^2+1},1)$. Its support on the sphere lies strictly in the upper hemisphere $r>0$. Use at every event the same finite velocity measure

$$
 d\nu=f(I)\frac{d\Omega}{r}
      = f(I)\frac{d^3v}{r^2}.
$$

For the added velocity drift its factor $1/r$ cancels the velocity-dependent multiplier of the rotation at each position. For the original drift both $I$ and $r$ are invariant, with total divergence zero as above. Thus the same smooth gas with a full-dimensional spread solves both transport equations.

All velocity-resolved crossings agree, including the moments of every order. The relative scales agree at $x=\pi/4$ but have different spatial derivatives there. Tracked trajectories or another species could supply information absent from the distributions. This construction treats the gas as test matter in external fields. The gas is omitted from Maxwell's sources, and neither fit is required to solve the Einstein equation.

[The replay](gas.py) checks the moment inversion in a moving frame, its conditioning, the histogram bounds, the charged cancellation, the timelike comparison and the hidden velocity flow. The global continuation in §3 is an analytical argument. None of these calculations identifies real matter as exactly collisionless or supplies the conformal class itself.
