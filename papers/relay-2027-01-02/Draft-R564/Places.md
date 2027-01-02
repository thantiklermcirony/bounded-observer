# When more capacity erases the difference

**R564 · Original five-door whole stack · Written proof for review**  
[Three-color case](../Draft-R563/Threshold.md) · [Exact arithmetic](places.py) · [Output](places.txt) · [Lean inequalities](Places.lean)

At layer growth $L/\log_2\beta\to1/50$, **three colors separate, but every fixed number of colors from four upward collapses to the scalar locus**. More room in the register need not give the reader more places to distinguish. This is a testable reversal within the proposed model. The model has no derived law fixing this growth rate.

More generally, below growth $1/8$ the number of limiting phase groups is bounded independently of the number of colors. The order of limits matters. First take the large-penalty limit at each fixed q. Only then compare the possibilities as q grows. This statement concerns unscaled joint phase differences. It neither excludes a different simultaneous limit nor rules out information at a magnified internal scale.

## 1. All fixed sizes reduce to one maximization

Use the exact R560 ring, unmarked spin tables, $b=1/2$, $r=5$ and the entire open determinant, with $q\ge3$ fixed and $\alpha=\lim L/\log_2\beta$ in $[0,1/4)$. Keep the functions g and $f_0$ of [R563](../Draft-R563/Threshold.md). Define

$$
 K_\alpha(x)=\frac{\alpha}{\log 2}(g(x)-f_0)-\tfrac12 .
$$

For a partition of q into k positive integers $n_a$, assign each part a position $x_a\in\mathbb T^4$. Ordered pairs are counted. Write

$$
 \Phi(n,x)=k-1+\sum_{a\ne b}n_a n_b K_\alpha(x_a-x_b),
 \qquad Z_s=\beta^{-(q^2-1)}\exp(q^2 Lf_0).
$$

**Claim.** The relative log partition function $\log(Z/Z_s)/\log\beta$ tends to $\max\Phi$ over this compact problem. The single group gives zero. Sequences concentrate near the union of the limiting commuting configurations of maximizers, including common changes of basis. Different formal groups may have the same limiting angle. The sum over their ordered cross pairs then uses $g(0)$, while the pairs **within** a group use $f_0$. Maxima with coincident positions represent limits of separated patches. The angle list alone can lose this scale information.

### Lower bound

First take distinct centers separated in their first phase. Set $M=\sum n_a^2$ and $t=q^2-M$. Use [the group tube](../Draft-R563/Scale.md) with fixed small center widths, layer-independent orientations, $4(M-k)$ internal coordinates of size $\beta^{-1/4}$ and $3t$ transverse coordinates of size $\beta^{-1/2}$. Its cost is $\beta^{-(M-k)-3t/2}$ up to constants, and $\beta S$ is bounded. At the block-scalar foot there are M ordered sectors including diagonals with log determinant $Lf_0$ each. All other sectors have log determinant $Lg(x_a-x_b)+O(1)$ uniformly in the chosen small patch. The whole determinant changes by a factor $1+o(1)$ across the shrinking coordinates by the R563 uniform inverse estimate. Divide by the scalar reference and make the fixed angle patches arbitrarily narrow. This gives $\Phi$. Approximate coincident centers by distinct fixed centers with different first phases, take the penalty limit first, then let those separations tend to zero. Continuity of g supplies every formal score.

### Upper bound including intermediate scales

Discard $S>(\log\beta)^2/\beta$ as in R563. Apply just the logarithm charts and volume estimates of [the collision tree](../Draft-R563/Phase.md) §2. No Weyl determinant from that auxiliary model is used. Put $s=\beta^{-1/4}$ and $u=\beta^{-1/2}$. At each nonsmall block split the largest traceless logarithm at a largest eigenvalue gap. The radius R is its norm. Stop below s or at singletons. The depth is bounded by q. Off-block terms cost at most a polylogarithmic factor times $u/R$, and the child commutator cutoff is still at most a polylogarithmic factor times u, since $R\ge s$. Replacing terminal blocks by scalars and dropping all such terms gives a commuting configuration within $s(\log\beta)^{C_q}$ in norm. Thus R563 §1 gives uniform log determinant error $o(1)$.

Pass to subsequences in a fixed binary tree and dyadic bins with radii of order $\beta^{-\gamma+o(1)}$, and with converging leaf center coordinates. One may bound each bin by its volume times the supremum of its weight. Only polylogarithmically many bins occur. The radii are nonincreasing on descent in Frobenius norm. Thus $0\le\gamma_{\rm parent}\le\gamma_{\rm child}\le1/4$. At each split let $h=n^2-n_1^2-n_2^2$ count ordered cross colors. The relative center and angular orbit Jacobian and the transverse coordinates give volume bounded up to polylogarithms by

$$
 R^{4+h}(u/R)^{3h},\qquad
 \text{cost exponent } \tfrac32 h+(4-2h)\gamma .
$$

A stopped leaf costs $n^2-1$ in the volume exponent. Allocate each ordered color pair to the node where it separates. Pairs remaining within a leaf contribute exactly their open scalar reference in the commuting approximation. For a pair whose angles have different limits, its node necessarily has $\gamma=0$. Its gain over the determinant reference in units of $\log\beta$ is at most $\alpha(g(x_a-x_b)-f_0)/\log2$. For a pair with identical limiting angle the upper bound is $4\max(\alpha-\gamma,0)$ by the rank-four estimate. The angular difference is at most a fixed multiple of the node radius. At $\gamma=0$ this last upper bound is exactly $\alpha(g(0)-f_0)/\log2$.

Consequently the net gain bound is convex in the ordered $\gamma$ coordinates, keeping all zero coordinates fixed. Threshold the coordinates at a common uniform number in $(0,1/4)$, replacing coordinates above the threshold by $1/4$ and the rest by zero. The average vector is the original. Convexity bounds its score by the largest rounded score. At $1/4$ the determinant gain vanishes and the node costs $h+1$ in volume. These costs telescope with the child costs to $n^2-1$. At zero the split costs $3h/2$. The resulting grouped volume exponent is exactly $M-k+3t/2$ and the score is $\Phi$. Rounding keeps every limiting angle unchanged since a positive exponent implies a common limiting angle. The same upper bound restricted away from the compact maximizing configurations has a strict gap by subsequence compactness. This proves concentration.

When the unique maximizing partition has one group, the root radius is at most $\beta^{-\gamma_0}$ with probability tending to one for any fixed $\alpha<\gamma_0<1/4$. Otherwise the rounding leaves a root split with probability at least $1-4\gamma_0>0$, giving a strict power loss. The scalar determinant ratio tends to one on this window. The R560 quartic law and R563 square-root waiting result then hold.

## 2. An explicit reversal between three and four

Use $U=(g_{\rm hi}-f_0)/\log 2$ and $V=(g_{\rm test}-f_0)/\log 2$. The [rational certificate](places.py) proves $`11<V\le U<45/4`$ by enclosing the square roots and raising the positive bases to integer powers. The tighter bounds used in the table follow from rational remainders on the atanh expansion of the logarithm.

At $\alpha=1/50$ each ordered cross term has $K_\alpha<-11/40$. For every partition

$$
 t=\sum_a n_a(q-n_a)\ge q(k-1)
$$

because each group has at least $k-1$ colors outside it. Thus for $q\ge4$ and $k\ge2$, $\Phi\le(k-1)(1-11q/40)<0$. In contrast the three singletons on the fifth-root test triple have $\Phi\ge2-6(7/25)=8/25>0$. R563 proves separation of all three there.

### The first loss of scalar dominance

Let $\alpha_c(q)$ be the minimum, over nontrivial partitions with positive denominator, of

$$
 \frac{(t/2+1-k)\log 2}{\max_x\sum_{a\ne b}n_a n_b (g(x_a-x_b)-f_0)} .
$$

Every denominator is positive after maximization by the co-located choice. This is the crossing of the scalar score with the best alternative. Below it only scalar collapse wins. Above it at least two distinct limiting angles occur. A nontrivial partition with all locations identical can always improve by moving one group to the fifth-root offset because $g_{\rm test}>g(0)$. At the crossing subleading weights matter.

The lower bound $(1/2-1/q)/U$ follows from the count t. For $q\le5$ place singletons at successive fifth-root offsets. Every pair has the test value, giving the upper bound $(1/2-1/q)/V$. For arbitrary q the split $(q-1,1)$ gives upper bound $(1/2-1/[2(q-1)])/V$.

| Colors | Certified lower bound | Certified upper bound |
|---:|---:|---:|
| 3 | 0.01485752 | 0.01498241 |
| 4 | 0.02228628 | 0.02247362 |
| 5 | 0.02674354 | 0.02696834 |
| 6 | 0.02971504 | 0.03595779 |
| 12 | 0.03714380 | 0.04086112 |

The brackets certify a size dependence without requiring an assumption of monotonicity at every size.

## 3. A ceiling on the number of places

Suppose $0\le\alpha<1/8$. Then $K_\alpha(0)=4\alpha-1/2<0$. By continuity choose $\delta>0$ and a finite cover of the angle torus by small cells such that two points within a cell have $K_\alpha(x-y)\le-\delta$ in both directions. The cells and $\delta$ may depend on $\alpha$ but are independent of q.

Take j groups in one cell with total mass M. Suppose $j\ge2$. Merge them into one group at a randomly selected one of their locations, choosing each with probability $n_a/M$. The expected score of all interactions with exterior groups is unchanged by linearity, in either order. The group reward falls by $j-1$. Eliminating internal cross interactions gains at least

$$
 \delta\left(M^2-\sum_{\rm cell} n_a^2\right)\ge\delta M(j-1).
$$

At a maximum even the expected gain cannot be positive. Thus $M\le1/\delta$ whenever the cell contains two or more groups. Each cell contains at most $\max(1,\lfloor1/\delta\rfloor)$ groups. Multiplication by the finite cover size proves the uniform ceiling. With a smaller cell width the numerical ceiling may be very loose. It is its independence of q that matters.

Conversely split a group of size n into formal singletons at the same limiting location. The gain is

$$
 (n-1)\left[1-n(1/2-4\alpha)\right].
$$

At and above $1/8$ every maximizing **formal** group must therefore be a singleton. These groups could approach each other. The score now reduces to maximizing the pair sum of g over q positions. Its large-size distribution, common operational distances and the physical choice of layer growth remain questions. The threshold $1/8$ is not a proof of an extended universe.

## 4. What to test

Use the same complete determinant in both sizes. Fix the ratio at $1/50$ and test the predicted loss of separation between three and four by the minimum distance from the scalar locus. At three the limiting scaled ring has shape 9 and the slow reader needs the linear scale. At four the corresponding predictions are shape 15 and the square-root scale. These are asymptotic statements. The required coefficients may be extremely large even for a few layers. The size reversal is a target for independent asymptotic analysis before any experimental claim.

The proof assumes an equilibrium weight, a specific local architecture, a quartic ring penalty and fixed-size limits. It does not force a layer rule from observer boundedness. The useful obstruction is precise. In the stated regime, infinitely many resolved locations at unscaled phase distance cannot be obtained by increasing the register size after taking the consistency limit.
