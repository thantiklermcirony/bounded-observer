# How many falling bodies set the scale?

**Daniel John Murray · The Bounded Observer · R226 · Analytical draft for review**

[Guide](README.md) · [Wave comparison](Scale.md) · [Numerical checks](paths.py)

A cone distinguishes possible motion from impossible motion. It does not say whether an atom takes the same amount of time to oscillate here as it did along the road. A massive body's path can reveal a change of scale even when **no clock is carried on the path**. But a force acting on that body can look like a change of scale.

Here are distinct counts in four spacetime dimensions. Each direction includes a local second derivative of a path through the same event. Each count has a different hypothesis.

| What is supplied | What can be recovered or tested at the event | Directions |
|---|---|---:|
| Unforced motion with a clock giving affine ticks | The entire local gradient of log scale | 1 |
| Unforced motion, path shape only | The same gradient | 2 |
| A possible unknown Lorentz force, path shape only | The gradient separately from that force | 3, in a common two-plane |
| The same force model | The gradient and the entire force tensor | 4 independent |
| A general quadratic connection law for path shapes | Whether **all** those shapes have the proposed conformal acceleration law at the event | 12 chosen |

The counts concern local directions. Finding a field requires data over a region. Finding one global metric requires another test on loops. There is also a distinction between finding a metric in the units of a particular carrier and demonstrating that every material standard realizes those units.

The relation between light cones, free paths and scale is classical. See [Matveev on reconstructing a connection from paths](https://arxiv.org/abs/1101.2069), [Matveev and Trautman on conformal and projective compatibility](https://doi.org/10.1007/s00220-013-1850-7) and [Matveev and Scholz on the light-cone criterion](https://arxiv.org/abs/2001.01494). The focus here is explicit finite designs, interference from unmeasured forces, accuracy and an independent test with waves. No claim of historical priority is made.

## 1 · What can be read without an inertial laboratory?

Let a connected region of dimension $n\ge3$ have smooth event coordinates and a smooth field of Lorentz cones. Choose any smooth representative $h$ of signature $(+,-,\ldots,-)$, including its first derivatives. The candidate metric is $g=s h=e^{2\phi}h$ with $s>0$. Define

$$
 \beta=d\phi,\qquad B=h^{-1}\beta,\qquad
 D=\nabla^h,\qquad
 \nabla^g_X Y=D_XY+\beta(X)Y+\beta(Y)X-h(X,Y)B . \tag{1}
$$

The connection formula follows by substitution in torsion freedom and metric compatibility. We use it also with a trial one-form $\beta$ before deciding whether that form is exact. For $h\mapsto e^{2\chi}h$ the same connection has $\beta\mapsto\beta-d\chi$. Thus the derivative assigned to scale depends on the chosen reference. The reconstructed $g$ does not.

Use any parameter $t$ along a regular observed timelike curve. Set $v=dx/dt$ and $q=h(v,v)>0$. Its second derivative in a chart gives

$$
 A=D_v v=\frac{d^2x}{dt^2}+\Gamma_h(v,v).
$$

Changing the parameter multiplies $A$ by a square and adds a multiple of $v$. We can report the class of $A$ modulo $v$, with the same square convention. Equivalently use the representative unit tangent $u=v/\sqrt q$ and its acceleration

$$
 a(u)=D_u u=q^{-1}\left(A-\frac{h(A,v)}q v\right).
$$

All these expressions require neighbouring event labels, no synchronized absolute clock. Free paths of a metric $g$ in the specified class must and do satisfy

$$
 \boxed{\quad a(u)=B-\beta(u)u.\quad} \tag{2}
$$

Indeed (1) gives precisely $\nabla^g_v v$ parallel to $v$, the condition for a local change to affine parameter. A null direction instead has $q=0$, and the entire correction to $A$ is longitudinal. Even knowing every unparametrized null geodesic cannot fix $\beta$.

For a **single** path (2) determines $B$ up to addition of a multiple of $u$. Two distinct future directions give two affine lines of candidates with at most one common point. If they do not intersect, reject the model. Neither an affine connection shared by other probes nor a globally inertial frame is needed to make this comparison. The physical identification of these paths as freely falling is an input being tested.

If a tick record $\tau$ along this path is affine for $g$, then $\tau'/\sqrt q=C e^{\phi(x(t))}$ for some fixed $C>0$ after choosing orientation. Thus the scalar

$$
 r=\frac1{\sqrt q}\frac{d}{dt}\log(\tau'/\sqrt q)=\beta(u)
$$

completes $B=a(u)+ru$. The unknown constant clock gain cancels. Assuming the path is unforced and the tick is affine is stronger than recording positions. A drifting oscillator can fail the equation.

## 2 · A material carrier with an unknown force

A model that actually produces the paths is useful. For a single species suppose its classical ray action is

$$
 \int \left[m(x)\sqrt{h(\dot x,\dot x)}+A_\mu^{\rm pot}(x)\dot x^\mu\right]dt,
 \qquad m(x)>0 . \tag{3}
$$

This is a restricted dynamical hypothesis. It also arises by eliminating $p$ and a positive multiplier $\lambda$ from the canonical action with integrand
$p(\dot x)-\lambda[h^{-1}(p-A^{\rm pot},p-A^{\rm pot})-m^2]/2$. Stationarity in $p$ gives $p=A^{\rm pot}+h(\dot x,\cdot)/\lambda$, and the constraint gives $\lambda=\sqrt q/m$. A local mass shell alone does not establish this canonical rule. The earlier project paper *A Ruler From Recoil*, Transport §3, used the forward motion law. Here the motion is measured and the coefficients are unknown.

For (3) put $\beta=d\log m$ and define the skew map $Z$ by $h(w,Zu)=m^{-1}dA^{\rm pot}(w,u)$. The Euler equation is

$$
 \boxed{\quad a(u)= B-\beta(u)u+Zu .\quad} \tag{4}
$$

Indeed the momentum is $m u^\flat+A^{\rm pot}$. Differentiate it along the curve, holding the metric parallel. The potential derivatives give $(\partial_\mu A_\nu^{\rm pot}-\partial_\nu A_\mu^{\rm pot})u^\nu$, and differentiating $m$ supplies the longitudinal subtraction. Under a change of representative $m\mapsto e^{-\chi}m$ and $Z\mapsto e^{-\chi}Z$. The effective metric in this species' units is proportional to $m^2 h$.

### Three paths isolate the scale

At the event choose an $h$-unit timelike $e$ and an orthogonal unit spacelike $r$ with $h(r,r)=-1$. Launch along

$$
 u_0=e,\qquad u_\pm=c e\pm z r,\qquad c>1,\quad z=\sqrt{c^2-1}.
$$

Let $t_0=r$, $t_\pm=\pm z e+c r$ and $\ell_j=-h(t_j,a(u_j))$. Use $\perp$ for the common transverse space, and write $B=B_0e+B_r r+B_\perp$. Then

$$
 \ell_0=B_r+f,\qquad \ell_\pm=c B_r\mp z B_0+f,
 \qquad f=-h(r,Ze).
$$

The unknown force contributes the same longitudinal term since it is skew and the two-by-two change of basis has determinant one. Transversely $a_\pm^\perp=B_\perp+c(Ze)^\perp\pm z(Zr)^\perp$, while $a_0^\perp=B_\perp+(Ze)^\perp$. Therefore

$$
 B_0=\frac{\ell_- -\ell_+}{2z},\qquad
 B_r=\frac{(\ell_++\ell_-)/2-\ell_0}{c-1},\qquad
 B_\perp=\frac{c a_0^\perp-(a_+^\perp+a_-^\perp)/2}{c-1}. \tag{5}
$$

They also determine $Ze,Zr$. Arbitrary skew action wholly within the transverse space is invisible. Three generic independent directions in four dimensions can fail where these three **coplanar** directions succeed.

Two distinct directions $u,v$ can never suffice in $n\ge3$ under (4). Choose any nonzero $b$ orthogonal to them and a covector $\alpha$ with $\alpha(u)=\alpha(v)=1$. The change

$$
 \Delta B=b,\qquad
 \Delta Z(w)=-b\alpha(w)+\alpha^\sharp h(b,w)
$$

is skew in its force part and cancels on both paths. This works for any independent list of fewer than $n$ directions. The changes can be realized at the event in (3), since the gradient of $\log m$ and the antisymmetric derivative of a potential can be specified independently there.

### How to recover all the force

With $n$ independent future unit vectors $u_i$, write $a_i=a(u_i)$, $b_i=\beta(u_i)$ and $c_{ij}=h(u_i,u_j)>1$ for $i\ne j$. Skewness gives

$$
 b_i+b_j=\frac{h(a_i,u_j)+h(a_j,u_i)}{1-c_{ij}} .
$$

Three pair sums determine a triangle's three values. The remaining sums then fix all $b_i$ and test consistency. Solve in the dual basis for $\beta$, then assign $Zu_i=a_i-B+b_i u_i$. These pair equations and $h(a_i,u_i)=0$ guarantee skewness. If the directions span codimension at least two, a nonzero skew map on their orthogonal complement is invisible. If fewer than $n$ directions span codimension one, the independent-list construction above applies. This proves the sharp count for both coefficients.

For several bodies the operation is performed separately. Equality of their inferred $\beta$ over a connected patch means their $m$ ratios are constant there provided each integrates. With a common potential and opposite charges at the same mass, averaging the two accelerations at each direction removes $Z$. In particular an independent pair of internal levels with the same scale factor and equal coupling to a potential can supply a different check. If their accumulated phases on one common path are given by (3) in units $\hbar=1$, subtracting gives $`(c_2-c_1)\int e^\phi\sqrt{h(\dot x,\dot x)}\,dt`$ when $m_i=c_i e^\phi$. This requires distinct levels, coherent comparison, and actual co-location or independent control of any separation and control phases. Equal couplings at unequal masses can give different free paths. If a probe couples to an unknown velocity-dependent force beyond (4), none of these counts certifies a separation.

## 3 · Can finitely many launches check every other direction?

Equations (2) and (4) are rival inputs. There is a wider test for the pure metric proposal (2) if one has a reason to allow any quadratic connection law. It can reject a false scale recovered from just two bodies.

At a point define the shape record $W(v)=v\wedge A$ of the selected curve with tangent $v$. Suppose every future timelike direction has a definite smooth path law and the record has a third-order Taylor expansion at the **zero tangent** from within the cone, with remainder $o(|v|^3)$. This concerns rescaling the parameter on rays, not a body travelling with vanishing four-velocity. A scaled tangent produces $W(\lambda v)=\lambda^3 W(v)$ for $\lambda>0$. Consequently the exact record is a homogeneous cubic. Lower terms vanish on an open cone and the cubic term agrees there by taking $\lambda$ to zero along each ray.

This regularity is a precise way to state the quadratic assumption without hypothesizing any coordinate system in which the observed paths are straight. Since $v\wedge W(v)=0$ identically, we can write

$$
 W(v)=v\wedge S(v,v),\qquad
 S^k(v,v)=\frac1{n+1}\sum_i\partial_{v^i} W^{ik}(v).
$$

Differentiate $v^iW^{jk}+v^jW^{ki}+v^kW^{ij}=0$ in $v^i$ and sum, using homogeneity. Polarization gives a symmetric bilinear map. A change of reference connection changes $W$ only by a cubic. Conversely every quadratic acceleration modulo the tangent gives such a record. The Taylor condition is thus substantive and equivalent to this form. A parameter choice or a relabelling of the chart cannot guarantee it. For example (4) adds $`\sqrt{h(v,v)}\,v\wedge Zv`$ to the shape record. This need not be cubic.

The freedom in $S$ is

$$
 S(v,v)\longmapsto S(v,v)+\alpha(v)v
$$

for any linear form $\alpha$. Indeed, if a quadratic map $Q$ is parallel to $v$, the polynomial identities $v^i Q^j=v^j Q^i$ imply $Q^i$ is divisible by $v^i$ and the remaining linear factors agree. Only this freedom is invisible. Ordinary paths also cannot see the antisymmetric part of an affine connection. The number of independent coefficients for the shape law is therefore

$$
 d_n=\frac{n^2(n+1)}2-n=\frac{n(n-1)(n+2)}2.
$$

**Sharp finite test.** For this class of laws the minimum number of timelike directions at an event needed to determine the whole law, or to decide whether it has form (2) for some $B$, is

$$
 \boxed{N_n=\left\lceil n(n+2)/2\right\rceil.} \tag{6}
$$

Each direction supplies at most $n-1$ independent entries. Below (6) some nonzero shape law is invisible on the queried directions by rank. With two distinct directions such a law cannot have form (2), since the only such law invisible there has $B=0$. If fewer distinct directions have been queried, add another direction before using this argument. This proves necessity even for a deterministic adaptive schedule by following the zero-answer branch. Each trial law is realized locally by a smooth connection, extending $S$ in a chart and using $D-S$. This is a pointwise unparametrized test without other knowledge about the unknown connection. Assuming separately that its null geodesics already follow the cone geometry restricts this class.

### A launch schedule attaining the count

Choose any basis $e_i$ of future timelike vectors within the allowed open velocity range, using a convex subcone of it. Positive combinations stay inside. Set $r=\lceil n/2\rceil$ and give each of $r$ pairs of indices its own colour. Remove the last member of the last pair if $n$ is odd, leaving exactly $n$ indices. Choose an orientation of the edge inside each pair. Between any two pairs orient their four cross edges as a directed four-cycle, deleting the missing vertex and its incident edges afterwards. Use $0<\tau<1$, for example $\tau=1/2$.

1. Launch along all $e_i$.
2. For every oriented edge $i\to j$ launch along $e_i+\tau e_j$.
3. For each colour $a$ launch along $\sum_i (1+\mathbf 1_{\mathrm{colour}(i)=a}) e_i$.

This uses $n+\binom n2+r=N_n$ directions. We show that a law giving zero answers is invisible everywhere. After the first set choose the free $\alpha$ to set $S(e_i,e_i)=0$ exactly. The second set implies $S(e_i,e_j)=c_{ij}(e_i+\tau e_j)$ for $i\to j$. Thus for $v=\sum x_i e_i$ the $`i`$th component of $S(v,v)$ is $`2x_i(Cx)_i`$ for a zero-diagonal matrix $C$ with $C_{ij}=c_{ij}$, $C_{ji}=\tau c_{ij}$ on that edge.

All $x_i$ in the third set are positive, so $Cx$ must have identical entries for each of those launches. Their coefficient vectors span all vectors constant on each colour, since on the colour space they are the columns of $I+\mathbf1\mathbf1^T$. Hence the sum of entries of any row of $C$ over the columns of colour $a$ is independent of the row. Looking at the two rows of that very colour gives values $c$ and $\tau c$. They must vanish. A singleton gives zero immediately by the diagonal. All the colour sums therefore vanish.

For any two distinct colours each row has at most one outgoing and one incoming edge to the other colour. Take a cross edge of maximal coefficient magnitude in that colour pair. In its outgoing row a cancelling term has magnitude at most $\tau$ times that maximum, which is impossible unless the maximum is zero. This proves $C=0$. The reconstruction is linear, and the count is sharp. Checking the fitted $B$ of (2) on the schedule now checks all directions under the stated class.

As the basis rays approach one another the inversion can be poorly conditioned. In a chosen component norm set the diagonal $`i`$th component of $S(e_i,e_i)$ to zero as a gauge. Stack the maps $S\mapsto [S(v,v)]$ modulo each known $v$ using orthonormal rows annihilating $v$ in the numerical coordinates. Call this matrix $L$. With coefficient vector in the same convention, a least-squares error from additive stacked error $d$ is at most $`\|d\|/\sigma_{\min}(L)`$. More generally, for true data $y=L_{\rm true}c$ and a fitted $\hat c$ with $`\|L\hat c-\hat y\|\le r_0`$, $`\|\hat y-y\|\le d_0`$, $`\|L-L_{\rm true}\|\le a_0<\sigma_{\min}(L)`$,

```math
 \|\hat c-c\|\le\frac{r_0+d_0+a_0\|\hat c\|}{\sigma_{\min}(L)-a_0}.
```

This follows by applying $L_{\rm true}$ to the difference. A nonzero residual on an independent extra ray can test the quadratic assumption itself. In four dimensions the minimum schedule has exactly 36 independent scalar entries and will fit arbitrary entries by a quadratic law. Passing its interpolation step alone is no confirmation.

Without a class restriction every finite directional schedule can fail. Multiply a fixed vector by $h(v,v)$ times a smooth bump in an untested open set of velocity ratios. This alters the path equation transversely there and preserves the selected rays. It can even extend once differentiably at the zero tangent by homogeneity and a smooth angular cutoff. An arbitrarily large finite schedule does not remove the need for a physical premise about untested motion.

## 4 · Precision and a preferred speed for a specified instrument

For error budgets choose normal coordinates of the **reference** $h$ at the event, with $h=\mathrm{diag}(1,-1,\ldots,-1)$ there. These are computed from the cone representative. The recorded matter need not have zero coordinate acceleration in this chart. Let $t=x^0$ and $w=d\mathbf x/dt$, $|w|<1$. Denote the spatial acceleration by $J(w)$. In a chart with the same zeroth-order frame but nonzero Christoffel symbols add the known correction $\Pi_w\Gamma_h[(1,w),(1,w)]$, where $\Pi_w(y)=\mathbf y-w y^0$. In (2),

$$
 J(w)=(1-|w|^2)(\mathbf B-w B_0). \tag{7}
$$

At velocities $w=\pm b r$ in (5), with $r$ now the unit spatial axis, $c=(1-b^2)^{-1/2}$ and $z=bc$, one has $\ell_\pm=c^3 J_\parallel(\pm b r)$ and $a_\pm^\perp=c^2 J_\perp(\pm b r)$. These identities follow by projecting $(0,J)$ perpendicular to $(1,w)$ and dividing by $1-b^2$. They hold with or without the force.

Suppose the corrected accelerations are known to absolute spatial norm error $\eta$ per setting, with exact directions and units. In (7), two settings $w_1,w_2$ give a bound on the error of $B_0$ of

$$
 \eta\frac{(1-|w_1|^2)^{-1}+(1-|w_2|^2)^{-1}}{|w_1-w_2|}.
$$

Subtract the normalized readings and project onto the velocity difference. For opposite speeds $b$ this becomes $\eta/[b(1-b^2)]$. By (5) that same bound survives **arbitrary unknown $Z$**. The best possible worst-case error over any number of settings with this deterministic error convention is

$$
 \boxed{ \frac{3\sqrt3}{2}\eta,\qquad b=1/\sqrt3 .} \tag{8}
$$

Indeed $`g_*=\max_{0<b<1} b(1-b^2)=2/(3\sqrt3)`$. The two laws $\mathbf B=0$, $Z=0$, $`B_0=\pm\eta/g_*`$ admit the identical zero record at every velocity. The opposite pair at the maximizing speed attains the lower bound. Speeds are relative to the local cone in the selected time frame. This is an optimal instrument setting, not a new invariant of matter. Random errors with independent repetitions are a different experiment.

For the full three-direction design (5), the errors on $B_r,B_\perp$ are bounded by $(c^3+1)\eta/(c-1)$ and $(c^2+c)\eta/(c-1)$ respectively. A slow pair costs precision when distinguishing the force from the spatial gradient. A pair near the cone costs precision when converting positions to unit-tangent accelerations.

Errors in the directions and chart must be budgeted separately. For example if velocities remain in the unit ball, $`\|\Delta w\|\le d`$, $`\|\Gamma_h\|\le C`$ and the connection error is at most $\eta_\Gamma$, the extra error in the chart correction is at most $`6Cd+2\sqrt2\,\eta_\Gamma`$ by expanding the two velocity factors and $\Pi_w$. If actual launches miss their intended settings also use a bound on the variation of the true corrected $J$ between the two settings, e.g. $L_J d$ for a verified Lipschitz constant $L_J$. Without speed and calibration control (8) is not an error certificate.

### From bounded position errors to a sharp launch experiment

The cost of obtaining a second derivative matters. Suppose a launch event at $t=0$ and initial velocity are known exactly. In the reference chart each recorded position has arbitrary norm error at most $\delta$. Assume $|\mathbf x^{(4)}|\le M$ on the measured interval with $M>0$. At $\pm l$ the centred second difference using the exact centre gives

$$
 \eta\le 2\delta/l^2+Ml^2/12 .
$$

The first term counts two position errors. The second follows from Taylor expansion. Put
$l=(24\delta/M)^{1/4}$ and $H=Ml^2/6=\sqrt{2\delta M/3}$.
Then $\eta\le H$ and (8) gives $`H/g_*`$. A two-sided segment centred on the event is required. An uncertain centre adds $2\delta/l^2$ if it has the same error allowance.

**Even continuous access to positions in this aperture, for every initial velocity, cannot asymptotically improve the leading constant** for $B_0$ at this event. To see this take a flat reference $h$ and two real metrics $e^{2\phi_\pm(t)}h$. Use

```math
 f(t)=Ht^2/2-Mt^4/24,\qquad
 \phi_\pm(t)=\pm k f'(t)/g_*,\qquad
 k=\left(1+\frac{12Hl}{g_*}+\frac{56H^3}{M g_*^2}\right)^{-1}.
```

Here $f(0)=0$, $f(l)=\delta$, and $f$ is increasing for $0\le t\le l$. For initial speed $b$ and fixed spatial direction the exact geodesic speed is

$$
 R_b(\phi)=\frac{b}{\sqrt{b^2+(1-b^2)e^{2\phi}}}.
$$

Indeed $`R'_b=-R_b(1-R_b^2)`$ gives (7) at all times. This includes rest. The derivative magnitudes through third order in $\phi$ are bounded respectively by $`g_*,2g_*,7g_*`$, by differentiating the scalar equation. At every measured time the two exact positions differ by at most $2k f(t)$ after integrating the speed difference. A common midpoint record therefore works for all velocities in both worlds. Also $|f''|\le2H$, $|f'''|\le Ml$, $|f''''|=M$. By the chain rule each position has fourth derivative bounded by

```math
 kM+12k^2 HMl/g_*+56k^3 H^3/g_*^2\le M.
```

Their $B_0$ values at the event are $`\pm kH/g_*`$. Thus the worst possible estimation error lies between $`kH/g_*`$ and $`H/g_*`$. The ratio tends to one as $\delta\downarrow0$ at fixed $M$. This lower bound uses actual unforced conformal geodesics, no independently selected perturbations of their accelerations. It concerns only paths passing through the event with the stated aperture. Extra clocks and wave measurements are outside the lower bound.

There is also a rate obstruction even with observations of those same paths over arbitrarily long times. Use $l_1=(\delta/M)^{1/4}$, $`A=\delta/(2g_* l_1)`$ and $\phi_\pm=\pm A\sin(t/l_1)$. For $A\le1/8$ the fourth derivative is bounded by $`g_* A(1+6A+7A^2)/l_1^3\le M`$. The speed difference changes sign after half a period and has fixed sign within each half. Its integral from zero is bounded in magnitude by $`4g_* A l_1=2\delta`$ at all times. Yet the two gradients give a lower error bound $`A/l_1=\sqrt{\delta M}/(2g_*)`$. Long observation alone does not improve this worst-case order.

## 5 · Is there one ruler on the region?

The local reconstruction gives a trial one-form $\beta$. A single metric requires every closed path integral of $\beta$ to vanish. Locally this is equivalent to $d\beta=0$ on sufficiently small balls. Globally check the periods too. If they vanish take

$$
 \phi(x)=\phi(x_0)+\int_{x_0}^x\beta,\qquad g=e^{2\phi}h .
$$

Path independence and differentiation along short segments prove sufficiency and uniqueness up to a constant. A single independently calibrated timelike duration, of known relation to $g$, fixes that constant. Loops here are sums and differences of readings, not closed journeys into the past. Locally one can join two events by going forward to a common later event and algebraically reversing the other leg. A compact circuit can be subdivided in such charts.

For (4) in addition put $m\propto e^\phi$ and $\mathcal F(w,u)=m h(w,Zu)$. A local potential in (3) exists precisely when $d\mathcal F=0$, by integration on coordinate balls. For one global ordinary potential require exactness of this two-form. The paths leave an additive closed one-form in the potential unmeasured. They cannot measure an independent phase around a hole. The unknown multiplicative normalization of $m$ scales $\mathcal F$ with it. These are tests on motion and its material action, not a derivation of a field equation for the force.

### Robust loop test without differentiating noise

For a finite connected network let an oriented edge have signed log-scale estimate $w_{ij}=-w_{ji}$ and positive error unit $\delta_{ij}=\delta_{ji}$. The exact least common enlargement of those units that permits a common scalar at the vertices is

```math
 r_*=\min_\phi\max_{ij}\frac{|\phi_j-\phi_i-w_{ij}|}{\delta_{ij}}
     =\max_C\frac{|\sum_C w_{ij}|}{\sum_C\delta_{ij}}. \tag{9}
```

Use zero if there are no nontrivial cycles. Summing proves necessity. Give each directed edge cost $`w_{ij}+r_*\delta_{ij}`$ with $`r_*`$ from the right side. There are no negative cost cycles, so shortest directed costs from a base vertex are finite. The triangle inequality for those costs in both directions gives exactly the required intervals. Simple cycles suffice by decomposing any closed walk. This tests the measured network only. For an edge of coordinate length $l$ sampled at its midpoint along a straight segment, one sufficient $\delta_{ij}$ is $l\epsilon_\beta+L l^2/4$ given pointwise covector error $\epsilon_\beta$ and true variation bounded by $L$ times distance.

There is a continuum counterpart. Let $D_0$ be a compact convex coordinate body with interior, $\beta$ continuous there. Use an ordinary fixed coordinate norm for lengths and its dual for covectors. Then

$$
 \boxed{\inf_{\phi\ {\rm smooth}}\ \sup_{D_0}|\beta-d\phi|
     =\sup_C\frac{|\oint_C\beta|}{\mathrm{length}(C)} .} \tag{10}
$$

Take smooth functions on a neighbourhood, and piecewise smooth closed curves of positive length inside the body. Summation again proves necessity. For the opposite inequality let $r$ be the supremum on the right. Take the infimum $f(x)$ of $`\int\beta+r\,\mathrm{length}`$ along paths from a fixed base to $x$. Returning along the straight segment bounds the infimum below since closed costs are nonnegative. In both directions,

$$
 \left| f(y)-f(x)-\int_{[x,y]}\beta\right|\le r|y-x|.
$$

Thus $f$ is Lipschitz. Convolve with a positive smooth mollifier of radius $\epsilon$ at points more than $\epsilon$ from the boundary. Apply the segment inequality under the integral and take directional difference quotients. The gradient differs from $\beta$ there by at most $r+\omega_\beta(\epsilon)$ for the modulus of continuity. To include the boundary first choose a homothety of ratio $1-\lambda$ about an interior point mapping the body strictly inside. Compose the smoothed function with this map, choosing $\epsilon$ below the new margin. The derivative acquires the same factor $1-\lambda$. Uniform continuity and boundedness of $\beta$ give an error tending to at most $r$ as $\lambda,\epsilon\to0$. This proves (10) as an infimum. A reported continuous estimate within $\epsilon_\beta$ of the true $\beta$ changes either side by at most $\epsilon_\beta$.

For a metric fit at tolerance $r$ in log gradient, the logarithm of the ratio of local scale factors $e^\phi$ at the ends of a segment of length $l$ differs from the integrated estimate by at most $rl$. The actual duration of a journey requires integrating the varying rate along its path. It does not give pointwise control of curvature. For example $\phi_j=j^{-3/2}\sin(j x^1)$ in a fixed flat chart has vanishingly small gradient and second derivatives growing in supremum. The connection difference in (1) is small while curvature can grow.

### Exact failures

* On a flat patch take $\beta=x^1 dx^2$. Use (1) to define a smooth connection. Its paths pass the pointwise test (2) in **all** directions and preserve the null paths. A rectangle detects a nonzero period equal to its signed coordinate area. No local metric in the cone class realizes those paths on a neighbourhood.
* On a spacetime with one spatial circle take $`\beta=\kappa\,d\theta`$ for nonzero constant $\kappa$. Every contractible loop passes. A circuit gives $2\pi\kappa$, so no single scale exists globally. Two future timelike segments from the same event to the same later event can compare different winding numbers on a sufficiently long flat cylinder. The comparison is of integrated $\beta$, not the claim that different trajectories have identical elapsed time.
* Give all bodies in a flat $h$ a common mass factor $m_i(x)=c_i e^{\phi(x)}$, with no force. The action (3) and all trajectories agree identically with constant masses $c_i$ in $g=e^{2\phi}h$. Clocks whose frequencies scale the same way agree too. No such experiment decides which of these two descriptions deserves the word gravity. A further material or dynamical assumption is needed. Different gradients for different species, however, rule out a single unforced metric for them.

## 6 · A single event can resolve even the continuous wave ambiguity

Here is a combined test in four dimensions. Use the hypotheses of [Scale](Scale.md), including the gain correction and the constant wave parameters. Let $U,V$ be two independent recovered scalar functions. Their span is generated by $s$ and $T_h(s)=sR_{s h}$ since each measured row has the form $m_i^2 s+b_i T_h(s)$. Hence **every** compatible scale satisfies

$$
 s=A U+B' V
$$

for constants $A,B'$. This conclusion needs the rank-two condition on the functions across the region. Assume also that the falling carrier measures this same scale up to a constant, so $\beta=d\log s/2$. The carrier may have the unknown force in (4).

Choose one event $`x_*`$ and a unit timelike direction $e$ there such that

```math
 \Delta=U_*\,dV_*(e)-V_*\,dU_*(e)\ne0 .
```

Such a choice exists on a connected rank-two region admitting a positive solution. Otherwise the ratio of either row to that positive solution has zero differential everywhere, making the rows dependent. A nonzero covector cannot vanish on the open set of timelike vectors.

At that event use only the **opposite pair** of section 2 to measure $B_0=\beta(e)$. Normalize $`s(x_*)=1`$ by the overall unit freedom. Solve

```math
 \boxed{
 \begin{pmatrix}U_*&V_*\\ dU_*(e)&dV_*(e)\end{pmatrix}
 \begin{pmatrix}A\\ B'\end{pmatrix}
 =\begin{pmatrix}1\\2B_0\end{pmatrix}. } \tag{11}
```

This fixes the whole candidate function on the connected measured region. Test positivity and all remaining wave and trajectory equations. Failure rejects the joint assumptions. The two paths cannot supply the original wave data elsewhere. One path alone is insufficient in general with the force allowed, since $Zu$ can be any vector perpendicular to $u$ at the event.

With exact wave records and uncertainty $\delta_0$ on $B_0$, the uncertainty in $s(x)$ is at most

```math
 2\delta_0\,|U_*V(x)-V_*U(x)|/|\Delta|.
```

Errors in the wave functions and derivatives require also bounding the conditioning of (11), for instance by the matrix bound of section 3. No conclusion follows at a zero determinant.

**Four-way test.** In the four-solution example of [Scale §6](Scale.md) take its first metric as $h$, $R=-2$, $e=\partial_t$, so $dR(e)=2$. With $U=1,V=2+R$, (11) has determinant two. The candidate scales $1,R+4,R+5,R+6$ give respectively

$$
 \beta(e)=0,\quad \tfrac12,\quad\tfrac13,\quad\tfrac14 .
$$

At speed $1/\sqrt3$ the four error intervals are disjoint for $\eta<1/(36\sqrt3)$ in the acceleration convention of (8), with exact chart and wave calibration. The common unknown vector force cancels. In the continuous example $R=2u^2$ and $s=1+bR$, the timelike unit $e=\partial_u+\partial_v/2$ gives $\beta(e)=2bu/(1+2bu^2)$, strictly increasing in $b$ at fixed $u>0$ where the scale is positive. The same test resolves the continuum in exact data.

### A check which avoids differentiating the acceleration data

Conversely, start from integrated paths and test wave rows. With the sign convention of Scale and compactly supported smooth weight $w$, use the volume of $h$ in all the integrals. The measured row $U_i$ must obey

$$
 \int w U_i=m_i^2\int w s+b_i\left[
 \int wR_h+6\int h^{-1}(dw,\beta)-6\int w h^{-1}(\beta,\beta)\right].
$$

This follows from (1) by the conformal curvature formula $`sR_{sh}=R_h-6\mathrm{div}_h B-6h(B,B)`$ and integration by parts. Two nonsingular rows of weights determine the two constants for that wave. Further weights test them. For fixed $h,w$ a uniform covector error $\epsilon$ with $`\|\beta\|\le C`$ perturbs the bracket by at most

```math
 6\sup\|h^{-1}\|\,\epsilon
 \left(\int |dw|+(2C+\epsilon)\int |w|\right)
```

in the chosen coordinate norms, with the scale integral budgeted separately. This check avoids a pointwise curvature estimate from second differences of noisy paths.

## 7 · What would count as a result in matter?

An informative comparison uses independent data. Identify a cone representative from signals, reserve wave settings to test the inferred scale, measure bending with both signs of launch velocity and repeat with a second composition. A disagreement can expose a force, an unreliable clock, a variable mass ratio or an incorrect wave model. Agreement constrains those possibilities within the assumed classes. The reconstruction does not derive a universal choice of bodies, the ray action, or a law sourcing curvature from stress.

The [calculation](paths.py) verifies rank 36 by rational elimination for the twelve directions in four dimensions. With equal pair weights $\tau=1$ and the same final two probes the rank falls to 34. The script also checks the other direction ranks, force cancellation and ambiguity, the position error construction, a loop with incompatible readings and the four wave alternatives. These are synthetic checks of the mathematics. No experimental data enter.
