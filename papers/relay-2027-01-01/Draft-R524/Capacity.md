# How much room does one exact record need?

**R524 · From a string to a dimension witness**  
[History optimization](Histories.md) · [Motion](Arrow.md) · [Experiment](Trial.md) · [Lean](Period.lean)

## A period you can count by hand

Take a specified word $w_0,\ldots,w_T$ of time-even readings, the fixed readout and reversal of the [motion model](Arrow.md), and a time-even launch. The word must be certain. Write $a_i=w_{|i|}$ for $-T\le i\le T$. Let $d$ be the first positive offset with $a_i=a_{i+d}$ at every overlapping position. Since the endpoints agree, $d\le 2T$ for $T\ge1$. No divisibility requirement applies. The optimal cost of selecting this word is $\log_2 d$ bits by [Histories](Histories.md).

The same integer determines the smallest device. Let $r$ denote initial rank in the unitary model or initial support size in the classical model.

| Model | Exact minimum size |
|---|---:|
| Quantum levels with unitary steps | $dr$ |
| Classical states with permutation steps | $dr$ |
| Classical states with stochastic steps | $d+r-1$ |

Unused labels can be omitted. All three constructions also minimize preparation cost. For instance 0120 gives 0210120 when reflected, so $d=6$. With two occupied initial states, 12 levels are needed for a permutation but seven states suffice for a stochastic step.

**Unitary and permutation steps.** Let $S$ be the support of the preparation. A probability-one pointer label puts the entire support in its sector. Projection then acts as identity on it. By induction, $U^i S$ lies in the sector of $a_i$ for $0\le i\le T$. Reflection gives the same conclusion for negative $i$. For $`0<h<d`$, take a mismatch $a_i\ne a_{i+h}$. Orthogonal sectors and unitarity give $S\perp U^h S$. The first $d$ translates are mutually orthogonal. [Period.dimension](Period.lean) proves this implication from translated inner products and mismatches.

Make a $d$-cycle with phase $i\bmod d$ reading $a_i$. Every phase occurs in the interval and any repeated assignment agrees by periodicity. Invert the phase under reversal, preserving its label by reflection. Start at zero. Take $r$ copies with identical positive mixture weights in preparation and reference, using uniform phase in the reference. Complex conjugation combined with phase inversion gives the quantum reversal.

**Stochastic steps.** At stationarity, conditional on any of the $r$ occupied start states, the future word is certain. So is the reflected past by reversibility and invariance of the support. Two visits to that set separated by fewer than $d$ steps contradict a mismatch. By finite stationary recurrence a shortest positive return path exists. Its interior has at least $d-1$ distinct states outside the set, since a repeated interior state would let us shorten it.

Split phase zero into $r$ copies. On arrival from phase $d-1$ choose a copy according to its launch weight. All copies proceed to phase one. Reflection fixes each copy. The stationary reference splits its phase-zero mass the same way, so each transition balances its reflected reverse. For $d=1$ use $r$ fixed states. The stochastic saving comes from merging trajectories. An external source of randomness may have its own cost.

## With mistakes allowed

Let $n$ be total quantum dimension, $A$ the effect of the target future and $B=\Theta A\Theta^{-1}$. For an even launch with success $p\ge1/2$,

$$
(2p-1)^2\le\mathrm{tr}(\rho^2)\mathrm{tr}(AB)
\le\mathrm{tr}(\rho^2)\frac{n}{d}.
$$

For a prescribed word use the same $d$ as above. For the event of $T$ advances from *any* initial label on a ring of at least three labels use $d=2T$. With the maximally mixed reference the probability of the reflected past and successful future together is $\mathrm{tr}(AB)/n$ by the sequential calculation in [Arrow](Arrow.md). For a word, occurrences of its palindrome must be spaced by at least $d$, so stationarity bounds this probability by $1/d$. For a directed run the corresponding valleys cannot overlap at separations below $2T$ because a forward step would have to go backward. This also follows from $g\le q$ and $q+(T-1)g\le1/2$.

To prove the other inequality stack $\sqrt A$ and $\sqrt B$ vertically in $V$. The nonzero spectra of $V^\dagger V=A+B$ and $VV^\dagger$ agree. The diagonal blocks of $VV^\dagger$ are bounded above by identities. Replace them by identities, increasing each ordered eigenvalue by the min-max principle. After subtracting identity, the positive eigenvalues of the new block matrix are exactly the positive singular values of $\sqrt A\sqrt B$ by singular value decomposition. Hence

```math
\mathrm{tr}\big[(A+B-I)_+^2\big]\le\|\sqrt A\sqrt B\|_2^2=\mathrm{tr}(AB),
```

where the norm is Hilbert–Schmidt. Since $2p-1=\mathrm{tr}[\rho(A+B-I)]$, dropping the negative part and applying Cauchy–Schwarz proves the claim. At certainty the direct support argument is stronger for unequal nonzero eigenvalues. At finite error this gives an upper bound with no claim of attainability.

For 16 levels and 16 advances, ignoring any improvement from mixedness gives $p\le0.853554$. This improves on the entropy-only ceiling of 0.903699. [Prospective test](Trial.md) · [Matrix checks](quantum.py) · [Numerical report](quantum.txt).
