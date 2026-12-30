# Storing many possible histories in a mixed register

**Daniel John Murray · Bounded Observer R444 · Construction for review**

[Theorem](Main.md) · [Rank arithmetic](Rank.lean) · [Synthetic test](mixed.py) · [Results](mixed.txt)

Fix a threshold $`0<u<1`$ for a binary, completely dephasing device. A string of length $j$ containing $k$ ones is affordable if
$$
 (j-k)d_0+kd_1\le -N\log_2 u.
$$
The first unaffordable input produces a permanent warning. Until then every output is the same basis letter as the input with coherence between histories erased. We construct two ways to do this using one repeated unitary. The device pays for all its counters.

## 1 · Exact construction for any examiner

Let $W$ be the largest $\binom jk$ over affordable types through $N$, including the empty word. Choose any integer $r\ge1$ and set
$$
 m=\max\left(r,\left\lceil (N+1)W/r\right\rceil\right).
$$
A register of dimension $m$ begins uniform on labels $0,\ldots,r-1$. Other private registers are pure with combined dimension polynomial in $N$. We use the same space twice, first to encode a phase and then to encode a shift.

**Order.** Among words with a fixed length and number of ones, compare at the last position where they differ. Zero precedes one. The empty word has rank zero. Given length $j$ and weight $k$, appending zero preserves the rank. Appending one adds $\binom j{k+1}$, the number of words of the new weight that end in zero. Pascal's rule gives every rank from zero through $\binom jk-1$ exactly once in a type. [Rank.lean](Rank.lean) establishes the recurrence, bounds, uniqueness, coverage, product inequality and one-step growth estimate.

**Switch.** Counters store $j,k$ and, once used, a split position $p$ and weight $h$. Starting unsplit, keep using phases while the new type size is at most $r$. Immediately **before** the first affordable letter whose new type exceeds $r$, freeze $p=j,h=k$ and start the shift part with that same letter. Never switch back. Keep no separate rank register.

Let $Z$ have diagonal $\exp(2\pi i\ell/r)$ on $`\ell<r`$ and one elsewhere. Let $X$ shift all $m$ labels cyclically by one. At each step apply the appropriate power of $Z$ or $X$ for the rank **increment**, computed from counters and current letter. For the shift part use length $j-p$ and weight $k-h$ before the update. The total operation is
$$
 U_w=X^{B_w}Z^{A_w},
$$
where $A_w$ is the frozen prefix rank and $B_w$ the suffix rank. For an unsplit word the prefix is the whole word and $B_w=0$.

**Capacity.** The phase rank is always below $r$. At a split, $\binom ph>r/(N+1)$ since the next type grows by at most $N+1$. Concatenating the two fixed types injects their product into the current type. Thus
$$
 \binom ph\binom{j-p}{k-h}\le\binom jk\le W,\qquad
 B_w<\binom{j-p}{k-h}\le m .
$$
Only histories with the same counter values can interfere. For these, equality of the two ranks implies equality of the histories. If $\tau$ is the initial uniform state, the overlap is
$$
 \mathrm{Tr}(\tau U_v^\dagger U_w)
 =\mathbf1_{B_v=B_w}\frac1r\sum_{\ell=0}^{r-1}
       e^{2\pi i(A_w-A_v)\ell/r}
 =\mathbf1_{v=w}
$$
within a counter class. The first equality uses the same input column $\ell$ on both sides. The shift acts on the full register, while the roots of unity require only the occupied columns. No physical register containing a second copy of the column index is supplied.

**Reversibility.** For an affordable child the port retains the incoming bit $i$. Holding $i$ fixed recovers the previous length and weight by subtraction. A new split is recognized by $p=j_{\rm new}-1$ and an older one by $`p<j_{\rm new}-1`$. Each label transformation is unitary. For an unaffordable child preserve the parent counters and label action, save $i$ privately, set the port to zero and store the time both visibly and privately. Advance a private age on later warning ticks, leaving the visible system unchanged. New warnings have age zero. Earlier warnings advance to positive ages. All needed columns are orthonormal, including columns for distinct depths. Complete this finite isometry on the used input subspace to one unitary by extending orthonormal bases. Subsequent examiner controls are gated off by the visible flag.

Expanding a coherent experiment over its basis histories gives the overlaps above after tracing the private registers. Different counter values, distinct first-warning letters and different warning times are orthogonal. Two warning histories with identical tags reduce to the quiet overlap at their common parent depth. Only diagonal histories survive, exactly as required, even when the examiner mixes earlier port outputs coherently. The type count obeys $W\le2^{N R_u}$ by the binomial entropy bound. Polynomial counters contribute a vanishing log rate.

The [enumeration](mixed.txt) also records a failure. At length 11 two different words produce identical records if the same rank increments drive phases and shifts in lockstep with periods 17 and 272. Splitting gives zero overlap. A dimension count alone does not implement the code.

## 2 · Approximation when the examiner has less storage

Use the [finite uniform bound in R439](../Draft-R439/Haar.md). Keep the deterministic affordability counters, new warning labels, time, age and placeholder operation from above. Omit the rank code. At a visit first run the actual examiner control if quiet, then the reversible counter and warning operation. Finally dephase the port by the ideal equal mixture of $I$ and $Z_{\rm Pauli}$ every tick, including after a warning.

This enlarged examiner has dimension $`D'\le D\,\mathrm{poly}(N)`$ including flags and counters. The controls still precede each ideal noise step. Quiet letters dephase on the current step. A first warning privately stores the input letter, so its two alternatives are orthogonal even though both place zero on the port. Warning and quiet branches have different private tags. Subsequent warning visits feed zero. Only after tracing the extra registers do we claim the classical flag mixture of the threshold target.

For accuracy $\delta=1/(N+1)$ choose the smallest even $m'\ge\max(2,r)$ with

```math
 m'r\ge\max\{16D'/t^2,\ 196608\,L^3 B\},\quad
 t=\delta/(8N),\quad L=5N/t^2,\quad
 B=\ln(4J_N N^2)+2D'\ln(1+16/\delta).
```

R439 supplies a repeated gate with a pure clock and a rank-$`r`$ flat state in dimension $m'$. The two nonzero Pauli ranks are exactly $m'/2$. The gate is controlled $I$ or $Z_{\rm Pauli}$ on the port. It fixes a zero port even in the presence of correlations. Its clock can advance after warning. The estimate holds at every terminal time over the entire enlarged laboratory and hence after discarding the private counters.

The enlarged examiner is a proof device. In the actual experiment the original examiner supplies only its own control. The threshold logic and approximate dephaser compose to one fixed gate on port, flag and private memory. All extra counters and the noise clock are charged to the simulator. With $v=(\log_2 r)/N$, the private log dimension per visit can therefore be at most

```math
 \max\{v,b-v\}+o(1)
```

uniformly for the thresholds used here, since $\ln J_N$ is polynomially bounded. The initial entropy of either construction is $\log_2 r$.
