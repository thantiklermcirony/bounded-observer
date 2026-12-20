# A local wave writes two distant records

[Illustrated guide](When-the-Clocks-Cross.pdf) · [Clock proof and notation](SlowClock.md) · [Field reader](ChargeMemory.md) · [Numerical check](TravelClock.py) · [Results](TravelClock.txt) · [Assumptions](../../docs/assumptions.md)

**21 December 2026 · Mathematical extension of the clock calculation.** In the [first experiment](SlowClock.md) a fixed source has its own site. Here we remove that special term from the law. Every site has the same types of field. The initial preparation chooses where the sign is put. The source travels by the same elastic interactions as the readers. There are no chosen site positions in space.

**[P] Within this model.** On any one finite connected graph, a local initial operation of either sign can lead with arbitrarily high probability to the corresponding sign of two separate pointer coordinates at an arbitrary distant site. In fact a common late read time works for all sites. This holds even when the clock and every settled field have the same free spatial spectrum. An initially local operation excites nonuniform modes. We retain those modes, including degeneracies. The cost convention, length and preparation below matter.

## 1. One field more, one special site less

Use the graph, weights, two functions $H,G_i$, and cyclic coordinates of [SlowClock, section 1](SlowClock.md). All inertias including those of the clocks now equal one. Remove the two-state source and its energy. Add a real coordinate $\theta_a$ with momentum $S_a$ at **every** site. Put $h_a=H(r_a/R)$, $g_{ia}=G_i(r_a/R)$, and use arithmetic endpoint averages on each edge. The Hamiltonian is

```math
 \begin{aligned}
 B_a&=Q_a+h_a S_a,\qquad C_{ia}=P_{ia}+g_{ia}B_a,\\
 \mathcal H={}&\tfrac12\sum_a\left(\pi_a^2+S_a^2+B_a^2+\sum_i C_{ia}^2\right)
 +\tfrac12\|Dr\|^2\\
 &+\tfrac12\|D\theta-\bar h DU\|^2
 +\tfrac12\|DU-\sum_i\bar g_i Dw_i\|^2
 +\tfrac12\sum_i\|Dw_i\|^2 .
 \end{aligned}
```

This is the entire apparatus after preparation. The parameter $R$ determines how far each clock must travel. The source has a gradient energy too. If the source is cut out of the gradient term the following equal-spectrum argument does not apply. Use the same positive form extension as before.

At fixed uniform settings define a triangular shear on the four field coordinates by
$$
 M(\theta,U,w_1,w_2)^t=(\theta-hU,U-g_1 w_1-g_2 w_2,w_1,w_2)^t .
$$
The kinetic form is $(M^t M)^{-1}$ on momenta and the gradient form is $M^tM$ on coordinate differences. Their product is the identity. For each graph eigenvalue $\omega_j^2>0$ every field therefore oscillates at $\omega_j$ with the clocks frozen uniformly. The free clock springs have exactly those frequencies as well. When the gates are on a plateau this is also the free clock spectrum of the coupled model there. No particular spectrum of the graph was assumed. Equality uses both the inverse kinetic form and the matching gradient form. Giving clocks a different mass without rescaling their springs changes it.

**Energy convention.** Set $\mathcal E_0=(5/2)\sum_j\omega_j$, counting **five** relative oscillator families including clocks. At arbitrary clock positions the field frequency matrix is the block edge shear times the block incidence times the inverse site shear. It is upper triangular by species with $D$ repeated four times on the diagonal. Its singular-value sum is at least $4\sum_j\omega_j$. One direct proof uses the block diagonal polar contraction of $D$ in trace norm duality. The full field energy is therefore bounded below by the four-field vacuum. Adding the independent lower bound for clock kinetic energy and springs gives $\mathcal H\ge\mathcal E_0$. Both bounds are quadratic form bounds. The reference can be approached by broad translations of the clock centre far into the early plateau with relative modes in their vacua, and by taking total field momenta near zero.

We count $\langle\mathcal H\rangle-\mathcal E_0$ here. It stays below 17 for the preparations below. **If the clock vacuum is charged to the apparatus** as in the original budget of [SlowClock](SlowClock.md), add $\sum_j\omega_j/2$ to the running cost above the four-field vacuum. This term grows on a long path. No conclusion about cancellation of vacuum stress in gravity follows. In these units the flow estimate still gives $\langle\mathcal H\rangle-\mathcal E_0\ge L P^2R^2/(2t^2)$ for the event that all clocks cross. One cannot replace $E$ by the smaller excess in every bound of the previous paper.

## 2. A local operation with an energy receipt

Let $\xi=(a,q,p_1,p_2)$ denote the total momenta of $\theta,U,w_1,w_2$. Translation in each field species by a common constant is a symmetry, so these totals commute with the Hamiltonian. Prepare a fixed real smooth normalized envelope with each total supported inside $(-1/8,1/8)$ and with zero means. Put the relative fields in their early vacua. Prepare the relative clock vacuum and the centre clock packet of [SlowClock, section 4](SlowClock.md) with $m=1$, $v=\sqrt{32/L}$, $R=vT$ and $s=t/T$. Use the same early cutoff. All preparations before the next step are independent of the chosen sign.

Choose any site $o$. Apply the single local unitary
$$
 \exp(i j\theta_o),\qquad j=+1\ \text{or}\ -1 .
$$
It translates $S_o$ by $j$ on states. It changes no other site's reduced state at that instant. Its energy cost in expectation is exactly $1/2$ for either sign since the gates are off, $\langle S_o\rangle=0$ and only $S_o^2/2$ changes. The preparation is an input. No process selecting the initial sign from an earlier common state is inferred. Including the relative clock cutoff, the total expected energy above $\mathcal E_0$ is at most
$$
 16+\tfrac12+\frac{4}{128L}+O_L(T^{-1})<17
$$
eventually. The two readout momenta and $q$ retain their original supports, while $ja\in[7/8,9/8]$. The position spreads of the envelopes and the timing of the gates remain supplied resources.

The kick is not confined to the uniform mode. In an orthonormal basis $V_{bj}$ of nonconstant graph modes, the mean occupation raised by a kick of magnitude one in mode $k$ is $V_{ok}^2/(2\omega_k)$, by translating a harmonic oscillator momentum of variance $\omega_k/2$. Their total energy increment is $(1-1/L)/2$. The remaining $1/(2L)$ goes into the mean mode. The probability of retaining the entire relative vacuum is
$$
 \exp\left(-\sum_k\frac{V_{ok}^2}{2\omega_k}\right)
$$
by the Gaussian overlap. For a kick at the end of a sixteen-site path it is about 0.438. Dropping these excitations would discard a majority of the probability in that example.

## 3. Why mode mixing does not remove the sign

At a common gate position $x$, the mean-field potential of the conserved totals is
$$
 V(x,\xi)=\frac{a^2+[q+H(x)a]^2+
        \sum_i[p_i+G_i(x)(q+H(x)a)]^2}{2L}.
$$
This follows by separating the graph constant mode in the uniform quadratic forms. All nonconstant field and relative clock frequencies are independent of $x$. At $x$ fixed the remaining fast eigenvalues are consequently $\mathcal E_0+V(x,\xi)+e$, where $e$ is any nonnegative sum of the five sets of oscillator excitation energies with integer occupations. For each fixed graph, each finite $e$ has finite multiplicity and strictly positive separation from the other distinct energies. There is no claim of a gap uniform over the graph size or over all excitation numbers.

Use the scalar equation of [SlowClock, section 4.2](SlowClock.md) for this $V$, writing $\epsilon=1/T$ and $k=-i\epsilon\partial_x$. The classical centre velocity from $x=-1,k=32$ again exceeds $7/10$ since the displayed $V$ is below $113/16$ on the full preparation support. The scalar packet concentration estimates and the parameter derivative estimate of that paper apply unchanged. The new issue is that the relative wave packet is a superposition of eigenvectors, and the clocks have exactly resonant frequencies.

**Finite excitation argument.** Fix a finite energy level $e$, treating its entire degenerate space together. Let $A(x,\xi)$ be the frozen fast operator including relative clock motion, $B(x,\xi)$ its first correction from $x+\epsilon y_a/v$ and $W(x)$ the isometry from an orthonormal basis of the entire level onto its space at $x$. It is given by the triangular coordinate shear above evaluated on the relative oscillator functions and the identity on relative clocks. It is independent of $\xi$. Put $\lambda=\mathcal E_0+V+e$, $\Pi=WW^\dagger$ and let $S_e$ invert $A-\lambda$ on the complement of $\Pi$ and vanish on its range. These are different uses of a spectral projection and the source momenta $S_a$.

For the classical ray $X(s),K(s)$ at this $\xi$ let the vector of amplitudes $c(s,\xi)$ in that finite space evolve by

```math
 i\dot c=\left[W^\dagger B W-i(K/32)W^\dagger W'\right]_{x=X(s)}c .
```

Start with the actual coefficients of the kicked relative state on the level. The first matrix is Hermitian and $W^\dagger W'$ is anti-Hermitian. This transport preserves the norm, and its momentum derivatives are bounded on the chosen compact interval and support. It includes transfers within the resonant space. No assumption sets the matrix elements to zero.

Use the following approximate wave, with $f$ the scalar packet and $c$ independent of the variable $x$:

```math
 e^{-is(\mathcal E_0+e)/\epsilon}
 \left[Wc+\epsilon\,S_e(B_{\rm rem})\right]f,\qquad
 B_{\rm rem}=\left[i(K(s)/32)W'-BW\right]c .
```

Here $S_e(B_{\rm rem})$ means application of the reduced inverse to a vector. The full first-order defect before the correction, divided by $\epsilon$ and with the common phase removed, is

```math
 iW\dot c\,f+(i/32)W'c\,kf-BWc\,f.
```

Replacing $kf$ by $K(s)f$ costs $O_{L,e}(\sqrt\epsilon)$ in this divided defect. The complement component then cancels by applying $A-\lambda$ to the correction. The component inside the level vanishes at $x=X(s)$ by the amplitude equation. Its difference from that value is $O_{L,e}(\sqrt\epsilon)$ in norm by concentration and bounded derivatives. All second-order terms are bounded as in the first paper. In particular $B$ and a derivative of the shear send each retained oscillator state to a finite polynomial times the Gaussian. Only finitely many energy denominators enter for fixed $e$. The same bounds apply when differentiating the corrected vector in $s$ or $x$ on the compact slow interval. This gives a residual of order $\epsilon^{3/2}$ and a norm error of order $\sqrt\epsilon$ over finite slow time by integration. The initial correction vanishes on the early plateau. This is a packet calculation with a degenerate level, related to the general framework of [space-adiabatic perturbation theory](https://arxiv.org/abs/math-ph/0201055).

For any fixed finite set of levels, sum the approximations with their respective phases. Each $e$ and its fast dynamical phase are independent of $\xi$. Hence multiplication by $i\epsilon\partial_{p_i}$ adds only $O(\epsilon)$ from differentiating the transported coefficient or the smooth input envelope. The dominant local scaled position remains the same function for every level,

```math
 F_i(s,\xi)=\frac1L\int_0^s
    [p_i+G_i(X(u))(q+H(X(u))a)]\,du .
```

For $4\le s\le5$, $G_i$ is positive only after the load has completed along the ray. We have $j(q+a)\ge3/4$. Therefore
$$
 LjF_i\ge-s/8+(3/4)(s-20/7)\ge5/14>1/4 .
$$
Use the smooth spectral separation argument of [section 4.4](SlowClock.md) on that finite sum. All local inequalities and clock crossings hold together with probability tending to one. The sign threshold is $T/(4L)$. The phases cannot be treated as classical probabilities in this step. The norm estimates apply to a coherent sum.

Finally, for any given error tolerance approximate the kicked relative state in norm by finitely many whole levels, with a cutoff chosen before $T$. The initial uncoupled relative kick is independent of $T$ and of the total momenta. Unitarity preserves the norm of the discarded part. Its influence on any probability is bounded by twice the norm error for normalized states. Let $T$ grow at the fixed cutoff first, then take the norm error to zero. This proves the high-probability statement with all the excited modes allowed. Nothing here is uniform in graph size, smallest spectral separation or time beyond the stated read interval.

**Finite observers.** The local form argument of [SlowClock, section 5](SlowClock.md) now uses five coordinates at each site. To keep the two preparations related by an exactly local unitary in every finite laboratory, start with the unshifted tensor interpolant. Enlarge the source coordinate space by including its images under multiplication by $e^{i\theta_o}$ and $e^{-i\theta_o}$. These are nested finite extensions still in the form domain. On the old source span each multiplication is an isometry, extendible to a unitary on the enlarged finite space. The two preparations agree off that site, and the Hamiltonian and read apparatus are the same for both. Multiplication by either phase preserves form convergence by the bounded change in the derivative on that coordinate. For a fixed graph, one can enlarge all sites in the same manner so that the site of the kick need not be built into the basis. The same convergence proof and the original trace law apply. No finite dimension bound independent of the requested accuracy follows.


## 4. Put the same kinetic terms into a changing geometry

A separate classical test uses a Lorentzian metric of signature $(+---)$ in four dimensions. Write
$$
 A=d\theta-H(r/R)dU,\qquad B=dU-\sum_i G_i(r/R)dw_i .
$$
Use the matter Lagrangian scalar
$$
 \mathscr L=\tfrac12\left[(dr)^2+A^2+B^2+\sum_i(dw_i)^2\right],
$$
where each contraction uses the spacetime inverse metric. This is the same triangular kinetic form. On smooth fields the arithmetic edge average of a coefficient times a field difference is consistent with the corresponding differential on a refining coordinate mesh. We make no claim here about convergence of the interacting lattice quantum theory. The metric, dimension and Einstein coupling are additional inputs.

The source and store now have currents, with indices raised by the metric. The cyclic equations are
$$
 \nabla\cdot A=0,\qquad
 \nabla\cdot(B-H A)=0,\qquad
 \nabla\cdot(dw_i-G_i B)=0.
$$
For the clock,

```math
 \Box r=-H_r A\cdot dU-\sum_i (G_i)_r B\cdot dw_i,
```

where the derivatives include $1/R$. These equations include the force on the clock. The field-space metric is positive because the field differentials are related by an invertible triangular transformation. The principal part after inverting this metric is the same $\Box$ for every field. In particular all have the same characteristic cone on any smooth background of this classical model. This result uses the shared contraction in the action. Different supplied kinetic laws can have different cones.

For the stress tensor take the sum over $`X\in\{dr,A,B,dw_1,dw_2\}`$ of
$$
 X_\mu X_\nu-\tfrac12g_{\mu\nu}X_\alpha X^\alpha.
$$
It is covariantly conserved on shell by metric variation of the scalar action and diffeomorphism invariance. If $H,G_i$ all change from zero to one throughout a closed room, integrate the cyclic equations over complete spacelike cuts. With initial fluxes $a,q,p_i$ of $A,B,dw_i$, the final flux of $B$ is $q+a$ and that of $dw_i$ is $p_i+q+a$. Even for an inhomogeneous solution, the same transfer law holds conditional on coverage. This is a way to feed the conserved charge from an actual dynamical carrier. It does not prove that a gravitational perturbation generates a source of known sign. See [the distinct calibrated curvature calculation](ChargeMemory.md).

## 5. A universe where waiting forever is insufficient

**[P] Homogeneous test with gravity.** Assume a spatially flat expanding Friedmann metric with compact unit comoving volume and homogeneous fields, no other matter, and vacuum density $\Lambda\ge0$ in $8\pi G=1$ units. These are additional selection assumptions. The volume $V(t)$ of the comoving cell starts at one. The field pressure equals its energy density $\rho$ since all gradients are temporal and there is no potential. Stress conservation gives $\rho V^2=\rho_0$. This is the usual stiff-fluid background, related to the [homogeneous solutions studied by Chavanis](https://arxiv.org/abs/1412.0743). We use its expanding branch to test the clock.

In proper time $t$ the Friedmann equation and the convenient field parameter $u$ are
$$
 \dot V=\sqrt{3(\rho_0+\Lambda V^2)},\qquad
 u(t)=\int_0^t\frac{dt'}{V(t')}.
$$
A prime below means differentiation in $u$. The conserved momenta per comoving cell are exactly $a,q,p_i$ from section 4. In this parameter
$$
 w_i'=p_i+G_i(q+H a),\qquad
 (r')^2=2\rho_0-a^2-(q+H a)^2-\sum_i[p_i+G_i(q+H a)]^2.
$$
The clock loses speed when the other fields acquire momentum, as in the graph calculation. Here the fields also set the rate of expansion. No homogeneous transfer from a single point is being presumed. A homogeneous solution is a different initial-value problem.

Prepare $r(0)=0$, $r'(0)=2$, $w_i(0)=0$, $a=\pm1$, $q=p_i=0$. The signs have the same $\rho_0=5/2$ and the same expansion. For the two identical read gates $G_i=G$ the speed is $\sqrt{4-H^2(1+2G^2)}\ge1$. The affine interval needed to finish is

```math
 u_*=R\int_0^1\frac{dx}{\sqrt{4-H(x)^2(1+2G(x)^2)}} .
```

In a nonexpanding laboratory this always fits given sufficient time. In the expanding room, integrate the volume equation:

```math
 u_\infty=\int_1^\infty\frac{dV}{V\sqrt{3(\rho_0+\Lambda V^2)}}
 =\begin{cases}
 \infty&\Lambda=0,\\
 \mathrm{arsinh}\sqrt{\rho_0/\Lambda}\,/\,\sqrt{3\rho_0}&\Lambda>0 .
 \end{cases}
```

Therefore a finite completion time exists exactly when

```math
 \boxed{\Lambda<\Lambda_*=\frac{\rho_0}{\sinh^2(\sqrt{3\rho_0}\,u_*)}}.
```

At equality the clock approaches its endpoint without reaching it at finite proper time. A larger vacuum density prevents completion even though the clock always advances in $u$. An incomplete switch can already impart some signed displacement. The threshold concerns the full gate. For a displacement $b>0$ **beyond** the value at completion the criterion is stricter. Replace $`u_*`$ by $`u_*+b`$ because the signed reader velocity in $u$ is then one.

For the degree-seven gates of [the numerical test](SlowClock.md), $`u_*\simeq0.62592574 R`$ and the signed displacement at completion is about $0.21033751 R$. Both values follow by one-dimensional quadrature. At $R=1$ the critical vacuum density is approximately 0.3465272, falling to 0.0838697 for a further quarter unit of displacement. All numbers are in the normalized model. They have no direct interpretation as the measured cosmological constant.

A useful form of the limitation is independent of these particular gates. The total field-space length travelled when $\Lambda>0$ is

```math
 \int_0^\infty\sqrt{2\rho(t)}\,dt
 =\sqrt{2/3}\,\mathrm{arsinh}\sqrt{\rho_0/\Lambda}.
```

The clock distance cannot exceed it because $(dr)^2$ is a separate nonnegative summand along the trajectory. This is length in the specified kinetic metric. It does not bound ordinary travel in space or the activity of a locally bound observer in a real expanding universe.

The [calculation](TravelClock.py) independently integrates proper-time equations for the evolving volume, clock, both identical readers and the integrated parameter. The stress in the volume equation is recomputed from those velocities. Six vacuum settings and both signs check the analytic energy, momenta, clock displacement and crossing test. At the critical setting a finite-time simulation can only approach the endpoint. The strict inequality comes from the integral.

## 6. Numerical scope and loss conditions

[TravelClock.txt](TravelClock.txt) reports the runs. At twelve network sizes and shapes the normal frequencies match at uniform frozen settings. The separate classical simulation evolves all local clocks and fields on five sites with $T=1,4,16,64$. At time zero only the source momentum at site 1 differs by sign. The two equal readers use their exact symmetry in the integration. Initial energy is 16.5 including the clocks. At $T=64$ the smallest signed $5w/T$ over all sites and 21 sampled read times is 2.2378 on the path, 2.2475 on the star and 2.2371 on the irregular graph. Sign reversal is checked with tighter solver tolerances. Disabling $H$ leaves both readers blank. The run checks classical evolution and frozen spectra. The quantum transport with degeneracies is a written proof. The small finite quantum simulation of the preceding paper uses the two-state source instead.

The homogeneous prediction can be tested against an independent integration with arbitrary declared gate shapes obeying the premises. For the gates above, reduce the switching range by half and hold all other initial data fixed. The full-completion threshold rises from about 0.34653 to about 2.67941. A converged proper-time solution crossing for $`\Lambda>\Lambda_*`$ with the same stress, branch and initial conditions contradicts the derivation. Other matter, clock potentials, spatial gradients and gravitational binding change the problem. No cosmological observations have been fitted here.

The same triangular kinetic prescription now supports transport, reciprocal clock reaction, a local quantum record on a finite web, and a separate homogeneous gravitating calculation. What remains unproved is whether such a prescription follows from the observer law, whether its quantum and curved versions have a controlled common limit, and whether it describes measured matter and cosmology. The next physical test is to include gradients and self-gravity together. Compare an unbound clock with a clock confined by local interactions in the same exterior expansion. A homogeneous clock can freeze while a local instrument continues to operate. That distinction must be tested before using any expansion threshold as a prediction about our world.
