# When one clock gains energy from the other

[Two meters](Pair.md) · [Clock supplies](Drive.md) · [Energy contrast](Reserve.md) · [Radiation](Radiate.md) · [Checks](BalanceSheet.py) · [Moving quantum centres](Recoil.md) · [Results](BalanceSheet.txt) · [Spherical command](Charge.md)

Run the two clocks with opposite signs and delay A by one percent of the spline time scale. In the example below **B gains kinetic energy**, A pays more than B gains, and a wave escapes with the difference. Varying the separation gives a second prediction. The slope of each directional phase fixes a component of the impulse on each lab. The ordinary gravitational forces on the apparatus have to be included to make sense of that small component.

**[P] Scope.** We supply general relativity at first order about flat spacetime and its leading radiative flux. We evaluate local forces on the unperturbed histories, including the full propagation delay. These are the first terms of a weak-field expansion with fixed source parameters. We use separately conserved matter at zeroth order and track what its first correction must pay. We do not solve for a material apparatus, quantum fluctuations of its stress, or errors from all higher orders. The last section checks several simultaneous scale inequalities. No data are fitted.

## 1. Vary the material action before solving for the field

Set $c=1$ with signature $(-,+,+,+)$. For a material element with four-velocity $U$ and spatial frame $e_i$ put

```math
 {\cal E}_{ij}=R_{\mu\nu\rho\sigma}e_i^\mu U^\nu e_j^\rho U^\sigma,\qquad
 S_{\rm el}=\int d\tau\left[-m_0+
 \frac{M_\chi}{2}\left(\frac{d\chi}{d\tau}\right)^2
 -\frac12 Q^{ij}(\chi){\cal E}_{ij}\right].
```

Here $\chi$ is an internal pointer with units of time. Use a comoving frame with orthonormality enforced and vary its orientation when computing torque. A free pointer with unit rate contributes $M_\chi/2$ to the gravitational monopole, by varying the proper time at fixed coordinate history. This energy must be counted once. The coefficient $M_\chi$ is an inertia in the pointer coordinate. A rate of one does not mean a material body travels at light speed.

We take the tidal coupling from [Tides](Tides.md), where $`E_{ij}=2{\cal E}_{ij}`$ in the continuum. For background see [Goldberger and Ross, section II](https://arxiv.org/pdf/0912.4254#page=6). We keep the raw quadrupole coupled to Riemann curvature. A trace can matter inside a material support. The linear interaction in flat coordinates is $\int T^{\mu\nu}h_{\mu\nu}d^4x/2$. The monopole is at rest. Integrating the curvature term by parts gives
$$
 T^{00}=\rho_0+\tfrac12 Q^{ij}\partial_i\partial_j W,\qquad
 T^{0i}=-\tfrac12\dot Q^{ij}\partial_j W,\qquad
 T^{ij}=\tfrac12\ddot Q^{ij}W .
$$
Use nonnegative radial, unit-integral $W$ and a radial static density $\rho_0$ of total mass $M$. They may differ. The formulas apply to a superposition of local elements with parallel frames and synchronized histories. In A use $Q^{11}=Q=a q s(t)$ on axis 1, all other entries zero. Use sign $b$ in B. The elements are stationary at this order. Establishing a single coherent clock for all those elements is a further problem.

**Local conservation.** For a generally covariant matter action on its equations of motion, variation under a compact displacement gives $`\nabla_\mu T^\mu{}_\nu=0`$. In coordinate form, for a vector $\xi$,

```math
 \partial_\mu(\sqrt{-g}\,T^\mu{}_\nu\xi^\nu)
 =\tfrac12\sqrt{-g}\,T^{\alpha\beta}{\cal L}_\xi g_{\alpha\beta}.
```

This follows by symmetry of $T$ and the product rule. For background translations or rotations the flat metric term on the right vanishes. To first order the right side therefore uses only the displayed flat stress and the retarded metric it sources. The left includes the corrections to matter momentum, the measure and the lowered index. Holding the flat stress exactly fixed at this order would usually violate the identity.

For a lab with no matter crossing its boundary, define $W_i$ as a positive loss of matter energy and $I_i$ as a gain of axial momentum. Between the initial and final times their leading changes are

```math
 W_i=\tfrac12\int T_i^{\mu\nu}\partial_t h_{\mu\nu}\,d^4x,\qquad
 I_i=\tfrac12\int T_i^{\mu\nu}\partial_1 h_{\mu\nu}\,d^4x .
```

Use the weak-field chart fixed in the remote past, or compare with a reference run having the same endpoint coordinates. For the transient impulses take endpoints outside all passing pulses at both labs and subtract the common static attraction. The sign-dependent endpoint metric then vanishes to this order. Compact gauge changes give zero in the integrals by flat stress conservation. An external clamp has to carry the opposite reaction to keep the centres fixed.

Equivalently, displace the receiving stress in $\tfrac12\int T_i h_{\rm ret}$ **with the field held fixed**. A delay differentiates to $W_i$ and a position shift differentiates to $I_i$. This gives a retarded force. Varying both slots after substituting a retarded solution in an ordinary single-history action would symmetrize the response. See [Galley and Tiglio](https://arxiv.org/pdf/0903.1122#page=15) for gravitational radiation reaction.

Rotation of the quadrupole at rest gives the torque component $`N_l=-\epsilon_{ljk}Q^{ji}{\cal E}_{ki}`$ with the tidal field averaged over the element distribution. The field of a centred, parallel axial source gives no such torque after radial averaging. More generally the integrated rotational identity vanishes here by rotations about axis 1 and reflections in planes containing it. There is no transverse force and the axial impulses have zero orbital torque about the line. This symmetry does not rule out internal stresses.

## 2. Which terms survive?

Use the retarded inverse of $\partial_t^2-\nabla^2$ and multiply the trace-reversed source by $16\pi G$. The labs have disjoint supports. Write $R=X_B-X_A>0$ and $\delta$ for the delay of A. The following terms are in the **receiving** action, with dimensions of action.

**Two static masses.** The common force on A is $+GM_AM_B/R^2$, and the force on B is opposite. For freely released bodies the initial rest trajectories suffice inside the leading force over the finite run. The static reference comparison removes this contribution.

**One mass and one quadrupole.** In either receiving action the transient cross terms are
$$
 S_{MQ}=\frac{G}{R^3}
  \left(a M_B q_A\int s_A dt+b M_A q_B\int s_B dt\right).
$$
For a static source this follows from $\mathcal E_{11}=\partial_1^2(-GM/R)$. In the other direction integrate the passing metric against the stationary receiver. Time integration removes the propagation shift. The integrated spatial stress of the transient source vanishes. Its density gives $\tfrac12\partial_1^2(1/R)=1/R^3$ after both radial averages by the shell theorem. No slow-switch approximation was needed. Each term is independent of the delay and contributes zero net work. Its spatial gradient gives an impulse. In a two-body phase count each mutual static term once. These phases are linear in the signs and can be calibrated as local phases at fixed masses and locations.

**Two quadrupoles.** The full linear gravitational exchange agrees with the tidal kernel of Pair. To see this, use Fourier waves $e^{i\mathbf k\cdot\mathbf x-i\omega t}$. An axial stress mode is $`-\widehat Q\,\widehat W\,v^\mu v^\nu/2`$ apart from its centre phase, with $v^\mu=(k_1,\omega,0,0)$. Contracting with the trace-reversed second mode gives $(\omega^2-k_1^2)^2/8$ times their amplitude product. The multiplier in the receiving action is therefore

```math
 \pi G\,\frac{(\omega^2-k_1^2)^2}{|\mathbf k|^2-(\omega+i0)^2}.
```

Replacing the numerator by $(k_2^2+k_3^2)^2$ changes this by a polynomial, supported at contact. It drops out **between** the labs. Apply $\pi G(\partial_2^2+\partial_3^2)^2$ to $\delta(t-R)/(4\pi R)$ on axis. This gives $2G[3\delta(t-R)+3R\delta'(t-R)+R^2\delta''(t-R)]/R^5$, the normalization of Pair with $\mu=1/(32\pi G)$. Thus the two receiving actions are $ab\hbar u(R,\delta)$ and $ab\hbar w(R,\delta)$. There is no additional instantaneous quadrupole potential to add.

**Self reaction.** For finite radial smearing keep the full kernel for the self term. Its time-symmetric real part, including contact terms, gives zero integrated work in a complete return. In frequency space the work pairs it with an odd time derivative. It can still give large intermediate forces. For the antisymmetric part use the imaginary part of the retarded multiplier, with $\pi\mathrm{sgn}(\omega)\delta(|k|^2-\omega^2)$ from the inverse wave operator. The angular integral of $(1-\hat k_1^2)^2$ is $32\pi/15$. Integrating $d^3k/(2\pi)^3$ gives the dissipative generalized force on $Q$,
$$
 \widehat F_{\rm diss}(\omega)=i(2G/15)\omega^5|\widehat W(\omega)|^2\widehat Q(\omega).
$$
In the smooth point limit this term is $-(2G/15)Q^{(5)}$. Use the spectral work for a spline. The withdrawal $-\int \dot Q F_{\rm diss}dt$ is the solo emitted energy

```math
 E_i=\frac{2G}{15}\int \omega^6|\widehat W(\omega)\widehat Q(\omega)|^2\,\frac{d\omega}{2\pi}.
```

The self impulse is zero by reflection symmetry. Static self terms have no net work over the cycle. The finite conservative self phases can depend on the reference density.

## 3. Two work readings and two impulses

Let $J=3S_{MQ}/R$. To the retained order, after subtracting the static attraction,

```math
 \begin{aligned}
 W_A&=E_A+ab\,\hbar\partial_\delta u,&
 W_B&=E_B-ab\,\hbar\partial_\delta w,\\
 I_A&=J-ab\,\hbar\partial_R u,&
 I_B&=-J+ab\,\hbar\partial_R w .
 \end{aligned}
```

Keep pulse durations, strengths, physical form factors and delay fixed when differentiating in $R$. The time formulas reproduce the work in [Drive](Drive.md). Indeed the effective clock equation gives

```math
 -\Delta K_\chi=\tfrac12\int \dot Q^{ij}{\cal E}_{ij}\,dt
```

along its unperturbed trajectory with the appropriate spatial average. It follows by multiplying the pointer equation by its rate. Integrating the receiving action by parts gives the same result when the tidal interaction is off at the endpoints. Changes of translational kinetic energy start at second order for initial rest. Other internal sinks would require their own accounts.

There is an independent check at infinity. With the displacement conventions of [Reserve](Reserve.md), let $f_i$ be the solo outgoing amplitudes and use the inner product linear in the second slot. The product $\overline f_A f_B$ has translation phase $e^{-i(k_1R+\omega\delta)}$. Then $`u-w=-2\mathrm{Im}\,\langle f_A,f_B\rangle`$. Differentiating gives the interference terms in the field energy and momentum, respectively,

```math
 E_{\rm out}=E_A+E_B+ab\,\hbar\partial_\delta(u-w),\qquad
 P_{{\rm out},1}=ab\,\hbar\partial_R(u-w).
```

Thus the two losses pay the outgoing energy, and $I_A+I_B+P_{{\rm out},1}=0$. The field has no solo linear momentum here by axial reflection. A delayed pair can carry momentum even though neither source alone does.

**Local phase calibration.** Recalibrate the local phase at each separation before pooling the quadratures. Alternatively keep the individual $z_b=\langle X_A\rangle_{+,b}-i\langle Y_A\rangle_{+,b}$. The continuous branch of $\tfrac12\arg(z_+\overline{z_-})$ gives $2u$ in the prescribed model, modulo the initial choice of branch. This cancels a label-independent offset of the phase of the A quadrature. Interchange the labs for $2w$.

**A separation test.** Define $\Delta Y=(Y_{++}+Y_{--}-Y_{+-}-Y_{-+})/2$. The single-sign terms in $J$ cancel. For the calibrated phases $\phi_A=2u,\phi_B=2w$ of Reserve, the work comparison has a spatial counterpart,
$$
 \boxed{\Delta I_A=-\hbar\partial_R\phi_A,\qquad
        \Delta I_B=+\hbar\partial_R\phi_B.}
$$
Compare independently measured impulses or reactions against the slopes from control runs, at the same endpoint conventions. This tests the supplied field, geometry and coupling. It does not follow merely from the existence of a finite observer.

**What the subtraction hides.** In the radial example $q=m_{\rm P}R^2/\sqrt8$, $T=2R$, $m_{\rm P}=\sqrt{\hbar/G}$, and $`\int s\,dt=T`$. The coefficient of sign $a$ in $S_{MQ}/\hbar$ is $M_B/(\sqrt2 m_{\rm P})$. If both possible mass configurations in B fit radius $R/10$ and have positive density, the peak quadrupole difference $4q/3$ requires $M_B\ge4q/[3(R/10)^2]$. Thus the coefficient of $a$ in $J$ is at least $100\hbar/R$. This can be much larger than the two-sign impulse. Subtracting a common acceleration or correcting a constant phase does not remove a possible record of the sign in the actual recoil.

## 4. A sign reversal with the six-shell instrument

Use the radial example of Drive. Each profile is the convolution of six uniform spherical measures of radius $T/120$. Put $x=R/T=1/2$ and $\Lambda=2Gq^2T/(\hbar R^5)=1/2$. Let $y=\delta/T$ and let $U$ be a sum of twelve independent uniforms on $[-1/120,1/120]$. This is the axial displacement difference of the profiles divided by $T$. Use the spline autocorrelation $a(z)$ of [Pair, section 4](Pair.md), distinct from the sign label. For the delays here all its arguments are between zero and one. Then

```math
 D_x(z)=3a(z)-3x a'(z)+x^2 a''(z),\qquad
 u=\Lambda\,\mathbb E D_x(x+U-y),\qquad w(R,\delta)=u(R,-\delta).
```

Differentiating **before fixing** $x$ and $\Lambda$ gives

```math
 -R\partial_R u=\Lambda\,\mathbb E H_x(x+U-y),\qquad
 H_x=15a-15x a'+6x^2a''-x^3 a''' .
```

At zero delay any radial smoothing supported within $R/10$ in each lab has $7.4085<\Delta I_A R/\hbar<7.4734$. The checker bounds all Bernstein coefficients of $H_{1/2}$ over $[0.4,0.6]$. The point value is $40133/5376$. This estimate holds at the nominal separation with fixed source sizes when taking the derivative.

For the six shells the following withdrawals are in units $\hbar/T$. Positive means the clock pays.

| A delay | Signs | A withdrawal | B withdrawal | Total |
|---|---|---:|---:|---:|
| Zero | Equal | 0.035464 | 0.035464 | 0.070928 |
| Zero | Opposite | 0.005229 | 0.005229 | 0.010457 |
| $T/100$ | Equal | 0.023382 | 0.047533 | 0.070915 |
| $T/100$ | Opposite | 0.017311 | **−0.006840** | 0.010471 |

The sums use unrounded values. In the last row B absorbs some of A's work. The outgoing axial momentum is about $`+0.00011350848\,\hbar/R`$. Reversing both signs preserves the result. The change of sign of B's withdrawal occurs at
$$
 0.00433093<\delta/T<0.00433094 .
$$
This is a root bracket in the prescribed model. For opposite signs $`W_B T/\hbar=E_BT/\hbar+\Lambda\,\mathbb E D'_x(x+U+y)`$. The checker uses exact moments of $U$, opposite endpoint signs for this expression and a strictly negative Bernstein bound for $`D''_x`$ on $[0.39,0.61]$. The bracket gives no estimate of calibration uncertainty.

For a separate radiation calculation take $z$ with density $15(1-z^2)^2/16$ on $[-1,1]$. In units of $`E_*=\hbar/(48T)`$ the solo energy is $1-7\mathbb E|U|/4$. The cross energy and cross momentum in those same units are

```math
 2ab\,\mathbb E[1-\tfrac74|xz+U+y|],\qquad
 2ab\,\mathbb E[z(1-\tfrac74|xz+U+y|)] .
```

The first follows from the sixth autocorrelation derivative in Reserve. The second weights each radiated mode by its axial velocity. For $`|h|<x`$ the derivatives with respect to $h$ of order two of $\mathbb E_z|xz+h|$ and $\mathbb E_z z|xz+h|$ are $2p(-h/x)/x$ and $-2h p(-h/x)/x^2$, respectively, with $p$ the density above. These give polynomials. [The calculation](BalanceSheet.py) verifies both balance identities coefficient by coefficient before radial averaging. It integrates the absolute self displacement from the cumulative distribution of twelve uniforms.

**Finite clocks.** The sign at delay $T/100$ survives the autonomous Hamiltonian estimate of Drive. Translate A's initial packet back by $T/100$ in its pointer coordinate. Both prescribed commands still fit inside $[0,6T]$, and the derivative ceilings, packet spreads and integration length in [Drive, equation 3](Drive.md) are unchanged. Even the half-width $10^{-26}T$ example has per-clock work error below $`0.00546\,\hbar/T`$ according to [its bounds](Drive.txt). Therefore the mean gain in B for opposite signs exceeds $`0.00137\,\hbar/T`$ in that Hamiltonian. This finite-clock conclusion uses the specified tidal Hamiltonian alone. The bracket for the zero and the impulse calculation are distinct leading predictions.

## 5. Can the large clock coexist with a weak metric?

A sufficient scale check is possible for a **spread** reference mass. We retain the mean stress at zeroth order and compute the first metric and its first force on those histories. A point supply with its own singular field would invalidate the estimates. Set
$$
 \ell_{\rm P}=\sqrt{G\hbar},\quad \lambda_R=R/\ell_{\rm P}=10^{82},\quad
 M_A=M_B=10^6m_{\rm P},\quad T=2R,\quad L=6T .
$$
The enormous example tests consistency of inequalities in a flat-background model. It is not an experimental proposal. The dimensionless clock inertia of Drive is $M_\chi T/\hbar=10^{64}$. Its mean kinetic energy is below $10^{64}\hbar/R$, hence below $10^{-18}m_{\rm P}$ here. The chosen reference mass includes this contribution. Take $\rho_0$ constant to $R/10$ and taper it smoothly and monotonically to zero at $R/8$, normalized to $M$. Distribute the pointer contribution proportionally to $W$ within that density. The remainder is positive by the bounds below. The active shape and calibration in section 4 are unchanged.

**Source and metric.** The six-shell transform is $\mathrm{sinc}^6(kR/60)$. For any individual derivative of order $j=0,1,2$, Fourier inversion split at $kR=60$ gives

```math
 R^{3+j}\|\partial^j W\|_\infty\le A_j=
 \frac{60^{3+j}}{2\pi^2}\left(\frac1{3+j}+\frac1{3-j}\right).
```

Thus $A_0<7400$, $A_1<500000$, $A_2<48000000$. The time profile satisfies $R^j|s^{(j)}|\le1$ for $0\le j\le3$ almost everywhere by the box convolution. The active volume is at most $4\pi(R/10)^3/3$. In units $m_{\rm P}/R^3$ the central plateau density lies between $10^6/[4\pi(1/8)^3/3]$ and $10^6/[4\pi(1/10)^3/3]$. The checker verifies

```math
 T^{00}\ge 2|T^{01}|+|T^{11}|,\qquad
 |T^{\mu\nu}|,\ R|\partial_t T^{\mu\nu}|\le 3\cdot10^8\,m_{\rm P}/R^3
```

componentwise on the unperturbed histories. The first inequality suffices for causal energy flux. This is a stress-level test. A positive material realization and internal stability require further equations.

For a ball of radius $d$ the integrals of $1/r$ and $1/r^2$ about any observation point are at most $2\pi d^2$ and $4\pi d$. This follows by integrating the volumes of intersections with concentric level balls, maximized when centred. Use both labs in the retarded solution $`4G\int\bar T(t-r,\mathbf x')\,d^3x'/r`$, with factor three sufficient for trace reversal. Differentiating the propagating delay as well as the denominator gives
$$
 |h_{\mu\nu}|<10^9/\lambda_R,\qquad
 R|\partial_\alpha h_{\mu\nu}|<2\cdot10^{10}/\lambda_R .
$$
Over $L=12R$ the absolute value of each integrated first-order translation force is below $5\cdot10^{18}\hbar/R$ per lab, using the full contraction and volume in section 1. Even assigning that momentum to a freely translating reference mass costs less than $1.3\cdot10^{-51}\hbar/R$ in Newtonian kinetic energy. This estimate concerns the centre alone. A small velocity still permits substantial momentum in units $\hbar/R$.

**Clock feedback on the nominal path.** The first proper-time correction of a stationary clock obeys $|\Delta\tau|/T\le (L/2T)\sup|h_{00}|$. Even the mean kinetic energy times the absolute proper-time correction divided by $\hbar$ is less than $1.2\cdot10^{-8}$ here. For the direct tidal force evaluate the pointer equation on its nominal path and put $B=2\cdot10^{10}/(\lambda_R R)$ and $`A=R\|\partial_1 W\|_1<2500`$. The averaged curvature uses

```math
 {\cal E}_{11}=\partial_t\partial_1 h_{01}
 -\tfrac12\partial_1^2h_{00}-\tfrac12\partial_t^2h_{11}.
```

In the first two terms put one spatial derivative on $W$. For the third, integrate once in time against $s'$. At any intermediate time keep the upper boundary term, with zero initial derivative of the switch. This avoids bounding second derivatives of a nonsmooth pulse. With $`s_j=\|s^{(j)}\|_\infty`$ the first tidal impulse on the common pointer satisfies
$$
 |\Delta P_\chi(t)|\le\frac{qB}{2}
 \left(\frac{3A}{2R}Ls_1+\tfrac12(s_1+Ls_2)\right)
 <2\cdot10^{14}\hbar/R .
$$
The corresponding first correction to progress, bounded by $L\sup|\Delta P_\chi|/M_\chi$, is below $2.5\cdot10^{-49}T$. This is small even compared with the $10^{-32}T$ packet half-width. The calculation includes the static mass field and conservative self field in the mean metric. Do not add the same retarded response again to a quantized exchange Hamiltonian.

These inequalities show that the large mean clock energy, the positive leading density and the leading metric and pointer corrections can be made compatible by a change of scale. They do **not** control the gravitational fluctuations of a quantum supply, implement a causal common pointer across the body, keep both centre states coherent, or bound the nonlinear remainder. Those questions still matter even at the largest separation. All checks use rational inequalities and polynomial identities apart from formatting the decimal output. The effective action and conservation arguments are written derivations.
