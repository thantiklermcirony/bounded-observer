# How much can identical local temperatures conceal?

**Bounded Observer R585 · Sharp moment bounds and global work comparisons**  
[Star model and local measurements](Reach.md) · [Exact calculation](sizes.py) · [Transcript](sizes.txt)

In the complete-graph model the allowed disagreement with the global Gibbs prediction **shrinks with size**. For fixed access to at most $h\ge2$ edges per laboratory, the largest upward change in the specified two-reading probability has order $N^{1-h}$. The largest downward change is a further power smaller. Both leading constants can be obtained.

A different question has a strikingly different answer. Even if **every accessible record has exactly the global Gibbs law**, the whole state can be almost perfectly distinguishable from Gibbs. Global work depends strongly on the additional symmetries that one assumes for that state. Section 5 gives the sharp single-specimen work limit with permutation symmetry. Section 6 removes that extra assumption and recovers almost the whole energy difference to the ground state.

## 1. The scalar to be tested

Use [Reach](Reach.md) with $N>4h$ vertices, edge signs $Z_e$, star signs $B_i=\prod_{e\ni i}Z_e$ and $H=-J\sum_i B_i$, $J>0$. Their product is $+1$. Let $t=\tanh(\beta J)\in(0,1)$, $s=1/t$. For each set of $j\le2h$ distinct vertices the required product moment is

$$
 m_j=t^j+a(s^j-t^j).
$$

The globally thermal value is $a_0=t^N/(1+t^N)$ because the star law there consists of independent mean-$`t`$ signs conditioned on their product being $+1$. In this note the two-reading probability means $(1+m_2)/2$ at the delay $\pi/(4J)$. Its signed change is $(a-a_0)(s^2-t^2)/2$.

Write $a_-,a_+$ for infimum and supremum over strictly positive star laws satisfying the moment requirement. These are also the endpoints for the uniform lifts of permutation-invariant laws to the edge signs. Indeed the constraints survive averaging over vertex permutations. For fixed $h\ge2$ and fixed $`0<t<1`$ as $N$ grows,

```math
 \boxed{
 \begin{aligned}
 a_+-a_0&\sim\frac{(h-1)!\,t^{2h}}{(1-t^2)^{h-1}}N^{1-h},\\
 a_0-a_-&\sim\frac{h!\,t^{2h}}{(1-t^2)^h}N^{-h}.
 \end{aligned}}
```

For $h=2$ and $t=1/2$, the upward and downward probability changes are asymptotic to $5/(32N)$ and $5/(12N^2)$. At $N=1024$ the exact finite computation gives approximately $0.000152276$ and $0.00000039646$.

## 2. Exact finite test

Let $X=N^{-1}\sum_i B_i$. Its grid is $x_k=1-4k/N$, $0\le k\le M=\lfloor N/2\rfloor$. For a polynomial $P$ set

$$
 \Phi_u(P)=\sum_{\ell=0}^N\binom N\ell
 \left(\frac{1-u}{2}\right)^\ell
 \left(\frac{1+u}{2}\right)^{N-\ell}
 P(1-2\ell/N),\qquad
 \mathcal L_a(P)=\Phi_t(P)+a[\Phi_s(P)-\Phi_t(P)].
$$

Here $\Phi_s$ is a signed linear functional. It need not be a physical law. The first $2h$ ordinary moments of $X$ must equal $\mathcal L_a(X^j)$, by expanding powers and cancelling repeated signs. Conversely, under exchangeability the expansion of degree $j$ is triangular in the distinct-site moments with leading coefficient $N(N-1)\cdots(N-j+1)/N^j$. Thus these ordinary moments suffice.

A closed feasible law exists exactly when $\mathcal L_a(P)\ge0$ for every polynomial of degree at most $2h$ nonnegative on the grid. This follows by separating the prescribed moment vector from the convex hull of the grid moment vectors if it is outside. Strict positivity throughout the grid holds for every interior $a$ by mixing a feasible point farther out with the full-support Gibbs law.

For a finite procedure use the coordinate $K=N(1-X)/4$, an integer from zero through $M$ on the grid. It suffices to use two types of polynomials.

* Multiply $h$ disjoint adjacent pairs $(K-u)(K-u-1)$.
* Multiply $K(M-K)$ by $h-1$ disjoint adjacent pairs on the interior nodes.

To see this, normalize a nonzero nonnegative polynomial to have sum one over the grid. The resulting compact polytope has vertices only when at least $2h$ distinct grid values vanish. Otherwise a nonzero perturbation preserving those zeros and the normalization works in both directions. A nonzero polynomial cannot have more than $2h$ roots, so the extremal roots are simple. The negative intervals between successive roots must contain no grid point, giving the first list for positive leading coefficient. For negative leading coefficient the two endpoint roots are mandatory, giving the second. Intersect the resulting linear inequalities in $a$. At either boundary a tight inequality forces support on its roots.

This is a discrete moment calculation. Related methods appear in [Infusino, Kuna, Lebowitz and Speer](https://arxiv.org/abs/1504.02989) and [Peled, Yadin and Yehudayoff](https://arxiv.org/abs/0801.0059). [The code](sizes.py) enumerates 262,672 inequalities in 17 cases using integer coefficients and rational comparisons. It reconstructs both extreme laws from the tight roots and verifies each distinct-sign moment independently by counting draws without replacement.

## 3. Sharp upper estimates

Set $v=1-t^2$, $d=s-t=v/t$ and $Z=\sqrt N(X-t)$. Under $\Phi_t$, moments of $Z$ through each fixed order converge to those of a centered normal $G$ of variance $v$. In the centered expansion every singleton index gives zero and only pairings survive at leading order. Likewise $\Phi_s(P(X))\to P(s)$ for any fixed polynomial, by counting terms with distinct indices. This last statement is algebraic and also holds for fixed-degree polynomials with converging coefficients.

Let $H_j$ be the monic orthogonal polynomial of degree $j$ for $G$, with $\mathbb E H_j(G)^2=j! v^j$. For example, differentiating the normal density $j$ times, multiplying by $(-v)^j$ and dividing by that density gives this monic polynomial. Integration by parts proves both orthogonality and the stated squared norm.

Put $Q_N(X)=(1-X)(X-x_M)$. The two tests below are nonnegative on the grid.

| Polynomial | Limit under $\Phi_t$ | Limit of the slope in $a$ after the stated rescaling |
|---|---:|---:|
| $Q_N(X)H_{h-1}(Z)^2$ | $(h-1)!v^h$ | $N^{1-h}(\Phi_s-\Phi_t)\to (1-s^2)d^{2h-2}$ on this test |
| $H_h(Z)^2$ | $h!v^h$ | $N^{-h}(\Phi_s-\Phi_t)\to d^{2h}$ on this test |

For the slope limits, after scaling the squared monic polynomials their coefficients converge to those of $(X-t)^{2h-2}$ and $(X-t)^{2h}$ respectively. The first slope is negative and the second positive. The resulting one-sided bounds are exactly the two constants of section 1 after simplification. The centering $a_0$ is exponentially small.

## 4. Both constants can be approached by physical laws

A useful elementary observation supplies the interior nodes. For $k\ge1$, take the normal moments through order $2k$ and decrease just the highest one by $\theta$ with $`0\le\theta<k!v^k`$. The resulting vector is represented by positive weights on finitely many real nodes with at least $2k+1$ distinct positive-weight nodes.

Indeed the roots of $H_\ell$ give a positive quadrature rule exact through degree $2\ell-1$. The roots are real and simple since otherwise multiplying by the polynomial on the fewer real sign-changing roots would violate orthogonality. Divide a test polynomial by $H_\ell$ and interpolate its remainder on the roots. The quotient term integrates to zero in the indicated degrees. Each interpolation weight is positive by applying the rule to the corresponding squared cardinal polynomial. For $\ell=k$ the moment deficit at degree $2k$ is exactly $k!v^k$ by using $H_k^2$. Mix that rule with the rule for $\ell=2k+1$ in proportions $\theta/(k!v^k)$ and its complement. Merge any repeated nodes. This proves the observation.

**Negative endpoint.** For $a=-cN^{-h}$ with $`0<c<h!v^h/d^{2h}`$, use coordinates $1,Z,\ldots,Z^{2h}$. Their required moments converge to the normal vector with only its last entry decreased by $cd^{2h}$. Choose the representing nodes above for $k=h$. Round each fixed real node $z$ to the nearest grid value of $Z$, an error at most $2/\sqrt N$ for large $N$. Keep the limiting masses provisionally. Correct $2h+1$ of them to satisfy the exact finite equations. Their matrix converges to an invertible Vandermonde matrix, and the residual tends to zero. Therefore all corrections tend to zero, preserving positivity.

**Positive endpoint.** Take $a=cN^{1-h}$ with $`0<c<(h-1)!v^h/[(s^2-1)d^{2h-2}]`$. Use the following $2h+1$ polynomial coordinates,

$$
 Q_N(X)Z^j\quad(0\le j\le 2h-2),\qquad
 N^{h-1}(X-t)^{2h-1},\qquad N^{h-1}(X-t)^{2h}.
$$

The first group is the subspace vanishing at both grid endpoints. The last two functions have independent evaluations there. The first group's limiting target is $v$ times the normal moment vector with its highest entry reduced inside that vector by $c(s^2-1)d^{2h-2}/v$. Choose the representing central nodes for $k=h-1$ and round them as before. The same invertibility argument on $2h-1$ columns, now with the factor $Q_N\to v>0$, gives positive central weights matching the first group exactly.

Give the two endpoints additional masses $N^{1-h}b_-$ and $N^{1-h}b_+$. They have no effect on the first group. The central nodes have vanishing contributions to the last two coordinates. Write $u=-1-t<0$ and $w=1-t>0$. The remaining two equations for $b_\pm$ tend to

```math
 \begin{pmatrix}u^{2h-1}&w^{2h-1}\\u^{2h}&w^{2h}\end{pmatrix}
 \binom{b_-}{b_+}
 =c\binom{d^{2h-1}}{d^{2h}} .
```

Both limiting masses are positive. Indeed $u^{2h-1}b_-=cd^{2h-1}(w-d)/(w-u)<0$ and $w^{2h-1}b_+=cd^{2h-1}(d-u)/(w-u)>0$. This uses $d>w$. Hence the exact finite solutions are positive for all sufficiently large $N$. The coordinates span all required polynomials, so normalization is automatic.

In both constructions an arbitrarily small admixture of the Gibbs law makes every allowed sign pattern strictly positive, changing $a$ by the corresponding mixture amount. Taking $c$ up to the allowed constant proves both asymptotics. These conclusions require fixed $h,t$ and are not uniform when the bias tends to an endpoint.

## 5. Exactly Gibbs local records with permutation symmetry

Set $a=a_0$ for the rest of this note. Require all moments up to $2h$ to equal the Gibbs values. For diagonal preparations lifted uniformly to the edge strings for each star pattern, this guarantees agreement of **all** measurements using a fixed set of at most $h$ edges per specimen under the stipulated access. Indeed the distribution of the stars touching those edges is determined by the joint moments by expanding their binary event projectors. Each allowed star pattern has the same number of edge configurations. To see this, prescribe the nontree edges arbitrarily, then solve for the remaining signs by stripping leaves of a spanning tree. The final sign constraint is exactly the total product condition. Removing the laboratory edges leaves the complete graph connected, so this also proves that under a uniform lift the initial laboratory edge signs are uniform and independent of the stars.

During a protocol the outside edge signs are conserved. Conditional on a basis configuration outside, the terms affecting the laboratory depend only on the exterior sign products at touched vertices. These are determined from the initial laboratory signs and the touched stars. Untouched terms give a common scalar phase. This proves record agreement for arbitrary local controls including ancillary registers and readouts, also on independent copies with such access. It does not cover a sequence that expands the total set of controlled edges within one specimen. The argument uses no permutation symmetry itself.

Let $W$ denote the largest mean energy decrease by an unrestricted unitary on **one** specimen. First consider permutation-invariant star laws lifted uniformly to edges. Put $p=(1-t)/2$ and $r=p/(1-p)$. Then the supremum over this class obeys

```math
 \boxed{\lim_{N\to\infty}\sup W
 =4J\sum_{j\ge1}\min\left\{1,\frac{r^{2j}}{1-r^2}\right\}.}
```

This remains finite at fixed $t>0$. At $t=1/2$ it is $9J/16$.

**Upper bound.** In the shell of $\ell$ negative stars, $\ell$ even, the state is uniform conditional on that shell. Its dimension is $\binom N\ell$ times a common fiber size. A unitary moving this conditional state into lower-energy shells with at least $2j$ fewer negative stars can put at most the following fraction there, by the dimension of the target subspace relative to the source,

```math
 \min\left\{1,\sum_{u=j}^{\lfloor\ell/2\rfloor}
 \frac{\binom N{\ell-2u}}{\binom N\ell}\right\}.
```

If $\ell/N\le p+\delta<1/2$ the sum is at most $r_\delta^{2j}/(1-r_\delta^2)$ for $r_\delta=(p+\delta)/(1-p-\delta)$ by successive binomial ratios. Each step down releases $4J$. Summing the tail probabilities bounds the expected gain even after ignoring moves uphill. For any fixed $\delta>0$ the excluded mass is $O(N^{-2})$ by the fourth moment of $\ell/N-p$, identical to that of the even-conditioned binomial because $h\ge2$. Indeed the ordinary binomial fourth central moment is $O(N^2)$ by independence, and the conditioning probability is at least $1/2$. The excluded shells therefore contribute at most $O(J/N)$. Letting $\delta$ decrease to zero gives the stated bound by geometric domination.

**Attainment.** Match all moments with $a=a_0$ using the central-node method in section 4 at zero limiting deficit. The grid counts then occupy finitely many shells around $Np$, with spacings tending to infinity. For any fixed depth $L$, the $L$ shells immediately below each occupied shell are empty and these bands are disjoint for sufficiently large $N$. Exchange source basis states with as many empty target states as possible in these bands, filling the lowest energies first. This achieves each of the preceding tail bounds with the sum cut off at $u=L$. The successive ratios converge to $r^2$ for every fixed step. A final admixture $2^{-N}$ of Gibbs ensures strict positivity and costs at most $`2JN\,2^{-N}`$ in additional work loss from that admixture. Take $N$ large and then $L$ large. This proves the limit. The [finite illustration](sizes.txt) uses five shells at $h=2$ with exactly matched rational moments.

These same distributions have total variation from Gibbs tending to one. The largest Gibbs shell probability is $O(N^{-1/2})$ by the binomial peak bound, and only finitely many shells carry almost all the new law's mass. Thus a large difference of global states need not give a large energy decrease per specimen.

## 6. Exactly Gibbs local records without permutation symmetry

Keep the same Hamiltonian, tested edges, moment equalities, classical diagonal states and uniform lifts. Drop only invariance under vertex relabeling. There exist full-support laws with

$$
 \frac{W}{JN}\longrightarrow 1-t .
$$

This is the maximum possible limiting fraction in these units. The mean energy is already fixed by $m_1$, and the ground energy is $-JN$.

For each even star pattern form the column of its products over all vertex subsets of size at most $2h$, including the constant. There are

$$
 M_h=\sum_{k=0}^{2h}\binom Nk
$$

rows. The Gibbs moment vector is a convex combination of these columns. It can be expressed on at most $M_h$ patterns. Whenever more are used, a linear dependence has coefficients summing to zero by the constant row. Move the weights along it until a weight reaches zero and iterate. This changes none of the tested moments. Mix in $\epsilon=2^{-N}$ of the original Gibbs law to make every pattern positive.

For fixed $h$ and sufficiently large $N$, $\binom N{2h+2}\ge M_h$. A permutation of star patterns can move the entire sparse support to patterns with at most $2h+2$ negative stars. It lifts to a permutation unitary on edge configurations because all fibers have equal size. Therefore

$$
 W/J \ \ge\ N(1-m_1)-2(2h+2)-2N\epsilon .
$$

This proves the limit and provides explicit finite checks by counting alone. The Gibbs mass of any such sparse support is at most the Gibbs probability of at most $2h+2$ negatives, since the lowest energies have the highest individual weights. Hence the total variation from Gibbs is at least one minus this probability and $\epsilon$. At $N=96,h=2,t=1/2$ the [calculation](sizes.txt) gives a guaranteed energy gain over $35.99J$ and total variation above $0.999997$ while every restricted laboratory sees the Gibbs law.

The counting argument can even tolerate $h$ proportional to $N$ in this last construction. If $`2h/N\to b<p`$, take any $`b<c<p`$ and round $cN$ to an even number $L$. The increasing binomial coefficients below $N/2$ give $M_h\le(2h+1)\binom N{2h}<\binom NL$ eventually. Indeed the ratio increases by a factor bounded above one at each of linearly many steps. Replace $2h+2$ by $L$ in the work bound. The limiting lower bound for $W/(JN)$ is at least $2(p-c)>0$, with total variation tending to one. This last argument concerns states with exactly matched local moments. The asymptotics for nonzero changes in section 1 still assume fixed $h$.

These witnesses need highly coordinated global operations and preparations. No efficiency claim is made for implementing them from restricted laboratories. The scale $N$ here is the number of stars, and the number of physical edge qubits is $N(N-1)/2$. The calculations concern the specified finite model and furnish no experimental verification.
