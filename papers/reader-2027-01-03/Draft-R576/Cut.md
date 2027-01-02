# When every return agrees but the weights of the cuts disagree

**Conditional inverse problem in four dimensions**  
[Exact calculation](cut.py) · [Recorded results](cut.txt) · [Earlier geometric model](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/returns-2027-01-02/Draft-R574/Shape.md)

Two ways to place a periodic lattice in the **same flat room** can give exactly the same probabilities for every timed path through the finite sites. Even a flag distinguishing a genuine wait from a step returning to the same site leaves the ambiguity intact. Three examples below have different products of lengths, triangle areas and tetrahedron volumes. Their differences are linearly independent on the log scale.

One extra bit suffices in each of these controlled comparisons. After walking once round a particular loop, ask whether the lift wound around a second period. One cut sometimes gives zero winding. The other never does. In a separate example even the number of sites changes. A two-tick test at an individually recognizable site then detects the change.

These results distinguish three questions.

1. The observer watches a walk on one fixed background. Its transition law need not tell the observer which cut is present.
2. A proposed measure sets the relative frequencies of backgrounds. Testing that measure needs repeated preparations, a known reference weight or a way to cancel it, and an observation sensitive to which background was prepared.
3. The choice of a physical action, dimension and preparation law is an independent question. Everything here starts inside a Euclidean periodic model. This is a test of what that model reveals.

## 1. A family with exact step probabilities

Use positive rational numbers $p_{ij}$ on the ten unordered pairs of $0,1,2,3,4$. Define a physical lattice with basis columns $E=(e_1,\ldots,e_4)$ by its Gram matrix $G=E^\top E$,

```math
 x^\top Gx=\sum_{i<j}p_{ij}(x_i-x_j)^2,\qquad x_0=0.
```

The quadratic form is positive definite. Let $V=\sqrt{\det G}$. For any nonempty subset $S$ of indices 1 to 4 let $u_S$ be its binary column. With unit gain, probability per tick for **each sign** of the step $E u_S$ in the facet walk is

$$
 r_S=\frac{F_S}{\ell_S V}
     =\frac{\tau(S)\tau(S^c)}{\det G}.
$$

Here $F_S$ is the Voronoi facet volume, $\ell_S$ the step length, the complement includes index zero, and $\tau(B)$ sums the products of edge weights over all trees spanning the induced graph on $B$. A singleton contributes one. Use hold probability $1-2\sum r_S$, positive in all examples.

**Strict simplices.** In each unit cube take each ordering of the four coordinate steps. The corresponding five cumulative vertices form a simplex. After translating the lowest vertex to the origin, orient each difference toward its positive sign on the chain. Replacing its square by this signed linear difference bounds the quadratic form from below at all integer points, because each integer satisfies $n^2\ge n$. Equality for every pair forces each coordinate into $`\{0,1\}`$ in exactly the specified weak order. Thus only the five chain vertices touch that support plane, giving a strict Delaunay triangulation. All nonempty binary steps and their negatives occur.

**Facet calculation.** Write $y=E^\top X$ for a physical point $X$. The Voronoi cell around zero in these coordinates is the sum of segments with endpoints $\pm p_{ij}(b_i-b_j)/2$, where $b_i$ are the coordinate columns and $b_0=0$. Indeed its support in any direction $v$ is $\sum p_{ij}|v_i-v_j|/2$. This meets the Voronoi inequalities for every integer direction and agrees with the required bound in all signed binary directions. Conversely, every real direction decomposes by its ordered positive and negative levels into positive multiples of signed binary directions without cancellation in any coordinate difference. Their bounds therefore imply the support bound in that direction. Separation gives equality of the sets.

On the facet with normal $u_S$, the crossing segments are fixed at endpoints. The internal segments of $S$ and $S^c$ remain free. Extrude by $b_i$ with $i\in S$. The physical height is $1/\ell_S$, since the scalar product of the extrusion with $E u_S$ is one. The volume in y coordinates is $V F_S/\ell_S$. The volume of a sum of segments is the sum of absolute determinants of all full-size column selections. This follows by adding one segment at a time, adding its length times the projected volume on its perpendicular space, then inducting on dimension. Here a nonzero determinant must include the extrusion and a tree on each side. Appending the edge $i0$ gives a tree, whose reduced incidence determinant has magnitude one by stripping leaves. The volume is precisely $\tau(S)\tau(S^c)$. Applying the same determinant count to the whole cell gives $`\tau(\{0,\ldots,4\})=V^2`$.

**One useful identity.** The step probabilities satisfy

$$
 \sum_S r_S u_S u_S^\top = G^{-1}.
$$

One proof is to differentiate $\det(G+t vv^\top)$ at $t=0$. Expand the determinant of the reduced incidence matrix with columns weighted by $\sqrt{p_{ij}}$ and one extra column $\sqrt t v$, times its transpose, by Cauchy–Binet. Each coefficient of $t$ comes from a two-component tree forest. The determinant with the appended column v has magnitude $|u_S^\top v|$ before weighting. This follows by linearity and the same tree calculation, since its cofactor vector annihilates all tree edges and is fixed up to sign by one crossing column. The derivative is also $`\det G\,v^\top G^{-1}v`$, establishing the identity.

## 2. Three pairs of cuts indistinguishable on every finite site

In each pair start with period generators $3e_1,e_2,e_3,3e_4$. Leave the periods fixed and change the lattice basis from $E$ to $ED$, where only column one changes, to $e_1+e_2/3$. The two lattices have the same cell volume. The new first three-step period is the old first period plus the second, so the room is exactly the same quotient. Both have nine sites labeled by first and fourth coordinate modulo three. The point sets differ. In either case take zero as the port.

The ten inputs below are in order 01, 02, 03, 04, 12, 13, 14, 23, 24, 34. The right Gram matrix is $D^\top G D$. Its positive pair weights are obtained from minus off-diagonal entries and row sums. The code checks positivity directly.

| Pair | Left input | Common determinant | Common hold probability |
|---|---|---:|---:|
| A | 3, 5, 3, 1, 7, 3, 1, 6, 2, 2 | 10160 | 833/2540 |
| B | 4, 2, 2, 7, 14, 1, 2, 5, 5, 1 | 26805 | 13027/26805 |
| C | 1, 6, 2, 2, 10, 4, 7, 3, 2, 3 | 24067 | 11911/24067 |

The first and fourth rows of $D^{-1}$ are unchanged standard basis rows. Hence the 1,4 principal submatrix of the inverse Gram matrix agrees exactly. For a positive step, the rates for projected displacements $(1,1),(1,0),(0,1)$ are respectively the 14 entry, the 11 minus 14 entry, and the 44 minus 14 entry of that inverse. Negative displacements have the same rates. This follows from the binary directions and the identity in section 1. Subtracting these and the true hold from one gives the hidden-loop probability. All these numbers agree within each pair. The [code](cut.py) independently compares the aggregate rates, including the true hold flag.

The tick increments are independent and identically distributed. Thus the two laws agree on every finite labeled trajectory, from any correspondingly labeled start. Every statistic or adaptive stopping rule based solely on this record has the same law. This covers missed ticks, site identities, visits in order, time at every site, and all first or subsequent returns. More waits, more ports on the same quotient or more unmarked trajectories cannot repair the ambiguity. Physical coordinates, directions of hidden traversals or local probes of the embedded mesh would give additional data. The identification in the fully marked R574 model remains intact.

**A bit that distinguishes.** Condition on three successive visible displacements $(+1,0)$. This is a closed path in the quotient, including a return after exactly three ticks if started at zero. All underlying steps must be positive. On the left, the winding along the second period is the sum of the three second-coordinate bits. On the right it is that sum **plus one** from the shear. For the left cut, the conditional probability of zero winding is

```math
 h=\left(\frac{r_{\{1\}}+r_{\{1,3\}}}
 {\sum_{S:\,1\in S,\ 4\notin S} r_S}\right)^3.
```

The corresponding right probability is zero. The two cuts agree on the selection event, so conditioning introduces no shift in their relative frequencies. The test needs a shared choice of which periods count. A marked covering space can supply it. It uses no length calibration.

| Pair | Probability of one selected step | Left zero winding given the three steps | Right |
|---|---:|---:|---:|
| A | 15/254 | 10793861/27000000 | 0 |
| B | 111/1787 | 4096/50653 | 0 |
| C | 822/24067 | 571787/2571353 | 0 |

The event probability is the cube of the second column. Detecting the zero can be expensive. Alternatively a single-tick flag for a loop of class $\pm e_2$ has different probabilities in each pair, listed in [the transcript](cut.txt). That flag requires distinguishing a specific winding class, even among loops.

## 3. What the hidden geometry changes

Use the positive weight family

```math
 W=\exp(\nu N+\xi n)\ \prod_{k=1}^4\prod_{\text{faces } f \text{ of dimension } k}
 \mathrm{Vol}_k(f)^{a_k},\qquad (a_1,a_2,a_3,a_4)=(a,\beta,\gamma,\sigma).
```

Here N counts lattice sites, n counts edge orbits under period translations, and the face products count **orbits of the lift**, including translated loops and parallel faces. All volumes are in fixed units. These quotients can be thin. Products are never taken over collapsed abstract vertex sets.

For each k, one representative per lattice site starts at a coordinatewise minimum and advances through k ordered disjoint nonempty subsets of the four coordinates, possibly omitting some coordinates. These chains extend to maximal simplex chains, and each face has a unique ordered chain of its vertices. There are 15, 50, 60, 24 such faces respectively. If the columns of B indicate the successive subsets, its squared volume is $\det(B^\top G B)/(k!)^2$. The code multiplies the determinants exactly. For the equal-size pairs the factorials cancel. The block product also cancels, since the maximal simplices have the same volume $V/24$.

The per-site differences of the right and left **log volume products** are as follows.

| Pair | Edges | Triangles | Tetrahedra |
|---|---:|---:|---:|
| A | 0.17670597 | 0.82444976 | 0.73318093 |
| B | −0.09497521 | −0.48943780 | −0.44607526 |
| C | 0.10034119 | 0.86503624 | 1.03675768 |

The determinant lies strictly between −0.00144 and −0.00142. The certificate reduces each rational product ratio to a power of two times a number in $[1,2]$. For such x set $y=(x-1)/(x+1)$. Twice the odd-power series for the inverse hyperbolic tangent through degree 31 gives the logarithm with omitted tail at most $2y^{33}/(33(1-y^2))$. The script encloses each entry within a rational box and checks all 512 vertices. The determinant is affine in each entry separately, so this covers the full box. Thus each nonzero triple of exponents changes the relative weight in at least one pair while leaving the entire observed site record law fixed.

**The proposed scale condition.** In a family of closed four-dimensional torus triangulations with f-vector $(N,n,4n-10N,5n-15N,2n-6N)$, require the extra power of common length dilation in the face products to vanish for all N and n. This convention keeps the weak-fluctuation factor fixed and treats the site-position contribution separately. The resulting two equations give

$$
 a=-4\beta/3,\qquad \sigma=-5\beta/6-15\gamma/8.
$$

Equivalently they cancel the coefficients of n and N in
$a n+2\beta(4n-10N)+3\gamma(5n-15N)+4\sigma(2n-6N)$.
Requiring this across complexes is an extra hypothesis. The Bravais examples alone have $n=15N$ and do not imply both equations. Within that sharp two-parameter family, the first two rows already suffice. Replace each row $(x,y,z)$ by $(y-4x/3,z)$. The resulting determinant lies between 0.00332 and 0.00334. Thus the zero power under dilation alone does not resolve the observational ambiguity.

## 4. A genuine change in site count

Take input $(1,6,13,10,1,6,4,1,1,4)$ and periods $(3e_1,4e_2,4e_3,3e_4)$. Change the basis by $D=\mathrm{diag}(1,4/3,2/3,1)$. The periods are now three, three, six and three steps of the new basis. The ambient torus is fixed, populated by 144 or 162 sites. This is a recutting, with one transverse direction coarsened and another refined. It is not a nested subdivision.

The detector now resolves the first and fourth coordinates and true holds, leaving transverse positions unobserved. The same argument gives identical recorded paths, with hold probability 115/234. This detector's port denotes a transverse layer. **A single-site port would detect the difference.** The mean return time there is the reciprocal of the stationary mass, hence the site count, since these finite translation-invariant walks are irreducible and uniform. More directly, the probability of a first return to the exact starting site at tick two is $2\sum_S r_S^2$. All periods are at least three steps, so only opposite steps can contribute. That probability is 2647669/99947952 on the left and 94431533/4797501696 on the right. A one-bit flag for this event separates the cuts without reading full windings. Doubling all lengths in both models divides each step rate by four and each of these two probabilities by sixteen, preserving the indistinguishability of the projected data.

## 5. Exactly which weight combinations can be observed?

In each pair suppose a fresh preparation can take **only those two** geometries, choosing the right with probability $\rho$. Suppose their selection odds are $b_R W_R/(b_L W_L)$ with a known positive baseline ratio $b_R/b_L$. This assumption supplies a measure experiment. It includes any orientation counts, fixed reference measure, conditioning volumes and other fluctuation factors in the baseline. For a continuous measure these point choices must be deliberately implemented as finite alternatives, or separately justified as controlled small-region limits.

Without the new mark the mixture is independent of $\rho$. In A through C the conditional frequency of the zero-winding flag is $(1-\rho)h$, which identifies $\rho$. In section 4 the new event frequency is $(1-\rho)h_L+\rho h_R$ with unequal known probabilities, again identifying $\rho$. Repetitions on one frozen, randomly chosen geometry can identify its side. Estimating the mixing probability needs **fresh preparations**.

Subtract $\log(b_R/b_L)$ from the log odds of the recovered $\rho$. The result is the difference of log weights. For A through C divide by nine and solve the nonsingular system in section 3 for the first three exponents. Under the proposed scale constraint, A and B alone give the two free exponents. In unconstrained models, repeat the recut in section 4 at both scales. Remove the known first three terms, subtract the two adjusted log odds and obtain

```math
 4\cdot24\cdot(162-144)\,\sigma\log 2=1728\,\sigma\log 2.
```

Either recut then determines $\nu+15\xi$ because the change in site count is nonzero. The two prices remain exactly confounded throughout this family since $n=15N$. A genuinely different edge-to-vertex ratio is necessary to separate them. Unknown independent baseline ratios could absorb **all** apparent weights.

This is a model identifiability result, with an exact observational obstruction and a conditional repair. It does not show that gravity realizes the proposed weight or that physical space has four dimensions. The proof is written, with [finite checks](cut.py) using standard Python rational arithmetic. The calculations are synthetic. Run **python -B cut.py** with assertions enabled.
