[All studies](../../ORDER.md) · [Original source](../../collection/Referee-Audit/Copies.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How many travellers have to go at once?

**21 December 2026 · [P] One-observer theorem checked in Lean**

[Audit](README.md) · [Formal proof](../../collection/Referee-Audit/FiniteCrowd.lean) · [Axiom output](../../collection/Referee-Audit/lean-log.txt) · [Original law](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107)

A reviewer saw an apparent tension. Why describe a bounded observer by a law that asks about every finite number of simultaneous travellers? The original proof already contains the ingredients to remove this particular quantifier for a specified observer. The general reduction below isolates exactly where they enter. No historical priority claim is intended.

## The answer

Let $W$ be the original complex return weight on a monoid with its reversal. Write $P_k$ for the original exchange-positivity test restricted to exactly $k$ simultaneous travellers. It still quantifies over all trips and all finite mixtures. Keep the original multiplication of weights around separate cycles.

**One size.** If staying put has a known positive real weight $r$, then

$$
 (\forall k,\ P_k)\quad\Longleftrightarrow\quad P_{\lceil r\rceil+1}.
$$

In particular when $r=2$ it suffices to consider triples. For $r=3$ it suffices to consider groups of four. For $r=2.3$ a group of four already detects a contradiction. The test forces integrality even when that is not assumed.

**Without a prior real-weight condition.** Ask first for $P_1$ and then test size $`\lceil\mathrm{Re}\, W(1)\rceil+1`$, using the nonnegative real value obtained from the first test. This also covers zero. These conditions are equivalent to the full law and hence to having the finite matrix representation. The theorem does not assume a matrix dimension.

## Why it works

1. With positive real $r$, use identity permutations and let all but one traveller stay put. The one-traveller quadratic form is multiplied by $r^{k-1}>0$. This recovers $P_1$ from $P_k$. Without calibration, $P_1$ itself forces $W(1)$ real and nonnegative.
2. Give the permutations of the idle travellers their alternating signs. Positivity at size $k$ implies $k!\prod_{i=0}^{k-1}(r-i)\ge0$. At $k=\lceil r\rceil+1$ precisely one factor is negative for nonintegral $r$. Therefore $r=n$ is an integer.
3. At $k=n+1$ the alternating mixture has exactly zero weight. Positivity of the same size after adding any other journey with an arbitrary complex mixing coefficient forces its cross term to vanish. That is the signed trace identity of order $n+1$.
4. The original library derives cyclicity from this identity. Single-traveller positivity, the identity and normalization now supply its reconstruction theorem. The resulting matrices imply positivity at every size. Restricting the full law to a given size is immediate.

The proof reuses the original library's argument and code for the signed mixture, the alternating polynomial and the reconstruction. It isolates their dependencies on group size. In particular the published $r=1$ theorem and the earlier search up to four travellers for recorded weights 1, 2 and 3 are natural precursors.

## Why a universal fixed ceiling still fails

**[D] Lower-bound argument.** Pick any integer $K\ge1$. Give the one-element monoid weight $r=K-1/2$. For every $k\le K$ the full exchange Gram matrix on permutations is positive semidefinite. Its entries are $r$ to the number of cycles of the relative permutation.

To see this, for integer $r$ count colourings fixed by the relative permutation. Group the colourings by their exact equality partition $\pi$. The count for a partition is the falling factorial $`(r)_{|\pi|}`$ times the indicator that each block is individually preserved. That indicator, as a matrix on pairs of permutations, is positive semidefinite. It is the Gram matrix of basis vectors labelled by images of the ordered blocks under the inverse permutations. The count identity holds at every real $r$ by polynomial identity. For $r=K-1/2$ all coefficients through size $K$ are positive. Repeating rows for repeated journeys preserves positivity. At $K+1$ the alternating test is strictly negative. [Exact examples](../../collection/Referee-Audit/example-results.txt) check the alternating factors through $K=7$.

Thus the bound needs to depend on the weight in the general class. The result does not say that $n+1$ is minimal for every known integer $n$.

## What a measurement can certify

The result removes an unbounded simultaneous copy count **for each given record weight**. It does not bound the number of available trips, length of a trip, number of coherent alternatives, precision of coefficients or number of measurement repetitions. The alternating construction may require $k!$ terms. It is not a finite experimental certification scheme. A confidence interval covering an integer cannot simply be rounded to assert exact rank. An ordinary normalized probability is also not automatically the identity weight of a complete trace.

The original complex representation equivalence remains fully charged for its algebraic inputs. This result says nothing about which Hamiltonian nature chooses.
