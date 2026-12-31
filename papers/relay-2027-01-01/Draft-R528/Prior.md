# What the earlier theorems give us

**Bounded Observer R528 · Literature and an independent proof route**

The question is whether a single population score forces a source label to be readable from **each local programme alone**. There are clear precedents for the ingredients. This targeted search establishes no priority claim.

## One sharp measurement already suffices at the endpoint

[Heinosaari and Tukiainen, Proposition 4](https://arxiv.org/pdf/1412.0419#page=8) require orthogonal programmes for distinct sharp observables on the same apparatus with fixed output interpretation. R528's product branch can have unsharp measurements away from the input actually used. A more direct tool is [Heinosaari, Miyadera and Tukiainen, Proposition 1, Eq. 14](https://arxiv.org/pdf/1610.07319#page=8). The product of the root fidelities of test inputs and programmes is bounded above by the classical overlap of their output distributions.

Here is an exact cross-check when both conditional programmes are separable. Compare any two positive-weight pure components on different branches at full performance. On the product branch two signed settings give opposite certain answers on $|0\rangle$. On the Bell branch the corresponding sharp spin directions differ by length $\sqrt3$. At one of those settings the Bell observable must give the opposite answer on $|0\rangle$ with probability at least $(2-\sqrt3)/4$. Otherwise the signed means would differ by more than $\sqrt3$. Use the eigenstate for that opposite answer as the second test input. Its overlap with $|0\rangle$ is nonzero and the two output distributions have disjoint support. Eq. 14 forces zero programme overlap. The argument applies to every cross pair and hence to the two local supports. For nearly optimal mixed states, small pairwise overlaps alone are inadequate. Two different orthonormal bases can each mix to the same state.

## A stronger route from the chained inequality

[Šupić, Augusiak, Salavrakos and Acín, Eqs. 3–6 and Theorems 3–4](https://arxiv.org/pdf/1511.09220) give the chain setting and exact and robust self-testing results. A short three-setting sum of squares gives an additional check here. **Only the product branch needs separable programmes.** On the Bell branch the additional systems can even share entanglement.

Dilate binary contractions locally to reflections on a common enlarged space, using a fixed fresh ancilla on each side. A contraction $B$ has reflection dilation with block rows $(B,\sqrt{I-B^2})$ and $(\sqrt{I-B^2},-B)$. This preserves every tested correlation. In the signed triangle let $D_{ij}=B_i-B_j$ act on the entire local laboratory. Write $A_{ij}$ for the other side's signed reflection, so the sum is $\sum\langle A_{ij}D_{ij}\rangle$ over three pairs. On a purification $\psi$ of branch one with deficit $d_1$,

```math
\sum_{i<j}\|(D_{ij}-\sqrt3 A_{ij})\psi\|^2+
\|(\sum_i B_i)\psi\|^2=2\sqrt3\,d_1 .
```

Expand using $\sum D_{ij}^2=9I-(\sum B_i)^2$. For $`\sqrt3<k<2`$ put $`P_{ij}=1_{\{|D_{ij}|\ge k\}}`$ and $Q=\sum P_{ij}$. Opposite sides commute, so $`\langle Q\rangle_1\le 2\sqrt3\,d_1/(k-\sqrt3)^2`$. To test the programme alone, supply a fresh zero signal. On branch one this simulated local state is dominated in operator order by twice the true local state, since the pure Bell signal factors and its local marginal is $I/2$. The expectation bound therefore doubles.

Predict Bell on $`L=1_{\{Q\le\tau\}}`$ for $\tau>0$. The false product probability is at most $`4\sqrt3\,d_1/[\tau(k-\sqrt3)^2]`$. On any pure product component of deficit $d_0$, some pair has absolute mean at least $2-d_0/2$, hence rejection probability for that pair at most $d_0/[2(2-k)]$. Since $`\|LP_{ij}\|^2\le\tau`$, the false Bell probability is at most $2\tau+d_0/(2-k)$. Average with the source weights. This works on either side. An extra Bell pair available on **both** branches still invalidates the inference.

The threshold $k$ is dispensable. Set $g=2-\sqrt3$, $`C_{ij}=(|D_{ij}|-\sqrt3 I)_+/g`$ and $Q=\sum C_{ij}^2$. Here the positive part clips negative eigenvalues to zero. Each $C$ is a positive contraction. For the chosen product pair, $`\|(I-C)v\|^2\le\langle I-C\rangle_v\le d_0/(2g)`$ and $`\|LC\|^2\le\tau`$. On the Bell branch $g^2 C_{ij}^2\le(D_{ij}-\sqrt3 A_{ij})^2$ by commutation. The same error estimates now hold with both $2-k$ and $k-\sqrt3$ replaced by $g$.

## What is being witnessed

[Buscemi, Definition 4](https://arxiv.org/pdf/1106.6095#page=3) allows quantum questions in nonlocal games. Here the questions are classical and independent. The programmes can depend on the hidden preparation. [Tavakoli and colleagues](https://arxiv.org/abs/1909.05656) use preparation guessing probability to constrain communication and infer information from correlations. Here the target is a designated subsystem of each receiver, requiring trusted source and access assumptions.

[Horodecki, Korbicz and Horodecki, Theorem 1](https://arxiv.org/pdf/1312.6588#page=2) distinguish readable records from the additional conditional independence needed for the product form of spectrum broadcasting. At the endpoint each local support projection can read the bit without disturbing the conditional joint state. Other correlations can remain. [Brandão, Piani and Horodecki, Section I C](https://arxiv.org/pdf/1310.8640#page=6) explain why generic access to a common observable need not yield readable outcomes. Here the source bit is assumed and performance constrains access. The argument supplies no dynamics by which nature creates the bit or distributes it.
