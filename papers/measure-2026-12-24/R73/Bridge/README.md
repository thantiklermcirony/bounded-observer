# From the local rule to a smooth arriving wave

**R73 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Selection proof](../Diamond/README.md) · [Continuum estimates](../Ray/README.md) · [Record](../Record/README.md) · [Full triangle](smooth.py) · [Output](smooth_results.txt) · [Calculation](check.py) · [Results](results.txt) · [Lean](Bridge.lean) · [Compiler](Lean-log.txt)

The exact finite launch in [Record](../Record/README.md) changes one site on one initial row. The smooth wave in [Ray](../Ray/README.md) has a fixed spatial width. Those are different limits. Here we put the **smooth** launch onto a refining sequence of the selected diamonds and let the earlier clock supply a record.

**Result.** For each fixed sufficiently smooth launch below, sufficiently fine grids preserve the four-way decision with the stated detector scale. There is no single numerical mesh threshold claimed over all ramp shapes. The model keeps a finite number of output words but demands improving resolution of the absolute gravitational increment as $h$ decreases.

## 1. A consistent pair of starting rows

Use a time step and spatial step $h$, vertices of even total parity and $t=1+nh$. Take a ring of period 2, $1/h$ a multiple of 16. Place the smooth ramp of [Ray](../Ray/README.md) next to zero, and close it by reflection about $x=1/2$. The return ramp and the periodic seam cannot enter the measured past. This changes the distant period in that calculation. Finite propagation leaves its local estimates unchanged. Assume the solution has bounded derivatives through order four on a fixed compact time slab extending slightly past the experiment. For a family, the estimates below are uniform if those bounds and the regular chart margins are uniform.

Sample the initial field on row zero. On row one use either exact samples of the solution or the following second-order start with $u_0=0.15$, $S=S_q$ and initial profile $\phi_0$.

$$
u_1=u_0+hv-\frac{h^2}2\left[v+S(u_0)S'(u_0)(\phi_0')^2\right],\qquad
\phi_1=\phi_0+\frac{h^2}2\phi_0''.
$$

The polar equations give these second derivatives at rest in angle. The row error is $O(h^3)$ and its divided edge error $O(h^2)$. Reflection maps the starting zigzag to itself with orientation reversed, so the signed sum of link costs vanishes exactly. Initialize the clock with free increments $h/t_{\rm mid}$. Integrate [the edge constraint](../Record/README.md) around this cut to define the initial scale, fixing one additive value. In this comparison take the common carrier base to be $h^3$ per link. Its accumulated log-scale shift through any fixed duration is $O(h^2)$. It cancels from the measured contrast. The calibrated detector and the permitted internal degeneracy are assumptions even when this base is small.

## 2. Local consistency in the embedding

Write $P$ for the bottom wave vector, $L,R$ for the sides, $M=(L+R)/2$, $D=M-P$, $V=(L-R)/2$, and $\rho=(t-h/2)/(t+h/2)$. Use the normalized form $[\cdot,\cdot]$ of [Diamond](../Diamond/README.md) for $q\ne0$. The linear part of the candidate top is $Z=M+\rho D$. Since $[P,P]=[L,L]=[R,R]=1$,

$$
[Z,Z]-1=(1+\rho)(\rho[D,D]-[V,V])=:E .
$$

The projected update is $Z+\eta M$ with the small root

$$
\eta=-E/\left([Z,M]+\sqrt{[Z,M]^2-[M,M]E}\right).
$$

The flat case has $\eta=0$ with affine embedding. Vector error estimates use an ordinary component norm to control calculations in a compact chart. It is independent of the metric used as a physical link cost.

For exact samples of the smooth solution $U$ centered at $(t,x)$,

$$
(t+h/2)U(t+h,x)+(t-h/2)P-2tM
=h^2[t(U_{tt}-U_{xx})+U_t]+O(h^4).
$$

The vector in brackets is normal to the target by the continuum wave equation. On a quadric it is proportional to $U(t,x)$, which differs from $M$ by $O(h^2)$. Hence the exact top is $`Z+\eta_*M+O(h^4)`$ with $`\eta_*=O(h^2)`$. The norm equation has derivative bounded away from zero at that root, so projection changes the answer by only $O(h^4)$. For a flat target the bracket vanishes. This establishes a fourth-order residual in position.

## 3. Why the error does not accumulate too fast

On the initial row all incoming intrinsic lengths are at most $6.3h$ for sufficiently small $h$ by the speed estimate of Ray and the accurate start. The [ball argument](../Diamond/README.md) propagates that bound. Over a fixed slab this keeps the image inside a fixed compact ball, and all edge differences in the embedding are $O(h)$.

Let $u$ bound position errors in the current two rows and $v_e$ the maximum error in their incoming edge differences divided by $h$. Differences of $D,V$ between the two calculations are bounded by $h v_e$. Consequently the discrepancy in the quadratic numerator $E$ is $O(h^2 v_e)$. Both denominators stay uniformly away from zero, and their discrepancy is $O(u+h v_e)$. Therefore the correction $\eta M$ differs by at most $C h^2(u+v_e)$ in the two calculations.

The uncorrected outgoing difference is
$$
Z-L=\frac{1+\rho}2(R-P)-\frac{1-\rho}2(L-P).
$$
Its absolute coefficient sum is one. This is the stability step lost by a naive bound on the whole three-point expression. With $w$ the next divided-edge error and $z$ the maximum position error on the next pair of rows,

$$
w\le v_e+Ch(u+v_e)+kh^3,\qquad z\le u+hw.
$$

For $h\le1$ their sum is at most $`[1+(1+2C)h]\,(u+v_e)+2kh^3`$. After at most $T/h$ steps the combined error is bounded by $e^{(1+2C)T}(u_{\rm initial}+v_{e,\rm initial}+2kTh^2)$. Hence it is $O(h^2)$. These are the inequalities checked in [Lean](Bridge.lean), with the residual estimates supplied by the preceding argument.

For the unforced clock, midpoint quadrature of $1/t$ accumulates $O(h^2)$ error. Each exact smooth wave chord cost differs from the corresponding null integral by $O(h^3)$ by midpoint expansion of the embedding and of the smooth integrand. Divided-edge convergence changes the cost by a further $O(h^3)$. Integrating a path of $O(1/h)$ edges gives $O(h^2)$ convergence of the unforced log scale after matching the anchor. These estimates concern smooth data. We use the exact discrete formula for the separate clock write, which introduces a localized disturbance.

## 4. Reading the same moving turn twice

Take stations at $-1/8,-1/4$. Choose a common offset $\delta_h$ in the Ray time window tending to $1/253$ such that $\delta_h/h$ is an even integer. Read the bottom angles at times $t_i=1+d_i+\delta_h$ where $d_i$ are the station distances. Each reading is a point in the allowed window. The two vertices lie on the same null line. The first write at the next diamond reaches the right input of the later diamond and leaves its bottom and left inputs untouched. The later report is at the top, two steps after $t_2$.

For this subsection let $a=t_1+3h/2$, $b=t_2+h/2$ be the two edge midpoint times, $d=h/a$, $e=h/b$. By [the record identity](../Record/README.md), with $f$ the stored fraction, the normalized comparison is

$$
G/d=(1-c)f+\tfrac12[(b/a)c^2-1]f^2+\zeta/d .
$$

Each of the intervening bounded time changes is $O(h)$. Thus the product $\prod (1-b_i^2)^{-1}=1+O(h)$ by summing logarithms, and $c\to\sqrt{t_1/t_2}$ with limiting times understood. For sufficiently fine grids $0.045<1-c<0.06$ and $0\le(b/a)c^2-1<0.01$. Each wave edge has chord length at most $6.3h$ for sufficiently small $h$ with slack in the initial speed bound. The nuisance term satisfies $|\zeta|/d\le ab(6.3)^2/(2\cdot4096^2)<1.8\cdot10^{-6}$. The maximum clock-step perturbation remains at most $d/4$ and all relevant clock increments are positive.

Adopt the [coherent word construction](../Record/Gate.md) with the following calibrations.

| Meter | Period | Allowed error |
|---|---:|---:|
| Each angle | 0.001 | $2\cdot10^{-8}$ |
| Signed comparison $G/d$ | 1/16 | $5\cdot10^{-7}$ |

Use $2^{23}$ words per register and the same charge fraction $f=j/(4J)$ for $J$ words. Reserve $10^{-8}$ per angle for position discretization, attainable by the convergence just proved since the two windows avoid the pole. The first reconstructed continuum angle then has error below $2.35\cdot10^{-7}$ and the second below $3\cdot10^{-8}$. The [outward calculation](check.py) reuses the pointwise angular bounds in Ray and widens the ratio by these new errors. It checks no phase wraps and joint failure below $10^{-14}$ under the stated controlled operations. The four inferred ranges remain **0.71–0.78, 0.52–0.60, 0.41–0.48 and 0.33–0.40** in order $+1,0,-1,-2$.

## 5. Numerical challenge and remaining physical limit

The [separate full-triangle simulation](smooth.py) takes a ramp of width $1/256$ and slope $(8/3)\sin^4(\pi x/w)$ on the ramp, zero elsewhere, with $v=6$. It evolves all vertices inside the backward triangle. At 4048, 8096 and 16192 steps per coordinate unit the ratios agree to five printed decimals in each case. [These sample checks](smooth_results.txt) test the wave equation and sampling. They do not certify an absolute error of $10^{-8}$ at those resolutions.

Maintaining constant precision in $G/d$ requires resolving absolute log scale to $O(h)$. The write signal itself shrinks. The proof establishes an asymptotic family of calibrated finite experiments. It gives no detector with fixed absolute resolution in the continuum and no derivation of how its control cost scales. Full local gravitational constraints for the sharply recorded labels are established at the discrete level only.
