# When a finite memory forces visible interference

[Study guide](README.md) · [Energy threshold](Cutoff.md) · [One-copy comparison](pairs.py) · [Two-copy comparison](swap.py) · [Earlier capacities](prefix.py)

A history is a sequence of orthogonal outgoing letters. A charge can label each letter. Suppose a fixed pure preparation has final state $\sum_h |h\rangle v_h$, where the unused vectors $v_h$ include **everything** left unread, including any purifying system. The weight of history $h$ is $`p_h=\|v_h\|^2`$. Calling a variable hidden does not make the space it takes free.

## 1 · A final dimension bound

Work in one charge sector of the unused system, of dimension $d$. Sort the positive $p_i$ in decreasing order. Let $\rho$ be the corresponding block of the emitted density matrix. Its diagonal is $p$ and its nonzero eigenvalues equal those of the frame operator $\sum_i v_i v_i^\dagger$. Within this sector the following quantity vanishes precisely for complete loss of interference in the specified basis,

```math
 C=\mathrm{tr}\,\rho^2-\sum_i p_i^2
   =\sum_{i\ne j}|\rho_{ij}|^2 .
```

If there are at most $d$ histories the smallest $C$ is zero, using mutually orthogonal residual vectors. Otherwise form the following spectrum. At each stage compare the largest remaining weight to the remaining mass divided by the number of remaining dimensions. If it is greater, give it its own dimension and repeat. When none exceeds the average, fill the remaining dimensions equally. If $j$ weights were removed and the remaining average is $t$, the exact minimum of the purity with only this last constraint is

$$
 \sum_{i=1}^j p_i^2+(d-j)t^2 .
$$

To see this, every candidate sorted spectrum has the same sum and its first $l$ entries have sum at least the first $l$ diagonal entries by the variational principle for eigenvalues. These inequalities dominate the proposed spectrum up to $j$. Beyond $j$ use concavity of the cumulative sum of a decreasing sequence between $j$ and $d$. Thus every possible spectrum majorizes the one displayed, giving the lower bound by convexity. Conversely the proposed spectrum padded with zeros majorizes the diagonal by the stopping rule. The finite Schur–Horn theorem gives a positive matrix with this spectrum and diagonal. Its Gram decomposition supplies the vectors. This use of optimal frame spectra is established mathematics. [Massey, Ruiz and Stojanoff](https://arxiv.org/abs/1302.3859)

A simple instance is four equally likely histories and two hidden dimensions. The purity is at least $1/2$, versus $1/4$ for a diagonal state. The difference alone says nothing about the physical mechanism. A separable state can still contain coherence between histories.

## 2 · Charging memory at earlier times

Suppose each letter leaves forever and the pure evolution at each tick is an isometry of the hidden system into a letter and the next hidden system. It can depend on time and remaining charge. There is no fresh uncounted observer. For prefix $u$ let

$$
 y_u=\sum_v |v\rangle v_{uv}
$$

where $v$ ranges over the future letters. At every time and charge the span of these vectors must fit the available hidden dimension. This condition suffices for the proposed final pure state, provided unused input columns can be completed in each outgoing sector. Choose orthonormal bases of those spans. Expanding each basis vector by the next letter produces vectors in the child spans. Thus each expansion gives the required isometry on its occupied input. Complete orthonormal columns on the unused space. This is the charge-resolved version of sequential generation by a finite ancilla. [Schön and colleagues](https://arxiv.org/abs/quant-ph/0501096)

**Exact classical-record criterion.** Given just a probability table, a completely diagonal final history state is possible precisely when at every cut there is room for each distinct positive-probability prefix of the corresponding charge, subject to the same extension condition. Necessity follows by tracing the diagonal state down to that cut. For sufficiency give each active prefix its own orthogonal residual label. Map it to the superposition of its children weighted by the square roots of conditional probabilities. The child sets of different prefixes are disjoint, hence the map preserves inner products. At the end the orthogonal full labels remove every cross term. A law constrained to be identical at every tick may require more memory to count the time.

This reasoning also gives a quantitative bound. Let $C_t$ be the sum of squared off-diagonal magnitudes of the prefix density and $C_T$ that of the final output. Suppose at most $m$ suffixes can continue **both** members of any distinct prefix pair in the same charge sector. For $m>0$,

$$
 C_T\ \ge\ C_t/m.
$$

Each prefix cross entry is a sum of at most $m$ final cross entries with matching suffix. Use Cauchy–Schwarz and note that different ordered prefix pairs use disjoint entries. When $m=0$ every prefix cross entry vanishes. A final capacity large enough to label every full history cannot undo a shortage of earlier memory.

[Proofs and explicit isometries](prefix.py) optimize three examples. The four-tick example has all sixteen binary histories positive and two dimensions in every charge sector. The minimum purity is **0.258**, while the final dimension considered alone allows **0.23995**. Giving just one earlier charge sector a third dimension removes the gap. [Replay](prefix.txt)

## 3 · Two ways to read it

**One copy per trial.** Choose two histories, interfere them with a calibrated phase and count the two signs. The unconditioned mean is twice one quadrature of the off-diagonal entry, assigning zero to other histories. Among $d+1$ positive weights the smallest possible largest magnitude is the unique positive solution

$$
 \sum_i \frac{c}{p_i+c}=1.
$$

If all off-diagonal magnitudes were smaller, the Gram form would be strictly positive by weighted Cauchy–Schwarz, contradicting its rank. The matrix with diagonal $p_i$ and all other entries $-c$ attains the result. For complex amplitudes, exactly $d(d+1)$ scalar quadratures suffice and can be required in the deterministic worst case for this restricted measurement family. [Detailed proof, unequal caps and sampling cost](pairs.py) · [Examples](pairs.txt)

**Two copies in a passive fermion experiment.** Use independent, aligned preparations of the same state on matched modes. Assume the state commutes with particle parity. Mix each corresponding pair of modes with matrix

```math
 \frac{1}{\sqrt2}\begin{pmatrix}1&-i\\1&i\end{pmatrix}.
```

For total count $N$ and count $n_-$ in the second outputs, assign zero to odd totals and $(-1)^{N/2+n_-}$ to even totals. The mean over all trials gives the purity. A swap of occupation strings with counts $r,s$ incurs a fermionic sign $(-1)^{rs}$. The extra phase contributes $\exp(i\pi(r-s)/2)$, canceled together with that sign by the indicated even-total correction. For odd totals the swap expectation vanishes by parity. [Derivation](swap.py) and [tests](swap.txt) include an equal-energy state of one and three particles for which an uncorrected prescription reads zero instead of one. Related two-copy methods appear in [Pichler and colleagues](https://arxiv.org/abs/1302.1187) and [Cornfeld and colleagues](https://arxiv.org/abs/1808.04471).

Estimate $\sum p_i^2$ separately by independent occupation coincidences. A purity difference constrains erased history. It does not by itself reject free-particle mixtures. The [threshold test](Cutoff.md) addresses that stronger question for a selected sector. Neither measurement restores an inaccessible environmental record, and both demand a physical identification of the compared modes.
