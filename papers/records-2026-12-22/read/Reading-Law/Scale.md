[All studies](../../ORDER.md) · [Original source](../../collection/Reading-Law/Scale.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How big must a loop be to tell two ages apart?

[Guide](README.md) · [Shape from a finite return](Returns.md) · [Detector assumptions](Observer.md) · [Computation](../../collection/Reading-Law/age.py) · [Output](../../collection/Reading-Law/age.txt)

**Question.** A fresh observer wakes up at age $t$ or $\alpha t$, $\alpha>1$, with equal odds. No previous records survive. Its only input is a spatial loop measurement. Can it do better than guessing by a fixed amount as $t$ grows?

**Answer within the models below.** The decisive quantities are the *length of the route*, whether a known rotation is included in the return, and who pays for delivering the readings. This calculation combines a classical expanding solution with two explicitly priced methods of sensing. It does not infer a cosmic scale from observation.

## 1. The common setup

Take the expanding $p=q=P/2>0$ family in [Dynamics §§4–5](Dynamics.md). Each spatial slice is hyperbolic. In local units of proper length about a chosen basepoint its metric and sectional curvature are
$$
 dz^2+e^{2rz}(dx^2+dy^2),\qquad -r^2,\qquad
 r(t)=p/A(t)\sim C/t,\quad C=p/m,\quad m=\sqrt{P^2+2}/2.
$$
Here $\dot A\to m$, so $r$ is eventually decreasing. The assumption concerns the intrinsic three-dimensional connection on equal-time slices. Spacetime holonomy along a light path includes different terms. The preparation of a spatial reading and the time required to deliver it must be specified separately.

Only the specified return enters the detector. Exclude side information such as the length of the upper edge of a coordinate rectangle, synchronization signals, arrival times or the reference frame's own variation with age. Use a protocol fixed for the pair of candidate ages. No apparatus knows which history it is in. Units are fixed when considering powers of $t$.

Use $n=1$ for a return trace compared with a common calibrated rotation, or a difference of two such traces. Use $n=2$ for a plain trace. Let $U$ be parallel transport around a closed path of total proper length at most $l$, including windings. For $rl\le1$ the signal's departure from the zero-curvature value is
$$
 \boxed{O((rl)^{2n})} . \tag{1}
$$
The bound is uniform over shapes, including self-intersections, on this simply connected spatial cover. Here is an elementary proof. In the orthonormal frame based at $z=0$, the parallel transport equation has skew coefficient $M=-re^{rz}(J_x\dot x+J_y\dot y)$ with unit infinitesimal rotations in the two vertical planes. Its integrated operator norm is at most $rl$ and $|z|\le l$. Closure cancels the integral with $e^{rz}$ replaced by one. Thus $`\|\int M\|\le rl(e^{rl}-1)`$. Orthogonality gives $`\sup\|U(s)-I\|\le rl`$ along the route. In the integral equation for the endpoint the remaining term $\int M(U-I)$ has norm at most $(rl)^2$. So $`\|U-I\|=O((rl)^2)`$. A fixed rotation followed by a trace is Lipschitz in $U$, whereas $`3-\mathrm{tr}\,U=\|U-I\|_F^2/2`$. This proves (1).

## 2. Continuously supplied return measurements

Assume the detector receives the intrinsic reading at every instant. Charge the total operator response $L$ as in [Observer §3](Observer.md). Charge no collection cost for this first comparison. The elapsed time is $s\ge0$. Suppose every available loop has length at most $l(t)=o(t)$ throughout either experiment. A common controlled choice of loops is allowed if the **whole** generator has difference bounded by $L$ times the largest available input difference. This excludes hidden gain from parallel copies.

Both hypotheses differ from the same zero-curvature return by at most $C_1(l(t)/(t+s))^{2n}$. Integrating the generator difference to infinite time bounds the distinguishability angle by
$$
 \frac{C_2 L}{\hbar}\frac{l(t)^{2n}}{t^{2n-1}} .
$$
This holds even if the shape changes at each instant. Thus success tends to $1/2$ below the sizes in the table.

| Supplied signal | Small-loop strength | Critical order of total length |
|---|---:|---:|
| Calibrated rotation contrast | angle | $t^{1/2}$ |
| Plain return trace | angle squared | $t^{3/4}$ |

**Sharpness in growth order.** Use the [rectangle](Returns.md) with lower width and height both $`d=b\,t^a`$, $0\le a<1$, held fixed throughout the experiment. Its length is $d(3+e^{rd})\sim4d$ uniformly. Its positive angle is $\omega=rd(e^{rd}-1)$. Use either $X_1=4\sin\omega$ or $X_2=2(1-\cos\omega)$. For large enough $t$ both decrease with age. The exact integrated difference between histories over unlimited listening is

```math
 I_\infty=\int_t^{\alpha t}X_n(v;d)\,dv
 \sim c_n (Cb)^{2n}\frac{1-\alpha^{1-2n}}{2n-1}
 t^{2na+1-2n},\qquad (c_1,c_2)=(4,1).
```

The integral identity follows by translating the later history and taking the upper endpoint to infinity. At $a=1-1/(2n)$ the result is a positive constant in the limit. [Observer (2)](Observer.md) attains limiting success $\frac12[1+\sin\min(\pi/2,LI_\infty/\hbar)]$ with a two-level detector using this signal. Above that order the optimum tends to one. This is a statement about the response to the indicated scalar signal. If two trace channels share a different total calibration their coefficient changes.

**Control.** Direct access to the local ruler stretch $u=1/A$ instead yields $`\int_t^{\alpha t}u(v)\,dv\to\log(\alpha)/m`$. A detector coupled with bounded response to $u^2$ loses this constant advantage. Taking a square root has unbounded slope at zero. Stating exactly which quantity an instrument senses changes the answer.

## 3. Paying for a route

Consider a second, discrete interface. An ideal instrument samples a loop at the start of a request, returns only its scalar output, and occupies one route for a prearranged time at least $l_i/v_0$ for a path of length bounded by $l_i$ in both histories. Use a tariff proportional to that bound. Charge the same duration in each history. Assume each use changes the detector's distinguishability by at most a fixed multiple of the difference of the two scalar signals. One implementation is an interaction of fixed integrated sensitivity per sample, with no further access to that sample after the interaction. An exact real number in a permanent accessible register would violate this response assumption.

On a serial schedule of start times $s_i$ the total trace distance is bounded by a constant times
$$
 \sum_i\frac{l_i^{2n}}{(t+s_i)^{2n}}
 \ \le\ l(t)^{2n-1}\sum_i\frac{l_i}{(t+s_i)^{2n}}
 \ \le\ C_3 v_0\left(\frac{l(t)}t\right)^{2n-1}
$$
for $l_i\le l(t)=o(t)$. The first bound follows by replacing one operation at a time, using contractivity for common operations. For the last bound integrate $(t+s)^{-2n}$ on the disjoint intervals $[s_i,s_i+l_i/v_0]$. Its endpoint ratio there is uniformly bounded for large $t$. The same count for $N$ independent routes multiplies this upper bound by $N$, assuming additive per-use sensitivity.

Every sublinear maximum length therefore fails in this serial model. A necessary order of parallel capacity for fixed advantage is $(t/l(t))^{2n-1}$. A *single* ideal snapshot with $d=bt$ for sufficiently small fixed $b>0$ does give distinct limiting angles at the two ages and thus permits fixed advantage with nonzero calibrated response. This proves the length order in the ideal delayed-snapshot interface. It does **not** construct a causal device that measures simultaneous spatial transport on a changing slice. A continuous streaming system with overlapping requests is also a different resource model.

## 4. Numerical test and limits

For $J=w=g=1$, the generous-budget optimum, $\alpha=2$, $b=L=\hbar=1$, [age.py](../../collection/Reading-Law/age.py) integrates the evolving scale factors and the finite difference integral. At $t=10^8$ the exposures from fixed unit loops are about $5.80\times10^{-9}$ and $2.45\times10^{-26}$. At the two critical sizes they are $0.57981$ and $0.02462$, approaching $0.579796$ and $0.024512$. The implied limiting success rates for these particular inputs are **77.39%** and **51.23%**. These percentages are sensitive to gain and units. The powers come from the model and response assumptions.

A nonvanishing worst-case absolute input error can obscure either critical signal before integration. The comparison assumes an ideal supplied signal and a bounded detector response, with no independent precision floor. Neither actual observer construction nor evidence for cosmic hyperbolicity follows from these idealized limits.
