# Four one-way limits suffice, and three can fail

**R211 · A sharp count in four dimensions · Conditional on the [scalar two-point and field assumptions](Wedges.md)**

One can cut the directional input down further. Replace the three stationary wedge tests by two suitably placed wedges. Equivalently for a sufficient condition, four selected **one-way** bounds on propagation work. Any three distinct one-way bounds alone admit a hidden direction. This count concerns entire directional laws, each tested for every relevant support. It is no claim that four pulses can certify relativity.

## 1 · A one-way bound

Use the fitted $G$ and a fixed time unit. Write $\ell_n(t,X)=t-n\cdot X$ for a unit spatial vector $n$. Call a one-way bound the operator commutation requirement at strictly separated displacements with $t\ge0$ and $\ell_n(t,X)<0$, where time is from earlier to later. More precisely impose commutation for smear pairs whenever every displacement between the two supports, oriented to the future, violates at least one supplied inequality. At equal times allow either orientation. This is the usual locality rule for the intersection of the given half-spaces with the future time half-space and its negative. No spatial rotation group on states is being assumed.

Two future null forms $\ell,\ell'$ define a wedge by $\ell<0<\ell'$. For displacements from its opposite into this wedge the same inequalities are strict by linearity. If time is positive the first bound applies. If negative, reversing gives the second bound. Thus the two one-way limits imply the opposite-wedge commutation in [the transfer proof](Wedges.md). The proof there applies to **any** such wedge by changing coordinates on the test space using the fitted form. It needs cyclicity for those wedges and the stated polynomial or core condition as before. No boost on the actual system is used to change those coordinates.

## 2 · Choosing the four normals

In spacetime basis $e_0,e_1,e_2,e_3$, take the first wedge with unit time $e_0$ and normal $e_1$. For the second take

$$
v=(5e_0-4e_3)/3,\qquad n=(3e_1+4e_2)/5.
$$

These have $G(v,v)=1$, $G(n,n)=-1$, $G(v,n)=0$. The second wedge is $-G(n,x)>|G(v,x)|$. Its two null directions are $v\pm n$. Normalize their time components to one. The four spatial normals are

$$
(1,0,0),\quad(-1,0,0),\quad
(9/25,12/25,-4/5),\quad (-9/25,-12/25,-4/5).
$$

They need not enclose a bounded polytope of speeds. The commutation assumptions permit arbitrarily large speeds towards positive axis three if taken in isolation. If boundedness in all directions is desired even before the transfer, one can change time coordinates to the unit vector along the sum of the four future null representatives. In that frame their spatial directions have a strictly positive weighted sum equal to zero and span space. The wedge commutations themselves are unchanged.

## 3 · Why two wedges work

Let $K_i$ generate the ordinary positive-sign boosts, and $J_i$ the spatial rotations by the right-hand rule. They obey $[K_i,K_j]=-\epsilon_{ijk}J_k$, $[J_i,K_j]=\epsilon_{ijk}K_k$, $[J_i,J_j]=\epsilon_{ijk}J_k$. In the second plane the boost generator is $x\mapsto nG(v,x)-vG(n,x)$. By [the wedge proof](Wedges.md) we already have invariance under the one-parameter groups of

$$
X=K_1,\qquad Y=15 K_1+20 K_2-16 J_1+12 J_2,
$$

where the second generator is multiplied by 15. Taking brackets gives

$$
T=[X,[X,Y]]=20K_2+12J_2,\qquad Y-T-15X=-16J_1.
$$

We now have $J_1$. Also $[X,[J_1,T]]=-12K_2+20J_2$. The determinant of these two combinations on axis two is 544. We get $J_2,K_2$, then $J_3,K_3$ by brackets. The neighborhood argument in [§4](Wedges.md) gives the entire connected Lorentz group. [skew.py](skew.py) verifies these identities in rational matrices. Two ordinary stationary axes would only generate boosts and rotations in a common three-dimensional spacetime subspace.

More generally let $l_i=(1,n_i)$ be any four linearly independent future null vectors. Equivalently the four normals are affinely independent. If cyclicity and the chosen domain assumptions hold for all six corresponding wedge pairs, four one-way bounds suffice without a special angle choice. The six maps $l_i G(l_j,-)-l_j G(l_i,-)$, each a nonzero multiple of the boost generator in its null plane, span the Lorentz Lie algebra. This follows by applying the invertible metric to identify the six exterior basis products with skew generators. In particular a tetrahedron about zero works. The explicit two-wedge arrangement above uses fewer region assumptions.

## 4 · Why any three can miss a direction

Take any three distinct future null directions normalized to time one. Two span a timelike plane. Adding a third gives a subspace of signature $(1,2)$ because the only null lines in the original plane are the first two. Let $s$ be the unit spacelike vector orthogonal to this three-dimensional span. Fewer directions can be extended to such a triple.

Use the [hidden-speed example](Mixtures.md) in coordinates with $s$ as the third spatial axis. In the original coordinates the extended propagation cone has quadratic form

$$
G'(x,x)=G(x,x)+(1-c^{-2})G(s,x)^2,\qquad c>1 .
$$

Each of the three original null vectors $l$ obeys $G'(l,x)=G(l,x)$ for every $x$. Thus its original null form is still nonnegative throughout the enlarged future cone. Choose $c$ sufficiently close to one that the original time coordinate is strictly positive on its nonzero future vectors. This is possible by continuity of the dual timelike inequality. It avoids an orientation ambiguity for superluminal displacements in tilted coordinates. More explicitly $G'^{-1}(dt,dt)=1-(c^2-1)dt(s)^2>0$ suffices.

The example's energy support is still contained in the ordinary future dual cone. Its full generating two-point matrix is unchanged. All three bounds are obeyed, because the commutators are supported within the enlarged double cone. Wedge cyclicity and the polynomial hypotheses hold as in the example. In the adapted frame the three-point rotation ratio is $c^8\ne1$. This defeats full Lorentz covariance for any such choice of at most three limits, including any collection of bounds confined to those three null forms.

**Scope of sharpness.** The impossibility direction concerns the polynomial theorem with only the listed one-way locality inputs and no other limits on the dynamics. The two-wedge construction and the general six-wedge construction both use the exact higher-operator commutations. Replacing those by commutation in vacuum mean would invalidate the conclusion even if infinitely many directions were checked. The old R203 two-wedge construction asked about the shape of the stability cone from different premises. Here the cone has already been found in scalar spectral weights. What is forced is the transformation of entire sequences of operations.
