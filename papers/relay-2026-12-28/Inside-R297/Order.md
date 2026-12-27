# Can the light remember which piece left first?

Daniel John Murray · Bounded Observer · R297 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](order.py) · [Output](order.txt)

Two distinguishable pieces of weights $a\ne b$ leave a body. One history sends $a$ first, the other $b$. They take the same total weight. Even a rule fixing **every count probability** can leave opposite interference signals possible. A two-copy comparison tells us when the two orders reach overlapping states of the body.

In a specified stirring experiment, the conditional mean sign of that comparison is exactly $1/d$, where $d$ counts the remaining states available to both orders. This is an ensemble prediction. Stirring both paths together or redrawing the body between copies changes the answer.

## 1. What the exterior can compare

Write $x=ab$ and $y=ba$ for orthogonal radiation words in a common experiment. Each step conserves weight, the radiation leaves permanently and later steps act only on the remaining body. The two words must both be available. For binary slots offering weights $a,b,a$, for instance, one can compare $110$ with $011$, including the silent steps. A schedule offering only $a$ then $b$ gives no such pair. Comparing two separately programmed devices would require an additional coherent control.

Start with a $k$-dimensional input space at one weight. The complete evolution restricted to that space has the form

$$
 |\psi\rangle\longmapsto |x\rangle X\psi+|y\rangle Y\psi
                  +\text{terms on other words}.
$$

The maps $X,Y$ land in the same $d$-dimensional residual sector. Count **all** unread records there, including any purification except a reference explicitly kept outside. Other words can have other residual sectors. For two successive emissions one has $X=B_{b|a}A_a$ and $Y=B_{a|b}A_b$. Different total weights would place the residual vectors in orthogonal sectors and erase the cross term automatically.

Assume the exterior can store the words and interfere them with calibrated relative phase within their common energy sector. Orthogonal time bins, collection of both pieces, absence of further superselection and the required joint gates are substantive resources. Merely detecting the two energies separately is insufficient.

Put $P=X^\dagger X$, $Q=Y^\dagger Y$ and $C=X^\dagger Y$. The counts on input $\rho$ are $\mathrm{Tr}(\rho P),\mathrm{Tr}(\rho Q)$. Measuring the two signs of

$$
 e^{-i\phi}|x\rangle\langle y|+e^{i\phi}|y\rangle\langle x|
$$

and scoring zero otherwise gives mean $2\mathrm{Re}(e^{-i\phi}\mathrm{Tr}(\rho C))$. Two phases give both quadratures. With spanning preparations this determines $C$ along with $P,Q$. A change of residual basis cancels. A change of radiation phase convention rotates $C$ by a scalar phase.

Exactly the following constraints apply to the two selected outputs of an unrestricted isometry with room for the unused probability,

```math
 P+Q\le I,\qquad
 G=\begin{pmatrix}P&C\\ C^\dagger&Q\end{pmatrix}\ge0,\qquad
 \mathrm{rank}\,G\le d .
```

Indeed $G$ is the Gram matrix of the columns of $[X\ Y]$. Conversely factor it in $d$ rows, then place $\sqrt{I-P-Q}$ on a distinct blank outcome with a sufficiently large residual space. Two factors for the same $G$ differ by a common residual unitary, since the identification of their columns preserves all inner products. Thus $`\mathrm{rank}\,G`$ is the least **final** dimension for these two blocks. Intermediate capacities and a prescribed microscopic interaction can restrict realizability further.

For a single pure input, every complex overlap of modulus at most $\sqrt{pq}$ is possible at fixed positive counts $p,q$ when $d\ge2$. Use two vectors of the given lengths and choose their angle and phase. At $d=1$ only the boundary circle is possible. The phase can reverse the signal even there. Equal path probabilities alone cannot establish equality of path amplitudes.

## 2. One measurement on two starts

For $k>1$, suppose the observer can prepare each input maximally entangled with a retained, degenerate reference, $k^{-1/2}\sum_i |i\rangle_R|i\rangle$. Use two independent starts of the **same** device in the same configuration. For $k=1$ no reference is needed. Measure

$$
 H=(|xy\rangle\langle yx|+|yx\rangle\langle xy|)\otimes S_R ,
$$

where $S_R$ swaps the two external references. This is a joint logical measurement on the collected words and references. It acts trivially on both remaining bodies. Its outcomes are $+1,-1,0$. The projector $H^2$ identifies a hit, one copy of each order, without identifying which copy had which order. Count zeros too.

Let $`p=\mathrm{Tr}\,P/k`$, $`q=\mathrm{Tr}\,Q/k`$ and assume $pq>0$. Then

$$
 \Pr(\text{hit})=2pq,\qquad
 \mathbb E H=\frac{2}{k^2}\mathrm{Tr}(C^\dagger C),\qquad
 R=\mathbb E[H\mid\text{hit}]=\mathrm{Tr}(\sigma\tau),
$$

```math
 \sigma=\frac{XX^\dagger}{\mathrm{Tr}\,P},\qquad
 \tau=\frac{YY^\dagger}{\mathrm{Tr}\,Q}.
```

For the cross term, swapping references pairs column $i$ of $X$ with column $j$ of $Y$ in one body and the conjugate pairing in the other. Summing gives $\sum_{ij}|C_{ij}|^2/k^2$ in each direction. Cyclicity of trace gives the residual overlap. In particular $R=0$ exactly for orthogonal residual ranges. The sign is insensitive to a fixed relative path phase. The single-copy experiment is needed to resolve that phase.

Without the references, two starts on the same mixed input $I/k$ give $`|\mathrm{Tr}\, C|^2/(\mathrm{Tr}\,P\mathrm{Tr}\,Q)`$ in place of $R$. The distinction can be complete.

### Sharp bounds from the counts on the input space

Let $s_i,t_i$ be the decreasing positive spectra of $`P/\mathrm{Tr}\,P`$ and $`Q/\mathrm{Tr}\,Q`$, each padded to $d$ with zeros. These are the spectra of $\sigma,\tau$. Then

$$
 \sum_{i=1}^d s_i t_{d+1-i}\ \le\ R\ \le\ \sum_{i=1}^d s_i t_i .
$$

In their two eigenbases $R=\sum_{ij}s_i t_j D_{ij}$ with $D_{ij}$ the squared basis overlaps. They sum to one along each row and column. The first $l$ entries of $Dt$ therefore sum to a weighted selection of $l$ entries of $t$, with individual weights between zero and one. This is bounded by the sums of the smallest and largest $l$ entries. Sum these prefix inequalities with coefficients $s_l-s_{l+1}$, setting $s_{d+1}=0$.

Both endpoints are attained by matching the eigenvectors in opposite or identical order. Every intermediate value follows by continuously rotating one residual basis into the other. In a two-step emitter with distinct intermediate weights this can be done by left multiplying the final $a$-emission block on the $b$-first route by a unitary. The step remains isometric and all count effects through that step are unchanged. This freedom need not survive extra restrictions on the interactions or additional later measurements.

In particular $P=pI,Q=qI$ require $d\ge k$ and give

$$
 \frac{\max(0,2k-d)}{k^2}\le R\le \frac1k .
$$

A shrinking residual sector with $`d<k`$ cannot give even one positive, input-independent scalar count effect on the whole code. An average count over a stirred ensemble does not impose this scalar property on a fixed member.

## 3. Counterexamples with a single repeated step

Use weights $3,2,1,0$ with two levels each. At weight three emit one or two with maps $I/\sqrt2$ into the corresponding remaining sectors. At weight two emit two with map $I$. At weight one emit one with map $U$. At zero emit vacuum and leave the body fixed. These four rules form one isometry on a fresh blank letter. Different initial weights have orthogonal total-weight outputs. Complete the columns in each sector to a conserving unitary. Apply it twice.

Here $X=I/\sqrt2,Y=U/\sqrt2$. The two words have probabilities $1/2$ for every input. The following entries use the uniform input and the one-copy phase $\phi=0$.

| Relative map $U$ | One-copy mean | Pair sign with reference on a hit | Pair sign without reference on a hit |
| --- | --- | --- | --- |
| $I$ | 1 | 1/2 | 1 |
| $-I$ | −1 | 1/2 | 1 |
| $\mathrm{diag}(1,-1)$ | 0 | 1/2 | 0 |
| Orthogonal embeddings into four final levels | 0 | 0 | 0 |

The last row replaces the two final maps by isometric embeddings with disjoint ranges. Without the reference the last two devices have identical full radiation states on the uniform input. In the third the lost fringe is a cancellation between two inputs. In the fourth the body itself retains a perfect order record.

## 4. What stirring actually predicts

Hold the body configuration fixed within a pair of starts. Across pairs allow an independent final rotation $Y\mapsto UY$ with the property

```math
 \mathbb E_U(UTU^\dagger)=\frac{\mathrm{Tr}\,T}{d}I
```

for every residual matrix $T$. Independent fair coordinate signs followed by a uniform permutation suffice. The signs kill off-diagonal entries and the permutation averages the diagonal. A uniform unitary rotation also has the property by invariance under these same operations.

Conditional on any fixed earlier maps and count effects, $\Pr(\text{hit})$ is unchanged and the mean signed score becomes $2pq/d$. Hence

$$
 \mathbb E[H\mid\text{hit}]=1/d
$$

even after mixing different count rates at the same $d$, provided there are hits and the rotation condition holds given those rates and the other path. This is a statement about the ratio of pooled expectations. For independent fresh configurations per pair the conditional plus probability is $(1+1/d)/2$. Rare hits can cost many starts.

This applies in particular to an ensemble of independently uniform isometries at the two distinct intermediate weights. Multiplying just one daughter block on the left by $U$ is a unitary change of outgoing coordinates at its step. It preserves the ensemble law, so the same averaging can be inserted without changing predictions. Reusing a step earlier on the same history can break that argument. Running one fixed draw many times estimates its own $R$, which can lie anywhere in the sharp interval.

Three changes are decisive.

- Applying the same final rotation to both paths preserves $C$ exactly. Thorough stirring after the paths meet cannot change the fringe.
- Drawing independent zero-mean rotations on the two starts replaces the cross term by a product of means and gives zero. If random settings are unobserved within a single physical device, the degrees of freedom keeping their records must also be counted before making a dimension inference.
- If additional conserved labels split the residual space into blocks $\Pi_j$ of dimensions $d_j$, independent signed permutations within blocks give instead $\sum_j\mathrm{Tr}(\Pi_j\sigma)\mathrm{Tr}(\Pi_j\tau)/d_j$. Independent block signs remove cross terms. Equal **total** weight does not remove these other records.

The [finite replay](order.py) uses a shrinking body with $5,4,4,3$ states in the four weight sectors and a two-level input subspace. An idle outcome is allowed. For the specified draw the hit probability is about $0.02915$ and the conditional mean is $0.44977$. The same count effects allow values from $0.03213$ to $0.69295$. Enumerating all 48 signed permutations on the three remaining levels gives $1/3$ with the rotation held for both starts, zero under independent redraws and the original $0.44977$ under common rotation of both paths.

## Scope

Earlier work on exchange (R267) specifies the need for coherent control within a conserved sector. The history bounds (R280) already use residual Gram matrices, capacity and two-copy comparisons. Here the selected order pair, a retained input reference and the timing of stirring distinguish three ways the same counts can arise. The calculation uses ordinary finite quantum mechanics. It does not derive the emission weights, supply the physical interferometer, establish which ensemble describes a gravitating body or claim priority for interference and swap tests.
