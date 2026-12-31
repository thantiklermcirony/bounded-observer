# How many temperatures expose a hidden multiplicity?

**Daniel John Murray · Bounded Observer R459 · Written theorem for review**

[The single-temperature price](Price.md) · [Measurement](Test.md) · [Calculation](heat.py) · [Output](heat.txt)

A coupling with several different configurations at one reading can imitate a single configuration by choosing their probabilities. Varying the preparation temperature ties those choices together. The resulting restriction is stronger than a test for a single known launch.

## Physical assumptions

Use $H=Z\otimes A+I\otimes H_E$ with $[H_E,A]=0$. Each fresh experiment starts with the hidden Gibbs state of the **same isolated** $H_E$ at positive inverse temperature $\beta$. The probe can be coupled after preparation. Use fixed Hamiltonians and the same set of distinct inverse temperatures for the two candidates, up to a constant conversion absorbed in energy units. Reading intervals and preparations remain supplied resources. Equilibrium of an unknown interacting whole would not by itself imply these conditions.

Let $A$ be a scalar plus a sum of nonzero qubit fields on the active sites, acting as identity on an additional factor of dimension $g$. This factor may interact through $H_E$. Call it the spectator for this **probe**, even when it affects equilibrium. Write $c_j$ for the number of active sign configurations giving the distinct eigenvalue at level $j$. The lowest level has $c_0=1$. The total dimension at $j$ is $g c_j$.

Commutation splits $H_E$ into blocks on these eigenspaces. With the block energies repeated by multiplicity,
$$
 Z_j(\beta)=\sum_{a=1}^{g c_j}e^{-\beta E_{ja}},\qquad
 \frac{P_\beta(j)}{P_\beta(0)}=\frac{Z_j(\beta)}{Z_0(\beta)}.
$$
The ratio removes the unobserved global partition function. No diagonality of the hidden motion within a block is required. There is no need for equally spaced levels in this argument.


![Endpoint probability at three temperatures](Heat.svg)

## The finite temperature bound

**Theorem.** Take two such finite models A and B with the same distinct probe levels. If their active multiplicities differ at even one level $j$, the complete laws can agree at no more than
$$
 v = g_Ag_B\min(c_{Aj},c_{Bj})
$$
distinct positive inverse temperatures. One can minimize this bound over the levels of disagreement. Distinct supports are distinguishable at a single temperature by faithfulness. Equal multiplicities need not imply equal dynamics.

**Proof.** Cross multiply the two ratios to the lowest level. Each product is a sum of exponentials with unit weights, with exponents given by pairwise sums of block energies. Exponentiate their negatives in fixed energy units. Agreement requires
$$
 \sum_{i=1}^u a_i^\beta=\sum_{i=1}^v b_i^\beta,\qquad
 a_i,b_i>0,\quad u>v,
$$
after exchanging the lists if needed. Repetitions are retained. Define
$`D(t)=\#\{a_i>t\}-\#\{b_i>t\}`$. It starts positive and finishes at zero. Ignoring zero intervals, each negative run followed by a positive one requires at least two upward unit steps from its negative value to the following positive value. A final negative run requires one to reach zero. These charges cover every sign change, using disjoint upward steps. Only the $v$ entries in the second list can supply those steps, including when jumps coincide.

For $\beta>0$ the difference of the power sums is $`\beta\int_0^\infty t^{\beta-1} D(t)\,dt`$. Suppose there are $s$ sign changes and at least $s+1$ distinct positive roots. A nonzero linear combination of the corresponding $s+1$ powers $t^{\beta-1}$ can vanish at one separator for each change, by solving $s$ homogeneous equations. This combination has at most $s$ positive zeros counting multiplicity. Divide by the smallest power and differentiate, then induct on the number of nonzero terms using Rolle's theorem. Therefore every prescribed zero is simple and there are no others. Choose its overall sign to match $D$. The integral of their product is strictly positive, contradicting the root conditions. The argument includes $s=0$. This proves the bound.

The underlying sign rule is classical. See [Jameson, Theorem 4.7](https://doi.org/10.1017/S0025557200179628) on the Laguerre rule for exponential sums and [Bhaskar and Song, Theorem 4](https://arxiv.org/pdf/1309.5056#page=9) on the Laplace transform version. The step here is to translate the number of terms into a constraint on the physically hidden multiplicities.

For equally spaced inverse temperatures $\beta,2\beta,\ldots,(v+1)\beta$ there is a second proof. Newton's identities give identical elementary symmetric sums through order $v+1$ for the two powered lists. The last sum vanishes in the shorter list and is strictly positive in the longer one. For unrestricted positive lists the bound $v$ is sharp. Start with $v$ distinct positive entries and append $u-v$ tiny entries. Adjust the first $v$ entries to maintain moments 1 through $v$ by the implicit function theorem. The Jacobian at zero added entries is a Vandermonde matrix with nonzero row factors. Physical blocks can impose extra restrictions on the lists.

## Recovering the probe weights

Compare a binary grid of $2^m$ distinct readings, one configuration per level and no spectator, to any larger active representation of that grid with $g\le G$. Some level must repeat, so **any $G+1$ distinct positive inverse temperatures suffice** for exact discrimination. Independent spectator factors whose partition function cancels may be dropped. This does not identify inactive spins.

With $g=1$ the endpoint consists of just one energy. At temperatures indexed by $\beta$ and $2\beta$ one can measure
$$
 \frac{P_{2\beta}(j)/P_{2\beta}(0)}{[P_\beta(j)/P_\beta(0)]^2}
 =\sum_{\alpha\in j}\pi_{\alpha|j}^2,\qquad
 \pi_{\alpha|j}=e^{-\beta E_{j\alpha}}/Z_j(\beta).
$$
This conditional purity equals one precisely for a single configuration. The index $\alpha$ labels a block energy eigenvector, even if it is a superposition of configurations.

More is possible with exact data and no spectator. At successive multiples $k\beta$ the level ratio is the $`k`$th power sum of $e^{-\beta(E_{j\alpha}-E_0)}$. Compute $e_0=1$ and $n e_n=\sum_{k=1}^n(-1)^{k-1}e_{n-k}p_k$ from these power sums $p_k$. The first zero occurs at $n=c_j+1$. This is an exact stopping rule per level, with no prior count required.

Now the number of active sites is $\log_2\sum_j c_j$. Shift the known levels by their minimum. The multiset of offsets with these multiplicities is precisely the multiset of subset sums of the positive flip sizes. Its least positive member is the smallest flip. Remove one such factor by repeatedly taking the least remaining entry $r$, retaining it in a new list and deleting the pair $r,r+\mathrm{flip}$ from the old one. Indeed, the least remaining entry has to be in the unshifted copy. The deletion preserves the two-copy decomposition until exhaustion. Recurse on the new list down to the singleton zero. This recovers all field magnitudes as half the flip sizes, up to permutation. It does not recover their axes or a spatial embedding. Testing equality to zero here requires exact probabilities.

## Sharp physical examples for one and two spectator states

All examples have pair interactions only and the grid $(-3,-1,1,3)$. In the reference system $A=Z_1+2Z_2$ and $H_E=0$, so every bin has probability $1/4$ at every temperature. The rivals both use $A=Z_1+Z_2+Z_3$.

* With no spectator let $`H_E=-(\log 3)/4\sum_{i<j}Z_iZ_j`$. Each interior configuration has one third the weight of an endpoint at $\beta=1$, exactly compensating for the three configurations there. This attains the [sharp correlation cost](Price.md). At $\beta=2$ each endpoint has probability $3/8$ and each interior level $1/8$.
* With a spectator qubit $X$ (its sign observable here), choose

```math
 H_E=-J\sum_{1\le i<j\le3}Z_iZ_j-\tfrac12(\log u)X(2Z_3-Z_1-Z_2).
```

Take a root $x\in(4,5)$ of $x^4-4x^3-4x^2+8x-8=0$, which exists by opposite endpoint signs. Set $u+u^{-1}=x$ with $u>1$, $S=x^2+2x-2$, $T=x^4-2x^2-2$ and $s=2/S=e^{-4J}$.

After removing the common endpoint energy, each endpoint has two unit weights. Each interior bin has the six weights
$$
 b=s(u^2,u^{-2},u,u,u^{-1},u^{-1})
$$
at $\beta=1$, obtained by flipping one sign away from an aligned triple and resolving $X$. At general $\beta$ its total is $W(\beta)=\sum_i b_i^\beta$. The polynomial says $2T=S^2$. Thus $W(1)=sS=2$ and $W(2)=s^2T=2$. But
$$
 W(3)-2=\sum_i b_i(b_i-1)^2>0 .
$$
The weights are positive and not all one. These are the only two matches, also apparent from strict convexity of $W$. The [Lean checks](Price.lean) cover the polynomial identity, the two normalized moments and the strict third-moment comparison given their premises.

| Inverse temperature | Reference, either endpoint | Three active | Three active plus spectator |
|---|---:|---:|---:|
| 1 | 0.500000 | 0.500000 | 0.500000 |
| 2 | 0.500000 | 0.750000 | 0.500000 |
| 3 | 0.500000 | 0.900000 | 0.445409 |

In this table “either endpoint” is the **total** probability of the two exterior levels. The matches include all probe-only adaptive strategies at that preparation. Conditional on a level the probe feels the same generator, while the hidden evolution stays in that block. No sequence of visible operations can distinguish the hidden configurations within it. The [independent enumeration](heat.txt) gives a simpler alternative at $\beta=3$. Prepare the probe along positive $X$ on the visible qubit, wait $\pi/6$ and read that Pauli observable. The probability of plus is about 0.415943 with the spectator versus 0.375 for the reference.

These examples establish sharpness for $G=1$ and $G=2$ against the reference. They do not establish the least number of temperatures for all larger spectator dimensions with pairwise interactions.

## How much energy can hide the difference?

A local estimate can eliminate any need to know spectator size. Write $H_E=\sum_T h_T$ with Hermitian terms supported on site sets $T$ and spectral widths $d_T$. Relative to the lowest active sign string let $F$ denote the set of flipped active sites. For a level $j$ put

```math
 L_j=\max_{F:\,\mathrm{level}(F)=j}\ \sum_{T:T\cap F\ne\varnothing}d_T.
```

Then
$$
 \left|\log(P_\beta(j)/P_\beta(0))-\log c_j\right|\le\beta L_j .
$$

**Proof.** Average each term under conjugation by $\exp(itA)$ over arbitrarily long times. In finite dimension the limit removes matrix elements between unequal local energies. It preserves support because $A$ is a sum of single-site terms, leaves the total Hamiltonian fixed by commutation, and keeps each term between its original scalar spectral bounds. The lowest local active sign string is the unique active minimizer, so it is a reducing sector, including all local spectator degrees of freedom. Compress the averaged term to that sector and extend its spectator operator by identity on active sites. The difference vanishes on the minimizing sector and lies between $\pm d_T$ times the complementary projector, by the two scalar spectral bounds. Sum these inequalities. The projectors are diagonal in the active signs, so on level $j$ the summed remainder lies between $\pm L_j I$. The extended compressions sum to $c_j$ copies of the endpoint spectator Hamiltonian there. Ordered eigenvalues differ by at most $L_j$ by the variational principle. Sum the exponentials of their negatives times $\beta$ to obtain the claim. This uses no operator monotonicity of the exponential.

Thus one temperature separates models if $\beta(L_{Aj}+L_{Bj})<|\log(c_{Aj}/c_{Bj})|$. Terms acting solely on spectators cost zero here. The first three-spin example saturates the log bound at an interior level. Two pair terms touch a flipped site and each width is $(\log 3)/2$.

See [finite accuracy and a failure without an energy scale](Accuracy.md). The count of exact matches alone supplies no uniform statistical margin.
