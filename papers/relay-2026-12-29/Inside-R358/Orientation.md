# Does the switch keep its meaning when the signal travels?

**R358 · A finite test for a common complex structure**

[Three settings](Access.md) · [Two-step test](Quarter.md) · [Checking the switch](Reference.md) · [Matrices](orientation.py) · [Output](orientation.txt)

A switch can pass a perfect calibration and square to the correct sign while the rest of the machine fails to respect its orientation. There is a further experiment. Send a signal along two coherent routes. Turn the switch before the trip in one route and after it in the other. Look for a return in the difference between the routes. In a specified finite model, silence for a sharp number of trips means the local turn extends consistently through every reachable part of the machine.

This is a test of compatibility between a local operation and motion. It does not decide whether the fundamental numbers of physics are real or complex.

## 1. Which resource is a quarter turn?

In a single real amplitude coordinate the only reversible scalars are $1,-1$. On a plane an exchange followed by a sign change can make

```math
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad J^T=-J,\qquad J^2=-I .
```

In particular there is an algebraic connection to [R339, ordered response](../Inside-R339/Order.md). For three pairwise anticommuting real symmetric involutions $\gamma_i$, their ordered product $`J_*=\gamma_1\gamma_2\gamma_3`$ commutes with all three. Reversing the product requires three interchanges, giving $`J_*^T=-J_*`$ and $`J_*^2=-I`$. An explicit choice uses the exchange $X$, sign $Z=\mathrm{diag}(1,-1)$ and $J=XZ$. Take

$$
\gamma_1=X\otimes I,\qquad \gamma_2=Z\otimes I,\qquad
\gamma_3=J\otimes J.
$$

These are signed permutations, with product $-I\otimes J$. This requires exchanges, distinct noncommuting operations and the ability to act conditionally at home. A lone scalar sign repeated on the same site cannot do it. The algebra does not establish that these operations can be powered, selected or delivered.

There are two different uses of a turn. In an already complex model a separate reference with unitary $`J_*`$ in a definite eigenstate can be turned conditional on home. The eigenvalues are $\pm i$. The selected phase is applied without changing the reference in that branch. With an independently supplied equally weighted mixture of the two signs and no readout, the single-use mean phase is zero. Reusing a correlated reference is a different problem. In an entirely real description, a **shared** rotation can instead define which pairs of real coordinates make up each complex amplitude. This is the case studied below. As in [R238, comparing orientations](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/relay-2026-12-27/Inside-R238/Flag.md), reversing all conventions together leaves relational comparisons invariant.

## 2. A local turn and an order experiment

Let $W$ be one fixed orthogonal movement on a real space of dimension $D$, and $P$ the orthogonal home projector with range $H$ of even dimension $h>0$. The supplied switch $Q$ acts as an orthogonal $J_0$ on $H$ with $J_0^2=-I_H$, and as identity away. Thus $Q^2=I-2P$. Neither this equation nor a calibration run assumes that $W$ respects a global choice of orientation.

For a unit launch $v\in H$ split a route coherently into two equal parts. Perform $W^k Q$ on one and $QW^k$ on the other, using the same movement, switch and relative route phase. Recombine with a real equal splitter. The joint probability of home and the minus port is

```math
L_k(v)=\frac14\|P(W^kQ-QW^k)v\|^2
=\frac14\|(C_kJ_0-J_0C_k)v\|^2,\qquad C_k=PW^k|_H.
```

The denominator counts both splitters. There is no conditioning on arrival. The test costs a coherent route, a controlled order, an idle path with matched timing, and a comparison that erases unobserved route labels. It is an additional experiment beyond the original site questions. If these operations alter the hidden movement, the formula need not apply.

**Exact local error.** Put $B=(C_k+J_0 C_k J_0)/2$. This is the part anticommuting with $J_0$. The remainder $C_k-B$ commutes with $J_0$. The minus amplitude is $BJ_0v$. Consequently

```math
\max_{\|v\|=1} L_k(v)
=\min_{A J_0=J_0 A}\|C_k-A\|_{\rm op}^2 .
```

Indeed $C\mapsto(C+J_0 C J_0)/2$ is a contraction in operator norm that kills every commuting matrix, and $C_k-B$ attains the minimum. A faithful input mixture on $H$ suffices to test exact silence because the measured positive quadratic form must then vanish on its support. On a single home plane every anticommuting matrix in the indicated basis is $`\begin{pmatrix}a&b\\b&-a\end{pmatrix}`$. It scales all lengths equally, so even one unit launch gives the maximum in this case.

## 3. From local checks to a common orientation

Write $`S_n=\mathrm{span}\{W^jH:0\le j\le n\}`$. Suppose the order probabilities vanish for all home inputs through $k=n$. Define on this span

$$
J_n\left(\sum_{j=0}^n W^j v_j\right)=\sum_{j=0}^n W^j J_0 v_j,\qquad v_j\in H.
$$

For $j\le l$ the inner product of $W^jv$ and $W^l u$ is $v^T C_{l-j}u$. This is unchanged when both inputs are rotated by $J_0$, since $C_{l-j}$ commutes with $J_0$. The reversed case follows by symmetry. Hence the rule preserves norms of all sums, including sums representing zero. It is well defined, orthogonal, squares to minus identity and agrees across nested spans. It preserves $H$ and commutes with $P$. Moreover $W J_n=J_n W$ on $S_{n-1}$.

**Finite horizon with no dimension bound.** On $S_n$ regard $J_n$ as multiplication by $i$ and use the inner product $x^Ty-i x^TJ_n y$ (linear in the second entry). The restricted movement $W:S_{n-1}\to W S_{n-1}$ is a complex-linear isometry. Complete orthonormal bases in $S_n$ to extend it once to a complex unitary. Before step $j+1$ every allowed history starting at home lies in $S_j$, because site projections, signs and the local switch preserve each span. Thus the completed unitary gives every original site transcript through $n$, including feedback. The construction only needs $n\ge1$ and makes no assertion about later original steps.

For the target of [Access](Access.md) with $|w|<1$, if those transcripts agree exactly through $m$ and the order tests vanish through $m$, then

$$
D\ge 2^{m+1},\qquad h\ge 2^m,\qquad D-h\ge 2^m
\quad\text{in real dimensions}.
$$

Indeed the reconstructed $2^m$ independent complex branch vectors split equally by final site. Each complex dimension requires two real dimensions. These bounds are attained by representing each entry $a+ib$ of the matching complex device by the real block $aI+bJ$. The common rotation commutes with all blocks. This counts the signal and its internal memory, excluding the external comparison route. A globally compatible real description is a rewriting of the complex one, with the corresponding count of coordinates.

**All future steps with a dimension bound.** Silence through

$$
K=\left\lfloor\frac{D-h}{2}\right\rfloor+1
$$

is necessary and sufficient for a common orthogonal complex structure extending $J_0$ and commuting with $W$ and $P$ on the span reachable from home. Sufficiency follows since every $S_j$ through $K$ has even dimension. Each strict growth adds at least two dimensions. One equality $S_j=S_{j-1}$ must therefore occur by $K$. That span is invariant under $W$, contains all later spans, and the preceding commutation statement now holds throughout it. Necessity follows by compressing the commuting movement back to home. An unreachable complement is unconstrained.

The horizon is sharp. Cycle one home plane through $K-1$ away planes, copying the coordinates until the last link, which reflects one coordinate on return. Leave all extra home planes and any unused away coordinate fixed. All earlier compressions on the moving plane vanish and the stationary blocks commute with their turns. At step $K$ the reflection anticommutes with the turn. The joint minus/home probability on the moving plane is one. This also works at $K=1$. In the absence of a dimension cap, any finite test can miss a sufficiently late failure.

The exact theorem uses exact probabilities. Small leakage controls the compressed maps at the measured times. The proof gives no uniform stability of an extension on poorly conditioned spans or at arbitrarily long times.

## 4. Perfect calibration can coexist with inconsistent motion

Use orthonormal real vectors $x,z$ at home and $y,t$ away. Let $J_0x=z$, $J_0z=-x$, launch $x$, and put $b=1/\sqrt2$. Take

$$
Wx=b(x+y),\quad Wz=b(x-y),\quad Wy=b(z+t),\quad Wt=b(z-t).
$$

All four joint probabilities with an intermediate read are $1/4$. The final home probabilities for idle, sign and $Q$ are all $1/2$. On a calibration path launch $b(x+y)$ and test the span of $b(z+y),b(-x+t)$. The three click chances are $1/2,1/2,1$. This is exactly the [target calibration](Reference.md), using the same local gate.

Nevertheless $L_1(x)=1/4$. No common rotation commuting with $W$ can extend the local one. The model lies outside the premise that a single complex scalar acts on the whole home subspace. It is an explicit reason to check that premise.

### A sharp positive probability with just one home plane

Assume the home space has real dimension two and the away space is arbitrary. For the [two-step test](Quarter.md), take $w=0$ and let $t$ bound every joint shortfall below $1/4$ and every absolute final deviation from $1/2$. Suppose $0\le t\le0.1$. Then

$$
L_1(v)\ \ge\
\frac{(\sqrt{1/2-t+\sqrt{1/4-t-t^2}}-\sqrt{1/2+t})^2}{2+8t}.
$$

In particular **perfect main rows force at least 4.2893% probability of a minus/home result** in the one-step order experiment with a single home plane.

To prove this, put $u=PWv$, $a=PWu$, $b=PW(I-P)Wv$. The two final-home paths have squared norms $A,B$ and $s=A+B$. Idle and sign give $s\pm X$, with $X=2a^Tb$. Thus $|X|\le t$, $|s-1/2|\le t$. The joint lower bounds and the argument in [Quarter](Quarter.md) give $4AB\ge 1/4-t$. Since the home space is a plane, $Y=2(J_0a)^Tb$ obeys $X^2+Y^2=4AB$. Write $R=\sqrt{1/4-t-t^2}$, so $|Y|\ge R$.

If the turn could be moved past the compression, the turned final probability would be $`\|J_0 a+b\|^2=s+Y`$. The actual probability is $`\|C_1 J_0 u+b\|^2`$ within $t$ of $1/2$. The two output lengths therefore differ by at least $\sqrt{1/2-t+R}-\sqrt{1/2+t}$. For $Y<0$ the lower interval gives an equal or larger length difference by concavity of the square root. The reverse triangle inequality bounds this length change by $`\|(C_1J_0-J_0C_1)u\|=2\sqrt{L_1(v)}\|u\|`$, using the plane identity in section 2. Finally $`\|u\|^2\le1/2+2t`$ by the other two joint counts. Squaring proves the bound.

At $t=0$ it is attained. Use a home pair $x,z$ as before and three away vectors $y,t',u'$. Let $b=1/\sqrt2$, $r=1-b$, $s=\sqrt{1-r^2}$. Choose

```math
Wx=b(x+y),\quad Wz=rz+s t',\quad
Wy=bz-(br/s)t'+b\sqrt{1-r^2/s^2}\,u'.
```

These three columns are orthonormal. Complete them to one orthogonal movement. For launch $x$ the two final-home paths are $x/2,z/2$, and the actual turned sum is $(br+1/2)z=bz$. All main rows are exact. The compression has diagonal entries $b,r$, giving $L_1=(b-r)^2/4=(\sqrt2-1)^2/4$. The bound at nonzero $t$ is sufficient, with no claim of optimality.

## 5. A second distinction visible with signs alone

Discard the quarter-turn setting and keep the two-step read, idle and sign rows at $w=0$. Suppose all amplitudes, both movements and both detectors are real in a common basis. For total real dimension at most three the smallest maximum of the four joint shortfalls and the two final absolute errors is exactly $1/\sqrt{20}$. In two **complex** dimensions the same rows have zero error by the construction at $d=0$ in [Quarter](Quarter.md).

One final outcome in the real device has dimension at most one. If absent it already misses by $1/2$. Otherwise write $a,b$ for its joint path probabilities. The two gate probabilities are $s\pm x$ with $s=a+b$, $x^2=4ab$. For maximum error $t<1/4$ put $l=1/4-t$ and $u=|s-1/2|\le t$. Then

$$
4l(1/2-u-l)\le4l(s-l)\le4ab=x^2\le(t-u)^2.
$$

The leftmost quantity minus the rightmost is concave in $u$. Its endpoint values on $[0,t]$ are $1/4-5t^2$ and $1/4-t$. Below the claimed threshold both are positive, a contradiction.

For equality choose $t=1/\sqrt{20}$, $a=1/4+t$, $b=1/4-t$. Let $x,z$ be at home, $y$ away, and prepare

```math
v=x/(2\sqrt a)+\sqrt{1-1/(4a)}\,z,\qquad f=\sqrt{2a}\,x+\sqrt{2b}\,y.
```

Map $v$ to $(x+y)/\sqrt2$ and $f$ to $y$. Both pairs have inner product $1/\sqrt2$, so this extends to one orthogonal movement used twice. The joint rows are $(b,a)$ and $(a,b)$, and the final home probabilities are $1/2-t,1/2+t$. Here the error score uses individual shortfalls. The total variation distance of the four-entry joint table is $2t$ in this example.

## What the comparison establishes

The initial resource is a supplied local pair of coordinates and a turn. The order experiment asks whether motion lets that one choice organize the rest of the reachable system. Its exact answer can be yes, no, or undecided at the available horizon. The argument does not force a choice of matter, an energy source or a direction of time.

[The numerical check](orientation.py) tests the signed matrices, sharp cycle family, two saturating examples, the calibration counterexample, a compatible eight-real-dimensional device and 3,125 transcript comparisons. These are model calculations. The general results are written proofs.
