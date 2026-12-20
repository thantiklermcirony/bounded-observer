# What if both receiving shells recoil?

[Guide](Where-the-Reference-Goes.pdf) · [Energy reference](Reference.md) · [Source and meter](TwoShell.md) · [Material metric](MetricBody.md) · [Common phase](Background.md) · [Arithmetic](ShellMotion.py) · [Output](ShellMotion.txt)

Let each of the two receiving layers expand or contract. Its clock energy contributes to its inertia, and its position changes the field it measures and the force it exerts. Can the motion store enough information about the tag to spoil an interference reading?

**In a specified two-coordinate quantum model, the joint state changes by less than $5\cdot10^{-5}$ in norm relative to the fixed receiver through time 1.5.** This allows the field to react and the clocks to become entangled with their motion. It compares to a receiver held at its initial radii, retaining the calibrated rest energies and common phases. A bounded score with outcomes $\pm1$ changes by less than $10^{-4}$.

The result uses the quadratic radial source of [MetricBody](MetricBody.md), a linear expansion of the clock Hamiltonian in the change of lapse and a collective radial coordinate for each layer. These coordinates are a restriction on the material. We show exactly how a stress can enforce the restriction classically without an additional trace. We have no local material law producing that stress and no estimate on the modes removed by the restriction.

## 1. Start with the point-clock action

Use the normalized uniform **volume** profiles $f_j$ on the shells of [TwoShell](TwoShell.md), with middle radii $r_1=1$, $r_2=1.68$ and half thickness $0.04$. Use the same initial source displacement and coupled radial ground covariance. Take two independent tags $Z_j=\pm1$ and set

$$
 a=0.7,\qquad h_j=1+aZ_j,\qquad \beta=10^{-50},\qquad m_j=h_j/\beta .
$$

For the intended opposite pair $Z_1=-Z_2=Z$ the two profiles add to $f_1+f_2+aZ(f_1-f_2)$. All four sectors are allowed in the estimate. The constant rest Hamiltonian $m_1+m_2$ has values $`(3.4,2,2,0.6)\,10^{50}`$ in order $(++,+-,-+,--)$. In particular it cannot simply be removed during an operation mixing different rest energies.

Within one layer suppress $j$. An element with reference radius $r$ moves to $r'=\alpha r$, with $\alpha=1+q/r_j$ and $\xi=r/r_j$. Its speed is $\xi\dot q$, so every element in the layer has the same fractional rate of expansion. The proper energy per reference volume is $m f_j(r)e^{-s_0(r)}$. The universal clock action on this set of motions has Lagrangian

```math
 -m\int f_j(r)\,e^{s_0(r')-s_0(r)+\beta\phi(t,r')}
             \sqrt{1-\xi^2\dot q^2}\,d^3x .
 \tag{1}
```

The volume here is the **reference** volume. The static potential outside the source is $s_0(r)=-k/r$ with $`0<k\le10^{-33}/3`$ by the background equation. The normalization at $q=0$ cancels the known static lapse exactly. The factor $e^{s_0(r')-s_0(r)}$ keeps the force due to that same static mass.

We supply a continuation for the quantum tails. In all position coefficients below replace $q$ in $\alpha$ by $d(q)$, where

```math
 d(q)=
 \begin{cases}
 q,&q\ge-0.1,\\
 -0.1+0.1\tanh(10(q+0.1)),&q<-0.1.
 \end{cases}
```

Thus $\alpha\ge0.8$, $|d|\le|q|$, $|d'|\le1$, $|d''|\le20$. This defines a bounded continuation of the smears through configurations that would reach the origin. The mechanical kinetic operator still acts on the whole real line. Equation (1) motivates the model where $d=q$. We do not interpret the continuation as a physical force law or assume that wave packets remain in the original interval.

## 2. A Hamiltonian with a moving interaction

First remove the change in local lapse from (1). With $\xi_{\max}=\max\xi$, let $v(p)$ be the maximizer on $|v|\le1/\xi_{\max}$ in

```math
 K(p)=\max_v\left[pv+m\int f_j\sqrt{1-\xi^2v^2}\,d^3x\right]-m .
```

The maximum is unique by strict concavity. The closed speed interval specifies the continuation at high momentum, including a possible endpoint maximum. Put $`L=\int f_j\xi^2\,d^3x>0.92`$. The penalty from the square root is at least $mLv^2/2$ and its derivative in magnitude is at least $mL|v|$. Thus
$$
 0\le K(p)\le p^2/(2mL),\qquad |v(p)|\le |p|/(mL) .
$$

At fixed canonical momentum, the first variation of the maximum in a small multiplicative change of the lapse uses the unperturbed maximizing velocity. This follows by bounding the difference of maxima with the two maximizing velocities and using uniqueness and continuity. Take the perturbation to be
$$
 e^{s_0(r')-s_0(r)}-1+\beta e^{s_0(r')-s_0(r)}\phi(t,r') .
$$
Retain the term linear in this perturbation. This specifies the approximation even at nonzero speed. In particular the field charge has a factor $\sqrt{1-\xi^2v(p)^2}$. Higher orders of the Legendre transform and of the quantum lapse are outside the estimate.

Write $B=e^{s_0(r')-s_0(r)}$, $b=(\xi/\xi_{\max})^2$ and $V(p)=\xi_{\max}^2 v(p)^2\le1$. Use $1-\sqrt{1-u}=\sum_{n\ge1}c_n u^n$, where $c_n>0$ and $\sum c_n=1$. The coefficients belong to an absolutely convergent series even at $u=1$. For each $n\ge0$ set

```math
 D_n(q)=\int f_j b^n(B-1)\,d^3x,\qquad
 g_{n,q}(r')=\alpha^{-3} f_j(r)b^n B,\qquad r=r'/\alpha .
```

The second formula accounts for the change in volume. In the radial interacting field representation write $\Phi(g)$ for the position field of the scalar component. Quantize $q,p$ canonically with $p=-i\partial_q$. With $\mathrm{sym}(X,Y)=(XY+YX)/2$, use the following per-layer Hamiltonian including its constant,

```math
 \begin{split}
 H_j={}&m+K(p)+mD_0(q)+h_j\Phi(g_{0,q})\\
 &-\sum_{n\ge1} c_n\mathrm{sym}
   \left(V(p)^n,mD_n(q)+h_j\Phi(g_{n,q})\right).
 \end{split} \tag{2}
```

This is an ordering choice. Each $m,K,V$ uses the actual tag value of that layer. The full generator adds the vacuum-subtracted interacting radial Hamiltonian $H_L=d\Gamma(\sqrt{\mathcal A})$ of the source and field, then any common control on the tags and other reference degrees of freedom. Our estimate allows a control independent of both shell coordinates and of the field, the same in both models. For example a self-adjoint reference generator and a bounded time-independent mixing suffice. With no explicit drive this model conserves its Hamiltonian. The two radii carry scalar radial momenta. Their spherical motion has zero net Cartesian momentum.

The **fixed reference** replaces each $H_j$ by
$$
 H_j^0=m+h_j\Phi(f_j).
$$
It leaves the wave packets of $q$ untouched. The reference retains the calibrated lapse, the common force on the field at the original shell positions and both tag energy gaps. The common force can still give a phase large enough to upset an uncalibrated read as in [Background](Background.md). Use the same reference rotation on both outputs. The estimate compares all such common bounded read operations.

## 3. Field bounds that do not count the source's entire energy as noise

For a real radial scalar smear $g$ put

```math
 d_g=\|\mathcal A^{-1/2}(g,0,0)\|.
```

Equation (4) of [MetricBody](MetricBody.md) bounds this by the supremum of $\int g u$ over radial tests with $`\|\nabla u\|\le1/\sqrt{0.99}`$. Radial integration gives $`|u(r)|\le\|\nabla u\|/\sqrt{4\pi r}`$. Uniformly in $j,n,q$ we have

```math
 \begin{array}{ll}
 \|g_{n,q}\|_2\le2,&d_{g_{n,q}}\le1,\\
 \|\delta g_n\|_2\le40\sqrt{|q|},&
 d_{\delta g_n}\le3|q|,\qquad \delta g_n=g_{n,q}-g_{n,0}.
 \end{array} \tag{3}
```

Here are details for the moving edges. Both $`\|f_j\|_\infty`$ and $`\|f_j\|_2`$ are below 1.1. Direct differentiation using $r'\ge0.768$ gives
$$
 |B-1|\le5\cdot10^{-34},\qquad
 |\partial_q B|\le7\cdot10^{-34},\qquad
 |\partial_q^2 B|\le2\cdot10^{-32} .
$$
The first row of (3) follows by change of volume and the radial test bound. For the dual difference differentiate $`\int f_j b^n B\,u(\alpha r)\,d^3x`$. The derivative of the test contributes at most $`1.1(1.001)(1.04)\alpha^{-3/2}\|\nabla u\|`$. The derivative of $B$ costs less than $`10^{-32}\|\nabla u\|`$. Integrate in $q$ and pass from smooth tests by density.

For $|q|\le0.01$ the radial function $f_j b^n$ has total variation at most 2.2 since it is monotone on its support and zero outside. Moving all its radial steps by at most $1.04|q|$ gives an $L^1$ difference in volume measure of at most $4\pi(1.74)^2(2.2)(1.04)|q|$. This is the integral of the volumes swept by its derivative measure. The difference in values is bounded by 1.1, giving the square-root estimate in $L^2$. The remaining prefactor $\alpha^{-3}B$ differs from one by at most $4|q|$. For $|q|>0.01$ the first row suffices. There is no differentiability assumption on a sharp shell edge in $L^2$.

For any vector $\Psi$ in the energy form domain the creation and annihilation bounds give

```math
 \|\Phi(g)\Psi\|\le\sqrt2\,d_g\|H_L^{1/2}\Psi\|
          +\sqrt{\|g\|_2d_g/2}\,\|\Psi\| . \tag{4}
```

Indeed the one-particle vector is $\mathcal A^{-1/4}(g,0,0)/\sqrt2$ and spectral Cauchy–Schwarz bounds its norm. Applying (4) at fixed positions and using (3) gives a uniform bound for the multiplication operators $\Phi(g_{n,q})$. The $V^n$ are contractions commuting with $H_L$. Thus the interaction series in (2) converges as operators from the field energy form domain to the Hilbert space. Together with the bounded $D_n$ this gives an infinitesimal operator bound relative to $H_L+\sum K_j$. The symmetric generator is self-adjoint on the free domain and bounded below before any extra reference generator. An independent self-adjoint generator can be added by the tensor sum, followed by bounded mixing. The same argument applies to the fixed reference.

### Subtract only the known free displacement

In the fixed reference remove the Weyl translation of the **unprobed** coherent motion of the coupled source, with classical scalar mean $\phi_z(t)$. This changes every $\Phi(g)$ into $\Phi(g)+\int g\phi_z$ and leaves the fluctuation state initially in the ground representation. For $0\le t\le1.5$,

```math
 \|\nabla\phi_z(t)\|\le 2\cdot10^8 .
```

To extend [TwoShell §2](TwoShell.md) to this time, the free-wave gradient estimates for the comparison wave and its derivative are $`2(1.5)\|P\|`$ and $`2(1+1.5\Omega)\|P\|`$. Adding the compact gradients $`\|X\|,\Omega\|X\|`$ still gives less than $10^8$ for each total. The same residual estimates give at most $(2+1.5)10^{-4}$ in the stiffness norm. This is a bound on the mean field gradient. Using the full loaded energy below $10^{50}$ to bound every translated smear instead would lose the desired tolerance.

Let $\Xi_t$ be the normalized fixed state after this displacement, including any tag and control degrees of freedom. Then

```math
 \|H_L^{1/2}\Xi_t\|\le\frac{t}{\sqrt2}\sum_j 1.7\|f_j\|_2 <5 . \tag{5}
```

Indeed the time derivative of field energy is a sum of momentum-field means. Their absolute values are bounded by $`\sqrt2\,1.7\|f_j\|_2\|H_L^{1/2}\Xi_t\|`$ since the tags commute with field operators at equal Schrödinger time. Integrate the resulting inequality for the square root starting from zero. This remains valid with tag mixing of arbitrary bounded strength and does not require a decomposition into orthogonal coherent histories. One may first truncate the spectral support of the two smears away from zero and infinity and then remove the cutoffs using (4) and lower semicontinuity of the energy. No finite momentum-field vacuum variance of a discontinuous shell is needed.

## 4. A joint vector estimate

Initialize each $q$ in a centred real Gaussian $\chi$ of root mean square width $w=10^{-22}$. Thus $`\|\chi'\|=1/(2w)`$ and $`\|\chi''\|=\sqrt3/(4w^2)`$. The initial product uses the same packets on every branch. The estimates below act on this product in the **fixed** evolution, including the full field and reference state. There is no postselection on the actual momenta.

| Per-layer term in $H_j-H_j^0$ | Bound on vector norm |
| --- | ---: |
| $K(p)$ | $2\cdot10^{-6}$ |
| $mD_0$ | $1.2\cdot10^{-5}$ |
| Sum of static terms with $n\ge1$ | $10^{-30}$ |
| All differences involving $\Phi$ | $10^{-11}$ |

For the first term use the kinetic bound with $m\ge0.3/\beta$. For the second use $D_0(0)=0$ and $`\|\partial_q B\|_\infty`$ with $m\le1.7/\beta$. The initial mean of $K$ is at most $1/(8mLw^2)$ and the mean of $mD_0$ has magnitude at most $`m\,10^{-32}w^2`$ by the second derivative and centring. The larger norm bound allows for spatial dephasing.

For $n\ge1$, $V^n\le V\le1.04^2 p^2/(mL)^2$ as momentum multipliers, so

```math
 \|V^n\chi\|<8\cdot10^{-56},\qquad
 \|V^n D_n\chi\|
 \le \frac{1.04^2}{(mL)^2}
 \left(5\cdot10^{-34}\|\chi''\|
       +14\cdot10^{-34}\|\chi'\|+2\cdot10^{-32}\right).
```

The opposite ordering uses $`\|D_n\|_\infty\le5\cdot10^{-34}`$. Multiplication by $m$ and summation with $\sum c_n=1$ gives the static bound in the table.

In the displaced representation write $\Phi_t(g)=\Phi(g)+\int g\phi_z(t)$. By the radial point estimate, the gradient estimate in (3) applied to $\phi_z$ itself, and (4)–(5),

```math
 \begin{aligned}
 \|\Phi_t(g_{n,q})\Xi_t\|&<3\cdot10^8,\\
 \|\Phi_t(\delta g_n)\Xi_t\|&
 \le(3\cdot2\cdot10^8+15\sqrt2)|q|+\sqrt{60}|q|^{3/4}.
 \end{aligned}
```

The second line has root mean square below $10^{-13}$ in the packet. This handles the whole change at $n=0$. In $V^n\Phi_t(g_{n,q})$ split off the fixed smear at $q=0$. The difference uses the last estimate and contraction, while the fixed smear commutes with $V^n$. For $\Phi_t(g_{n,q})V^n$ use the first line after moving $V^n$ onto the packet. For tag superpositions apply the field bound on each orthogonal sector with its own state norm and field energy norm, then take the direct-sum norm. The packet estimates are uniform and the result uses only (5). Including $h_j$ gives the last row. No derivatives of the discontinuous profiles have been applied to a quantum field vector.

Let $\Psi_t$ and $\Psi_t^0$ denote the mobile and fixed states including both packets, without dropping any branch phases. Unitarity and Duhamel's identity give

```math
 \boxed{\|\Psi_t-\Psi_t^0\|
 \le\int_0^t\left\|\sum_j(H_j-H_j^0)\Psi_s^0\right\|ds
 <5\cdot10^{-5},\qquad 0\le t\le1.5.} \tag{6}
```

One may first take an initial vector in the free operator domain with smooth spectral data and bounded mixing. The fixed solution is then a trial solution with a vector residual for the mobile evolution. For a coherent finite-energy initial displacement beyond the operator domain, approximate it by spectral cutoffs in the free stiffness form and state norm. The means converge uniformly in gradient on finite intervals by energy conservation. Smooth spectral truncation of the fixed linear smears converges in the two norms of (4). An independent reference generator unbounded on both sides may first be cut off spectrally. Tensor evolution and the bounded-mixing series converge strongly when its cutoff is removed, and (5) is uniform. The comparison also works up to a common instantaneous read, since applying the same unitary does not change the distance.

The difference of expected scores of norm at most one is below $10^{-4}$, including any common final operation and discarded shell motion. For example, measuring whether either displacement exceeds $10^{-10}$ has actual probability at most $`(5\cdot10^{-5}+\sqrt2\,w/10^{-10})^2`$ at any one specified time, by projection and the fixed packet second moment. This is a marginal probability, not a monitored trajectory. A controller depending explicitly on the actual $q_j$ or measuring new field modes would require another bound.

### The nominal read

For the uninterrupted opposite pair, keep the common phase calibration of [TwoShell](TwoShell.md). For the constant time integral at $T=1.25$ use the spectral measure of $F=(f_1-f_2,0,0)$ for $\sqrt{\mathcal A}$. From $\sin^2 u\le |u|$,

```math
 \mathrm{Var}\,Y_{\rm obs}=
 \tfrac12\int\frac{4\sin^2(T\nu/2)}{\nu^3}\,d\mu_F(\nu)
 \le T\|\mathcal A^{-1/2}F\|^2 < 0.05 .
```

Here the final inequality uses $389/9900$ from the two-shell Newton integral with its negative cross term. The fixed mean $0.80<\mu<0.94$ gives $\sin(1.4\mu)>0.90$. Thus even after the recoil error the calibrated score exceeds

```math
 (1-0.98\cdot0.05)\,0.90-10^{-4}>0.85 .
```

This uses the ideal read and known reference operation. The bound (6) itself does not promise that a different reference operation implements this score.

## 5. What enforces a collective radius?

Uniform expansion of a finite thickness is a material restriction. There is a useful stress check for the underlying classical action (1). It explains the choice of a dilation instead of a constant shift across the thickness.

Take a smooth classical field and a subluminal solution of the **exact** projected action (1) in the physical range, before any continuation. Let $r$ now denote the *current* radius. The layer velocity is $v(t,r)=H(t)r$ with $H=\dot\alpha/\alpha$. For the point-clock dust stress define its residual in the flat balance law of [MetricBody §1](MetricBody.md),

```math
 \mathcal D^\nu=\partial_\mu(e^{6s}T^{\mu\nu})
               -e^{4s}T^\gamma{}_\gamma\,\partial^\nu s,
 \qquad s=s_0+\beta\phi .
```

In spherical symmetry write $\mathcal D^\nu=(v F,F\hat r)$. The time component follows from orthogonality of the four-acceleration to the dust velocity, or directly from differentiating the point action. Varying only the collective position gives

```math
 \int r^3 F(t,r)\,dr=0 .
```

Indeed a variation of $q$ moves an element by $`r\,\delta q/(r_j+q)`$ in the radial direction. In these coordinates the spatial residual is the Euler equation per coordinate volume, as also follows by varying $-m e^s\sqrt{1-v^2}$ on each line. This moment condition implies $`\int r^2 v F\,dr=0`$.

A trace-free reaction stress can cancel **both** residual equations. Work with the added flat density $\Sigma^{\mu\nu}=e^{6s}\delta T^{\mu\nu}$. Write its energy as $E$, radial current as $J$, radial pressure as $P$ and both transverse pressures as $(E-P)/2$ in the flat orthonormal directions. Its metric trace is zero. The two equations to be solved are
$$
 \partial_t E+r^{-2}\partial_r(r^2 J)=-v F,\qquad
 \partial_t J+r^{-3}\partial_r(r^3P)-E/r=-F . \tag{7}
$$
All integrals below use zero extensions off the instantaneous layer. Choose a smooth function $u(t,r)$ supported strictly inside it with $`\int r^2u\,dr=0`$, $`\int r^4u\,dr=1`$. Two disjoint radial bumps with different mean squares, rescaled with the layer, suffice. Put

```math
 E=L_0(t)u(t,r),\qquad L_0(0)=0,\qquad
 \dot L_0=-\int r^4 v F\,dr .
```

Then define

```math
 \begin{aligned}
 r^2J(t,r)&=-\int_0^r x^2(v F+\partial_tE)(t,x)\,dx,\\
 r^3P(t,r)&=\int_0^r x^2[E-x(F+\partial_t J)]\,(t,x)\,dx .
 \end{aligned}
```

The first primitive vanishes above the layer by the zero integrated work and $\int r^2E=0$. Multiplying its differential equation by $r^2$ and integrating gives $`2\int r^3J\,dr=\int r^4(v F+\partial_t E)\,dr=0`$. Hence the second primitive also vanishes above the layer. For bounded smooth interior residuals with moving edges the traces of $J,P$ vanish at both edges. There is no delta-function surface traction or energy flux. Equations (7) hold by differentiation, including the moving boundaries in the weak sense. The added stress is symmetric, has zero net coordinate energy and contributes no extra scalar source. Together with the matter and a field solving the corresponding sourced equation it restores local stress balance.

This construction permits signed local reaction energy and uses spatial integrals over a layer. It provides neither a positive independent support material nor an evolution law for it with finite signal speed. The quantum estimate is for (2), with its ordering and fixed number of mechanical modes. The stress check is for (1). It does not promote (2) to a quantization of a complete local support. Neither calculation bounds nonlinear scalar interactions, self-gravity outside the quadratic source theory, the preparation of the heavy coherent energy branches or the cost of an internal read.

The [arithmetic](ShellMotion.py) checks the numerical margins, Gaussian derivative estimates and the two conservation equations on polynomial radial data.
