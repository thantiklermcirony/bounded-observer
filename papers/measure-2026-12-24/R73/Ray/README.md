# Reading a turn in a universe that gravitates locally

**R73 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [R72 two stations](../../R72/Limit/README.md) · [R72 gravitational observables](../../R72/Launch/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Ray.lean) · [Compiler](Lean-log.txt)

A wave reaches two observers in succession. Each sees a small angular change. One asks how much of the turn survived the journey. The other compares the turn with the gravitational effect of the wave passing through their own station. **Either experiment distinguishes all four field geometries below.** If the second observer keeps only the accumulated gravitational reading, all four laws can produce exactly the same number.

The leading transfer law from the [refining lattice](../../R72/Limit/README.md) follows directly from a derivative jump in the continuum. The finite proof uses a smooth wave, sensors with nonzero spatial and temporal extent, and local Einstein constraints throughout. It does not take a small-amplitude limit. The same bounds can exclude whole families of variable curvature under the hypotheses in section 7. Both experiments treat the sensors as probes. The proof supplies no detector capable of the specified precision and includes no stress from a recorder.

## 1. What the experiment assumes

Use the classical [Einstein wave map with a material clock](../../R72/Launch/README.md) with quiet gravitational polarization and one periodic longitudinal coordinate of period $2\pi$. Take $8\pi G=c=1$, $r_0=1/4096$, and

$$
ds^2=e^{2\sigma}(-dt^2+dx^2)+t(dy^2+dz^2),\qquad
G_{\rm field}=r_0^2 g,\qquad g=du^2+S(u)^2d\phi^2.
$$

The four laws have $S''=-qS$, $S(0)=0$, $S'(0)=1$, with $q=1,0,-1,-2$. These give $\sin u,u,\sinh u,\sinh(\sqrt2u)/\sqrt2$. Physical field curvature is $q/r_0^2$. Use the complete standard surfaces and one angular lift over the small region used here. This is a comparison of kinetic metrics for matter fields.

Write $U=(u,\phi)$, with norms and inner products in $g$. The clock scalar is $\log t$. In area coordinates the equations read

$$
\nabla_tU_t-\nabla_xU_x=-U_t/t,\qquad
\sigma_t=\frac{1}{4t}+\frac{r_0^2t}{2}(|U_t|^2+|U_x|^2),\qquad
\sigma_x=r_0^2 t\langle U_t,U_x\rangle .
$$

At $t=1$ set $u=u_0=0.15$, $u_t=v$ with $5.94\le v\le6.06$, $\phi_t=0$ and $\sigma=0$. The initial angle is zero to the left of the origin in the past of the experiment. Put one rising ramp immediately to its right. Its slope $h(x)=\phi_x(1,x)$ satisfies

```math
w=1/256,\qquad 0\le h\le3,\qquad
\mathrm{supp}\, h\subset[0,w]\ \text{locally},\qquad
0.7w\le\int_0^w h(x)\,dx\le1.3w .
```

Take at least $C^2$ angle data. The shape is otherwise free. Keep the angle constant after the ramp and use a reflected descending ramp near $x=1$ to close the circle. This return cannot enter the measured past. The pointwise initial momentum vanishes since $U_t$ and $U_x$ are orthogonal. Thus $\sigma(1,x)=0$ satisfies the local momentum constraint even though $\sigma_t(1,x)$ changes across the ramp. Metric compatibility gives $\partial_t[t\langle U_t,U_x\rangle]=(t/2)\partial_x(|U_t|^2+|U_x|^2)$, preserving both the local constraint and zero total momentum. There is no spatial averaging of the gravitational equations.

### The records

Use station distances $d_1=1/8$, $d_2=1/4$ to the left, with nominal arrivals $T_i=1+d_i$. The test regions are

$$
|x+d_i|\le 1/65536,\qquad 0.00393\le t-T_i\le0.00398 .
$$

Record the angular change $Y_i=\phi(t,x)$ from the initially quiet reading, allowing any positive normalized average within each region. The two stations can compare records after the wave passes. At the farther station one may instead pair $Y_2$ with the accumulated gravitational quantity $\mathcal J$ defined in section 5. Average the **paired** quantities with the same weights. The error bounds on the resulting records are $2\cdot10^{-8}$ per angle and $10^{-6}$ for $\mathcal J$. They include calibration, sampling and any numerical integration. Hats denote recorded values.

| $q$ | Two stations, $\widehat Y_2/\widehat Y_1$ | Far station alone, $\widehat{\mathcal J}/\widehat Y_2$ |
|---:|---:|---:|
| $+1$ | 0.71–0.78 | 1.10–1.19 |
| $0$ | 0.52–0.60 | 1.64–1.81 |
| $-1$ | 0.41–0.48 | 2.32–2.60 |
| $-2$ | 0.33–0.40 | 3.15–3.58 |

These are outward bounds, including the errors, for the full preparation family. Each column separates the four cases. The two-station ratio cancels a common multiplicative angular gain with errors expressed in the corresponding units. The one-station comparison requires an absolute angular calibration and gravitational normalization. The finite time windows assume the initial slice and station distances are known. Section 3 gives a proper-clock schedule.

## 2. Exact propagation at a sharp front

Use null coordinates $a=t-1+x$, $b=t-1-x$ so $t=1+(a+b)/2$. Write

```math
P=\sqrt t\,U_a=(p,j),\qquad Q=\sqrt t\,U_b=(c,-k)
```

in the orthonormal radial and angular frame. Define $m=1/(4t)$ and $f=S'(u)/(\sqrt t S(u))$. The wave equation gives $\nabla_b P=-mQ$ and $\nabla_a Q=-mP$. Rotating the polar frame along each ray adds $S'(u)\phi_b$ or $S'(u)\phi_a$ times the positive right-angle rotation. In components,

$$
p_b=-mc-fjk,\qquad c_a=-mp-fjk,\qquad
j_b=(m+fp)k,\qquad k_a=(m+fc)j . \tag{1}
$$

Ahead of the wave $`u=u_*(t)=u_0+v\log t`$, $\phi=0$. First consider piecewise smooth Cauchy data with a slope jump from zero to $\alpha>0$ at $x=0$, all other initial data as above. This paragraph concerns the sharp alternative. On the incident edge $a=0^+$, $b>0$, the field is continuous, and the derivative tangent to the front is $Q=(v/(2\sqrt t),0)$. Equivalently integrate $\nabla_a Q=-mP$ across the edge with bounded first derivatives. Thus $j$ stays equal to $J_0=S(u_0)\alpha/2$ along it, and $p=v/(2\sqrt t)$ by the first equation. The outgoing corner from the same launch goes in the opposite direction. The formulas use one-sided traces, obtainable by the characteristic equations on the smooth sectors. Across the front only the transverse derivative can jump, so no delta source is required in the mixed wave equation. The jumps of $\sigma_t$ and $\sigma_x$ are equal, consistent with continuity of $\sigma$ along it.

The onset slope at fixed station position is

```math
\phi_t(T^+,x)=\frac{J_0}{\sqrt T\,S(u_*(T))},\qquad
\frac{\phi_t(T_2^+,-d_2)}{\phi_t(T_1^+,-d_1)}
=\sqrt{\frac{T_1}{T_2}}\frac{S(u_*(T_1))}{S(u_*(T_2))}.
```

This is the R72 limiting ratio. It needs only a positive smooth warp along the visited interval. The local constraint gives $\Delta\sigma_t=r_0^2J_0^2$ across the front. Consequently one ideal observer can infer $`S(u_*(T))`$ as $`\sqrt{\Delta\sigma_t}/(r_0\sqrt T\,\phi_t(T^+,x))`$. The physical angular displacement per radian is $r_0 S$. The clock alone at the jump sees the same $J_0$ for suitably adjusted launch slopes. A finite rise has no such derivative jump, which motivates the following independent estimate.


## 3. Finite waves and physical clocks

Return to the smooth ramp. Set $W=0.004$ and consider the whole strip

$$
0\le a\le W,\qquad -a\le b\le0.505 .
$$

The incoming Cauchy line is $b=-a$, with $p=c=v/2$, $j=k=j_0(a)=S(u_0)h(a)/2$. The edge $a=0,b\ge0$ has the free field and $k=0$. The measured region is contained in the strip. The rest of the relevant past on the negative side is quiet.

**Uniform speed and timing.** For $X_\pm=U_t\pm U_x$ the characteristic equations are $(\nabla_t\mp\nabla_x)X_\pm=-(X_\pm+X_\mp)/(2t)$. The maximum of the two norms over space cannot increase. In a parallel frame integrate each equation with its diagonal damping term on the left. A constant upper bound on the other norm gives the same upper bound on the propagated norm, or use a strictly increasing barrier and first contact. The initial norm is at most $\sqrt{6.06^2+0.456^2}$ since $S(u_0)<0.152$. Thus $|P|,|Q|\le3.43$ through $t=1.2545$. These bounds keep the image in a bounded target ball. On a complete smooth target the local characteristic evolution continues here by bounded first derivatives and differentiation of the transport equations for higher regularity. Equivalently one can solve on small characteristic rectangles by successive integration and continue using these bounds.

The constraint reads $\sigma_t=1/(4t)+r_0^2(|P|^2+|Q|^2)$. Therefore
$$
0\le\sigma-\tfrac14\log t\le 2r_0^2(3.43)^2(0.2545)<3.6\cdot10^{-7}.
$$
The proper clock on each fixed-$`x`$ worldline, synchronized at $t=1$, advances by $d\tau=e^\sigma dt$. Its accumulated departure from $`\tau_*(t)=4(t^{5/4}-1)/5`$ is below $10^{-7}$. The schedule $`\tau_*(T_i+0.003955)`$ with an entire exposure inside $\pm0.000020$ of this indication puts every sample inside the required time window, because $`d\tau_*/dt\ge1`$. Fixed-$`x`$ stations may need acceleration to stay there.

**A bound that allows unknown shape.** Write $`M=\int_0^w j_0(a)\,da`$. We prove on the strip

```math
p,c\ge2.30,\qquad
0\le j(a,b)\le j_0(a)+75M,\qquad
0\le k(a,b)\le j_0(-b)\mathbf1_{b<0}+1.30\,L(b)M ,
\tag{2}
```

where $j_0$ is extended by zero and $L(b)$ is specified below.

Work first up to a putative first exit from $p,c>2.30$ or the chart $`0<u<\pi/2`$. With $b_+=\max(b,0)$ one has

$$
u_0+5.94\log(1+b_+/2)\le u\le
u_0+6.06\log(1+b_+/2)+3.43W<1.529 .
$$

Indeed, integrate $u_a=p/\sqrt t$ from the free edge for $b\ge0$ and the initial line for $b<0$. In this chart $S'>0$ and the largest possible $S'/S$ is the decreasing function $\sqrt2\coth(\sqrt2 u)$ from $q=-2$. The ordering follows from $\cot u\le1/u\le\coth u$ and monotonicity of $z\coth z$ for $z>0$, by differentiation. Hence $0\le f<6.77$ and both angular coefficients in (1) lie between zero and

$$
L(b)=\tfrac14+3.43\sqrt2\coth\left(\sqrt2[u_0+5.94\log(1+b_+/2)]\right).
$$

The [outward calculation](check.py) gives $L<24$, $L<6.2$ for $b\ge0.2499$, $\int_0^{0.505}L^2 db<36$, $\int_{0.249}^{0.505}L^2 db<8$. For the integrals, left endpoint sums of a decreasing majorant with spacing $0.001$ suffice.

For the given coefficients, the angular pair in (1) is a linear system of coupled integral equations along the two characteristics with nonnegative kernels and initial values. Successive substitution preserves nonnegativity. Bounded coefficients and ordered integration in $t$ bound the iteration tails by an exponential series on the finite strip. Thus $j,k\ge0$, and in particular $j(a,b)\ge j_0(a)$.

Let $N$ be the supremum of $`\int_{\max(0,-b)}^a j(z,b)\,dz`$ over the part of the strip reached so far. Integration first along $a$ gives $k\le j_0(-b)\mathbf1_{b<0}+L(b)N$. Along $b$ this yields

```math
j(a,b)\le j_0(a)+24M+(W\,24^2+36)N
\le j_0(a)+24M+39N .
```

Hence $N\le M+W(24M+39N)$ and $N\le1.30 M$, proving the angular bounds of (2). The term $24M$ includes the oppositely moving part of the initial ramp. Omitting it would incorrectly assume purely one-directional data.

Now $M\le0.152(1.3)w/2$ and $\max j_0\le0.228$, so $j<0.26$, $k<0.25$. The radial derivatives in (1) have absolute values at most $3.43/4+6.77(0.26)(0.25)$. Both integrations have length at most $0.505+W$. Initial radial components are at least $2.97$ and the free incoming $c$ at $a=0$ is $v/(2\sqrt{1+b/2})$. For that edge the loss from $v/2$ is bounded by $3.43b/4$ by the free equation. Including the remaining $a$ interval still costs at most the same bound over $0.505+W$. Both components exceed 2.309. No first exit is possible.

## 4. Two stationary receivers

At any sampled point put $\delta=a$. Then $w\le\delta\le W$ and $2d_i+w\le b\le2d_i+W$. For $b\ge0$ define

```math
H_\delta(b)=\int_0^\delta j(a,b)\,da,\qquad
Y(\delta,b)=\int_0^\delta\frac{j(a,b)}{\sqrt t\,S(u)}\,da .
```

The latter is exactly the angular reading at the point since $\phi(0,b)=0$. These are null integrals used in the proof. The sensor need only read its own local angle.

By (1), $0\le k(a,b)\le L(b)H_\delta(b)$ for $0\le a\le\delta$. Consequently

$$
0\le H_\delta'(b)\le \delta L(b)^2H_\delta(b).
$$

For $b_1\le b_2$, integrate and bound $H_\delta$ inside by its endpoint $H_\delta(b_2)$. Between the two station windows the relative growth measured against the later value is at most $8W=0.032$. In particular $H_w(b_1)\le H_w(b_2)\le1.034H_w(b_1)$. The uncertain exposure endpoints only add a tail between zero and $75(W-w)M<0.008 M$ by (2). Since $H_w\ge M$, for any pair of sampled points, $H_i=H_{\delta_i}(b_i)$ obeys
$$
H_1\le 1.008 H_2,\qquad H_2\le1.042 H_1 .
$$

For station $i$ the denominator in the angular integral lies between

```math
g_i=\sqrt{T_i+w/2}\,S(u_0+5.94\log(T_i+w/2)),
```

```math
G_i=\sqrt{T_i+W}\,S(u_0+6.06\log(T_i+W/2)+3.43W).
```

These bounds use the entire null segment in the integral. Thus $g_iY_i\le H_i\le G_iY_i$ and

$$
\frac{g_1}{1.008G_2}\le\frac{Y_2}{Y_1}\le
\frac{1.042G_1}{g_2}.
$$

The inequalities hold for every pair of points, so multiplying through and taking independent positive normalized averages preserves them. Both angles exceed $5\cdot10^{-5}$ since $M\ge0.149(0.7)w/2$. Their absolute error allowances multiply the ratio by a factor between 0.999 and 1.001. This gives the first column.


## 5. A local replacement for the earlier record

At the far station read the material clock, proper clock, signed acceleration and longitudinal geodesic deviation as in [R72](../../R72/Launch/README.md). In these conventions $N_{\rm lapse}=d\tau/dt=e^\sigma$, acceleration is $\sigma_x/N_{\rm lapse}$ and the tidal reading is $\mathcal T=(\sigma_{tt}-\sigma_{xx})/N_{\rm lapse}^2$. Form

$$
A=\frac{\sigma_t-1/(4t)+\sigma_x}{2r_0^2}=|P|^2,\qquad
B=\frac{\sigma_t-1/(4t)-\sigma_x}{2r_0^2}=|Q|^2,
$$
$$
C=\frac{-t}{2r_0^2}\left(N_{\rm lapse}^2\mathcal T+\frac1{4t^2}\right)=\langle P,Q\rangle .
$$

The first two equalities follow from the constraints. For the third, differentiate them and substitute the field equation to get $\sigma_{tt}-\sigma_{xx}=-1/(4t^2)-r_0^2(|U_t|^2-|U_x|^2)/2$. Define the accumulated length of the component of $P$ perpendicular to $Q$,

```math
\mathcal J(t,x)=\int_1^t\sqrt{A-C^2/B}\,dt' .
```

This is a gravitational measurement in the specified matter model. The integrand vanishes before arrival. On the strip $B>0$ and the Gram determinant gives

$$
\sqrt{A-C^2/B}=\frac{jc+pk}{\sqrt{c^2+k^2}} .
$$

The sign follows from (2). For a fixed observer position, write $b_0=-2x$. The integration after arrival has $b=b_0+a$, $dt=da$, $0\le a\le\delta$, with $b_0>0.2499$. Here $k\le 6.2(1.30)M$ and $c\ge2.30$. Therefore $c/|Q|\ge0.999$ and $p/|Q|\le1.5$. The integrand is between $0.999j$ and $j+1.5k$.

The station follows a timelike path. This matters because the earlier estimate integrated along a null path. Put $H=H_\delta(b_0+\delta)$. By monotonicity of $j$ in $b$,

```math
H_\delta(b_0)\le \int_0^\delta j(a,b_0+a)\,da\le H .
```

The growth bound in section 4 gives $`H_\delta(b_0)\ge(1-W^2\,6.2^2)H`$. Since $M\le H$, integration now gives

$$
0.998 H\le\mathcal J\le H+1.5W(6.2)(1.30)M\le1.05H .
$$

Hence $0.998g_2Y_2\le\mathcal J\le1.05G_2Y_2$ pointwise and under matched positive averaging. The lower bound on $\mathcal J$ exceeds $0.0002$. Measurement errors multiply the ratio by a factor between 0.994 and 1.006. This gives the second column.

The cancellation of large terms in $A,B,C$ makes the stated error on $\mathcal J$ demanding. It is an end-to-end assumption on the integrated record. Inferring such precision from the clock schedule alone would be invalid. The experiment with two angular records avoids these tidal and acceleration measurements.

### A finite sampling budget

A slope cap does not by itself control arbitrarily rapid variation of the slope. For one implementation impose the extra bound $|h'|\le5000$, including on the return. The family in section 6 satisfies it. At each fixed sample location take 32,768 midpoint samples of $A,B,C$ over the last $0.0041$ of area time ending at the angular reading. This interval contains the entire nonzero signal so far. Require each of the three quantities to within $10^{-9}$ at its intended sampling time. For example, at known $t$ absolute errors at most $10^{-17}$ in each of $\sigma_t-1/(4t)$, $\sigma_x$ and $N_{\rm lapse}^2\mathcal T+1/(4t^2)$ suffice. Timing errors must also fit within the stated budgets.

Here is a bound on quadrature error. Put $X=\nabla_aP$, $Z=\nabla_b Q$. Commuting derivatives gives

$$
\nabla_b X=Q/(8t^2)+m^2P+R(U_b,U_a)P
$$

and the interchanged equation for $\nabla_a Z$. Each right side has norm below 82 because $|q|\le2$ and $|P|,|Q|\le3.43$. At the initial line $\nabla_x=\nabla_a-\nabla_b$, so each initial norm is bounded by
$$
0.076(5000)+1.03(3)(3.43)+3.43/4 .
$$
The terms are the derivative of $j_0$, rotation of the frame by $S'(u_0)h$ and the other null derivative. The path from the Cauchy line has length at most $0.509$ in the corresponding null coordinate, including any quiet part. Adding the remaining null derivative at the station gives $|\nabla_t P|,|\nabla_t Q|<435$. The integrand is the absolute determinant of $P$ and $Q/|Q|$. Its Lipschitz constant is at most $435(1+3.43/2.30)<1100$, also across a zero. Before arrival $c=v/(2\sqrt t)>2.30$ at the station.

Throughout the error box $B>5$ and $|C|<12$. Thus the residual $A-C^2/B$ moves by at most $(1+24/5+144/25)10^{-9}<12\cdot10^{-9}$. Clip at zero before taking the square root. This changes the ideal integrand by at most $\sqrt{12\cdot10^{-9}}$, including in the quiet region. For $l=0.0041$ the accumulated error is bounded by

$$
l\sqrt{12\cdot10^{-9}}+\frac{1100l^2}{2(32768)}<8\cdot10^{-7}.
$$

This leaves $2\cdot10^{-7}$ for numerical rounding and accumulation. The requirement on the corrected gravitational signals is severe. The calculation establishes a finite resource target, conditional on local sensors with that performance.

## 6. An exact collision with a finite smooth pulse

Drop the angular record from the last experiment. At fixed $v=6$, take the family

$$
h(x)=\alpha(1-\cos(2\pi x/w)),\qquad 0\le x\le w,\qquad
0.7\le\alpha\le1.3 ,
$$

zero outside the rising interval until the remote return. This gives $C^2$ angle data, slope at most 2.6 and total turn $\alpha w$. Choose a fixed normalized sampling window in the allowed region. The bounds above give

$$
\mathcal J(0.7)\le1.05(1.30)\frac{0.152(0.7)}{512}<0.00033,\qquad
\mathcal J(1.3)\ge0.998\frac{0.149(1.3)}{512}>0.00033 .
$$

Solutions and observations depend continuously on $\alpha$. On the bounded chart this follows by subtracting the characteristic integral equations and applying the Lipschitz estimate for their smooth coefficients on the compact range. The fixed window preserves continuity. Thus **every one of the four laws attains exactly $\mathcal J=0.00033$** for some permitted launch. This collision concerns one real number. It does not establish equality of gravitational histories. With an unknown independent multiplicative angular calibration one could also rescale each corresponding positive angular reading to a common output.

## 7. A test of whole classes of variable curvature

The table also yields conditional inequalities for a continuous family of fields. Keep the rotational metric with a regular pole and assume

```math
-2\le K(u)=-S''(u)/S(u)\le1,\qquad 0<u\le1.529 .
```

Use a smooth complete continuation, with the prescribed chart on this interval. For any reference law $S_q$ the Wronskian satisfies

$$
(S'S_q-SS_q')'=(q-K)SS_q,\qquad (S'S_q-SS_q')(0)=0.
$$

Consequently $K\ge q$ throughout implies that $S/S_q$ decreases weakly from one. If $K\le q$ it increases weakly from one. Comparing first with the two extreme reference laws proves $\sin u\le S\le S_{-2}$ and $\cot u\le S'/S\le\sqrt2\coth(\sqrt2u)$. Both the scale bounds and the derivative bounds used in the finite proof therefore persist. For the optional quadrature construction the same estimates give $S'(u_0)\le S_{-2}'(u_0)$ and $|K|\le2$ on the measured past.

Now apply the comparison with an intermediate $q$. The first station's upper radial argument is smaller than the second station's lower radial argument. If $K\ge q$, the lower bound $g_1/G_2$ for the scale ratio can only increase relative to that reference, and $G_2$ can only decrease. If $K\le q$ the corresponding reverse comparisons hold for $G_1/g_2$ and $g_2$. The error budgets are uniform.

* Under $K\ge q$ the two-station ratio must be at least the **lower** endpoint of its table row. The one-station score must be at most the **upper** endpoint of its row.
* Under $K\le q$ the two-station ratio must be at most that row's **upper** endpoint. The one-station score must be at least its **lower** endpoint.

For example, a two-station ratio below $0.41$ or a one-station score above $2.60$ forces $K<-1$ somewhere in the stated radial interval, given all the other hypotheses. The comparison reaches back to the regular pole, so it does not locate the curvature at the detector. The finite estimates exclude a class of profiles without proving constancy of any particular profile.

### What was actually established

A common local continuum evolution accounts for propagation, clock rates, and two finite ways to distinguish the stated field metrics. The assumptions include a prescribed initial ramp and free radial flow, a quiet gravitational polarization, a known field family and no other unmeasured stress. Changing the wave orientation within the ramp can invalidate positivity. Changing the source content can invalidate the gravitational reconstruction. A fifth smooth metric can agree on the entire visited chart and differ elsewhere. These deductions leave selection of the physical matter law and realization of the sensors open.

Run **python check.py** with SymPy and python-flint. The [replay](results.txt) checks the frame identities symbolically and the uniform estimates with 192-bit Arb arithmetic. The mesh used in the two left sums bounds an explicit scalar function. There is no numerical evolution of the wave equation. Run **lean -DwarningAsError=true Ray.lean** in the project Mathlib environment. The [24 declarations](Lean-log.txt) use only the standard axioms. They check null and constraint algebra, jump conservation, integral transfer inequalities, mass, quadrature and error estimates, ratio bounds, Wronskian algebra and the intermediate-value implication. The continuum solution argument, geometry, sign preservation and derivation of the integral hypotheses are written proofs.
