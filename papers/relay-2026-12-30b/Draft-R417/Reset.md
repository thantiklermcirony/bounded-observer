# Can one reset work for every hidden history?

**Daniel John Murray · The Bounded Observer · R417 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Returning the battery](Machine.md) · [Formal test](Reset.lean) · [Lean report](Reset-log.txt) · [Examples](reset.py) · [Output](reset.txt)

A reset button may know the visible reading while having no access to the noise or the phase that produced it. If the instrument started in an unknown state, can the same button restore it in every case?

## 1. The exact criterion

In a finite space of dimension $N$, let $E$ be a nonzero projection of rank $m$ onto all admissible launch states. Fix the visible transcript. Let $K_r$ be each possible hidden branch map before reset, with its probability amplitude retained. Ask for a common isometry on the reachable subspace sending
$$
 K_r x\longmapsto x\otimes u_r,\qquad Ex=x .
$$
This preserves coherence even with another system. The archive vectors $u_r$ may be unnormalized, overlapping or zero. The operation can depend on the visible transcript. It cannot vary with $r$.

**Criterion.** Such a reset exists precisely when
$$
 E K_r^\dagger K_s E=c_{rs}E\quad\text{for every pair},\qquad
 c_{rs}=\mathrm{Tr}(E K_r^\dagger K_s E)/m .
$$
This is the [Knill–Laflamme condition, Theorem 3.2](https://arxiv.org/pdf/quant-ph/9604034#page=13) applied within a visible transcript. Necessity follows by comparing inner products. Conversely $c$ is the Gram matrix of the vectors $K_rx_0$ for any one unit launch $x_0$. Choose vectors realizing this Gram matrix. The displayed rule preserves inner products of all finite linear combinations, so it is well defined and isometric. Extend orthonormal bases to obtain a unitary with enough prepared space. If charge is conserved, the extension must be made in compatible sectors. No unrestricted supply of blank physical records follows from the criterion.

The smallest coherent archive dimension is $`\mathrm{rank}\,c`$. The input span has dimension $`m\mathrm{rank}\,c\le N`$. For infinitely many alternatives take the supremum over finite subfamilies. A demand for sharply distinguishable visible transcripts requires separate orthogonal archive sectors. It does not require distinguishable labels for every hidden alternative.

A rank-one launch always passes the scalar test. It still pays for storage. Conversely, the two hidden operations $I$ and $\mathrm{diag}(1,-1)$ preserve every input norm and cannot be reversed by one common reset on the whole qubit. Reading probabilities alone misses the obstruction.

## 2. A test in the founding scalar language

Use the [One Law representation](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) with return $W$ and represented paths $e,a,b$ acting as $E,K_r,K_s$. Put $`x=(ae)^*(be)`$ and $c=W(x)/W(e)$. Then

```math
 W(x^*x)-cW(x^*e)-\bar c\big(W(e^*x)-c W(e^*e)\big)=0
```

if and only if the compressed product is scalar on the code. Indeed the left side is the squared Hilbert–Schmidt norm of the matrix representing $x$ minus $cE$. [Reset.lean](Reset.lean) proves this equality, the scalar equivalence, the forced value and the simultaneous representation statement. The physical assignment of the paths and the recovery interpretation are additional ingredients. If the table contains only single-path probabilities, the mixed paths used in this test may be unavailable.

## 3. A finite stopping point for repeated comparisons

Suppose each visible letter $u$ has a time-independent map $K_{u,\lambda}$ on the same space for each possible fixed hidden device $\lambda$. Include any needed internal memory in the dimension $N$. For a visible word $w$ apply its letters in chronological order to obtain $K_{w,\lambda}$. The target is a separate reset for each visible word, common to every hidden device. Then it is sufficient to check all words of length at most
$$
 L=N^2-m^2+1.
$$

Fix any pair of devices $\lambda,\mu$. Span the matrices $K_{w,\lambda}^\dagger K_{w,\mu}$ for all words of length at most $k$, starting with the identity alone. To get the next span, include every image of the current span under $X\mapsto K_{u,\lambda}^\dagger X K_{u,\mu}$. This prepends a letter. Once a span fails to grow the chain is stationary. All passing matrices lie in the linear subspace with scalar compression to $E$, of complex dimension $N^2-m^2+1$ since compression is onto all $m$ by $m$ matrices. If every word through $L$ passes, strict growth at each step would give dimension at least $1+L$, impossible. Hence every length passes. Repeat for every device pair.

When unobserved alternatives can vary arbitrarily at every use, include every allowed paired map for the same visible letter at each step. The identical argument works. Correlated hidden choices need an explicit transition model or the fixed-device treatment. The bound concerns word length only. It does not turn a continuum of hidden parameters into finitely many tests, yield a bounded-memory decoder for all transcripts or control approximate drift.

**A delayed failure.** For an identity device versus a unit cyclic shift of $N$ states and launch states at positions $0,j$, the first nonscalar cross compression occurs at length $\min(j,N-j)$. Before then the compression is zero for positive lengths. The first overlap is off-diagonal. The [checks](reset.txt) also verify archive rank and compare the finite stopping rule with full periods in 506 small families.
