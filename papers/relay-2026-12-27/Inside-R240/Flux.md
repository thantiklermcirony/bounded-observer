# The cost of keeping a channel open

**Daniel John Murray · The Bounded Observer · R240 · Analytical manuscript for review**

[Research guide](README.md) · [Independent checks](flux.py) · [Transcript](flux.txt)

## 1 · A change of material changes the answer

R239 found a material that read transverse area correctly and transmitted two opposite signals intact. It failed when disturbed. The original interaction allowed propagation beyond the light cone. A proposed repair produced an instability at arbitrarily short wavelengths. Crucially the material had no restoring force against a bend along the line of transmission.

Here two labels define a dynamical conserved flux. A bend costs energy. In a specified family we can calculate exactly how much signal the tension can support, how gravity records the cost, and what goes wrong at the maximum load.

For two crossing signals of field lengths $\ell_+,\ell_-$, let $A$ be the area of a transverse symmetry orbit and $\Delta A$ its mixed difference across the four corners of the crossing. Under the hypotheses below,

$$
 \boxed{4\Delta A>\ell_+\ell_- .}
$$

This is a strict, sharp bound in the family. A quadratic flux energy and an equal mixture of two kinetic terms give the optimal local envelope. Approaching that envelope drives a physical shear speed towards zero. A minimum response speed increases the cost. These are conditional selection results. Neither maximizing throughput nor the assumed material family follows from bounded observation alone.

The order of the argument matters. Sections 2 through 5 treat all directions of high-frequency perturbation, including ones absent in the symmetric geometry. Sections 6 through 9 couple the medium to gravity and derive the area law, its sharpness and the readout conditions.

## 2 · The covariant model

Use $+---$, $8\pi G=c_{\rm light}=1$. Introduce two scalar labels $X^I$, $I=1,2$, whose gradients span a spacelike plane. Define

$$
 H=dX^1\wedge dX^2,\quad M^{IJ}=-\nabla X^I\cdot\nabla X^J,\quad
 b=\sqrt{\det M}=\sqrt{H_{ab}H^{ab}/2},\quad
 C_s^I=\nabla X^I\cdot\nabla\theta_s .
$$

Here $s=\pm1$ labels two independent scalar channels with fixed positive calibrations $f_s$. The matter Lagrangian per unit proper volume is

```math
 \mathcal L=-\rho(b)+\frac b2\sum_s f_s^2\left[
  \nabla\theta_s\cdot\nabla\theta_s+\alpha\, C_s^{\mathsf T}M^{-1}C_s\right].
```

The flux is closed, $dH=0$, by construction. The labels have their own Euler equations. There is no constraint tying them to the current of a separate observer. Relabellings preserving oriented area leave the action invariant. The two-form and its magnitude determine the transverse projection. Observable local perturbations can therefore be expressed through the flux and the signal differentials. A fixed coordinate spacing of the labels alone has no physical significance.

The two terms at $\alpha=0,1$ use respectively the full inverse metric and its restriction to the Lorentzian plane tangent to the sheets of constant labels. Intermediate $\alpha$ mixes these two choices. We take a constant mixing parameter. Require $\rho'>0$. The background has signal gradients tangent to the sheets, one null in each direction. At such a point the signal invariants and $C_s$ vanish. The signal stress is the sum of the two null stresses. Metric and label variations of the kinetic coefficients multiply vanishing contractions here. The flux alone has rest density $\rho$, longitudinal pressure $-\rho$ and transverse pressure $b\rho'-\rho$. These follow by varying $\sqrt{-g}\rho(b)$ or by changing the longitudinal length and transverse area at fixed label flux.

The two tests of the carrier are distinct.

1. The coefficient $b$ cancels transverse dilation on the chosen solutions. It permits undistorted passage of arbitrary profiles even with unequal transverse stretches.
2. The derivatives of $b$ and the transverse projection enter the propagation of perturbations. Suppressing them would hide the speed and stability tests below.

## 3 · Principal action in a local physical frame

Choose an orthonormal frame adapted to the flux. Write the signal gradients $`K_s(dt-s\,dz)`$ and the transverse displacement as $\xi$. Locally change the label basis to unit background gradients when taking relative variations, retaining $b$ for the actual background magnitude. Define

```math
 R=\sqrt{b\rho'}\,\xi,\quad v_s=f_s\sqrt b\,\delta\theta_s,\quad
 g_s=\frac{f_s K_s}{\sqrt{\rho'}},\quad c^2=\frac{b\rho''}{\rho'},\quad
 q=1-\alpha,\quad D_s=\partial_t+s\partial_z .
```

Here $R$ has two components and is unrelated to the area symbol $A$. Primes on the density are derivatives with respect to $b$. Freezing coefficients, the quadratic principal Lagrangian, up to a divergence, is

```math
 \begin{aligned}
 2\mathcal L_2={}& |R_t|^2-|R_z|^2-c^2(\mathrm{div}_\perp R)^2\\
 &+\sum_s\left[
 v_{s,t}^2-v_{s,z}^2-q|\nabla_\perp v_s|^2
 +\alpha g_s^2|D_sR|^2
 -2qg_s(\mathrm{div}_\perp R)D_s v_s\right].
 \end{aligned}
```

For the expansion, $\delta X^I=-\xi^I$ in the unit basis. The relative change in $b$ through order two is

```math
 -\mathrm{div}_\perp\xi+\det(\partial_\perp\xi)
 +\tfrac12(|\xi_z|^2-|\xi_t|^2).
```

The transverse determinant integrates to a boundary term at frozen coefficients. The $-\rho$ term gives the first line, including the axial restoring force $-|R_z|^2$. The signal coefficient supplies $`-2g_s(\mathrm{div}_\perp R)D_s v_s`$. The projection adds $\alpha|\nabla_\perp v_s+g_sD_s R|^2$. Integrating its mixed term twice gives the expression above. The [script](flux.py) independently varies the covariant action on rank-one changes of the gradients.

Put $m=|k_\perp|$, $z_0=k_z$, $u_0=\omega^2-z_0^2$ and define

$$
 L=\sum_s g_s^2(\omega-sz_0)^2,\quad
 P=u_0+\alpha L,\quad B=u_0-qm^2 .
$$

The shear displacement orthogonal to $k_\perp$ gives $P$. The three other variables have diagonal $P-c^2m^2,B,B$ and off-diagonal entries $q m g_s(\omega-sz_0)$ between the longitudinal transverse displacement and each signal. Taking the determinant gives the complete polynomial

```math
 P B\,\big[(u_0-c^2m^2)B+(\alpha u_0-qm^2)L\big].
```

At $m=0$ either transverse basis works. There is no division by $B$, $P$, $\omega$ or a wave number in this calculation.

## 4 · Necessary restrictions and a selected action

Require real causal modes and a nondegenerate evolution of the physical flux and all first signal derivatives through zero load and through nonzero overlap. At zero load this requires $`0<c^2\le1`$ and $`0<q\le1`$. A negative squared speed gives a growing mode. Zero compressive speed at $k_z=0$ permits a velocity to generate a density derivative proportional to wave number times time. The analogous problem for $q=0$ affects transverse signal gradients. We count those gradients amongst the physical data.

At any nonzero load $\alpha<1/2$ fails the cone test. Take $z_0\ne0$ and choose the sign of the metric-null frequency so $L$ has a positive limit as $m$ tends to zero. The bracket at $u_0=m^2$ is

$$
 \alpha(1-c^2)m^4+(2\alpha-1)m^2 L .
$$

For sufficiently small $m>0$ this is negative. At large frequency it is positive. Hence there is a timelike characteristic covector with speed greater than one. Testing only exactly axial or exactly transverse modes could miss this obstruction.

The axial shear discriminant of $P$ as a polynomial in $\omega$ is $4z_0^2(1-4\alpha^2 g_+^2g_-^2)$. Consequently

$$
 \boxed{\tfrac12\le\alpha<1,\qquad
 \chi=2\alpha |g_+g_-|<1}
$$

are necessary. The product is invariant under boosts along the flux. At equality a frame with equal squared amplitudes gives a shear equation proportional to $R_{tt}=0$. For nonzero axial wave number the physical tilt $R_z$ then grows as wave number times time from an initial velocity. Thus a repeated real frequency at the boundary does not furnish a uniform first-order estimate. Above the boundary there are complex frequencies.

One way of selecting the parameters is to demand a metric-null root for every direction and arbitrary small nonzero null backgrounds. At generic oblique directions only the bracket can vanish on the metric cone. The two coefficients in its displayed value must separately vanish. This selects $\alpha=1/2$ and $c^2=1$, hence $\rho=\kappa b^2/2+\Lambda$ on the tested density interval, $\kappa>0$. Section 7 gives a separate optimization argument without the demand for a metric-null root.

The quadratic part of this density is the magnetic energy of the decomposable two-form $H$. The equations vary two potentials defining that flux. This restriction does not give the complete vacuum Maxwell theory or select the particle content of electromagnetism.

## 5 · Sufficiency requires an energy estimate

For the selected action $c^2=1,\ \alpha=1/2$, the complete determinant factors as

```math
 P\, (u_0-m^2/2)\, (u_0-m^2)\, (P-m^2/2).
```

Choose a longitudinal boost so $G=g_+^2+g_-^2<2$. It exists precisely at $\chi<1$. With both waves present the balanced frame minimizes $G$ at $2|g_+g_-|$. With only one wave present a finite boost makes $G$ as small as needed. In the balanced frame $P=(1+\chi)\omega^2-(1-\chi)z_0^2$. Thus all four factors are causal, with exactly one full metric cone at generic nonzero loading. The shear factor has no transverse spatial derivative. Its axial speed squared is

$$
 v_T^2=\frac{1-\chi}{1+\chi}.
$$

In a general frame no factor vanishes for a timelike covector since $L\ge0$.

It is important to check repeated roots. Use four velocities $U=(R_t,v_{+,t},v_{-,t})$ with two components in $R_t$, and nine strains $`W=(R_z,\mathrm{div}_\perp R,\nabla v_+,\nabla v_-)`$. The signal gradients here are spatial. Together the five material variables describe the independent changes of the simple flux $H$ and the remaining eight describe both signal differentials. No norm on a static area-preserving relabelling is imposed. The energy density obtained by the time Legendre transform is

```math
 \begin{aligned}
 2\mathcal E={}&(1+\alpha G)|R_t|^2+\sum_s v_{s,t}^2
 +(1-\alpha G)|R_z|^2 +(c^2-q^2G)(\mathrm{div}_\perp R)^2\\
 &+\sum_s\big[(v_{s,z}+q s g_s\mathrm{div}_\perp R)^2
                   +q|\nabla_\perp v_s|^2\big] .
 \end{aligned}
```

It is positive definite for the selected action at $G<2$. To see symmetry explicitly, write $W=D^j\partial_j(R,v_+,v_-)$ and $\mathcal L_2=U^\mathsf T A_0U/2+U^\mathsf T B_0W-W^\mathsf T C_0W/2$. The equations use $\partial_t W=D^j\partial_jU$. The time matrix is $\mathrm{diag}(A_0,C_0)$ and the spatial matrices are symmetric,

```math
 \begin{pmatrix}
 B_0D^j+(B_0D^j)^\mathsf T & -(D^j)^\mathsf T C_0\\
 -C_0D^j&0
 \end{pmatrix}.
```

Nonzero characteristic speeds are precisely those of the second-order polynomial, by elimination. The extra zero speeds of the enlarged system do not form Jordan blocks because the time matrix is positive definite. Curl constraints and $`\partial_z\mathrm{div}_\perp R=\mathrm{div}_\perp R_z`$ propagate. Equivalently the physical flux equations are $dH=0$, $H\wedge H=0$ and $H_{ab}\nabla_c(\partial\mathcal L/\partial H_{cb})=0$, with the last equation obtained by varying the two labels. This representation explains why the missing transverse curl of a displacement is not independent material data. The estimates control the flux. They do not control arbitrarily chosen coordinate labels in a stronger norm.

The positive time matrix remains positive when contracted with any future timelike normal in the chosen local frame, because no characteristic crosses that cone. One can work in patches with strict margin. This establishes symmetric principal evolution for physical linear perturbations on these backgrounds, with no instability growing proportionally to arbitrarily large wave number. It does not exclude long-time growth from lower-order terms or prove a nonlinear theorem for arbitrary off-background states.

### The remaining range of the density law

For $`1/2\le\alpha<1,\ 0<c^2\le1`$ the shear bound alone can be insufficient. With both signals present use the balanced value $G=2|g_+g_-|$ and put $c=\sqrt{c^2}$. The additional strict condition is

```math
 qG<c^2+q+2c\sqrt{q(1-\alpha G)} .
```

Indeed at $\omega=0$ the bracket is

$$
 (1-\alpha G)z_0^4+[q(1-G)+c^2]z_0^2m^2+c^2q m^4.
$$

It is positive for all nonzero spatial covectors exactly under the strict condition. A negative value gives a root at negative $\omega^2$ in this balanced frame. At equality with $\alpha G<1$ and $c,q>0$, both spatial components are nonzero and the static kernel is one dimensional because $B\ne0$ there. The polynomial is even in $\omega$ so the repeated zero frequency lacks enough eigenvectors on the compatible displacement and velocity system. This mode has nonzero physical compression or signal gradient.

For sufficiency split the mixed Lagrangian term $`-q g_s(\mathrm{div}_\perp R)D_sv_s`$ between this form with weight $r$ and $-q g_s D_sR\cdot\nabla_\perp v_s$ with weight $1-r$ by integration by parts. Completing squares in the spatial energy then requires

$$
 c^2>r^2 q^2G,\qquad
 1-\alpha G>(1-r)^2 qG.
$$

An $r\in[0,1]$ exists precisely when $`q\sqrt G<c+\sqrt{q(1-\alpha G)}`$, equivalent to the strict condition above. The same symmetric construction applies. At $u_0>m^2$ both terms in the bracket are nonnegative and their sum is strictly positive, so the propagation cone is causal. When a wave vanishes choose a boost with sufficiently small $G$. This analysis is specific to independent flux labels. A stiff current with no axial bending energy would lack the positive axial term.

### A decisive failure beyond the null preparation

The optimal action above is exactly at the edge of a cone test. Its causal property does **not** extend to an open set of unrestricted signal gradients. Here is an explicit perturbation. In the flux frame write $\nabla(f_s\theta_s)$ as covectors $`T_s\,dt+Z_s\,dz`$, allowing small departures from nullness. Set $Q_0=\sum_s(T_s^2-Z_s^2)$. Take the null test covector $k=dt+dx$ and vary the two normalized label gradients from $dx,dw$ to $dx+\epsilon u k,dw$. Vary the scaled signal gradients by $\epsilon V_s k$.

The squared flux scales by $1+2\epsilon u$. Hence the quadratic magnetic density contributes no second variation here. The relative magnitude is $\sqrt{1+2\epsilon u}$, and the nonzero projected contraction in unit label coordinates is $\epsilon(uT_s-V_s)$. For the half projection the coefficient of $\epsilon^2$ in the proper Lagrangian is exactly

$$
 \frac b4\left[\sum_s(V_s+uT_s)^2-Q_0 u^2\right].
$$

Any $Q_0>0$, however small, gives a negative direction on the light cone by choosing $V_s=-uT_s$. The time kinetic matrix remains positive by continuity near a strictly subthreshold balanced null state. Increasing frequency at fixed spatial covector must then cross a zero above the metric light speed. That nonzero-frequency polarization is a physical flux change. Thus the model can pass the all-direction linear test **on** its exact solutions yet lose causality upon changing the background by an arbitrarily small amount.

This matters for an observer subject to uncontrolled perturbations. The sharp bound below belongs to prepared null channels in this family. The maximizer fails the stronger requirement of an open causal neighborhood. An interaction of order $Q_0^2$ could change the second variation, including the on-background tests. [The other family](Selection.md) investigates a different response to such variations.

## 6 · The same fields gravitate

Let $u=t-z,\ v=t+z$ be two future-directed null coordinates, now on a curved patch. Use unit transverse periods. Allow a time-dependent or position-dependent transverse shape $D$,

```math
 ds^2=e^{2\sigma}du\,dv-A(e^{2D}dx^2+e^{-2D}dw^2),\qquad A>0.
```

Here $g_{uv}=e^{2\sigma}/2$. Use $X^1=x,X^2=w$, and $\theta_+=p(u),\theta_-=q_0(v)$. Then $b=1/A$. Multiplying the inverse longitudinal metric by $b\sqrt{-g}$ gives constant null weights, independently of $\sigma,A,D$. Thus both profiles propagate exactly. Label equations hold by transverse independence. Smooth compact derivatives are allowed. Write

$$
 F=f_+^2(p')^2,\qquad J=f_-^2(q_0')^2 .
$$

A free canonical scalar $\psi$ will include the clock and the prepared receiver stress below. Write $\Psi=(\psi,\sqrt2D)$. Its second component represents geometry. In trace-reversed Einstein form the two signals supply $F/A$ and $J/A$ to the $uu,vv$ components. The flux supplies $e^{2\sigma}(b\rho'-\rho)/2$ to the $uv$ component and $A e^{\pm2D}\rho$ to the transverse diagonal. The resulting equations are

```math
 \begin{aligned}
 A_{uv}&=\tfrac12 A e^{2\sigma}\rho=:E,\\
 \sigma_{uv}&=\frac{A_uA_v}{4A^2}
 -\tfrac14 e^{2\sigma} b\rho'-\tfrac12\Psi_u\cdot\Psi_v,\\
 \Psi_{uv}&=-\frac{A_u\Psi_v+A_v\Psi_u}{2A}.
 \end{aligned}
```

The two null constraints are

$$
 A_{ii}-2\sigma_i A_i-\frac{A_i^2}{2A}
 +F_i+A|\Psi_i|^2=0,\qquad (F_u,F_v)=(F,J).
$$

Here $F_i$ denotes the incident energy in channel $i$, never a derivative of $F$. To check propagation, differentiate the $u$ constraint in $v$, using $E_u=E(2\sigma_u+A_u/A)-e^{2\sigma} b\rho'A_u/2$. The mixed equations cancel every term. The reflected argument preserves the other constraint. The [tensor replay](flux.py) derives the Ricci entries with arbitrary $A,\sigma,D$ and checks propagation for the selected density.

This is a local characteristic value problem. Prescribe smooth $\sigma,\Psi$ on the incoming axes with matching corner values, $A>0$ at the corner and finite initial area derivatives. The constraints determine $A$ along the two axes by ordinary differential equations. For $A$ bounded away from zero and smooth density, the mixed equations give a solution on a sufficiently small rectangle. For example integrate the mixed right sides along each characteristic to update the first derivatives and twice to update values. On a bounded ball the right sides are Lipschitz. A short enough side length makes the iteration contractive. Differentiating gives higher regularity for smooth data. Section 8 constructs whole crossings on a specified finite rectangle.

## 7 · A geometric budget and the optimal density

At any point on a crossing,

```math
 |g_+g_-|=\frac{e^{-2\sigma}\sqrt{FJ}}{\rho'},\qquad
 \frac{\sqrt{FJ}}{4A_{uv}}=\frac{b\rho'}{4\alpha\rho}\,\chi .
```

The factors of $e^{-\sigma}$ are local conversions from coordinate to orthonormal amplitudes. A boost cancels out of their product. This identity is invariant under separate increasing reparametrizations of $u$ and $v$.

Assume $\rho>0$ and the dominant energy bound on the transverse pressure, $b\rho'\le2\rho$. The latter also follows from $c^2\le1$ on the entire lower density interval with $\rho(0)\ge0$. Indeed $\rho'(b)/b$ is nonincreasing, so $\rho(b)-\rho(0)\ge b\rho'(b)/2$. Independent causal testing gave $\alpha\ge1/2$ and $\chi<1$. Thus

```math
 \eta=\frac{b\rho'}{4\alpha\rho}\le1,\qquad
 \sqrt{FJ}=4A_{uv}\,\eta\,\chi < 4A_{uv}.
```

This upper envelope has a specific optimizer. To have $\eta=1$ throughout a tested range requires simultaneously $\alpha=1/2$ and $b\rho'=2\rho$. Integration gives exactly $\rho=\kappa b^2/2$ with $\kappa>0$, without an additive constant. For this choice section 5 has no extra restriction below the shear threshold. Nonzero positive vacuum energy would reduce the efficiency at fixed $b$. A density can match the envelope on an interval and differ outside it. The optimization is over the stated law, without independent negative stress, nonquadratic signal terms or added fields canceling the transverse source.

For a rectangle $[u_0,u_1]\times[v_0,v_1]$ let $A_{ij}=A(u_i,v_j)$ for corner indices $i,j=0,1$. Define

```math
 \Delta A=A_{11}-A_{10}-A_{01}+A_{00},\quad
 \ell_+=\int_{u_0}^{u_1}\sqrt{F}\,du,\qquad
 \ell_-=\int_{v_0}^{v_1}\sqrt{J}\,dv .
```

Integration yields $4\Delta A>\ell_+\ell_-$. For complete turns the lengths obey $\ell_s\ge2\pi f_s|m_s|$ with winding integers $m_s$. Outside the compact-angle setting the same bound uses the actual total variations. The quantity on the left is a mixed difference of invariant orbit areas. It is independent of the null coordinates used to identify the same four events. It is not the physical area of a single detector, the number of stored bits or a direct measure of entropy. Four area readings are additional data. One station with one flag need not have them.

More precisely the shear speed in the balanced frame gives

```math
 \frac{\ell_+\ell_-}{4\Delta A}
 =
 \frac{\int A_{uv}\,\eta\,(1-v_T^2)/(1+v_T^2)\,du\,dv}
      {\int A_{uv}\,du\,dv}.
```

Use the limiting convention $v_T=1$ for the product formula where one signal vanishes. In a unidirectional background this is an invariant continuation, with no finite balanced frame asserted. If a shear response with $`v_T\ge v_*>0`$ is needed throughout the overlap, $`v_*<1`$, the mixed area cost is at least

```math
 \boxed{\displaystyle \Delta A\ge
 \frac{\ell_+\ell_-}{4}\frac{1+v_*^2}{1-v_*^2}.}
```

The numerator and denominator in the ratio above give a quantitative rigidity test. If the measured ratio is $1-\epsilon$, the $A_{uv}$-weighted fraction where $\eta\le1-\delta$ is at most $\epsilon/\delta$ for $0<\delta\le1$. The fraction where $`v_T\ge v_*`$ on the overlap is at most $`\epsilon(1+v_*^2)/(2v_*^2)`$. A nearly saturated channel would have a soft shear mode over most of the weighted region. This makes the optimum a risky place to operate.

## 8 · Can the bound actually be approached?

For the optimizer, $E=\kappa e^{2\sigma}/(4A)$. Use the unit null square. Fix smooth incoming gradients $F,J$ as squared amplitudes and choose $C>\max\sqrt{FJ}/4$. On both incoming axes prescribe

$$
 A(0,0)=N,\qquad e^{2\sigma}=4CN/\kappa,\qquad
 \Psi(u,0)=a u/\sqrt N,\quad \Psi(0,v)=a v/\sqrt N .
$$

Here $a$ is a fixed vector with nonzero positive clock component. Use fixed finite initial slopes for $A$, large enough to keep both directions expanding if desired. Write $A=N+r$, $\sigma=\tfrac12\log(4CN/\kappa)+h$, $\Psi=\Phi/\sqrt N$. The axis equations have a regular limit, for example

$$
 r_{uu}=\frac{r_u^2}{2(N+r)}-F-(1+r/N)|a|^2 .
$$

The limiting mixed equations are $r_{uv}=C$, $h_{uv}=0$, $\Phi_{uv}=0$. Their solution on the square is bounded with $h=0,\Phi=a(u+v)$. For large $N$ the exact right sides, written in terms of $1/N$, are smooth on a fixed neighborhood of the bounded limiting values and first derivatives. In particular

$$
 r_{uv}=\frac{C e^{2h}}{1+r/N},\quad
 h_{uv}=\frac{r_ur_v}{4(N+r)^2}-\frac{r_{uv}}{N+r}
          -\frac{\Phi_u\cdot\Phi_v}{2N}.
$$

The $\Phi$ equation has the same mixed form as $\Psi$ with denominator $2(N+r)$. Continuous dependence here follows directly by covering the unit square by finitely many short rectangles with the contraction bound in section 6 uniform in $1/N$. On each, the change in values and first derivatives is bounded by a fixed multiple of the incoming change plus $O(1/N)$. Induction across this fixed grid gives $O(1/N)$ convergence in the first derivatives and values. Thus $A_{uv}=C+O(1/N)$ uniformly. The timelike clock property and the strict load bound persist, and $\Delta A\to C$.

For constant gradients $\max\sqrt{FJ}=\ell_+\ell_-$. With smooth pulses that turn on and off, choose each speed nearly constant with narrow smooth tapers, preserving its integral. Their peak product tends to $\ell_+\ell_-$. Choose $C$ above the corresponding threshold, then take $N$ large for each fixed taper before reducing the margin. This proves sharpness as an infimum. For a speed floor replace the threshold by $`\max\sqrt{FJ}(1+v_*^2)/(4(1-v_*^2))`$ and repeat.

The [numerical replay](flux.txt) takes $F=J=1$, equal positive initial area slopes two, $a=(1/2,0)$ and $C=1/4+2/N$. For $N=16$ the constraint residual drops by about four on each mesh doubling. At $N=4096$ the computed mixed area is about $0.25038$, with minimum $4A_{uv}$ about $1.00104$. These are finite difference checks. The analytical limiting argument keeps $C$ fixed until the final choice of a sequence.

There are costs outside this area difference. The base transverse area tends to infinity in this construction. The proper longitudinal scale grows as $\sqrt N$ on the square. Keeping finite initial area, fixed proper duration, finite physical read precision and a minimum stability margin would be a stronger optimization problem.

### A finite proper-time constraint

For the selected action the pointwise threshold also gives a bound involving a clock. Let $`\chi\le\chi_* \le1`$ with $`\chi_*>0`$, and $A\ge A_{\min}>0$. On any future timelike path from the lower to upper corner at fixed transverse coordinates,

```math
 d\tau^2=e^{2\sigma}du\,dv \ \ge\
 \frac{A_{\min}}{\kappa\chi_*}\,d\ell_+\,d\ell_- .
```

The differentials denote the positive incremental lengths of the two profiles along the path. Their geometric mean integrated along the path depends on timing. To obtain the strongest bound use the path on which both cumulative lengths traverse the same fraction of their totals. Then

```math
 \boxed{\displaystyle \tau_{\sup}^2\ge
 \frac{A_{\min}\ell_+\ell_-}{\kappa\chi_*}.}
```

Here $\tau_{\sup}$ is the supremal proper time between the corners. For strictly positive speeds the matched path is timelike and realizes the largest overlap integral $\sqrt{\ell_+\ell_-}$ by Cauchy–Schwarz. For zeros, normalize both speed densities to integral one and replace each by its sum with a small positive constant, renormalized. Along the matching path for the modified densities their pullbacks coincide. Each original pullback differs from this common probability measure by arbitrarily small total variation, since increasing reparametrizations preserve that distance. The integral of the geometric mean of the original densities is at least the integral of their pointwise minimum, which tends to one. This proves the supremum statement for smooth finite profiles. Vanishing total length makes the inequality trivial.

This is a statement about the available causal diamond. A particular station need not follow the matched path. In the reflection-symmetric unit-square example the central path $u=v$ is a geodesic and the clock current follows it. With equal normalized profiles the same bound applies to this station. In the limiting family the lapse is uniformly $\sqrt{4CN/\kappa}(1+O(1/N))$. Every timelike path confined to the square has proper duration at most that maximum lapse by Cauchy–Schwarz on $du,dv$. The central path attains the leading duration. Thus the physical time price survives even where the dimensionless area efficiency tends to its optimum.

## 9 · Can the answer be copied?

There is a direct embedding of a local receiver, kept independent of the flux labels. For clarity take two independent positive constants $a_1,a_2$ with $a_1^2+a_2^2=1$. Use a free scalar clock $y=a_1\psi$ and a first-order material potential $`\phi=\sqrt{2e}\,a_2\psi`$ with $e>0$. These relations specify a solution of separate field equations. The receiver density is

```math
 \mathcal L_d=j^a\left[\partial_a\phi+
 \tfrac i2(Z^\dagger\partial_aZ-\partial_a Z^\dagger Z)
 -Z^\dagger\mathcal A_a Z\right]
 -e\,g_{ab}j^aj^b/\sqrt{-g} .
```

Here $j^a$ is a timelike vector density. On the prepared branch use $`j^a=\sqrt{-g}\,\nabla^a\phi/(2e)`$. Its conservation follows from the mixed equation for $\psi$. The trace-reversed fluid stress plus clock stress is exactly $d\psi\otimes d\psi$. The formulas above include this contribution.

A four-level internal amplitude suffices. Choose two real skew matrices $J_1,J_2$ acting on real four-vectors $(v,w)$ where $v,w$ are two-vectors. Set $J_1(v,w)=(-w,v)$ and $J_2(v,w)=(0,(-w_2,w_1))$. Use the Hermitian connection

```math
 \mathcal A=\tfrac i8J_1(d\theta_++d\theta_-)+iJ_2\,d\beta(y).
```

The internal equation is $ij^a\partial_a Z=j^a\mathcal A_a Z$. Start in $v=(1,0),w=0$. The evolution preserves real unit vectors, so $Z^\dagger iJ_k Z=0$ and $Z^\dagger dZ=0$. Consequently the variations with respect to the clock and signal gradients have zero source from the apparatus, and the current variation gives precisely the stated material current. The first copy window is chosen after both passages at the station, with $\beta$ rising by $\pi/2$. The first generator rotates the two pairs through $(\Delta\theta_++\Delta\theta_-)/8$, and the second rotates $w$ into its second coordinate. The flag is $v_2^2+w_2^2$. It is one for equal single turns and zero for opposite single turns. Later applications of the first generator preserve it. This requires a calibrated clock gate, a chosen gain, exact degeneracy and a specified readout. The square may be extended slightly beyond the support of compact turns to allow the copy. The limiting construction permits a fixed extra coordinate interval by the same bounded-domain argument. The cost of designing the gate as the clock range changes is outside the sharp geometric bound.

For the principal test one can treat the real internal transport directly. It is along a timelike flow. There is also a useful check against spurious derivative mixing in an enlarged first-order formulation. Set $\pi=d\phi+iZ^\dagger \mathcal D Z$ on unit-norm states, where $\mathcal D=d+i\mathcal A$. Then $`j=\sqrt{-g}\,\pi^\sharp/(2e)`$ and $\mathcal D_j Z=0$. Differentiating gives

$$
 d\pi=i(\mathcal D Z)^\dagger\wedge\mathcal D Z-
 Z^\dagger(d\mathcal A+i\mathcal A\wedge\mathcal A)Z .
$$

Contraction with $j$ removes the first term. The remaining curvature is algebraic in the signal and clock first derivatives. Similarly divergences of $j^a Z^\dagger iJ_k Z$ reduce by conservation and the internal equation to algebraic commutators in those variables. Thus the stiff material principal equations are divergence of $\pi^\sharp$ and contraction of $d\pi$ with $\pi^\sharp$. In the local rest frame they reduce to $\partial_t\pi_t-\partial_i\pi_i=0$, $\partial_t\pi_i-\partial_i\pi_t=0$ at principal order. These are symmetric with light and transport speeds. The clock has the wave principal part. In a first-order wave formulation of Einstein gravity the matter sources use only the evolved fields and first derivatives. The metric connection in the matter equations also enters at lower differential order. These observations check characteristic compatibility on the prepared backgrounds. They do not establish stability of every choice of internal preparation or prove global nonlinear existence.

## 10 · What has been selected?

Two assumptions do much of the work. The material is specified by a conserved simple flux with a density depending on its magnitude, and its signals use the stated two-term derivative law. Within that family, causal transmission and transverse energy bounds limit the local product of the two incoming profiles. Maximizing that product at fixed mixed area growth selects the quadratic magnetic density and half projection. Requiring a persistent light-speed branch independently selects the same kinetic terms up to a constant vacuum density. The first criterion excludes a positive additive constant at saturation.

There is no reason established here that nature optimizes this product, or uses only these fields. A slower medium below the envelope can be perfectly viable. The price of approaching the optimum is slow shear recovery. The model predicts an inequality connecting area measurements, calibrated profile lengths and an independently measurable speed. It has yet to be tied to an observed material. No claim of quantized gravity, particle selection, experimental confirmation or mathematical priority is made.

[Calculation source](flux.py) · [Saved tests](flux.txt) · [Guide](README.md)
