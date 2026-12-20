# Four forward directions and the origin of a quadratic response

[Guide](What-the-Split-Reveals.pdf) · [Lean](RouteLaw.lean) · [Arithmetic](FourWays.py) · [Output](FourWays.txt) · [Charge](ChargeRoutes.md) · [Which paths see it?](Shear.md) · [Original law](LawPaths.md)

Two pulses can split and rejoin with no impulse left on a mirror. If a laboratory is made smaller and smaller, what change of relative phase can it still register per unit path length?

**[P] In the carrier model below, the absence of a first-order phase difference in one family of four-direction comparisons is equivalent to a single symmetric biadditive response.** The count argument works with positive sums alone. With real carrier labels and mild regularity it gives a quadratic field. The same paths at finite size then measure a weighted integral of its linearized curvature. A probe of independently transferred charge has a different leading order.

**The price.** We assume which carriers exist, how transport is tied to a conserved amount and what the apparatus can mix. The small-size cancellation is a physical condition to test. It does not follow from probability positivity. We derive neither a spacetime signature nor Einstein's dynamics.

The quadratic functional equation itself is well established. [Kominek, 2009](https://doi.org/10.5486/PMD.2009.4398) studies this very equation on semigroups and its stability. We give the path construction, a proof using forward additions, a finite resource estimate and checks of what it does and does not select. No priority claim is made for the functional equation or its stability.

## 1. A comparison with just one final read

Use an affine space and a cone of forward displacements. Fix a local calibration. A leg labelled $a$ carries conserved vector $a$ and follows $X+s a$, $0\le s\le d$. It accumulates real first-variation phase $`\int_0^d L(X+s a,a)\,ds`$. Every leg is counted. A local operation may mix configurations with the same total label. All operations, programmed order and starting state are assumed to have no extra branch-dependent response to the test field, or that contribution must be included. We assume distinguishable channels at a crossing where no meeting is requested. Positions are specified by addition. No angle or norm on the label space is used.

Choose forward $x,y$, set $p=x+y$, $q=y$. The four vertices relative to launch are $O=0$, $B=dq$, $C=dp$, $D=d(p+q)$. The **four** carrier types are $p+q,p-q,p,q$. No backward carrier is needed since $p-q=x$. The two histories are

| Vertex | Diagonals | Sides |
|---|---|---|
| O | Send $p+q$ straight to D | Send $q$ to B and $p$ to C |
| B | Let the common incoming $p-q$ pass through to C | Combine the common input with $q$ and send $p$ to D |
| C | Continue $p-q$ out of the experiment | Split $p$ into the same outgoing $p-q$ and a $q$ going to D |
| D | Receive $p+q$ | Receive $p$ and $q$ |

The extra particle at B is essential. Both inputs together carry $2p$. At B and C, a swap between $p$ and the pair $(p-q,q)$ can leave the lone $p-q$ untouched. The direct $p+q$ leg and the through $p-q$ leg cross midway. A coherent mixing at O and an inverse or phase-shifted mixing at D convert the relative phase to an output population. At a given output all external lines coincide. This is an ideal network prescription. Any residual mark from B or C can spoil interference.

Freeze the position at O, write $f(a)=L(O,a)$ and divide the diagonal-minus-side phase by $d$. In the small-size limit it tends to

$$
 E(x,y)= f(x+2y)-2 f(x+y)+f(x)-2f(y). \tag{1}
$$

Continuity in position suffices. No assumption of homogeneity or of a tensor coupling entered. A linear read can be the derivative of an unwrapped phase at zero loading. A single phase known only modulo $2\pi$ at fixed size does not give (1).

## 2. Only positive additions

Now take any commutative semigroup of labels, including a discrete one without zero. Assume (1) vanishes for all ordered choices. Define $B(x,y)=f(x+y)-f(x)-f(y)$. The following two identities hold for arbitrary $f$.

```math
 \begin{aligned}
 2[B(x+y,z)-B(x,z)-B(y,z)]
   &=E(x,y+z)-2E(x+y,z)+E(x,z)-E(x+2z,y),\\
 2[f(2x)-4f(x)]
   &=E(x,x)+2E(2x,x)+E(3x,x)-E(x,2x).
 \end{aligned} \tag{2}
```

Expand and regroup. Thus $B$ is symmetric, additive in each place and $B(x,x)=2f(x)$. Conversely any $f$ obtained as half such a diagonal makes (1) zero by expansion. Expanding at $x+y$ proves uniqueness. [RouteLaw.four_ways](RouteLaw.lean) proves the equivalence on the whole semigroup. In particular we can derive the degree of homogeneity assumed in [MoversAgree](MoversAgree.md). More precisely, duplicating the label gives four times the rate per affine parameter. Comparing overlapping identical carriers requires a coherent implementation of their labels. For real open cones the collinear cases follow by continuity from noncollinear settings.

On an open convex cone in a real vector space all vectors are differences of two forward vectors. Indeed add a sufficiently large multiple of an interior vector. An additive function on the cone extends uniquely by taking differences, since $u-v=u'-v'$ gives $u+v'=u'+v$. Apply this in each slot. If $f$ is locally bounded, the additive extensions in each slot are bounded on a neighbourhood of zero and therefore real linear by scaling, rational homogeneity and continuity. This gives a unique symmetric field $h_X$ with

$$
 L(X,a)=\tfrac12 h_X(a,a).
$$

The position regularity of $h$ is inherited from finitely many edge evaluations by taking a basis in the cone and their sums. Nothing here assigns a sign to $h_X(a,a)$ or makes $h_X$ nondegenerate. This field describes perturbations.

**A finite version.** For $n$ atoms $a_i$ reconstruct $f(\sum a_i)$ from the quadratic table $B$ on the atoms. If every defect used in (2) has magnitude at most $\epsilon$, the error is bounded by

$$
 \frac54 [(n-1)(n-2)+n]\epsilon . \tag{3}
$$

Indeed the additive error of $B$ is at most $5\epsilon/2$. In adding atom $j$ to the preceding sum, expanding the cross term costs at most $(j-2)5\epsilon/2$ for $j\ge2$. Replacing each single $f(a_i)$ by $B(a_i,a_i)/2$ costs at most $5\epsilon/4$. This proof requires only the indicated finite settings. If the single rates are kept instead of reconstructed, omit the $n$ term. For an exact law only the first two layers of sums of a generating set are needed to tabulate it. An imperfect fit at one bounded scale cannot guarantee arbitrarily large sums.

For comparison, if a common bound $\epsilon$ holds for **all** labels with unlimited duplication, (2) makes $4^{-k}f(2^k x)$ Cauchy with successive changes bounded by $5\epsilon/(8\cdot4^k)$. Its limit solves (1) exactly by linearity of the defect and differs from $f$ by at most $5\epsilon/6$. Any other exact solution at uniformly bounded distance agrees by rescaling. This familiar stability argument uses arbitrarily large carriers.

## 3. Why three directions can miss the effect

In a finite network let $a_e$ denote the forward label of edge $e$, its displacement be $d_e a_e$, and $n_e$ its signed occupancy difference. Conservation and equal exterior data imply

```math
 \sum_e n_e d_e\,a_e\otimes a_e=0 . \tag{4}
```

To see this, multiply each vertex imbalance by the position of that vertex and sum over vertices. This is a moment identity. It also proves that a constant quadratic field is invisible on **every** closed comparison of this type.

For at most three distinct rays the tensors $a\otimes a$ of their representatives are independent. To isolate one, use a product of two linear forms, each vanishing on one of the others and both nonzero on the target. Thus for **any** rate homogeneous of degree two, however nonlinear in direction, the frozen signal vanishes on at most three rays. Four rays are necessary to test directional dependence this way. This lower bound does not concern anomalous scaling along a single ray.

For an explicit failure take the forward half-plane $a_0>0$ and the constant-in-position response $f(a)=a_1^4/a_0^2$. Every [three-direction circuit](Diamond.md) is blind. But $x=(1,-1), y=(1,1)$ give $p=(2,0),q=(1,1)$, with defect $1/9+1-2=-8/9$. This rate also passes all the narrow and finite-opening tests of MoversAgree since its spatial derivatives vanish. It respects the conserved labels. [LawPaths](LawPaths.md) explains why finite matrix positivity leaves room for phase assignments of this kind.

## 4. The exact finite-size measurement

Suppose the cancellation holds pointwise and the resulting $h$ is twice continuously differentiable in position. Use coordinates $X=O+d(sp+tq)$ on the unit square. Write $h_{pq}=h_X(p,q)$, and similarly for the other entries. Put

$$
 W(s,t)=\max(0,\min(s,1-s,t,1-t)).
$$

On the whole parameter plane the distribution $-W_{tt}$ is the sum of the two diagonal line measures minus the horizontal edges, all parametrized by $ds$ on the square. This follows by following the slopes $0,1,0,-1,0$ in $t$ at fixed $s$. Similarly $-W_{ss}$ gives the diagonals minus the vertical edges in $dt$. The mixed derivative $W_{st}$ gives the increasing diagonal minus the decreasing one. The weight vanishes on the boundary. Its integral equals $\int_0^{1/2}(1-2a)^2 da=1/6$.

Insert the diagonal values $\tfrac12 h(p\pm q,p\pm q)$ and subtract the four side rates. Move the distributional derivatives onto $h$. With the curvature sign convention of [Diamond](Diamond.md) we get

```math
 \begin{aligned}
 R_X(p,q,p,q)
  &=D_pD_q h_{pq}-(D_q^2 h_{pp}+D_p^2 h_{qq})/2,\\
 \Phi
  &= d^3 \int_0^1\int_0^1 W(s,t)R_{O+d(sp+tq)}(p,q,p,q)\,ds\,dt . \tag{5}
 \end{aligned}
```

Thus $6\Phi/d^3$ is a positive weighted average of a signed curvature component. No assumption of constant curvature enters. All plus and minus signs in (5) refer to **diagonals minus sides**. The time parametrization of both diagonals uses the full interval $[0,d]$ even though their coordinate-time lengths can differ. The frame and momentum calibration have to be supplied before interpreting $R$ as physical gravity.

**The entire invisible part for these comparisons.** On a convex open region, zero signal on every four-way comparison, at all sufficiently small sizes, implies (1) and hence a quadratic field. By (5), $R(p,q,p,q)=0$ on an open set of pairs and therefore for all pairs by polynomial continuation. Polarization and the algebraic Bianchi identity give zero curvature tensor. To see the remaining freedom, form

$$
 \Gamma_{i,jk}=(\partial_j h_{ik}+\partial_k h_{ij}-\partial_i h_{jk})/2 .
$$

Zero curvature says $\partial_l\Gamma_{i,jk}=\partial_k\Gamma_{i,jl}$. Integrate the closed one-form in the last index, then use symmetry in $j,k$ and integrate again. Convexity permits both integrations by straight paths. Thus $\Gamma_{i,jk}=\partial_j\partial_k \xi_i$. Subtract $\partial_j\xi_i+\partial_i\xi_j$ from $h_{ij}$. The residual has zero $\Gamma$, hence zero first derivatives by adding two permutations. Absorb the constant residual into the symmetric derivative of a linear covector. Conversely such a field gives on each leg the endpoint difference of $\xi(a)$. These differences cancel at every vertex by the conserved label. This proves invisibility for all the closed networks here, including those with more than four types. Noncontractible domains need a separate global analysis.

## 5. A finite loss condition

**[H] Test the absence of a first-order neutral signal.** Choose two calibrated sizes $d$ and $d/2$ with the same four labels at the same origin. Write $Y(d)=\Phi(d)/d$. With a justified bound $|R(p,q,p,q)|\le M$ on the patch, the quadratic hypothesis requires $|Y(d)|\le M d^2/6$. If the measurement interval misses this range, at least one premise fails. No finite test can impose a ceiling on arbitrary unresolved curvature without a regularity or amplitude assumption.

Alternatively the combination $2Y(d/2)-Y(d)$ estimates (1) without a curvature model. For each of six legs write its position as $`O+d\,r_i(s)`$ for $0\le s\le1$. If $|D_{r_i(s)}^2L(X,a_i)|\le H_i$ along the corresponding rays, expansion about zero size, or linear interpolation with remainder, gives an error at most $d^2\sum_i H_i/4$. To see the constant, use the second difference on $0,d/2,d$. Add the two measurement errors with absolute weights two and one after normalization. This bound also covers a response affine in position with no second derivative cost. A common unknown gate phase cannot simply be omitted from this comparison.

[FourWays.py](FourWays.py) checks the positive flows, power laws, finite errors and polynomial integrals. [RouteLaw.lean](RouteLaw.lean) checks the equivalence and the signed identities in (2). The continuum arguments, arrow calibration and the experimental assumptions are separate. The formulas alone do not explain why nature would suppress the first-order term.
