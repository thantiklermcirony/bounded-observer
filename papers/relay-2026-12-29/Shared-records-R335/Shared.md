# Every group of five agrees. Can all six be right together?

**R335 · Addendum on shared records · Local draft, 28 December 2026**

[Exact enumeration](records.py) · [Output](records.txt) · [Lean](Order.lean) · [Axioms](Order-log.txt) · [Deadline calculations](ticks.py)

Five stations use a large setting and one uses a small setting. Remove any one. The five that remain can supply all the rankings predicted by the tangent angle rule. They can even do this so that every overlapping group has the same distribution of its **whole order** whichever station was removed. Nevertheless no distribution of a simultaneous order of the six can have these triple rankings.

We allow arbitrary interaction. We require one real score per station per observation, used consistently in every comparison. Nothing here prevents different answers in different experiments when the question affects the measurement.

## 1. Count what one score can do

Choose a centre and $m\ge2$ outer stations. These names describe roles in a comparison. No spatial arrangement is assumed. Each run gives one strict order. Suppose the centre comes above $k$ outer scores. Exactly $k(m-k)$ pairs straddle it. Thus, if $z$ is the average probability the centre is middle across all outer pairs,

$$
z\le B_m=\frac{\lfloor m^2/4\rfloor}{\binom m2}.
$$

This is the complete-graph maximum cut bound. It needs no assumption about geometry, locality or classical versus quantum physics. If each triple prescribes strict rankings summing to one, ties have zero probability in the common record.

For symmetric tables with identical outer settings, uniform ranks on outer triples and equal polarities, the bound is sufficient. Uniformly permute the outer scores. With probability $z/B_m$ insert the centre in a most balanced position, randomizing equally between two positions when necessary. Otherwise put it outside all the others, equally often at either end. Each outer pair straddles with probability $z$. Symmetry under outer permutations and reversal determines every remaining triple rank. Assign real scores by position.

## 2. One example has three different answers

Give the centre gain 1 and each outer port gain 5. The tangent rule gives distances 6 from centre to outer and 10 between outer sites. The predicted middle probability at the centre is

$$
z=\frac{2}{\pi}\arcsin(5/6)=0.627141002645\ldots .
$$

| Total sites | What can be done with this same triple law? |
|---|---|
| 4 | One shared order is possible. A single inner product geometry works. |
| 5 | One shared order is possible. No single inner product geometry realizes these distances. |
| 6 | Every subset of five admits a shared order, yet a shared order on all six is impossible. |

For four outer sites $B_4=2/3$, so the construction works. But unit directions from a common centre would have pairwise inner products $1-100/72=-7/18$. The Gram eigenvalue on the constant direction is $1+3(-7/18)=-1/6$. This excludes a single inner product realization in any dimension. With three outer sites the eigenvalue is positive. The triple angles fix the length ratios by the sine rule, and shared edges propagate one scale through all triples. Changing the overall unit cannot repair the five-site obstruction.

With five outer stations $B_5=3/5$. The predicted mean number of straddling pairs exceeds 6.27. Even a perfectly balanced order gives only six. The discrepancy persists if each centre probability changes by less than 0.027. This is a model check, with no measured data.

For each five-site subset containing the centre take the four-outer construction with the appropriate names. The remaining five-site subset is uniformly ordered. When two subsets both contain the centre, permutation symmetry makes their restrictions agree on the intersection. If the intersection excludes the centre the order is uniform. Smaller subsets inherit these properties. The [check](records.txt) verifies all 62 nonempty proper subsets symbolically as affine functions of $z$, and all 720 global permutations. The agreement concerns order distributions. No common absolute scores on overlaps are claimed.

## 3. Four is the last size where the distances must fit

Suppose four labelled sites have positive pair lengths, every face is a nondegenerate triangle and each face asks for its angles divided by $\pi$ as middle probabilities with equal polarities. Then **one joint random order exists if and only if the six lengths have a common inner product realization**.

Fix one site. The other three give three binary signs relative to its score. Two signs disagree exactly when the fixed site is middle. If $A,B,C$ are the three face angles there, the disagreement probabilities are $A/\pi,B/\pi,C/\pi$. In any observation the number of disagreements is zero or two and each is bounded by the sum of the others. Therefore $A,B,C$ obey triangle inequalities and $A+B+C\le2\pi$.

Put $s=(A+B+C)/2$. The determinant of the unit-diagonal matrix with off-diagonals $\cos A,\cos B,\cos C$ is

```math
1+2\cos A\cos B\cos C-\cos^2 A-\cos^2 B-\cos^2 C
=4\sin s\,\sin(s-A)\sin(s-B)\sin(s-C)\ge0.
```

Every sine is nonnegative by those constraints. The smaller principal minors are nonnegative too. Realize this Gram matrix and scale the three unit vectors by the three incident lengths. The cosine rule gives the remaining lengths. Conversely a common inner product configuration with a single isotropic Gaussian projection gives every angle probability at once, with equally likely reversed rankings. This proves both directions including the planar case.

This strengthens the [R333 distance test](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/relay-2026-12-28c/Inside-R333/Middle.md) for four sites. No vector geometry was presumed of the observed scores in the necessity argument. The example with five sites shows exactly where that implication can fail.

## 4. No fixed group size can certify the whole

For $m=2r+1$ outer sites the capacity drops by

$$
B_{2r}-B_{2r+1}=\frac{r}{2r-1}-\frac{r+1}{2r+1}=\frac{1}{4r^2-1}.
$$

Choose $z$ strictly between the two bounds. At $I=1$ the ratio $t=\sin(\pi z/2)/(1-\sin(\pi z/2))$ realizes this probability at the centre. The construction in Section 2 gives consistent orders on all proper subsets and the full order is impossible. Thus examples exist at arbitrarily large even total sizes.

Now fix $I\in[0,1]$ in the family with squared distances $a^2+b^2+2Iab$. Require one ordering per list, reproducing every triple **for every finite list of arbitrary positive gains**. Even the joint law itself may depend on the list. This requirement is possible **exactly for $I=0$**.

For $I>0$, one small gain and two equal much larger gains have central probability tending to $\arccos(-I)/\pi>1/2$. First choose a finite ratio giving $z>1/2$. Then choose sufficiently many equal outer sites that $`B_m<z`$. For $I=0$ each station can return its own gain times an independent standard Gaussian. All pair difference variances are $a^2+b^2$ and projection of the corresponding orthogonal point configuration gives all triple probabilities. This proves the claim.

The usual comparison of consistent local distributions with global extensions belongs to [the theory of contextuality](https://arxiv.org/abs/1102.0264). Our observations here are orders and restrictions of orders. Failure of a joint classical list alone does not identify its physical cause.

## 5. The alternatives are experimentally different

Allowing one joint reading per observation and allowing one fresh reading per requested triangle are different rules. With a tree of triangles, each new triangle meeting the previous union in just an edge and bringing one new site, the polarity-symmetric order laws can always be joined. Both laws give each orientation of that edge probability half. Draw the next local order conditional on the already realized edge order, then insert the new site somewhere in its required interval of the existing ranking. This preserves every previous comparison and gives the required marginal. An edge pair alone cannot break the model at the level of these rank distributions. Actual phase traces or assigned raw scores require more.

More generally, around a chosen centre draw an auxiliary graph on the outer sites and join a pair exactly when its triple with the centre is recorded. The sum of the centre probabilities on these edges cannot exceed the largest cut of that graph. Each actual observation partitions the outer scores into those above and below the central score. The complete graph in Section 1 is one case. On an ordinary triangulated sheet the graph of neighbours is often just a cycle. The complete-graph contradiction does not automatically apply to such a sheet.

For the R335 feedback deadlines there is a finite consequence. Add one more large station to a lone small and two large ones. Demand the same law on **all four triples**. With the common ratio in $[1500,1600]$ the centre probability is below $2/3$ through tick 4 and above it from tick 5. This follows from [the endpoint checks](ticks.txt) and monotonicity in the main deadline paper. With three outer stations, $B_3=2/3$. Thus the full four-site record exists exactly through tick 4 for these tables. From tick 5 it cannot exist even with unrestricted communication. One triangle interrogated at a time remains realizable. An isolated Bell pair can imitate the individual three-site experiment through tick 11.

That difference is the next constraint on the programme. A physical proposal needs to say which comparisons refer to the same event, which may be made simultaneously, and what changes when another site is brought in. The all-triples interpretation of a positive coefficient fails. A specified local comparison network remains possible.

## Reproduction

Run **python -B records.py** and **python -B ticks.py** with assertions enabled. Both use the standard library and [rational angle bounds](angles.py). Compare [the saved enumeration](records.txt) and [tick report](ticks.txt). The [Lean file](Order.lean) checks eight supporting statements covering pair counting, the finite bound, sharp odd examples and the strict capacity drop. Use **lake env lean -j3 -DwarningAsError=true** and the absolute path in the same Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e environment as the main study. The Gram argument, probability constructions and scope of the conclusion are on paper. No physical measurements or outside review are claimed.
