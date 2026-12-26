# A shrinking core leaves a weak, extended second field

**Daniel John Murray · The Bounded Observer · R217 · Analytical draft for review**

[Guide](README.md) · [Charge budgets](Budget.md) · [Fourier check](halo.py) · [Output](halo.txt)

A body held together by one of its own fields can keep moving on a fixed charge budget. How much of the other field can a reader still see? In the example below, near the slower wave front the core contracts in the direction of motion. The second field retains a profile on the original spatial scale, while its amplitude falls. This extended weak profile is called the halo here.

## 1 · A fixed-charge limit

Let $u,v$ be complex classical fields in three dimensions, with wave speeds one and two and no tilt. Write $x=|u|^2$, $y=|v|^2$ and use

$$
 V=x+y-\mathrm{Re}(\bar u v)-\kappa W(x),\qquad
 W(x)=\frac{x^2}{1+x},\qquad 0<\kappa<1/4 .
$$

The potential combines unit mass, linear mixing $|u-v|^2/2$ and an attraction in the slow field alone. For $\Phi=(u,v)$ and $\Pi=\partial_t\Phi$ define

```math
\begin{aligned}
 E&=\tfrac12\int (|\Pi|^2+|\nabla u|^2+4|\nabla v|^2)+\int V,\\
 Q&=\mathrm{Im}\int\Phi^\dagger\Pi,\qquad
 P=-\mathrm{Re}\int\Pi^\dagger\partial_1\Phi,\qquad F_b=E-bP .
\end{aligned}
```

All integrals use spatial coordinate volume unless indicated otherwise. The equations are $\phi_{tt}-c_\phi^2\Delta\phi+\nabla_\phi V=0$ using real two-component gradients. The conserved charge is the sum $Q=Q_u+Q_v$. Its two terms need not be conserved individually. Seek minimizers of $F_b$ at $Q=q>0$ in $H^1\times L^2$. Take $`0<b<1`$ and put $a=1-b^2$, $h=\sqrt a$.

**Result.** Take any fixed $q$ binding in the scalar problem below. This holds for all sufficiently large fixed $q$. As $b$ tends to one, minima exist and are stable as a set. Every minimizing state satisfies

$$
 \int |u|^2=\Theta(h),\qquad
 \int |v|^2=\Theta(h^2),\qquad
 \int\mathrm{Im}\big[\bar v(\partial_t+b\partial_1)v\big]=\Theta(h^3),\qquad Q_v=o(h^2).
$$

The order bounds are uniform over the minimizing set at fixed $q,\kappa$. Section 3 gives a positive mass coefficient along each convergent subsequence. The comoving reading uses the derivative along a moving trajectory, while $Q_v$ uses the lab derivative. The last estimate is for the signed integral.

### The scalar comparison

For a single complex profile $U$ in coordinates $(z,Y)\in\mathbb R\times\mathbb R^2$ set

$$
 H(U)=\int\big(\tfrac12|\nabla U|^2+|U|^2-\kappa W(|U|^2)\big),\quad
 J(U)=\mathrm{Im}\int\bar U\partial_z U,\quad
 e(q)=\inf_{-J(U)=q} H(U).
$$

With $`M=\|U\|_2^2`$, the field $e^{i(q/M)z}U$ has gradient cost lowered by $q^2/(2M)$. Taking its modulus further lowers or preserves that cost. Conversely $e^{-i(q/M)z} f$ has the required charge for any nonnegative $f$ of mass $M$. Hence

```math
 e(q)=\inf_{0\ne f\ge0}\left[H(f)+\frac{q^2}{2\|f\|_2^2}\right].
```

Assume $`e(q)<\sqrt2\,q`$. The number $\sqrt2$ is the free threshold by completing the square in the longitudinal gradient and approaching equality with wide envelopes. To produce strict binding, multiply a fixed real compact envelope $f(X/L)$ by $e^{-i\sqrt2 z}$. The excess of $H$ above $\sqrt2 q$ equals a gradient term of order $L$ minus a positive attraction of order $L^3$, with $`q=\sqrt2 L^3\|f\|_2^2`$. This works for every sufficiently large $q$.

### Compactness used twice

Here is the common argument for the scalar problem and for the full system at any fixed $b<1$. In each case the cost is a coercive quadratic form minus $\kappa\int W(x)$, and stays coercive. For the full problem use

$$
 F_b=\tfrac12\int\left(
 |\Pi+b\partial_1\Phi|^2+
 h^2|\partial_1u|^2+|\nabla_\perp u|^2+
 (3+h^2)|\partial_1v|^2+4|\nabla_\perp v|^2\right)+\int V
$$

and $V\ge(1/2-\kappa)(x+y)$. Denote the infimum at positive constraint $q$ by $I(q)$, and the infimum of purely quadratic cost per positive charge by $\tau$. Then $c q\le I(q)\le\tau q$ for some $c>0$, with even extension by conjugation. On scaling a charge-one state by $\sqrt q$ the cost is concave in $q$ since $q^2x^2/(1+qx)$ is convex. The infimum is therefore concave on the positive axis, continuous and strictly increasing there by the positive linear lower bound.

When $I(q)<\tau q$, any minimizing sequence has $\int W$ bounded away from zero. Under amplitude scaling by $\sqrt\theta$ for $\theta>1$, the extra gain compared with $\theta$ times the original cost is

$$
 \kappa\theta(\theta-1)\int W(x)/(1+\theta x).
$$

This is uniformly positive on that sequence because the $H^1$ bound controls $\int x^3$ and hence the tail of $\int W$. Thus $I(\theta q)<\theta I(q)$. For $`0<p<q`$, either $I(p)=\tau p$ or strict scaling applies at $p$. This proves $`I(q)<I(p)+I(q-p)`$.

After translations and passage to a subsequence there is a nonzero weak limit. Otherwise the largest local slow-field mass on unit cubes tends to zero by local compactness. Interpolation on cubes gives $`\int|u|^{10/3}\le C\sup_K\|u\|_{L^2(K)}^{4/3}\|u\|_{H^1}^2`$ and hence vanishing $L^4$ by interpolation with $L^6$, contrary to the attraction bound. Quadratic costs and charges split into the contributions of limit and remainder up to $o(1)$. So does the attraction, since the bounded Hessian of $W(|u|^2)$ gives a cross error bounded by a constant times the product of the two absolute field values. Use local strong $L^2$ convergence and the small tail of the limit.

If the weak limit has charge $`0<p<q`$, strict subadditivity gives a contradiction. Evenness and monotonicity exclude charges outside $[0,q]$. A nonzero limit of zero charge has positive cost and would leave the remainder the entire original charge. Thus the limit has charge $q$ and the remainder tends strongly to zero by coercivity. This proves attainment and compactness modulo translations. In the full problem, conservation of $F_b,Q$ then gives orbital stability of the minimizing set by the usual exit argument. States at a purported fixed-distance exit for initial data approaching the set would form a minimizing sequence upon a charge correction by factors tending to one. The wave force is globally Lipschitz, so the dynamics exists continuously on the energy space. The argument is at fixed velocity and gives no uniform stability radius as $b$ tends to one.

### The shape of scalar minima

Every scalar minimum up to constant phase is $`U_*=e^{-i\Omega z}f`$, where $f$ minimizes the real expression and $`\Omega=q/\|f\|_2^2`$. Variation gives

$$
 (-\Delta+2-\Omega^2)f=N(f),\qquad
 N(f)=2\kappa[1-(1+|f|^2)^{-2}] f .
$$

Amplitude variation gives $\Omega q=e(q)-\kappa\int |f|^4/(1+|f|^2)^2$, so $0<\Omega<\sqrt2$. The nonlinearity is bounded in absolute value by a constant times $|f|$. Elliptic regularity gives $H^2$ and then smoothness, continuity and decay at infinity. The positive massive Green kernel gives $f>0$. This also justifies the equality case in taking the modulus above, since the remaining phase gradient must vanish. Outside a large ball the coefficient $N(f)/f$ is less than half of $2-\Omega^2$. Comparison with a decaying exponential over radius gives exponential decay.

For clarity, radial symmetry follows without an assumption of uniqueness. Choose any plane bisecting the integral of $f^2$. On one side put the larger of $f$ and its reflection, on the other the smaller. This preserves the distribution of values and the Dirichlet integral by the gradient formulas for maximum and minimum. The new profile minimizes and solves the same equation. In the first half-space its difference from $f$ is nonnegative and solves a linear elliptic equation with bounded zeroth-order coefficient. By the strong maximum principle it is identically zero or strictly positive there. The latter would require the original reflected profile to exceed $f$ throughout that side, contradicting the equal masses. In the zero case the equal masses force equality to the reflection too. Each bisecting plane therefore contains the barycentre of $f^2$, which exists by exponential decay. Such a plane exists in every direction, proving radial symmetry about one point.

## 2 · The contracted coordinate and the exact forced field

At a full minimizer let $\omega$ be the multiplier of $Q$. Variation of $F_b-\omega Q$ gives $\Pi=i\omega\Phi-b\partial_1\Phi$. The motion is $e^{i\omega t}\Phi(X_1-bt,Y)$ by the spatial Euler equation and uniqueness. Define rescaled profiles $U(z,Y)=u(hz,Y), L(z,Y)=v(hz,Y)$ and $\Omega_h=\omega/h$. This section also uses the velocity formula for explicit trials.

**Binding at fixed charge.** Choose $U=e^{-ib\Omega z}f$, $L=0$ with the scalar minimizer from §1 and choose $\omega=h\Omega$ in the trial velocity formula. Since $b^2+h^2=1$, the trial has exactly $Q=q$ and $F_b=h e(q)$. The free threshold $\tau_b$ satisfies $\tau_b/h\to\sqrt2$. To check this, use Fourier variables $(p,\eta)$ dual to $(z,Y)$ and substitute trial multiplier $h\nu$ in the quadratic cost minus multiplier times charge. Completing the velocity square gives the two spatial diagonals and off-diagonal $-1$,

```math
\begin{aligned}
 A_h&=2-h^2\nu^2+2b\nu p+p^2+|\eta|^2
     =2-\nu^2+(p+b\nu)^2+|\eta|^2,\\
 D_h&=2-h^2\nu^2+2b\nu p+(3+h^2)p^2/h^2+4|\eta|^2 .
\end{aligned}
```

The single slow field alone gives $\tau_b\le\sqrt2 h$. For $\nu$ in any fixed closed subinterval of $[0,\sqrt2)$ there is a constant $c>0$ such that for all sufficiently small $h$,

$$
 A_h D_h-1\ \ge\
 c(1+p^2+|\eta|^2)(1+p^2/h^2+|\eta|^2). \tag{1}
$$

Indeed the first diagonal bounds its factor by the completed square, and completing half the second longitudinal square gives $D_h\ge 2-O(h^2)+p^2/h^2+4|\eta|^2$. For sufficiently small fixed $|p|$ both diagonals exceed $1.8$. Elsewhere the second tends uniformly to infinity. This proves (1) and $\tau_b\ge h\nu$ for each such $\nu$. The scalar trial then ensures strict binding and the compactness argument applies. At a minimizer amplitude variation gives

$$
 0<\omega q=F_b-\kappa\int x^2/(1+x)^2\le h e(q).
$$

Here the positivity follows because $W+x^2/(1+x)^2=x[1-(1+x)^{-2}]\le x$ and the quadratic potential dominates $(x+y)/2$. Consequently (1) applies uniformly at $\nu=\Omega_h\le e(q)/q<\sqrt2$.

**The exact Fourier layer.** Use the unitary transform with kernel $(2\pi)^{-3/2}e^{-i(pz+\eta\cdot Y)}$. In the rest of the calculation set $\nu=\Omega_h$. The profile equations are $A_h\widehat U-\widehat L=\widehat{N(U)}$ and $D_h\widehat L-\widehat U=0$. Thus

$$
 \widehat L=\frac{\widehat{N(U)}}{A_hD_h-1},\qquad
 \widehat U=\frac{\widehat{N(U)}+\widehat L}{A_h}. \tag{2}
$$

The energy bound divided by $h$ controls $`\|U\|_{H^1}`$ and $`\|L\|_{H^1}`$ uniformly. Since $|N(U)|\le4\kappa |U|^3$, the source is bounded in $L^1\cap L^2$. In particular its transform is uniformly bounded. On writing $p=h\zeta$, equations (1) and (2) imply

$$
 |\widehat L(h\zeta,\eta)|\le
 \frac{C}{(1+|\eta|^2)(1+\zeta^2+|\eta|^2)} . \tag{3}
$$

The right side is integrable, and its square times $1+\zeta^2+|\eta|^2$ is integrable. Integrating in $\zeta$ first verifies both claims. Plancherel and Fourier inversion now give

```math
 \|L\|_2^2+\|\nabla_Y L\|_2^2+h^{-2}\|\partial_z L\|_2^2=O(h),
 \qquad \|L\|_\infty=O(h).
```

In particular $J(L)=O(h^2)$. In the rescaled variables,

```math
 q=h^2\Omega_h(\|U\|_2^2+\|L\|_2^2)-b[J(U)+J(L)],\qquad
 F_b/h=H(U)+o(1).
```

The second equality follows from the completed energy in §1. The fast gradients contribute $O(h)$ and the mixing integral tends to zero by Cauchy–Schwarz. Thus $-J(U)\to q$. Correcting the amplitude by a factor tending to one and using $F_b/h\le e(q)$ gives $F_b/h\to e(q)$. Along any sequence $h\to0$ we can take a subsequence, translate both profiles together and choose a common phase so $`U\to U_*`$ in $H^1$ by scalar compactness.

Along a further subsequence $\Omega_h$ converges. Equation (2) then identifies its limit with $\Omega$. Indeed the limiting equation for $`U_*`$ has multiplier $2+p^2+|\eta|^2+2(\lim\Omega_h)p$, and the scalar equation after the phase ramp has the same expression with $\Omega$. A difference would force $`\widehat U_*`$ onto $p=0$, impossible in $L^2$ for a nonzero field.

## 3 · What remains on the original scale

Take the translated, phase-adjusted subsequence of §2. Let $`n=\widehat{N(U_*)}`$ and

$$
 K(\zeta,\eta)=(2+|\eta|^2)(2+3\zeta^2+4|\eta|^2)-1 .
$$

The physical fast profile has transform $h\widehat L(h\zeta,\eta)$. Strong $L^3$ convergence of $U$ gives strong $L^1$ convergence of $N(U)$ since its derivative is bounded by $C|U|^2$. The source transforms converge uniformly. At each fixed $(\zeta,\eta)$ the denominator in (2) at $p=h\zeta$ tends to $K$. Dominated convergence using (3) proves

$$
 \boxed{\frac{v}{h}\longrightarrow g\quad\text{in } H^1(\mathbb R^3),\qquad
 \widehat g(\zeta,\eta)=\frac{n(0,\eta)}{K(\zeta,\eta)} .} \tag{4}
$$

This convergence uses the original spatial coordinates, with the translations understood as above. It also holds uniformly by the integrable bound (3). The slow core has longitudinal scale $h$ in these coordinates. For the fast field, a thin layer $p=O(h)$ in the rescaled Fourier variable produces a finite shape on the original length scale. Taking the large-wave-number approximation $D_h^{-1}=O(h^2)$ for fixed $p\ne0$ before integrating would miss this contribution.

**Strictly positive coefficient.** The source $`N(U_*)=e^{-i\Omega z}N(f)`$ has a radial, exponentially decaying envelope, nonzero by positivity of $f$. Hence $n(0,\eta)$ samples the radial Fourier transform of $N(f)$ at radii $\sqrt{\Omega^2+|\eta|^2}$. That radial transform is analytic on the real line since the exponential decay permits a complex strip in the Fourier integral along any axis. It cannot vanish on the whole interval $[\Omega,\infty)$ without vanishing everywhere. Thus

```math
 \lim\frac{\|v\|_2^2}{a}=\|g\|_2^2
 =\int_{\mathbb R\times\mathbb R^2}\frac{|n(0,\eta)|^2}{K(\zeta,\eta)^2}\,d\zeta\,d\eta>0 .
```

Every sequence has such a subsequence with a strictly positive limit. Together with the upper bound this proves the two-sided order uniformly over minimizers, without assuming uniqueness of $f$. Similarly $`\|u\|_2^2/h\to\|f\|_2^2`$ along the subsequence.

**Two readings.** At a comoving site the derivative $\partial_t+b\partial_1$ gives exactly $i\omega v$. The comoving oriented reading integrated over the whole field divided by $h^3$ thus tends to $`\Omega\|g\|_2^2>0`$. A fixed region with $\int_{\rm region}|g|^2>0$ also retains that order on the chosen subsequence. The lab derivative includes $-b\partial_1 v$. The limit $g$ is real in the chosen phase convention, since the source envelope has real radial transform and $K$ is even. The strong convergence in (4) gives

```math
 \frac{Q_v}{h^2}=\omega\|v/h\|_2^2
 -b\,\mathrm{Im}\int\overline{(v/h)}\,\partial_1(v/h)
 \longrightarrow 0 .
```

This proves the stated $o(a)$ bound along all sequences. The same cancellation holds in any fixed region after centring. The analysis does not determine the next coefficient of the lab charge. The positive comoving reading still shrinks to zero. An observer with a fixed absolute sensitivity may lose access to this second part of the record despite survival of the whole pair.

### Numerical scope

[The numerical check](halo.py) inserts the Fourier source $\exp(-[(p+1)^2+|\eta|^2]/2)$ with $\Omega_h=1$ into the *linear response* (2). This choice permits a direct comparison with (4) and isolates the low-frequency contribution. The [saved values](halo.txt) give the mass coefficient, the fraction from $|p|\le8h$, the lab cancellation and convergence of the rescaled field in $H^1$. The source is synthetic. Its use neither solves the nonlinear variational problem numerically nor provides physical data.
