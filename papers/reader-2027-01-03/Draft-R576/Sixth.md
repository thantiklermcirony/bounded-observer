# Two changes of cutting test the entire dilation constraint

**A conditional test using a point detector**  
[The weight model](Cut.md) · [Exact cell census](sixth.py) · [Recorded results](sixth.txt)

A walk on a fixed web cannot by itself reveal the rule that selected that web. Suppose instead that **each trial prepares a fresh web** from a controlled pair, then samples a walker at equilibrium. Repeat with both candidates dilated by the same factor. Ask just one question each time. Is the walker at the marked point?

For the two pairs below, agreement of the four resulting probabilities **within each pair across scales** tests the whole family of dilation equations. No relative preference between the cuts at the original size need be supplied. An unknown change of that preference with size is a real confounder.

## 1. What is being tested?

For the face-product weight in [Cut](Cut.md), let $a,\beta,\gamma,\sigma$ be the powers of length, triangle area, tetrahedron volume and four-volume. For a closed four-dimensional torus with face counts $(N,n,4n-10N,5n-15N,2n-6N)$, dilation by $s>0$ adds this number times $\log s$ to the log weight,

$$
 C(N,n)=a n+2\beta(4n-10N)+3\gamma(5n-15N)+4\sigma(2n-6N)
       =L n+M N.
$$

Thus $L=a+8\beta+15\gamma+8\sigma$ and $M=-20\beta-45\gamma-24\sigma$. The exponential site and edge prices do not change when the counts are fixed. We test the sharp condition $L=M=0$ on these additional factors. The selected pair of powers in the restricted length-and-block family is $a=\sigma=0$ when $\beta=\gamma=0$. In the larger family two parameters remain free.

The experimental assumptions are specific.

* Each pair has two allowed configurations, left and right, with positive probability. Their selection odds equal the right-to-left ratio of the proposed weights times an arbitrary positive baseline ratio. This baseline can be different in the two experiments. Within each experiment it must be invariant under the common dilation, or its change must be separately corrected.
* The same reference units, exponents and site and edge prices apply. The room, including both candidates, undergoes a common homothety with $s\ne1$. The factor can differ between experiments. Use dilations upward for the discrete clock here.
* For each realized web the walker is sampled in the stationary law of the volume-clock facet model, conditionally uniform in these examples. Sample at a prespecified time in that law, without favoring worlds with faster returns. There is an individually recognizable port belonging to both candidates.

These are finite comparisons of statistical weights. A continuum path integral, uncalibrated relative phase, equilibrium sampling on a fixed unknown geometry, or unknown scale-dependent fluctuation determinants do not automatically supply the experiment. The reference weight must also absorb all known counting factors and Jacobians.

## 2. Why two pairs suffice

Write $\rho$ for the probability of preparing the right cut. For vertex counts $N_L$ and $N_R$ the measured port probability is

$$
 P=\frac{1-\rho}{N_L}+\frac{\rho}{N_R}.
$$

In both experiments $N_R>N_L$, so this function is injective. The shift of the preparation log odds is $(L\Delta n+M\Delta N)\log s$, where the differences are right minus left. Because both preparations occur, invariance of P is equivalent to zero shift. Only the fact that the common dilation is nontrivial is needed for this equality test.

| Experiment | Left sites | Right sites | Change of edge count | Log odds shift divided by log dilation |
|---|---:|---:|---:|---|
| [Transverse recut](Cut.md), section 4 | 144 | 162 | 270 | $18(15L+M)$ |
| Extra coset, section 3 below | 81 | 162 | 1863 | $81(23L+M)$ |

The two rows have different edge-to-site increments. Hence **both measured port probabilities are unchanged exactly when $C(N,n)$ vanishes for every N and n**. This statement concerns exact population probabilities. Most importantly, changing just the number of sites within a Bravais lattice family does not test the second direction because all its rows have $n=15N$.

A difference can be estimated without inferring the preparation probability. One unscaled and one dilated trial give a difference of two indicator bits in $[-1,1]$. For $m$ independent paired trials per experiment, the empirical mean of each difference has error at most $\sqrt{2\log(4/\alpha)/m}$ simultaneously with probability at least $1-\alpha$ by Hoeffding and a union bound. This bound can be very conservative for rare port visits. Failure to detect a difference does not prove equality. No finite sample separates every nonzero score arbitrarily close to zero.

If a baseline ratio changes by an unrestricted factor between scales, that factor can cancel any nonzero score exactly. Conversely it can make the zero score appear nonzero. The zero test therefore concerns a joint model of preparation and weights. In particular it cannot decide how an extra term is divided between action and measure.

## 3. A strict periodic mesh outside the Bravais count ratio

Take the basis $E$ with Gram matrix $64(5I-\mathbf1\mathbf1^\top)$ and periods $3E$ in all four directions. Compare two site sets in this same flat four-torus,

$$
 E\mathbb Z^4,\qquad
 E\big(\mathbb Z^4\ \cup\ (b+\mathbb Z^4)\big),
 \qquad b=(1,2,3,5)^\top/17.
$$

Use zero as the port. The new set has two cosets. Translation symmetry and $X\mapsto Eb-X$ exchange the two types, so Voronoi cells have equal volume. This proves the uniform stationary law by detailed balance. We count simplex orbits under period translations as in [Cut](Cut.md).

**Finite certificate.** Temporarily remove the common multiplier 64 and put $G=5I-\mathbf1\mathbf1^\top$, $y=Gx$. The base lattice has all pair weights equal to one in section 1 of [Cut](Cut.md). Its cell inequalities are $2y\cdot u\le u^\top G u$. Only the 30 signed nonzero binary directions are needed. Its 120 vertices are all ordered selections of four entries from $-2,-1,0,1,2$. This follows by maximizing a generic linear functional on the segment sum in that proof. Ordering five distinct coefficients fixes all segment signs, and the sum of signed half-edges at an index is its rank minus two. Each listed vertex has four active facets.

The unscaled maximum squared radius is two, since $G^{-1}=(I+\mathbf1\mathbf1^\top)/5$ and $y^\top G^{-1}y=2$ at each vertex. An extra site can touch the cell only at squared distance at most eight by the triangle inequality. Such a displacement $u=b+h$ satisfies $`u_i^2\le8(G^{-1})_{ii}=16/5`$, so each integer component of h lies in $`\{-2,-1,0,1\}`$. Exactly 31 candidates survive.

The [script](sixth.py) clips the base cell successively by these planes using rational numbers. At each step no old vertex lies on the new plane. Retain surviving vertices and intersect every crossing edge with the plane. In a simple four-polytope an edge is obtained by fixing three incident facets. The script checks two endpoints for every such triple. Clipping away from old vertices preserves simplicity because a new vertex cuts an edge transversely. This induction enumerates every final vertex. The final pass checks all candidate inequalities, equality on precisely four planes at each vertex, and nonzero determinant for those planes. By translation and inversion the same holds in every cell. Hence the full Delaunay triangulation is strict.

A face incident to zero is given by any subset of the incident directions at a cell vertex. Deduplicate these subsets and divide each total incidence count by the number of vertices on that face to obtain counts per period.

| Quantity | Edges | Triangles | Tetrahedra | Four-simplices |
|---|---:|---:|---:|---:|
| Base, incident to one site | 30 | 150 | 240 | 120 |
| Extra coset, incident to one site | 38 | 198 | 320 | 160 |
| Base, per original period | 15 | 50 | 60 | 24 |
| Extra coset, per original period | 38 | 132 | 160 | 64 |

The difference per original period is therefore one site and 23 edges. The $3^4$ cover multiplies both counts by 81. To check the unit-gain clock, every physical squared edge length is at least $64\cdot74/289>8$. This follows from the candidate enumeration, inversion and the base lattice minimum. For one Voronoi cell the facet-pyramid volume formula gives $\sum_e (F_e/(\ell_e V_i))\ell_e^2=8$ over outgoing directions. Thus total jump probability is less than one, also after increasing all lengths.

## 4. Resolving both prices with known baseline odds

For the stronger calibrated experiment of [Cut](Cut.md), section 5, five comparisons identify all four face powers and $u=\nu+15\xi$, the combination of site and edge log prices. Use the sixth comparison above at its original scale with known baseline odds. Infer $\rho$ from P and remove the known baseline and face-volume contributions from the observed log odds. The residual is $81(\nu+23\xi)=81(u+8\xi)$. This uniquely determines $\xi$ and then $\nu$.

For each dimension k the [script](sixth.py) computes the product of squared volumes incident to a single site in each model, $Q_L$ and $Q_R$. It uses the determinant of the physical edge Gram matrix divided by $(k!)^2$ for each squared volume. The right-minus-left log product difference per original period is $\log(Q_R^2/Q_L)/(2(k+1))$. The arguments of the logarithms are exact rationals. Printed logarithms are only for orientation.

The algebra is conditional. A measured change can reject a specified joint model. Equalities do not establish the action, the dimension, a theory of physical sampling or the unique measure of a fluctuating universe. No experimental data were used.
