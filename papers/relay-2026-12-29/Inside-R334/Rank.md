# When distinguishable prefixes require separate dimensions

**R334 · Finite-dimensional lemma**

[Lean source](Rank.lean) · [Axiom log](Rank-log.txt) · [Guide](README.md)

A prefix is the part of a trial already performed. Suppose $m$ prefixes leave states in the same complex vector space of dimension $d$. Give each prefix a matching query. If the matching response in every column exceeds the sum of all mismatched responses **in amplitude**, then $d\ge m$.

## One vector per prefix

For linear functionals $\ell_i$ and vectors $v_j$, put $B_{ij}=\ell_i(v_j)$. A common basis factors $B$ into an $m\times d$ matrix times a $d\times m$ matrix. Thus its rank is at most $d$. Strict column dominance

$$
\sum_{i\ne j}|B_{ij}|<|B_{jj}|
$$

makes $B$ invertible by Gershgorin's theorem. These are `rank_bound`, `full_rank` and `prefix_bound`. Vector-valued linear queries $L_i$ also work. For each row take a linear functional of norm at most one that preserves the norm of its selected diagonal output. This can only decrease the other magnitudes in that row (`detector_bound`).

## Finite mixtures

For prefix $j$ allow a finite collection $v_{jt}$ with nonnegative weights $w_{jt}$. Fix the column and write $`a_{it}=\|L_i v_{jt}\|`$. Dominance in weighted mean amplitudes gives a positive-weight component with the same strict inequality (`mean_bound`). If the available measurements are mean squares, set

$$
P_{ij}=\sum_t w_{jt}a_{it}^2,\qquad r_i=\sqrt{P_{ij}}.
$$

Assume $`\sum_{i\ne j}r_i<r_j`$. Weighted Cauchy–Schwarz gives

```math
\sum_t w_{jt}a_{jt}\sum_{i\ne j}a_{it}
\le r_j\sum_{i\ne j}r_i
<r_j^2=\sum_t w_{jt}a_{jt}^2.
```

Select a component with positive $w_{jt}a_{jt}$ and strict amplitude dominance. Do this once per prefix, **using that same component for all queries**. The preceding rank proof applies to these selected vectors (`square_bound`). The proof never assigns a rank bound directly to the matrix of square roots. `scaled_square_bound` also allows fixed nonnegative row multipliers $c_i$ if $`\sum_{i\ne j}c_i\sqrt{P_{ij}}<c_j\sqrt{P_{jj}}`$ holds for every column.

## Why the square roots matter

As a written check, take three real unit vectors separated by $120^\circ$ in a plane and use their inner products as the three queries. Each matching probability is one and both mismatches are $1/4$. The sum of the wrong probabilities is only $1/2$, yet the space has dimension two. The wrong amplitudes sum to one, exactly the boundary excluded by strict dominance.

The ten Lean results cover the algebra and finite selection. A physical application must supply the common state space, linear queries, mixture representation and response inequalities. Each query can be a separate experiment. Probability normalization and experimental error bounds lie outside this lemma.

The check used Lean 4.37.0-rc2 and Mathlib commit `6ab08a033f29692d52a38863426c26b85ddbd89e`. Run the command below in that environment, replacing the path with this source's full path.

```text
lake env lean -j3 -DwarningAsError=true /absolute/path/to/Rank.lean
```
