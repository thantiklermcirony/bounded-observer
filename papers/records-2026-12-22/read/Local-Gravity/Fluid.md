[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Fluid.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A gravitating fluid with an internal quantum state

[Guide](README.md) · [Clock sign and margins](../Clock-Tail/Turning.md) · [Unloaded evolution](../Clock-Tail/Curvature.md)

**Finite-time result.** A compressible carrier can run a smooth finite-dimensional Hamiltonian along each of its worldlines. Its internal energy and its force on the clocks enter the Einstein and scalar equations. For either time-seven design, fix the weak expansion and a compact band of nonzero amplitudes strictly inside the sign regime. Fix the matrices of the reader, including any steep thresholds. With fixed positive pressure coefficient, sufficiently large rest mass per carrier and sufficiently small positive loading, there is smooth coupled evolution on a central domain through time 8. The two clock signs persist on the whole inspection region. The smallness thresholds depend on the chosen reader.

The model uses classical gravity, scalars and fluid motion, with quantum expectations for a local internal system. This is a constitutive assumption about matter. The theorem does not quantize any of the propagating fields.

## 1. Local equations and energy exchange

Use signature $(-+++)$, $D_g=-\Box_g$, and the sampling units of [Curvature](../Clock-Tail/Curvature.md). Write $\phi=(T,S,\mathbf R,\psi,\boldsymbol\chi)$ for the eight canonical real scalars and use the same positive square
$$
 V=\frac{m^2}{2}\left|\boldsymbol\chi-m^{-2}\mathbf g(T,\mathbf R)\psi\right|^2.
$$
Here $m$ is the probe mass. Let $W(\phi)$ be a smooth bounded Hermitian matrix with bounded derivatives for the fixed design. It vanishes outside late windows in $T$. The unit vector $z$ lives in a fixed complex Hilbert space of finite dimension. Its components are spacetime scalars. The word spin here means an internal degree of freedom with no spacetime spin connection.

Let $n>0$, $u\cdot u=-1$ with $u$ future pointing, $\Theta=\nabla_\mu u^\mu$, and $P_\nu{}^\mu=\delta_\nu{}^\mu+u_\nu u^\mu$. A dot denotes $\nabla_u$. Set
$$
 w=z^\dagger Wz,\qquad b_A=z^\dagger(\partial_A W)z,\qquad
 B_\nu=\sum_A b_A\nabla_\nu\phi^A .
$$
Take $K>0$, $`m_0>\sup\|W\|`$, and loading $\varepsilon>0$. Use
$$
 \rho=\varepsilon[n(m_0+w)+K n^2/2],\qquad p=\varepsilon K n^2/2,\qquad
 h=m_0+w+Kn.
$$
Thus $\rho+p=\varepsilon n h$, $p=n\partial_n\rho-\rho$ at fixed $\phi,z$, and $\rho\ge p$. The number current is conserved. The equations for a carrier in its proper time, together with the wave equations, are

```math
\begin{aligned}
 \dot n+n\Theta&=0,\qquad i\dot z=Wz,\\
 h\dot u_\nu+K P_\nu{}^\mu\nabla_\mu n&=-P_\nu{}^\mu B_\mu,\\
 D_g\phi^A&=-\partial_A V-\varepsilon n b_A .
\end{aligned} \tag{1}
```

Couple by $G_{\mu\nu}=8\pi G(T^\phi_{\mu\nu}+T^f_{\mu\nu})$ with

```math
\begin{aligned}
 T^\phi_{\mu\nu}&=\sum_A\nabla_\mu\phi^A\nabla_\nu\phi^A-
 g_{\mu\nu}\left(\tfrac12\sum_A\nabla_\alpha\phi^A\nabla^\alpha\phi^A+V\right),\\
 T^f_{\mu\nu}&=(\rho+p)u_\mu u_\nu+p g_{\mu\nu}.
\end{aligned}
```

The interaction energy $nw$ carries the same weight $\varepsilon$ as the carrier rest energy. It is counted once in $T^f$.

Hermiticity preserves the norm and gives $\dot w=B_\mu u^\mu$. The two derivatives of $z$ in this identity cancel. **The force uses the derivative of the Hamiltonian at fixed state.** The full gradient of $w$ would add $2\mathrm{Re}[(\nabla_\nu z)^\dagger Wz]$, which can be nonzero transverse to the flow. In particular the pressure has no gradient of $z$ in its differential. These choices give

```math
\begin{aligned}
 \dot\rho+(\rho+p)\Theta&=\varepsilon n B_\mu u^\mu,\\
 \nabla^\mu T^f_{\mu\nu}
 &=\varepsilon n(B_\alpha u^\alpha)u_\nu-\varepsilon n P_\nu{}^\mu B_\mu
 =-\varepsilon n B_\nu,\\
 \nabla^\mu T^\phi_{\mu\nu}&=\varepsilon n B_\nu.
\end{aligned}
```

Thus both momentum and energy balance pointwise. For example the difference $Y=T-S/\sqrt2$ now obeys

```math
 D_gY=\psi\,\partial_T\mathbf g\cdot(\boldsymbol\chi-m^{-2}\mathbf g\psi)
       -\varepsilon n(b_T-b_S/\sqrt2).
```

If the gate depends on $S$, one must allow $S/\sqrt2$ to depart from harmonic time.

## 2. The initial slice

On the Euclidean initial slice let $N$ denote its future unit normal. Take
$$
 T=S=0,\quad NT=1,\quad NS=\sqrt2,\quad
 \mathbf R=\mathbf y,\quad \psi=x f(|\mathbf y|),\quad \boldsymbol\chi=0 ,
$$
with remaining normal derivatives zero. The smooth profile $f$ equals one through radius 20. Set $u=N$, $n=1$, $z=z_0$ a constant unit vector. Both switches vanish initially. The total momentum density is zero. Write $H^2=8\pi G$ for the **unloaded** expansion squared and $\rho_{f,0}=\varepsilon(m_0+K/2)$. The initial density on the plateau is $3+\rho_{f,0}$. In the positive expansion convention take the extrinsic curvature to be the spatial metric times
$$
 H_{\rm in}=H\sqrt{1+\rho_{f,0}/3}.
$$
This solves the momentum constraint and $6H_{\rm in}^2=16\pi G(3+\rho_{f,0})$ exactly. For an exterior taper of the signal with the fluid still uniform, the angular and radial eigenvalues can be continued by

```math
 \omega^2=H_{\rm in}^2+\frac{2G}{r^3}
 \int_0^r4\pi s^2\frac{x^2 f'(s)^2}{2}\,ds,\qquad
 \omega_{\rm rad}=\omega+r\omega' .
```

The latter relation solves the radial momentum equation and $2\omega^2+4\omega\omega_{\rm rad}$ gives $16\pi G$ times the full density. This local construction requires neither a free fluid boundary nor finite mass of the homogeneous exterior.

## 3. A regular symmetric system even at the comparison limit

Dividing the force balance by $\varepsilon n$ in (1) is legitimate for positive loading and density. Simply setting $\varepsilon=0$ in the stress balance would lose the fluid equations. To exhibit a regular family, keep $K$ fixed and introduce
$$
 \sigma=\sqrt{K/m_0},\qquad \Lambda=\varepsilon m_0^2/K,\qquad
 q=2\sigma\sqrt n,\qquad \widehat h=1+\sigma^2 w/K+q^2/4 .
$$
Here $\Lambda$ is a loading parameter. There is no cosmological constant. It suffices to keep $`0<\Lambda\le\Lambda_*`$ for any fixed finite $`\Lambda_*`$ while taking $\sigma$ small. Equivalently $`0<\varepsilon\le\Lambda_*K/m_0^2`$ is a sufficient range once $m_0$ is large. One gets

```math
\begin{aligned}
 \dot q+(q/2)\Theta&=0,\\
 \widehat h\dot u_\nu+(q/2)P_\nu{}^\mu\nabla_\mu q
   &=-(\sigma^2/K)P_\nu{}^\mu B_\mu,\\
 \rho&=\Lambda\left[(1+\sigma^2 w/K)q^2/4+q^4/32\right],\\
 p&=\Lambda q^4/32,\qquad \varepsilon n=\Lambda\sigma^2 q^2/(4K).
\end{aligned} \tag{2}
```

No inverse power of $\sigma$ occurs in the evolution. The extended system at $\sigma=q=0$ describes an unloaded geometry and a test congruence. Recovery of physical $n$ is needed only at $\sigma>0$.

Use three independent velocity coordinates $v^i$ on the future unit hyperboloid near the initial velocity, with $e_i=\partial u/\partial v^i$ at fixed metric and $\gamma_{ij}=g(e_i,e_j)$. Contract the force equation with $e_i^\nu$. The principal matrix of the fluid block at a covector $\xi$ is

```math
 \begin{pmatrix}
  \xi(u)&(q/2)\xi(e_j)\\
  (q/2)\xi(e_i)&\widehat h\,\xi(u)\gamma_{ij}
 \end{pmatrix}.
```

It is symmetric. For a timelike $\xi$ with $\xi(u)>0$, its Schur complement is positive since
$$
 \gamma^{ij}\xi(e_i)\xi(e_j)<\xi(u)^2,\qquad
 c_s^2=\frac{q^2}{4\widehat h}=\frac{Kn}{h}<1.
$$
In the extension use the middle expression for $c_s^2$. Even when the sound speed vanishes the matrix at the time covector stays uniformly positive near the reference solution. Coincident characteristic speeds cause no loss in this estimate. For $\sigma>0$ the recovered $n$ equals $`\exp(-\int\Theta\,d\ell)`$ along the flow with proper time $\ell$, so finite bounded expansion preserves strict positivity.

The real and imaginary spin components have transport block $\xi(u)I$. In harmonic coordinates the reduced Einstein equations and the scalar equations are wave equations. Use the fields and their first derivatives as unknowns with the usual symmetric first-order wave reduction. Derivatives of $g$ from the velocity parametrization and connection, and derivatives of $\phi$ in $B$, are algebraic in these wave variables. The other blocks involve $z$ only as a coefficient or source. In particular differentiating coefficients in an energy estimate requires control of $z$ at the same Sobolev order as the other first-order variables. There is no derivative of $z$ in a wave source or in a fluid principal off-diagonal block.

This gives a closed quasilinear symmetric hyperbolic system with causal propagation. Initialize lapse one and shift zero and impose harmonic gauge through the initial gauge derivatives. The first-order derivative constraints propagate by the wave reduction. Conservation in section 1 gives the homogeneous subsidiary wave equation for the harmonic gauge constraint. Its value and normal derivative vanish by gauge initialization and the Einstein constraints. These are the usual [hyperbolic Cauchy and harmonic constraint arguments](https://link.springer.com/article/10.12942/lrr-2012-9), applied here after checking the matter blocks.

## 4. Why the flow lasts through inspection

Work on nested interior domains of dependence. For example, coordinate speeds below $1.1$ suffice to protect a cylinder of coordinate radius 3 through harmonic time $8.25$ from data outside radius 20. These bounds have slack around Minkowski space. The extra time allows conversion between harmonic and material time. All estimates below use smooth initial data and finitely many spare derivatives.

At $\sigma=0$ the solution with $q=0$ consists of the unloaded Einstein and scalar solution of [Turning](../Clock-Tail/Turning.md), its initially normal timelike geodesics and the unitary transport of $z_0$ on those geodesics. For sufficiently small $H,|x|$ the metric is close to Minkowski in $C^2$ on a slightly larger slab. The geodesic ODE and its first variational equation then keep the spatial flow map at fixed time $C^1$ close to the identity. In particular on an interior ball the displacement has Lipschitz constant below one, preventing crossings. Integrating the finite-dimensional linear equation for $z$ along that map gives a smooth reference solution. Its high norms can be large when the thresholds in $W$ are steep. They are finite once $W$ is fixed.

For clarity, take integer Sobolev order $j\ge4$ for the first-order variables and a reference bounded at least one order higher. On a small fixed neighborhood of that solution the positive time matrices, coefficient bounds and margins at the lateral boundary are uniform in $`0\le\Lambda\le\Lambda_*`$. The difference from the reference initially has norm $O(\sigma)$ from $q=2\sigma$, with $H_{\rm in}-H=O(H\Lambda\sigma^2)$. The residual of the reference inserted into (2) and the other equations is $O(\sigma^2)$. Subtract the systems with the perturbed principal matrices on the left. The coefficient differences multiply first derivatives of the smooth reference. The differentiated symmetric energy estimate, Sobolev products and the outgoing boundary flux on shrinking balls give for the difference norm

```math
 E_j(\tau)\le C\sigma+C\int_0^\tau(E_j(t)+\sigma^2)\,dt .
```

Local existence, Grönwall and continuation inside the chosen neighborhood close the estimate through $8.25$ for small $\sigma$. This excludes a shock on that finite domain for the specified data. It gives no long-time stability or shock exclusion at arbitrary carrier mass.

One can improve the geometry estimate. Since $q=O(\sigma)$ in these norms, the extra metric stress is $O(\Lambda\sigma^2)$ and the extra scalar source is $O(\Lambda\sigma^4/K)$. Applying the wave difference estimate to the geometry and canonical fields alone gives

```math
 (g,\phi)-(g,\phi)_{\rm unloaded}=O(\Lambda\sigma^2)=O(\varepsilon m_0)
 \tag{3}
```

in $C^1$ on the interior, with higher fixed orders by starting higher. In the velocity equation $q\nabla q=O(\sigma^2)$ with one derivative spent. Transport comparison then gives $O((1+\Lambda)\sigma^2)$ changes in the velocity, flow and transported state relative to the test congruence and its state. All constants may depend on $K$, the compact slab, the chosen amplitude band, $H$, the switch designs and the fixed matrix function including its derivatives.

## 5. What a local state can record

The material map $(T,\mathbf R)$ is close to the identity in harmonic coordinates for the unloaded solution. Estimate (3) keeps an inverse on the central tube. Its change and the change in $Y$ evaluated at fixed material coordinates are bounded by $C\varepsilon m_0$. Thus for fixed $H>0$ and $`0<x_{\min}\le |x|\le x_{\max}`$ in the strict regime of [Turning, section 2](../Clock-Tail/Turning.md), a sufficient condition in addition to regularity is

```math
 C\varepsilon m_0<\frac{0.001\,H^3x_{\min}^2}{16\pi}.
```

It leaves at least half the stated sign margin at each $6.5\le T\le7.5$, $|\mathbf R|\le1/4$. Choose the band and expansion first, then any threshold inside this remaining gap, then the large mass and small loading. This order is important. For example the initial fluid trace combination $\rho-3p=\varepsilon(m_0-K)$ already changes the homogeneous conformal acceleration. The unloaded cancellation of an order $H^2$ term cannot simply be assumed for a fixed load. No numerical bound on $C$ is inferred.

For an example let $`d=0.001\,H^3x_{\min}^2/(16\pi)`$, let $F$ be smooth with values in $[0,1]$, zero below $-d$ and one above $d$, and let $k\ge0$ be smooth with unit integral supported inside the inspection window. For a qubit initially in $|0\rangle$ take

```math
 W=\pi k(T)F(Y)\,(I-X)/2
```

with $X$ the Pauli flip. One may multiply by a smooth rod cutoff equal to one in the central tube. The initially central carrier stays inside that tube by the same flow comparison and smallness of the unloaded displacement. Along it the heavier design leaves the state fixed. For the lighter design the probability for $|1\rangle$ after passage is

```math
 \sin^2\!\left(\frac{\pi}{2}\int k(T)\frac{dT}{u^\mu\nabla_\mu T}\right).
```

The denominator is uniformly close to one by the reference estimate and the small perturbation. The probability approaches one by choosing the unloaded parameters sufficiently small, then choosing the gate and the loading in the order above. This formula uses proper time and includes variation of the carrier speed. Once $W$ vanishes the internal state is constant along its worldline.

There is an exact variant specific to expectation sourcing. Replace $(I-X)/2$ by $-X/2$. This removes a field-dependent identity term, so it changes the physical force law even though at prescribed fields it changes only the spin phase. With this second choice $\langle X\rangle$ is conserved and initially zero on every trajectory. Thus $w=b_A=0$ identically for the evolving states. The rest energy and pressure still gravitate, and the proper-time probability formula still holds with the resulting fields. Here one may solve the fluid and wave system first and then transport the spin. In this special case the size of the gate derivatives does not enter the estimate for the classical background. A vanishing mean force does not imply vanishing force fluctuations.

Expectations in (1) use the evolving state along each trajectory, conditional on the chosen classical initial data. A final projective test has the local Born probabilities of that state. The balance law holds for the expectation source during unitary transport. It supplies no rule for sourcing a new geometry after conditioning on a measurement outcome. The continuum loading is a classical weight. Sending it to zero gives no lower bound on the number of physical particles available in a finite cell. The model omits individual particle stress fluctuations and quantum dynamics of the clocks.

**Compatibility with the separate [state difference law](Excess.md).** The example gate depends only on the classical controllers $T,S,\mathbf R$. Under that additional law the signal and probe wave operator still acts linearly for fixed controllers and metric. If the specified second-moment difference has the single positive classical representative used here, the wave stress and controller force coincide with those in (1) on the coupled solution. The same construction therefore applies conditionally on that identification. For a general $W$ depending directly on $\psi,\boldsymbol\chi$ the argument above is purely the classical scalar model. Replacing these arguments of $W$ by quantum fields would require new dynamics.
