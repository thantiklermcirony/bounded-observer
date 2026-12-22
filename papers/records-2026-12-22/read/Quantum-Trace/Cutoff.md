[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Trace/Cutoff.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How many spatial modes suffice?

[Guide](README.md) · [Classical separation](../Autonomous-Reader/Price.md) · [Control of the moving labels](../Autonomous-Reader/Bound.md)

Take the two positive-square readers with masses $1/2$ and $2/3$, unit label slopes, $0.0009\le |x|\le0.001$ and gain $216\pi$. In a periodic cube of side 48 keep integer Fourier indices $`\|k\|_\infty\le N`$. The following sufficient cutoffs hold uniformly in the designs and amplitudes for the uniform input and periodic rod displacement of section 1.

| Desired accuracy | Sufficient $N$ |
|---|---:|
| Both final probe errors $\le10^{-8}$ and charge error $\le10^{-12}$ with the smooth weight below | $3\times10^7$ |
| Same three errors with any allowed charge weight, including a sharp ball | $2\times10^{11}$ |
| Also approximate all fields and their first derivatives through time 3 to $10^{-6}$ | $10^{25}$ |

These are conservative analytical bounds. No simulation at these sizes was needed. The count is $(2N+1)^3$ real coordinates per scalar. The estimates concern classical trajectories and fixed-coordinate measurements.

## 1. Finite initial energy and the same local experiment

Use $y\in[-24,24]^3$ with periodic faces. Write $R=y+H$ with periodic rod displacement $H$. Extend $g(T,R)$ periodically in each rod argument by summing its translates by $48\mathbb Z^3$. Their supports are disjoint. At time zero take
$$
T=0,\qquad \dot T=1,\qquad H=\dot H=0,\qquad
\psi=x,\qquad \dot\psi=\chi=\dot\chi=0 .
$$
Put $U=(T,H,\psi,\chi)$, $Y=(T,R,\psi,\chi)$ and $q=(\psi,\chi)$. In radius units the equations are
$$
(\partial_t^2-\Delta)U=F(Y),\qquad
F=-\nabla_Y V,\qquad
V=\tfrac12 m^2|\chi-g(T,R)\psi/m^2|^2 .
$$
The initial potential vanishes. Initial energy is $2\cdot48^3$ from the clock velocity and three rod gradients. The cross term between the affine gradients and periodic displacement integrates to zero.

The [moving-label bounds, sections 2 and 3](../Autonomous-Reader/Bound.md) apply through time 3. The interacting sources in the central cell are confined to radius $1.01$ and times $I=[0,0.51]\cup[0.99,1.51]$. Their disturbances stay within radius $4.01$. Periodically repeating the **disturbances** gives an exact solution here because their causal regions are disjoint through time 3. Between them the free fields equal the specified backgrounds. This construction needs only the retarded integral estimates on bounded domains of dependence. It uses no integral of an infinite homogeneous energy.

Take

```math
M_i=-216\pi\int h(y)\chi_i(3,y)\,d^3y,\qquad
\Delta Q=\int w(y)[\dot T(3,y)-1]\,d^3y .
```

Use the normalized radius-$`1/4`$ bump $h$ of [the receiver](../Physical-Reader/Receiver.md). Allow measurable $0\le w\le1$ equal to one up to radius $4.1$ and zero beyond $4.25$. Our smooth choice is $w=S((4.25-|y|)/0.15)$ with that paper's step. The continuum labels are exactly unperturbed near the small output at time 3 by massless propagation on the cone. The clock disturbance has yet to reach the transition of $w$. The charge flux argument in [Price, section 2](../Autonomous-Reader/Price.md) identifies these continuum quantities with its material readings. We keep the displayed linear smearings at finite $N$. We make no finite-speed assertion for a truncated Fourier sum.

## 2. Uniform bounds on the fields

Use ordinary spatial volume, Euclidean component norms and $D=\sqrt{-\Delta}$ with eigenvalues $\kappa |k|$, $\kappa=2\pi/48$. Throughout $0\le t\le3$,

```math
\sup |q|<0.002,\qquad
(\|D^2 U\|_2^2+\|D\dot U\|_2^2)^{1/2}\le K=0.022,\qquad
\|D\dot T\|_2\le0.0009 . \tag{1}
```

Separate the free mass term on the left in the probe equations. On the interacting support [Bound](../Autonomous-Reader/Bound.md) gives $|\psi|\le1.09|x|$, $\max|\chi_i|\le0.141|x|$, $`|g|_1\le0.14`$. Thus the absolute signal source is below $0.106|x|$ and each probe source below $0.153|x|$. Integrating the wave kernel over the source times gives at most $3(1.03)$, or $1.03\sinh(3m)/m<5.61$ for the absolute massive kernel. Hence $|q|/|x|\le[(1+3.09(0.106))^2+2(5.61(0.153))^2]^{1/2}<2$.

The two label forces have spatial derivative norms at most $398x^2$ and $441x^2$ respectively, the latter an operator bound for three rods. The signal and each probe source have spatial gradient bounds $5.9|x|$ and $4.61|x|$ by the spatial bootstrap in [Bound, section 3](../Autonomous-Reader/Bound.md), since
$$
0.14(4.25)+4(0.14)^2(4.6)+3.63(0.141+8(0.14)(1.09))<5.9 ,
\quad 0.14(4.6)+3.63(1.09)<4.61 .
$$
The combined gradient has Frobenius norm below $10|x|$, allowing a factor $\sqrt3$ for the rod block. The duration times the square root of the source volume is below $2.15$. Differentiate in space and apply the free energy estimate to all components together. The square root of twice the summed energy grows by at most the time integral of the spatial $L^2$ norm of the differentiated forcing, by Cauchy–Schwarz. The initial differentiated energy vanishes. Since $`\|\nabla^2U\|_2=\|D^2U\|_2`$ this proves (1), using $2.15(398)10^{-6}<0.0009$ for the clock separately.

For $p_Z=(\dot T,\dot H)$, $e_0=(1,0,0,0)$ the undifferentiated label energy estimate gives

```math
\|p_Z-e_0\|_2\le2.15\sqrt{5.2^2+2.6^2}\,10^{-6}<0.000013 .
```

The uniform time derivative bounds of [Bound, section 3](../Autonomous-Reader/Bound.md) also give $|p_Z-e_0|<0.001$ pointwise. In particular $`V_*=1.01`$ bounds $|p_Z|$. For the inhomogeneous norm, conservation gives $`\|\dot U\|_2,\|\nabla U\|_2\le2\cdot48^{3/2}`$. Integrating the velocity and using (1) yields $`\|U\|_{H^2}=\|(1+D^2)U\|_2<2300`$.

**A force bound independent of the label amplitudes.** Write $V=q^\top A q/2$, with blocks $A_{11}=|g|^2/m^2$, $A_{21}=-g$, $A_{22}=m^2I$. The switch derivative table in [Bound](../Autonomous-Reader/Bound.md) implies Euclidean operator bounds $`|g|\le0.14,\ \|g'\|\le8,\ \|g''\|\le2000`$ in the four label arguments. For the latter, the two-by-two majorant has rows $(1590,180)$ and $(180,400)$. Thus $`\|A\|\le0.53,\ \|A'\|\le17,\ \|A''\|\le4800`$ by $m^2+|g|^2/m^2$, $`(1+8|g|)\|g'\|`$ and $`(1+8|g|)\|g''\|+8\|g'\|^2`$. On the convex tube $|q|\le0.01$,

```math
\|F'\|\le0.53+17(0.01)+2400(0.01)^2<1 . \tag{2}
```

The off-diagonal block and its transpose together have the norm of one block.

## 3. Orthogonal Galerkin evolution

Let $P_N$ be the orthogonal projector onto the stated cube of frequencies, using the constant and real sine and cosine pairs. Project both initial data and the full force,
$$
(\partial_t^2-\Delta)U_N=P_N F(Y_N),\qquad
Y_N=(T_N,y+H_N,\psi_N,\chi_N) .
$$
These are the Hamilton equations of the kinetic and gradient terms plus the **exact spatial integral** of the potential on the retained fields. Sampling the nonlinear force on a grid can introduce aliasing and requires another estimate. Conservation and nonnegativity bound the velocity norm and hence the position norm on every finite interval, so the smooth ordinary differential equations continue.

Put $e=U_N-P_N U$ and $`E^2=\|\dot e\|_2^2+\|\nabla e\|_2^2+\|e\|_2^2`$. Until the first exit of $q_N$ from the tube in (2), the Lipschitz bound, projection orthogonality and $`2\|\dot e\|_2\|e\|_2\le E^2`$ give

```math
\dot E\le E+\|(1-P_N)U\|_2,\qquad
E(0)=0,\qquad E(t)\le(\exp(3)-1)K(\kappa N)^{-2}<1200K/N^2 .
\tag{3}
```

Here $\kappa^{-2}<60$. Regularizing the norm handles zeros. To close the tube, the Fourier Cauchy–Schwarz estimates for $N\ge1$ are

```math
\|(1-P_N)u\|_\infty\le N^{-1/2}\|D^2u\|_2,\qquad
\|P_Nu\|_\infty\le0.12\sqrt N\|P_Nu\|_{H^1}.
\tag{4}
```

Indeed the shell $`\|k\|_\infty=n`$ has $24n^2+2$ points. The squared tail constant is at most $26\kappa^{-4}/(48^3N)$ and the squared retained constant at most $(1+26\kappa^{-2}N)/48^3$. Use the orthonormal normalization $48^{-3/2}$ and sum component squares for vectors. Thus $|q_N-q|\le K/\sqrt N+0.12(1200K)/N^{3/2}<0.001$ for $N\ge3\times10^7$. A first exit is impossible and **$|q_N|<0.003$**.

In the [quantum comparison](Joint.md) this last vector is called $\bar u$. For all seven classical momenta the distance in $L^2$ to the projected continuum momenta is at most $26.4/N^2$ and to the full continuum momenta at most $26.4/N^2+0.176/N$ by (1). In particular $`\|p_{Z,N}-e_0\|_2<0.000014`$. These bounds hold through time 3.

## 4. The three errors

The bump before normalization is at least $e^{-1/3}$ on radius $1/8$ and at most one everywhere. Hence $`\|h\|_2<14`$. Also $`\|w\|_2<18`$. The initial clock velocity is projected exactly. Equations (1) and (3) give

```math
\begin{aligned}
|M_{i,N}-M_i|&\le 9501(1260K)/N^2,\\
|\Delta Q_N-\Delta Q|&\le18\left(1200K/N^2+0.0072/N\right).
\end{aligned} \tag{5}
```

The last term is the high-frequency tail of the continuum velocity, bounded by $0.0009/(\kappa N)$. For the smooth weight $`\|\nabla w\|_2<241`$ from $|S'|\le2$. Pair the omitted velocity only with $(1-P_N)w$ to improve the second line to
$$
|\Delta Q_N-\Delta Q|\le [18(1200K)+241(0.0009)(60)]/N^2 .
$$
At $N=3\times10^7$ the bounds are below $2.93\times10^{-10}$ for each probe and $5.43\times10^{-13}$ for the smooth charge. At $N=2\times10^{11}$ the general charge bound is below $6.49\times10^{-13}$. These estimates also apply if the test functions are projected when paired with retained fields.

## 5. A uniform bound for first derivatives

Let $J$ bound both $`\|D^3U\|_2`$ and $`\|D^2\dot U\|_2`$ through time 3. Such a bound is finite by smooth evolution, and an explicit estimate follows below. For each of the field, its spatial gradient and its time derivative, the retained error in sup norm is at most
$$
\frac{(2N+1)^{3/2}}{48^{3/2}}E\le 0.016(1200K)/\sqrt N .
$$
The omitted part is at most $\max(K,J)/\sqrt N$ by (4). Thus the sum of all three sup norms, with the spatial derivatives grouped in Frobenius norm, is at most
$$
\frac{3[\max(K,J)+19.2K]}{\sqrt N}. \tag{6}
$$

**An explicit third derivative estimate.** The step in [Bound, section 2](../Autonomous-Reader/Bound.md) has $|S'''|\le30000$. To check this, use its parameter $w=2\xi/(1-\xi^2)$ with $\xi=2u-1$ and $S=(1+\tanh w)/2$. With $a=1+w^2$ one has $|w'|\le4a$, $|w''|\le24|w|a$, $|w'''|\le240a^2$ by differentiating $w'=2(a+\sqrt a)$. The first three derivatives of $\tanh w$ are bounded by $4/\cosh^2w$. Thus $|S'''|\le1184a^3/\cosh^2w\le29600$ by comparing coefficients through degree six in $\cosh^2w$.

Use the notation of the switch proof with $F_i$ here denoting derivative bounds of order $i$ on the **target profiles**. In the combined time and space norm take
$$
(F_0,F_1,F_2,F_3)=(0.62,30,10000,10^9),\quad
(G_0,G_1,G_2)=(0.14,8,2000),\quad
(v_1,v_2,v_3)=(5,3,10).
$$
For $F_3$, the time and radial scales are 20 and 10. A radial third derivative in arbitrary spatial directions is bounded by $|f'''|+3|f''|/r+3|f'|/r^2$ in the transition $r\ge0.9$. The time-only term costs at most $0.62(20^3)30000$ and the three mixed terms of each type use $|S'|\le2,|S''|\le24$. For $v_3$ the third derivative of the Bessel factor in the squared argument is bounded by $1/3072$ by the same alternating series, and the argument has first and second derivative norms at most 3 and 1.

Differentiate the trilinear switch equation of [Bound](../Autonomous-Reader/Bound.md) once more. Put $G=G_0$, $L=3.203$ and $d=4.85-2LGF_0$. An upper bound for $`d\|g'''\|`$ is
$$
(1+LG^2)F_3+3v_1G_2+3v_2G_1+v_3G
+6L[GG_1F_2+(GG_2+G_1^2)F_1+G_1G_2F_0].
$$
Each factor differentiates by translation of the compact sources. This gives $`\|g'''\|\le3\times10^8`$. Consequently $`\|A'''\|\le2.12(3\times10^8)+24(8)(2000)<6.4\times10^8`$. Returning to the force notation, $`\|F''\|\le3(17)+3(0.01)(4800)+(0.01)^2(6.4\times10^8)/2<40000`$ in the tube.

Differentiate the wave equation twice in space, now keeping the mass in $F$. The linear chain-rule term has spatial $L^2$ norm at most $K$ by (2). The quadratic term is bounded by $40000|\nabla Y|^2$ and is confined to the interaction region, where $|\nabla Y|<2$ by the label and signal bounds in [Bound, section 3](../Autonomous-Reader/Bound.md). The twice differentiated initial energy vanishes. The energy estimate gives $J=350000>3K+2.15(4)(40000)$. Substitution into (6) proves the last row. This estimate is especially loose.

## 6. Optional compact tapers

One can instead use ordinary periodic rods initially $R=yS((20-|y|)/4)$ with zero velocity and the original unextended $g$, with signal $xS(11-|y|)$. Project $R$ itself. Now the initial free rod difference from the affine profile is confined to $|y|\ge16-t$. Until time $1.51$ it cannot meet the signal, supported inside $11+t$, so it activates no source even where the rods return to zero. Later the clock has passed the windows everywhere. The taper waves therefore evolve freely outside the central experiment. The signal free solution has magnitude at most $(1+2t)|x|$ by spherical averaging, giving $|q|<0.008$ in place of $0.002$. All central estimates and continuum readings are unchanged.

For this case use $K=6000$ for the differentiated energy in (1)–(6). The initial rod Hessian has Frobenius norm below 32 on the ball of radius 20 by the product rule and the step bounds. The initial signal Hessian is below $0.025$ on radius 11. Their $L^2$ norms sum to less than 5900. In the tube argument use only the signal and probes for the high tail, with bound $2/\sqrt N$ from their initial Hessian and the forcing estimate. Thus (3) closes for $N\ge10^{10}$. The readout tolerances follow at $N\ge2\times10^{11}$ even for the sharp weight. For (6), add the initial $`\|D^3U(0)\|_2`$ to $3K+2.15(4)(40000)$. The same radial third derivative formula gives each Cartesian third partial of each initial component below $11000$ on radius 20. Thus $J=10^8$ suffices even after summing component squares, and $N\ge10^{30}$ suffices for the combined first-derivative test.

The rod taper may itself pass through values in the support of the switch. There $q$ and its spatial derivatives vanish during switching, so the quadratic chain-rule term in section 5 still vanishes outside the central interaction. The two constructions exhibit finite choices in one fixed volume. Feasibility in hardware and comparison with quantized retained modes require separate estimates.
