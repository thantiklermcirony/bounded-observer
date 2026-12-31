# Extracting a common record from incompatible measurements

**R531 · A quantitative finite quantum argument on paper**  
[Experiment](Inside.md) · [Exact argument](Quantum.md) · [Numerical checks](extract.py)

Assume the specified star instrument, uniform splitting among three roles and three separated finite tensor factors with local binary measurements. A trial has one joint preparation. It may be mixed and entangled. The readers need no simultaneous answer tables, external word or prior independence from the verifier. The readouts we construct are alternatives to playing the test on that preparation. Implementation may require coherent access to the devices.

## Claim

There are local isometries $W_j$ writing one word register each. After applying them let $\Pi$ test that all three registers agree on some $x$ and that the instrument projects onto $\psi_x$ from [Inside.md](Inside.md). This is a sum of orthogonal projections indexed by common output $x$. For loss $\ell$ and $n\ge1$,

```math
1-\langle\Pi\rangle\le
\min\left(1,\ [2\sqrt{n(n-1)}+2+1/\sqrt2]^2
\,\frac{24n\,\ell}{\min(\tau,1-\tau)}\right).
```

At zero loss there is a common locally readable word. Coherent superpositions of different common words are allowed. At $n=16,\tau=1/2$ this conservative bound requires loss below roughly one in a million to give a useful guarantee. No trial or sharpness claim is implied.

## 1. Convert loss to vector errors

Purify with an untouched spectator. Replace each Hermitian sign contraction $A$ by the reflection on two copies with blocks $A,\sqrt{I-A^2},\sqrt{I-A^2},-A$ in row order and embed in the first copy. This uses the same enlarged local space for all settings. A single query per site has identical statistics. Any extracted POVM pulls back by the embedding.

Write the normalized state as $\Psi=|0\rangle v+\sum_i |i\rangle w_i/\sqrt n$. Vectors on the right include readers and spectator. Let $S$ be the product of the three anchor reflections. Replace role $j$'s anchor by setting $i$ to form the reflection $M_{ji}$. The unitary $P_{ji}=M_{ji}S$ acts only on group $j$. Put

```math
r_{ji}=\|M_{ji}v-w_i\|,\quad
d_{ji}=\|P_{ji}v-w_i\|,\quad
d'_{ji}=\|P_{ji}w_i-v\|.
```

Write $p$ for loss conditional on the anchor and $l$ for loss conditional on a unit trial, so $\ell=\tau p+(1-\tau)l$. The negative anchor projector is $(I-S)/2$. For a unit sign $y$ the conditional vector before the reader projection, omitting role and coin factors, is $(v+yw_i)/\sqrt{2n}$. Apply $(I-yM_{ji})/2$ and sum both squared norms to obtain $r_{ji}^2/(2n)$. Hence

```math
\|(S-I)v\|^2+\frac1n\sum_i\|(S-I)w_i\|^2=4p,
\qquad \sum_{ji}r_{ji}^2=6nl.
```

Since $M_{ji}$ is an involution, $`d_{ji}\le r_{ji}+\|(S-I)v\|`$ and $`d'_{ji}\le r_{ji}+\|(S-I)w_i\|`$. Squaring and summing gives $`E:=\sum_{ji}(d_{ji}^2+(d'_{ji})^2)\le24n(l+p)`$.

## 2. Transfer a sequence across the three readers

At reader $j$ coherently append one sign at a time in order $i=1,\ldots,n$ by the isometry

```math
B_{ji}a=\sum_{b=\pm1}|b\rangle\,(I+bP_{ji})a/2.
```

Unitarity gives norm preservation, even if $P_{ji}$ is not Hermitian. Let $Z_{ji}$ multiply the new output by its sign. Direct expansion gives

```math
\|B_{ji}w_i-Z_{ji}B_{ji}v\|^2=(d_{ji}^2+(d'_{ji})^2)/2 .
```

Choose the remaining groups $k,m$ cyclically after $j$. Write $F$ for the prefix of reader $j$ up to but excluding $i$, and $G$ for the **reversed** prefix performed at $k$, labeling the new registers by the same indices. Then

```math
\|(F-G)v\|\le L_{ji}:=\sum_{a<i}(d_{ja}+d_{ka})/\sqrt2 .
```

For one index the norm of the difference is $`\|(P_{ja}-P_{ka})v\|/\sqrt2`$. For a sequence transfer the first operation to $k$ at this cost. Commute it past all remaining operations at $j$ because the groups and output registers are disjoint. Transfer the next operation on the original $v$ and repeat. The resulting order at $k$ is reversed. Previously moved isometries preserve each norm. No same-site commutation is assumed.

On $w_i$, replace $w_i$ by $P_{mi}v$ on both sides. The third group commutes with both prefixes, so $`\|(F-G)w_i\|\le L_{ji}+2d_{mi}`$. Now replace $F$ by $G$ on both vectors in the one-index comparison. The latter prefix commutes past $B_{ji}$ and can be removed from the norm. Subsequent isometries at $j$ and all the other readers preserve that norm and commute with $Z_{ji}$. With $W=W_1W_2W_3$ the full extraction, we get

```math
\|W w_i-Z_{ji}W v\|\le C_{ji}:=
2L_{ji}+2d_{mi}+\sqrt{(d_{ji}^2+(d'_{ji})^2)/2}.
```

This step uses two distinct remote readers. A single remote reader could not both receive the prefix and independently carry $P_{mi}$.

## 3. Turn vector agreement into a readable word

Let $\Pi_j$ project onto the target instrument state for the word in register $j$, controlled by that register. A vector in its range is

$$
|0\rangle Wv+\frac1{\sqrt n}\sum_i |i\rangle Z_{ji}Wv .
$$

Therefore $`\|(I-\Pi_j)W\Psi\|^2\le\sum_i C_{ji}^2/n`$. In a block of three equal words, $\sum_j(I-\Pi_j)=3(I-\Pi)$. In any unequal block pick two different words. Their state overlap is $`1-\mathrm{dist}_{H}(x,y)/n\le1-1/n`$ and is nonnegative. The sum of their rank-one projectors has norm at most $2-1/n$ by the two-vector Gram matrix. Hence $I-\Pi\le n\sum_j(I-\Pi_j)$ even though these projectors need not commute.

Finally the strictly lower triangular matrix of ones has operator norm at most its Frobenius norm $\sqrt{n(n-1)/2}$. The array $`(d_{ka})_{ja}`$ is a permutation of $`(d_{ja})_{ja}`$. The triangle inequality on arrays gives

```math
\|C\|_2\le(2\sqrt{n(n-1)}+2+1/\sqrt2)\sqrt E .
```

Combine this with $1-\langle\Pi\rangle\le\sum_{ji} C_{ji}^2$ and $l+p\le\ell/\min(\tau,1-\tau)$. This proves the claim. The construction certifies a possible common readout. It does not establish that actual readers perform it, that every original response is close in operator norm to a classical table, or that the label represents a fresh event.
