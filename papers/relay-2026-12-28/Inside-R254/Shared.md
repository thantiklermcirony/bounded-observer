# Do the carriers have to share the cone?

**R254 · An additional test using a single return clock**

[Guide](README.md) · [Triangle theorem](Triangle.md) · [Finite record model](Rails.md) · [Numerical examples](routes.txt)

## 1 · Which signal is being timed?

Distinguish a signal restricted to one specified carrier from a message that can use any available route. A slow carrier at the source may convert to a fast one for the journey. The result is an upper speed for that communication task. It need not be the speed of either carrier in isolation.

For example, let $T_A(L),T_B(L)$ denote optimal delivery times for two endpoint formats of the same message at separation scale $L$. If each format can be converted to and from the other with feasible pre- and post-processing and the same reliability requirement, then

$$
 T_A(L)\le T_B(L)+c_{AB}(L),\qquad
 T_B(L)\le T_A(L)+c_{BA}(L).
$$

If both total overheads are $o(L)$ then the normalised times differ by a quantity tending to zero. The conclusion needs no spatial metric. The costs include preparing and reading the converters. For imperfect conversion one must budget its errors or prove stability under the resulting change in allowed error. Repetition of a lossy conversion along the whole route need not be negligible.

When any finite number of legs from different cones can be joined at negligible cost, their attainable directions include the convex conic hull, up to closure. Equality requires a separate bound excluding other mechanisms. Compare [Geroch on combined hyperbolic systems](https://arxiv.org/pdf/1005.1614#page=9). Distinct excitation velocities within one material are experimentally familiar, for instance [spin and charge propagation in Hubbard chains](https://arxiv.org/abs/1905.13638). Such examples do not test a universal spacetime cone directly. The [finite reversible model](Rails.md) here addresses calibration and communication alone.

## 2 · Swap the outward and return carriers

Suppose two physically distinguishable routes A and B are separately selectable for each leg. For the same displacement $x$ in a moving laboratory compare

* A outward, B back,
* B outward, A back.

Assume both use the same parallel endpoints, stationary earliest arrivals and equal total internal turnaround delay, or a justified delay subtraction. The difference in total time is

$$
 T_{A,v}(x)+T_{B,v}(-x)-T_{B,v}(x)-T_{A,v}(-x)
 =2(L_{A,v}(x)-L_{B,v}(x)).
$$

Thus a tie says that the two odd parts agree. A change in the convention for assigning distant times adds the same endpoint term to both one-way times and cancels. There is no comparison between different clocks.

## 3 · A common cone from mixed returns

**Assume** A passes the [triangle theorem](Triangle.md) and thus supplies the quadratic form $G$ in its echo convention. Assume B has its own closed convex propagation cone and all the tested laboratory directions are interior to both. Start with a time coordinate positive on both cones. B need not be quadratic. Use the A-synchronised coordinates after the mixed rest test below.

**Result.** Suppose the mixed returns tie for every displacement at rest and for every displacement in the $n-1$ moving laboratories used for A. Then B agrees with A in a spatial subspace of codimension one. In a suitable common splitting the two squared norms differ by just one transverse coefficient. Either of the following additional observations forces complete equality.

* At rest, compare the ordinary A and B out-and-back times for **one displacement outside the span** of the tested velocities. They agree.
* The mixed returns also tie on every displacement in one additional independent interior motion.

No independent triangle survey of B is needed.

**Proof.** In the original rest coordinates the two odd parts agree. Therefore the same linear time change makes both rest gauges even, giving norms $N_A,N_B$. In the A-synchronised moving labels, mixed ties give $L_{B,v}=L_{A,v}$. The transformations from section 3 of [the triangle proof](Triangle.md) preserve **both** cones. In particular for $v=\beta u$, $N_A(u)=1$, the moving odd parts on $u$ are

$$
 \frac{\beta N_j(u)^2}{1-\beta^2N_j(u)^2},\qquad j=A,B .
$$

Equality gives $N_B(u)=1$. Thus the rapidities and the spatial functionals $p_i$ agree, including the two small motions. The continuous boosts generated from those same matrices preserve both closed cones. The splitting argument gives

$$
 N_j(a+r z)^2=G(a,a)+r^2 N_j(z)^2,
 \qquad a\in U,\quad 0\ne z\in\bigcap_i\ker p_i .
$$

The last kernel is one-dimensional. A single ordinary echo off $U$ fixes $N_B(z)^2$. Alternatively, the additional mixed test along the extra velocity already fixes its norm by the preceding one-dimensional identity.

**The remaining number is real freedom.** In three spatial dimensions take $N_A^2=x^2+y^2+z^2$ and $N_B^2=x^2+y^2+4z^2$. Each separately passes every triangle test. Mixed returns tie for all motions in the $x,y$ plane, including triangles and displacements that leave that plane. Along the third axis B takes twice as long for an ordinary return. On the other hand, if B can always switch to A and only the fastest route is timed, the different coefficient can disappear from every record.

## 4 · A clock ratio that can falsify the premise

Even with the same rest synchronisation, comoving mixed ties are a real test. Along one common line take $N_A(u)=1$, $N_B(u)=R$. Let the laboratory move at $\beta u$, where $0<\beta<1$ and $\beta R<1$. Divide the B-out minus A-out mixed difference by the ordinary A round-trip time over the same line. The measured dimensionless number is

$$
 d=\frac{\beta(R^2-1)}{1-\beta^2R^2},\qquad
 R^2=\frac{\beta+d}{\beta+d\beta^2}.
$$

For $R=2$ and $\beta=1/10$, this gives $d=5/16$. Both carriers independently have perfect triangle reversal. A laboratory able to select them sees the mixed discrepancy without an absolute clock or ruler. In this ideal geometry a nonzero discrepancy excludes an exact common cone for the selected routes. A physical inference would also need controls for material dispersion, delay, rotation, routing and uncertainty.

This test concerns propagation. The existence and transportability of stable clocks, energy positivity along moving directions and common dynamics remain additional questions.
