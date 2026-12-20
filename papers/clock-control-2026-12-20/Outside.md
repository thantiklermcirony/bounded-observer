# What can a second meter see outside a quiet source?

[The compact control](TensorChoice.md) · [Universal coupling](LightTest.md) · [Spherical transfer](Charge.md) · [Calculation](Outside.py) · [Output](Outside.txt)

Take the control that tests the trace and the longitudinal components together. Run it as a source. Put a copy far enough away that the first run is over before the second begins. Time the copy for the arrival of a light signal.

* In linearized Einstein gravity the change in the unbounded exterior is a coordinate change. An exterior meter sees no curvature change, pulse memory or integrated response to the change in stress.
* For the Newton-normalized massless scalar of LightTest the delayed copy must respond. It measures a strictly positive squared norm. Every positive admixture of this scalar survives in the exact mean. Finite precision limits its detection.
* A separated test cannot determine what happens where the stress is applied. Allow calibrated overlap and the same source shape, translated in spacetime, determines the complete linear response within a specified class. We give a finite version when a bound on derivative order is available.

**[P] Scope.** All statements refer to the change from a common background, at linear order about Minkowski space with retarded conditions. We first calculate the Einstein field directly. The inverse result later assumes universal Lorentz-invariant stress coupling with a simple massless pole and local polynomial corrections. We do not assume a vacuum noise law or Gaussian statistics for that result. Conversely the more general noise argument of [TensorChoice](TensorChoice.md) does not need this spacetime response class. These tests have different premises. The ability to prepare and measure the specified stress combinations is an additional physical assumption.

## 1. The conserved source

Use signature $(-,+,+,+)$, $c=1$, $L=\partial_t^2-\Delta$ and $\mathcal D=L_{\rm ret}^{-1}$. For a real compact smooth function $f$ set
$$
 b=\ell a,\quad |a|=1,\quad v_i=b_i f,\quad d=\nabla\cdot v,\quad \Phi=f+d,\qquad
 F_{ij}=\delta_{ij}f+\tfrac12(\partial_i v_j+\partial_j v_i).
$$
Here $\ell>0$. This is the control of TensorChoice. In the stress normalization of [Tides](Tides.md) the actual signed perturbation is

```math
 \begin{aligned}
 S^{00}&=\partial_i\partial_j F_{ij}=\Delta\Phi,\\
 S^{0i}&=-\partial_t\partial_j F_{ij}
       =-\partial_i\dot f-\tfrac12(\Delta\dot v_i+\partial_i\dot d),\\
 S^{ij}&=\ddot F_{ij},\qquad
 \tau=S^\mu{}_\mu=L\Phi+2\ddot f .
 \end{aligned}
```

Every divergence vanishes by commuting derivatives. The total energy, momentum, energy dipole and angular momentum changes vanish at each time by integration by parts and symmetry. The second moment is $2\delta_{ij}\int f(t,x)d^3x$. The gradient term contributes no net second moment. The integrated scalar charge $`-\int\tau\,d^3x=-3\partial_t^2\int f\,d^3x`$ can vary while energy is conserved. All parts of the source, including any supports and stores that change, must be included in $S$. A perturbation by itself need not have positive density.

## 2. The complete metric in the Einstein calculation

Use the Lorenz gauge retarded solution $h^E_{\mu\nu}=16\pi G\mathcal D(S_{\mu\nu}-\eta_{\mu\nu}\tau/2)$. Then

```math
 \boxed{\,h^E_{\mu\nu}/(16\pi G)=H_{\mu\nu}+\partial_\mu\xi_\nu+\partial_\nu\xi_\mu\,}
```

with the compact representative and gauge vector
$$
 H_{00}=-\Phi/2,\qquad H_{0i}=-\dot v_i/2,\qquad
 H_{ij}=-\delta_{ij}\Phi/2,\qquad
 \xi_0=\mathcal D\partial_t(f+d/2),\qquad
 \xi_i=\mathcal D\ddot v_i/2 .
$$
Apply $L$ to the right side. The result is exactly the lower-index trace reversal of $S$. The zero past fixes the solution. In particular the derivative terms can propagate in this gauge even when all the curvature is confined. No long-wavelength expansion, radial symmetry or slow switch was used. The formula for the metric also holds for any compact vector $v$ independent of $f$.

A compact conserved receiving stress $D^{\mu\nu}$ measures the action

```math
 \tfrac12\int D^{\mu\nu} h^E_{\mu\nu}\,d^4x
 =8\pi G\int D^{\mu\nu}H_{\mu\nu}\,d^4x .
```

The gauge terms integrate to zero. The change vanishes outside the support of the controls in the gauge $16\pi G H$. This includes the near exterior during the pulse. A path crossing the material may still register curvature. The zero exterior statement applies to physical comparisons in that region with the same initial conditions. A coordinate value at an endpoint held fixed through a gauge change need not be such a comparison.

### Which exterior?

For $v=b f$ there is a stronger statement. The representative $H$ vanishes on the whole unbounded connected component of spacetime outside $`\mathrm{supp}\, S`$. On a vacuum patch, contract $S^{ij}$ twice with a unit vector perpendicular to $b$ to get $\ddot f=0$. Thus $\ddot\Phi=0$ and $\Delta\Phi=0$. Locally $\Phi$ is affine in time with harmonic spatial coefficients, hence real analytic there. On the unbounded component it is zero by continuation from outside the compact controls. With $\Phi=0$, the mixed equations give
$$
 \nabla\dot f+b\Delta\dot f=0,\qquad b\cdot\nabla\dot f=-\dot f .
$$
Consequently $\nabla\dot f=-b\dot f/|b|^2$ and $\partial_t\dot f=0$. The function $e^{b\cdot x/|b|^2}\dot f$ is constant on that component and must vanish. This also removes $H_{0i}$. If $b=0$ the mixed entry already vanishes.

One cannot replace the unbounded component by every point where $S=0$. Take a smooth compact $f$ that equals $1/r$ on an open annulus during a time plateau, regularized at smaller radii and cut off at larger radii. Throughout that part of the annulus $S=0$ but $`R^{(1)}_{0i0j}=4\pi G\partial_i\partial_j\Phi`$ need not vanish. For $b=\ell e_1$ on the positive axis the 11 Hessian entry there is $2/r^3-6\ell/r^4$. A vacuum cavity can be surrounded in spacetime by the changing source. This is why temporal separation or disjoint **control** supports are useful when invoking silence.

## 3. A scalar that cannot hide from a delayed copy

Adopt the pole assumptions of [LightTest](LightTest.md) with $G>0$ fixed by slow attraction. A fraction $\sigma=(1-\gamma)/2$ of the Newtonian strength can couple to the transverse trace. Positivity gives $0\le\sigma\le1$. Up to pure gauge and local terms the response is

```math
 h=(1-\sigma)h^E+\sigma h^0,\qquad
 h^0_{\mu\nu}=8\pi G\,\eta_{\mu\nu}\mathcal D\tau
             =8\pi G\,\eta_{\mu\nu}(\Phi+2\mathcal D\ddot f).
```

**The gradient part alone is blind to both poles outside the controls.** Its trace is $Ld$. The trace part of $F$ is what distinguishes the scalar. Other sectors invisible to universal conserved stresses are unconstrained. Additional ranges, preferred directions or independent material charges would invalidate this classification.

Let the receiver be a translated copy. Use $y=(t,\mathbf y)$ and let

```math
 C(y)=\tfrac12\int S^{\mu\nu}(x-y)h_{\mu\nu}[S]\,(x)\,d^4x,\qquad
 f^\vee(x)=f(-x),\qquad K=\mathrm{supp}\, f .
```

Here $C$ is a calibrated retarded response in action units. A phase experiment must determine its sign, coupling and phase convention. For disjoint control supports, $y\notin K-K$, every polynomial contact term vanishes. The Einstein contribution vanishes too. In the trace pairing each factor $L\Phi$ cancels the retarded inverse and leaves only another local term. Exactly

```math
 C(y)=16\pi G\sigma\,\partial_t^4\mathcal D(f^\vee*f)(y)
 \qquad (y\notin K-K).
```

Now impose the radial spatial symmetry of TensorChoice at each time. Take spatial radius $d_0$, time duration $T_0$, and assume $`F_*=\int f\,d^4x\ne0`$. For any direction $n$ put
$$
 g(u)=\int f(u+n\cdot x,x)d^3x,\qquad
 A(s)=\int g(u+s)g(u)du,\qquad D=T_0+2d_0 .
$$
The profile $g$ does not depend on $n$, has integral $`F_*`$ and fits an interval of length $D$. For $R>2d_0$ the exact response is

```math
 \boxed{\quad C(R+s,Rn)=\frac{4G\sigma}{R}A^{(4)}(s)
 =\frac{4G\sigma}{R}\int g''(u+s)g''(u)\,du .\quad} \tag{1}
```

For the proof transform in time. The outgoing Green function is $e^{i\omega R}/(4\pi R)$. Averaging over a shell of radius $`r<R`$ multiplies it by $\sin(\omega r)/(\omega r)$, by integrating in the distance to the receiver. Apply this twice, permissible since the two balls are disjoint. The factors for $f^\vee,f$ then give $|\widehat g(\omega)|^2$. This argument also covers a nonseparable radial space and time profile.

**One strictly later measurement.** Choose $R>\max(2d_0,T_0)$ and set $s=0$. The receiver begins after the sender finishes. Equation (1) is positive for every $\sigma>0$ because a compact affine $g$ would vanish, contrary to $`F_*\ne0`$. In fact

```math
 C(R,Rn)\ge\frac{2880 G\sigma F_*^2}{R D^5}.
```

To see this, pair $g''$ with the shifted degree-two Legendre polynomial on its interval. The integral is $`12 F_*/D^2`$ by parts and the polynomial's squared norm is $D/5$. Apply Cauchy–Schwarz. Thus **zero response in this single configuration is equivalent to the Einstein pole** in this class. No hypothesis on the order of contact derivatives is needed.

## 4. Timing and size

Translation in the $L^2$ norm gives

```math
 A^{(4)}(0)-A^{(4)}(s)
 =\tfrac12\|g''(\cdot+s)-g''\|_2^2
 \le\tfrac12s^2\|g'''\|_2^2 .
```

There is also a way to remove an unknown constant timing offset without finding the peak. Measure over $[-B,B]$ in nominal lag, covering the true support even with that offset. Integrating by parts four times gives

```math
 \int_{-B}^B P(s)\,C(R+s,Rn)\,ds=\frac{96G\sigma}{R}F_*^2
```

for **any monic quartic** $P$. All lower moments vanish. This is why a plain integral over the entire response would see zero. A time shift adds only lower powers to the weight. One compact receiver can implement the weighted integral by linear superposition if that operation is available. To keep all shifted receivers later than the source, allow $R>T_0+B$ plus the maximum timing offset.

For a uniform absolute error bound $\varepsilon$ on the response, take
$$
 P(s)=s^4-\tfrac34B^2s^2+B^4/16 .
$$
Its absolute integral on the window is $B^5/8$, so the inferred scalar fraction changes by at most $`R B^5\varepsilon/(768G F_*^2)`$. This is optimal among monic quartics for that error model. After rescaling to $[-1,1]$ the sign of this polynomial integrates to zero against degrees zero through three. The positive roots are $(\sqrt5\pm1)/4$. The checker integrates the signed moments exactly. For any other monic quartic the integral against that sign is unchanged and cannot exceed its absolute integral.

**Numerical scale.** Use the pulse of [Charge](Charge.md), $f=q b_4(t/T) W(x)/2$, up to a time translation, $q^2=\hbar T^4/(128G)$. Use the six shells of radius $T/120$ and $R=5T$. For (1) only the finite derivatives displayed here are needed. This spline example follows by smooth approximation. For a law allowing arbitrarily high contact derivatives use genuinely smooth controls for overlap tests.

Let $U$ sum twelve independent uniforms on $[-1/120,1/120]$. The shifted spline autocorrelation in [Pair](Pair.md) gives

```math
 \begin{aligned}
 \|g''\|_2^2&=\frac{q^2}{4T^3}
  \mathbb E[8/3-10U^2+(35/6)|U|^3],\\
 \|g'''\|_2^2&=\frac{q^2}{4T^5}\mathbb E[20-35|U|].
 \end{aligned}
```

Consequently the centred response is $`C/\hbar\simeq0.004162392876\,\sigma`$. At least half remains for a timing error up to $0.36T$. Under the conditional radio-delay window in LightTest the centred response would be below $5.21\cdot10^{-8}$ in these units. This is an action divided by $\hbar$, prior to any conversion to a two-sign phase or meter output. We have no demonstration of this measurement accuracy.

## 5. Include contacts and test the field equation

The exterior result is limited. For instance, adding $8\pi G c_0 S_{\mu\nu}$ to the metric for a constant $c_0$ is local. It changes no separated response and generally spoils the Einstein equation in matter. We can sharpen the implication if overlapping response measurements are admitted.

Use the full linear class, modulo pure gradients,

```math
 h_{\mu\nu}[T]=8\pi G\left[
  (1+\gamma)\mathcal D T_{\mu\nu}-\gamma\eta_{\mu\nu}\mathcal D T^\alpha{}_\alpha
  +P(L)T_{\mu\nu}+Q(L)\eta_{\mu\nu}T^\alpha{}_\alpha\right].
```

Here $T$ is any conserved source, $P,Q$ are arbitrary real finite polynomials and the earlier lag weight is no longer used. This is the reciprocal Lorentz-invariant class with one simple pole and polynomial contacts of LightTest. Momentum factors on an exposed index vanish on conserved tests. The only contractions left are the full pairing and product of traces. We require that the same measured metric and couplings apply inside matter, and that direct material interactions can be distinguished from its response. This assumption is substantial. The on-shell commutator or a vacuum noise measurement cannot determine the polynomial contacts.

**Equivalence.** For fixed $G$ in this class, the following conditions imply one another.

1. The one measured function $L_y C(y)$ agrees with the Einstein prediction on a neighbourhood of the compact set $K-K$.
2. $\gamma=1$ and $P=Q=0$.
3. The retarded linear law satisfies $`G^{(1)}_{\mu\nu}[h]=8\pi G T_{\mu\nu}`$ for every compact conserved source, including where the source is nonzero.

For condition 1 the reference Einstein action is just $8\pi G\int S^{\mu\nu}(x-y)H_{\mu\nu}(x)d^4x$ from section 2. There is a continuum of translations in this statement. The compactness comes from applying $L$ to the response. We next give a finite version for known derivative order.

**Proof.** Use the Fourier convention $e^{-i\omega t+i k\cdot x}$ for plane waves. Write $z=|k|^2-\omega^2$. Define the contractions $X,Y$ of the Fourier symbols of the test stress with its conjugate, with the common $|\widehat f|^2$ removed. For $w=\omega^2$, $p=b\cdot k$,

```math
 \begin{aligned}
 X&=z^2+2w^2+z\left[(|k|^2-w/2)p^2-\ell^2 w|k|^2/2\right],\\
 Y&=(z-2w)^2+z^2p^2 .
 \end{aligned}
```

$X$ uses Lorentz contraction of the two tensors, including the two negative mixed terms. $Y$ uses the traces. Both are polynomial identities checked from section 1. For $D_C=L_y C$,
$$
 \widehat D_C=4\pi G|\widehat f|^2
   [U(z)X+V(z)Y],\qquad
 U(z)=1+\gamma+zP(z),\quad V(z)=-\gamma+zQ(z). \tag{2}
$$
This distribution in position space is supported in $K-K$ because $L\mathcal D=1$ and the other terms are differential. At the same $z=2t^2$ take two frequency and momentum pairs, with a unit vector $e$ perpendicular to $b$,

```math
 \begin{array}{c|c|c}
  (\omega,k)&X&Y\\ \hline
  (0,\sqrt2\,t e)&4t^4&4t^4\\
  (t,\sqrt3\,t e)&(6-3\ell^2t^2)t^4&0 .
 \end{array}
```

Both filters are nonzero for all sufficiently small $t$ since $`F_*\ne0`$. The second row determines $U$ and the first then determines $V$ on a nonempty interval. Matching the Einstein response gives $U=2,V=-1$ there. Polynomial identity gives the same values everywhere and condition 2 follows. This source tests both independent off-shell contractions even though it is silent on the Einstein wave cone.

Condition 2 gives the usual trace-reversed retarded solution in harmonic gauge and hence condition 3. Conversely, with the same initial conditions, two solutions of the linearized Einstein equation differ only by gauge. One can put their difference in harmonic gauge with a retarded gauge vector and solve the homogeneous wave equation with zero past. Conserved tests remove the gauge term, giving condition 1.

### Finite measurements and their limitations

If both contact degrees are at most $m$, then $m+2$ distinct small positive values of $t$ in the table suffice by interpolation in $z$. Each Fourier value in (2) is real. A single real compact receiving pattern can measure it. Choose a smooth cutoff equal to one on a neighbourhood of $K-K$, multiply by the cosine of the indicated spacetime phase and apply $L$ to that weight. Superpose the translated test stresses with the resulting real weight. Integration by parts gives the desired number. This is a matched source and readout **throughout** the overlap. It cannot be replaced by a kick followed only later by a readout. Small $t$ also amplifies absolute measurement errors through the $t^4$ divisor.

Even when $G$ is unknown there is a compact normalization test. For a dimensionless pair $p=(\omega,k)$ define

```math
 J(p)=\frac{1}{24 F_*^2}\int (\omega t-k\cdot y)^4 D_C(t,y)\,dt\,d^3y .
```

Use the same cutoff procedure. Equation (2) starts at fourth order in the Fourier scale along each ray. Contact corrections first enter at sixth order. Reading the fourth-order coefficient gives
$$
 J(0,\sqrt2 e)=16\pi G,\qquad J(1,n)=16\pi G\sigma\quad (|n|=1).
$$
Their ratio measures the scalar fraction independently of every polynomial contact coefficient. The null-ray moment is consistent with the exterior result. Its quartic weight is annihilated by $L$ where the cutoff is constant. After integration by parts the receiver for this moment therefore uses only shifts outside $K-K$. Disjoint here means in spacetime. The receiver need not be strictly later unless we choose the cutoff accordingly. For instance take a large spacetime ball, leaving the cutoff constant on its interior. Only the future light cone broadened by the compact set $K-K$ can meet the transition shell in the response. Retaining a smooth neighbourhood of that portion suffices and allows positive time and distance gaps. This particular separated construction works even without radial symmetry or a far-field limit.

With no known derivative cap a finite list of linear readings cannot generally certify condition 1. Already in the one-polynomial subfamily $Q=0$, $N$ independent real constraints on $P$ admit a nonzero null polynomial of degree at most $N$. Adding it to the Einstein law does not alter the pole or its positivity. It will fail the full compact translation test. Conversely, an extra nonlocal response, a different matter coupling or an unmeasured sector falls outside the equivalence. These arguments isolate what would establish the **linear** Einstein equation under explicit assumptions. They leave the nonlinear equations and the physical preparation of the controls open.

[Outside.py](Outside.py) verifies the differential identities and contractions as exact polynomials, the radial example and lag-weight constants by exact moments, and a sample two-ray recovery of independent contact terms. The geometric and operator arguments are written derivations.
