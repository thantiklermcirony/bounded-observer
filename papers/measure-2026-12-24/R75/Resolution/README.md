# What changes when the observer uses a finer clock?

**R75 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [R74 action](../../R74/Action/README.md) · [R73 wave](../../R73/Diamond/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Resolution.lean) · [Compiler](Lean-log.txt)

Run a wave that is identical everywhere in space. The field follows one geodesic through its own internal space. Even in this simple experiment, **three gravitational increments determine the expansion exponent** in the R74 action family. The inference needs no knowledge of the wave current or the field curvature. With an absolute calibration it also recovers the curvature.

The experiment brings out a conflict between two uses of a grid. If the same local rule and constants apply at every resolution, a finite nonzero response forces the clock exponent $p=1$. If the normalization can change with the grid, any $p>0$ can survive refinement. Even at $p=1$, replacing two curved steps by one loses information. We calculate exactly how much of that information a chain of the same kind must retain.

## 1. One current through the entire history

Use the [R74 classification](../../R74/Action/README.md) on its short, regular branch. Take the area midpoint $t>0$, step size $h$, multiplier $k=t/h$, fixed exponent $p>0$ and coefficient
$$
\kappa=C_h k^p,\qquad
L=\kappa X_q(\ell)/2,\qquad
X_q(\ell)=4S_q(\ell/2)^2 .
$$
Here $\ell$ is the intrinsic field length, $S_q''=-qS_q$, $S_q(0)=0$, $S_q'(0)=1$, and $C_q=S_q'$. The target curvature label is $q$. The gravitational reading $E$ is the **wave contribution** to a log-scale increment, with the clock, apparatus, common background and all other sources subtracted. Divide out the known factor $r_0^2$ if using the R73 units. Hold $h$ and $C_h$ fixed in the scale variation. Then
$$
J=\partial_\ell L=\kappa S_q(\ell),\qquad
E=k\partial_kL=p\kappa X_q(\ell)/2 .
$$
Take nonzero motion in one orientation, with $J>0$ and $C_q(\ell)>0$.

These are actual solutions of the [diamond update](../../R73/Diamond/README.md). Set every site on each of the first two rows to a common point for that row. In every subsequent diamond the side points coincide. The outgoing tangent displacement about their midpoint is the negative of the incoming one times $\kappa_{\rm in}/\kappa_{\rm out}$. Hence successive rows continue on the same oriented geodesic and **the same $J$ crosses every step**. No spatial momentum correction or arbitrary intermediate minimization is needed. Individual small arcs admit this calculation even if the total path is long. When combining them into a single short arc below, require the sum itself to remain on the short branch.

Write $r=1/\kappa$. The identities $C_q(\ell)=1-qX_q(\ell)/2$ and $C_q^2+qS_q^2=1$ give

```math
E=\frac{p\,rJ^2}{1+\sqrt{1-qr^2J^2}},\qquad
\boxed{(pJ)^2=2p\kappa E-qE^2}. \tag{1}
```

For fixed $p,J,q$ the reading decreases strictly with $\kappa$. Differentiating the equivalent expression $E=pJ S_q(\ell/2)/C_q(\ell/2)$ with respect to $\ell$ gives $pJ/(2C_q(\ell/2)^2)>0$, and the length decreases as the stiffness grows. In this comparison $J$ is held fixed.

## 2. Three readings recover the exponent

Choose three increasing midpoint areas $`t_0<t_1<t_2`$ on a **single uniform grid**. Assume a common power law, fixed calibration, a homogeneous solution and isolated positive wave readings $x>y>z$ there. Set
$$
B=\frac{pJ^2}{2\kappa_0},\quad C=\frac{q}{2p\kappa_0},\quad
R=(t_1/t_0)^p,\quad \lambda=\frac{\log(t_2/t_0)}{\log(t_1/t_0)}>1 .
$$
Equation (1) becomes three linear relations in $B,C$ once $R$ is known,
$$
x=B+Cx^2,\qquad yR=B+Cy^2,\qquad zR^\lambda=B+Cz^2 .
$$
Eliminating the nuisance parameters leaves
$$
aR^\lambda-bR+c=0,\quad
a=(x^2-y^2)z,\quad b=(x^2-z^2)y,\quad c=(y^2-z^2)x .
$$
All three coefficients are positive. The key sign follows from
$$
b-a-c=(x-y)(y-z)(x-z)>0.
$$
At $R=1$ the function is negative. It is strictly convex for $R>0$ and grows without bound. There is exactly one root above one. For geometrically spaced areas, $\lambda=2$, so the decoder is explicit,

```math
R=\frac{b+\sqrt{b^2-4ac}}{2a},\quad
\widehat p=\frac{\log R}{\log(t_1/t_0)},\quad
\widehat C=\frac{x-yR}{x^2-y^2},\quad
\widehat q=2\widehat p\,\kappa_0\widehat C . \tag{2}
```

A common multiplicative change of the three readings cancels from $R$. The sign of $q$ also survives. Its magnitude requires consistent wave and stiffness units. Indeed replacing $(\kappa,J,q)$ by $(s^2\kappa,sJ,s^2q)$ for $s>0$ preserves the readings exactly. Background subtraction matters because a common **additive** offset does not have this symmetry.

Three descending numbers always give a root. They do not by themselves validate the model. Check $\widehat B=x-\widehat Cx^2>0$ and the short-branch condition. A fourth reading at a declared area is a test. It must solve $E(t/t_0)^{\widehat p}=\widehat B+\widehat C E^2$ on the same branch. Varying hidden sources, drift in the calibration or spatial structure can spoil this test.

### A bounded-error version

Use $h=1/64$, $t=1+(n+1/2)h$ and edges beginning at ticks **3, 48 and 123**. Their $t/h$ values are $67.5,112.5,187.5$, an exact progression with factor $5/3$. Calibrate $\kappa_0=67.5$. Across the full ranges

```math
0.5\le p\le2,\qquad 5.94\le J\le6.06,\qquad q\in\{1,0,-1,-2\}
```

every individual arc is shorter than $0.1$. The smallest possible stiffness occurs on the first edge at $p=2$ and $6.06/[67.5(64.5/67.5)^2]<\sin(0.1)$.

Allow any errors at most $10^{-6}$ per normalized reading, including errors in background subtraction. With exact times and stiffness calibration, [interval evaluation](results.txt) gives
$$
|\widehat p-p|<0.00037,\qquad |\widehat q-q|<0.30 .
$$
Rounding to the nearest candidate recovers the label. This tolerance is demanding. At $r_0=1/4096$ it is about $5.96\cdot10^{-14}$ in the original log scale. The result assumes access to the increments. It does not construct a meter or prove that the required subtraction can be achieved.

**Error calculation.** Form the noisy quadratic $\widetilde Q(U)=\tilde a U^2-\tilde b U+\tilde c$. The code checks strict ordering throughout each input box. The second root is below one, giving
$$
|\widetilde R-R|\le\frac{|\widetilde Q(R)|}{\tilde a(R-1)}.
$$
At fixed true $R$, the original quadratic vanishes. Enclose the difference by the three errors times the respective partial derivatives on the box joining the true and measured prices. For instance the $x$ derivative is $2x(zR^2-yR)+y^2-z^2$. Compute $\Delta p=\log(1+\Delta R/R)/\log(5/3)$. For price errors $u,v$ on $x,y$ and $D=x^2-y^2$, use
$$
\Delta C=\frac{u-vR-(y+v)\Delta R-C\Delta D}{D+\Delta D},\qquad
\Delta D=(2x+u)u-(2y+v)v .
$$
This avoids subtracting two loose enclosures of nearly identical terms. The [code](check.py) covers 256 exponent intervals, eight current intervals and all four labels with 256-bit Arb balls. A separate ambient-coordinate recurrence starts with the first turn and actually traverses 249 steps at 16 nominal settings. It evaluates the prices directly from the chords.

**Reserve the fourth observation.** Tick 248 has multiplier $312.5$, the next member of the progression. Keep the unrounded fitted parameters, put $U=R^3$ and predict the reading from the first three alone,
$$
w=\frac{2B}{U+\sqrt{U^2-4BC}} .
$$
The same boxes bound the prediction error below $63\cdot10^{-6}$. To check this calculation denote the changes in $B,C,U$ by $b',c',u'$ and the predicted reading by $\tilde w$. Subtract the two quadratic equations to get

```math
\bigl[U+u'-(C+c')(\tilde w+w)\bigr]\,(\tilde w-w)=b'+c'w^2-u'w.
```

The bracket stays positive. Include a further $10^{-6}$ measurement error at tick 248. **A discrepancy of $64\cdot10^{-6}$ or larger rules out the joint assumptions of this test.** A pass alone cannot select the model. This threshold checks the whole fitted history at that time. It is too loose to distinguish neighboring curvatures by the fourth reading alone.

## 3. Does changing resolution force $p=1$?

Take a fixed smooth probe with nonzero speed $v$ at a fixed area $t$, so $\ell=hv+O(h^2)$. Put $A_h=h\kappa$. Then
$$
\frac{J}{A_h}\to v,\qquad
\frac{E}{hp A_h}\to v^2/2,\qquad A_h=C_h t^p h^{1-p}.
$$

**Fixed normalization.** If both the exponent and a positive coefficient $C_h=C$ are fixed, either a finite nonzero current or a finite nonzero gravitational rate requires $p=1$. Even a dyadic sequence suffices, since $A_{h/2}/A_h=2^{p-1}$. A smooth nonzero clock with unit charge has $\Delta T=h/t$ and price $h/(2t)$, so the same test can use the wave-to-clock price ratio. The clock cannot absorb a divergence while holding its charge, units and finite rate fixed.

**Running normalization.** For any $p>0$ choose $C_h=C h^{p-1}$. The limiting current and rate become $Ct^p v$ and $pCt^p v^2/2$. This is a common continuum dynamics at every resolution. In the smooth wave-map equation it gives damping $p/t$ by differentiating $t^p U_t$ covariantly. The existence of a separate material clock imposes no equality between its coefficient and the wave coefficient. Requiring a common current coefficient up to a fixed calibration at two different areas would impose $t^{p-1}$ constant and force $p=1$. Another operational test is to compare displacements over equal logarithmic clock intervals $[a,b]$ and $[\mu a,\mu b]$ on the homogeneous solution. Their limiting ratio is $\mu^{1-p}$, derived below. Equality at any $\mu>1$ selects one.

Equivalently, at any fixed step the work $`\int_0^\ell J(u)\,du`$ in the family of arcs at the same $\kappa$ equals $\kappa X_q(\ell)/2$. Postulating that this work gravitates with the same coefficient as the scalar clock forces $p=1$. This is an extra coupling postulate. If $h$ is a physical cutoff with no finer realizations, the limiting argument does not apply. The finite three-reading test still does.

## 4. Can two steps be replaced by one?

Here resolution has a different meaning. Keep the incoming current and both endpoint fields fixed. Require the coarse description to give the **same accumulated gravitational reading**. Two positive steps on one geodesic suffice for an obstruction. Define
$$
b_i=\frac{E_i}{pJ}=\frac{S_q(\ell_i/2)}{C_q(\ell_i/2)}.
$$
A single step of the same curvature covering $\ell_1+\ell_2$ at the same $J$ would need
$$
b_{\rm one}=\frac{b_1+b_2}{1-q b_1 b_2},\qquad
\frac{b_{\rm one}-(b_1+b_2)}{b_{\rm one}}=q b_1 b_2 .
$$
This follows from the sine and cosine addition laws in the target. At $q=-1$ it is the bounded addition law. The actual gravitational reading adds linearly. Thus **the two readings disagree whenever $q\ne0$**, even after allowing the coarse stiffness to be adjusted to fit the endpoint. This calculation holds on the positive short branch with a common $p$. The error is positive for a sphere and negative for a hyperbolic target.

For $J=3$, $p=1$ and successive stiffnesses $64.5,65.5$, the one-step reading minus the two-step sum is approximately $+7.39\cdot10^{-5}$ at $q=1$ and $-7.36\cdot10^{-5}$ at $q=-1$ in normalized units. The flat difference is exactly zero. This mismatch concerns replacing a history by a single new edge. It does not break the equality of the two paths around any original diamond.

### Allowing the curvature to change

Demand reproduction for **every sufficiently small current**, so the coarse law must reproduce a response curve. This stronger version admits an exact classification, even allowing a different effective curvature on each substep of the scalar response. Write

```math
r_i=\kappa_i^{-1},\qquad z_i=q_i r_i^2,\qquad R_*=\sum_i r_i .
```

For the physical homogeneous histories all $q_i=q$. Varying $q_i$ here only parametrizes alternative one-dimensional laws along the ray. It does not identify different target manifolds. Let $`L_*(J)`$ be the total arc length and $`G_*(J)`$ the sum of the wave prices. Differentiating $S_{q_i}(\ell_i)=r_iJ$ gives

```math
L_*'(J)=\sum_i\frac{r_i}{\sqrt{1-z_iJ^2}},\qquad
G_*'(J)=pJ L_*'(J).
```

Both length and price vanish at zero. A matching single step must have inverse stiffness $`R_*`$ and the same $p$ by the leading terms. Expanding the first derivative gives coefficients

```math
[J^{2m}]L_*'(J)=\frac{\binom{2m}{m}}{4^m}\sum_i r_i z_i^m .
```

Matching the first three is equivalent to matching total weight, mean and second moment. For a proposed single parameter $`z_*`$ this implies

```math
\sum_i r_i(z_i-z_*)^2=0 .
```

Every weight is positive. Hence one step suffices **if and only if all $q_i/\kappa_i^2$ coincide**. Sufficiency follows by factoring the common square root and integrating both derivatives. The effective curvature is then $`z_*/R_*^2`$. Equal steps of stiffness $\kappa$ and curvature $q$ give $q_{\rm coarse}=q/n^2$ for $n$ steps. Unequal steps of a fixed nonzero curvature fail already at fifth order in the length curve after fitting its linear and cubic terms.

A formal escape is to let $`q_i=z_*/r_i^2`$ at every resolution. For $`z_*\ne0`$ this sends the target curvature to infinity as $r_i\to0$. It abandons a common finite target. A fixed nonzero $`z_*`$ cannot describe a regular fixed-curvature continuum.

### Can several effective steps do better?

The exact minimum is the number of distinct $z_i$. Equal parameters can be combined by adding their $r_i$. Conversely, suppose the alternative uses only parameters in a finite set $T$. Evaluate the moment equality on the polynomial
$$
P(z)=\prod_{w\in T}(z-w)^2 .
$$
The alternative gives zero. Every original contribution $r_iP(z_i)$ is nonnegative. Thus each original $z_i$ belongs to $T$. Moments through order $2|T|$ suffice. The [Lean proof](Resolution.lean) includes the polynomial induction and the count bound.

For fixed $q\ne0$ and strictly increasing stiffnesses, a history of $n$ steps needs at least $n$ steps **within this chord family** to reproduce the full ideal response. This does not lower-bound the memory of arbitrary programs computing the curve. Nor does it guarantee that noisy observations resolve the parameters. For three successive negative-curvature steps the [exact rational test](results.txt) gives a positive moment determinant only about $1.85\cdot10^{-36}$. The normalized moment matrix has entries $\sum_i r_i z_i^{j+k}$ for $j,k=0,1,2$, with the binomial factors removed. The determinant equals the product of weights times the squared Vandermonde determinant.

## 5. What survives refinement

For a fixed bounded curvature, bounded $J$ and positive coefficients with $\max_i r_i\to0$, define $\eta=\max_i|z_i|J^2<1$. For $0\le u\le J$ the mean value theorem bounds

```math
|L_*'(u)-R_*|\le R_*\,\eta/[2(1-\eta)^{3/2}] .
```

The same relative factor bounds the error of $`L_*`$ from $`R_*J`$ and of $`G_*`$ from $`pR_*J^2/2`$ by integration. With $\kappa_i=Ct_i^p/h_i$ at the midpoint of each subinterval, $`R_*`$ tends to

```math
R(a,b)=\frac1C\int_a^b t^{-p}\,dt,\qquad
R(\mu a,\mu b)=\mu^{1-p}R(a,b).
```

The limiting price for total traveled arc $\ell$ is therefore

```math
G=\frac{p\,\ell^2}{2R(a,b)}.
```

On a short geodesic this is squared **intrinsic** distance times a coefficient. One can also hold that short endpoint fixed, since the length curves converge uniformly to the strictly increasing line $R(a,b)J$ near its required current. A quadratic law has emerged even for a curved target. It describes the accumulated price of a refined geodesic history. Substituting it back as the elementary two-direction diamond action would violate the [R74 selection theorem](../../R74/Action/README.md) when $q\ne0$. The radial derivative of $\ell^2$ with respect to $X_q$ is $\ell/S_q(\ell)$, which is then distance-dependent.

**The clock has its own discretization error.** In the flat case an exact single edge matching all serial currents requires inverse stiffnesses to add. The unique additive rule with local density $1/(Ct^p)$ is $R(a,b)$ above, by subdividing and taking Riemann sums with locally uniform short-edge consistency. For the unit clock this gives $\log(b/a)$. The R73 midpoint step $(b-a)/[(a+b)/2]$ is smaller by strict convexity of $1/t$. The midpoint steps converge, although they do not add exactly across grid changes. This alone can generate a false discrepancy if clock and wave are compared at different resolutions.

At fixed current and with these regular continuum scalings, curvature disappears from the leading **homogeneous** signal. The finite-grid curvature decoder exploits smaller effects. As $r\to0$ the correction to $p rJ^2/2$ is $p q r^3 J^4/8+O(r^5)$. Thus fixed absolute precision will not support this decoder indefinitely. A genuinely physical mesh and a numerical resolution parameter call for different interpretations of the experiment.

## Reproduction and scope

Run **python -B check.py** with python-flint. The [transcript](results.txt) includes the two-step mismatch, a refinement table and the three-reading test. The table columns are step count, clock error, length error and wave-price error for $q=-1$, $J=2$, $p=C=1$ over $[1,1.25]$. Printed diagnostic numbers are rounded. The bounds on the decoder are checked with balls. The direct ambient trajectories use higher precision to cover repeated interval widening.

The [32 Lean statements](Resolution.lean) cover the dyadic limit, running normalization, addition obstruction, positive-weight moment witness, count bound, clock composition and algebra for the decoder and its errors. The homogeneous solution, series expansion, general root argument, physical interpretation and limiting estimates are written arguments. These calculations neither establish a fundamental grid nor select a particular curvature or exponent in nature.
