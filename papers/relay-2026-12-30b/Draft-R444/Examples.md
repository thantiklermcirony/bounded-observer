# What half the memory costs

**Daniel John Murray · Bounded Observer R444 · Synthetic examples**

[Adjust the illustration](index.html) · [Theorem](Main.md) · [Script](trade.py) · [Replay](trade.txt)

Suppose both letters have warning cost $d$, so the chance of staying quiet for all $N$ visits is $2^{-d}$. For $d>0$ let $G=\min(b,1,-\log_2(\epsilon)/d)$. For $d=0$ use $G=\min(b,1)$. A pure start costs $G$ in private log dimension per visit. Below $G/2$ no launch distribution works in the worst case. At or above $G$, zero initial entropy suffices.

For $G/2\le a\le G$, integrate the horizontal slices of the area in [Main](Main.md). At height $`a\le y<G`$ the width is $2^{-dy}-\epsilon$. Thus the minimum launch entropy rate is

```math
 s_{\min}=\int_a^G(2^{-dy}-\epsilon)\,dy
 =\frac{2^{-da}-2^{-dG}}{d\ln 2}-\epsilon(G-a).
```

At $d=0$ the answer is $(1-\epsilon)(G-a)$.

| Full survival | Error | Examiner rate | Pure rate | Private rate used | Minimum entropy rate |
|---:|---:|---:|---:|---:|---:|
| 50% | 50% | 1 | 1 | 0.5 | 0.048792 |
| 50% | 1% | 1 | 1 | 0.5 | 0.293792 |
| 100% | 1% | 1 | 1 | 0.5 | 0.495000 |
| 1/256 | 1/16 | 1 | 0.5 | 0.25 | 0.018188 |

The first row permits a very large error. The second tightens it while keeping the physical model fixed. In the third row all visits are guaranteed and much more of the initial state must be spread out. The comparison is asymptotic. Halving the rate for log dimension corresponds to a square root in dimension at leading exponential order. It need not halve the number of components in a finite apparatus.

## Checks and their limits

The [first table](trade.txt) uses the exact probability intervals for a finite horizon, rounding the last affordable visit down. The weighted rate differs from the continuous answer by at most $1/N$ since the positive part and minimum with the examiner cap are both 1-Lipschitz. Its last column uses $N=4096$ and excludes selector entropy, rounding up ranks and polynomial registers. It is a check on the integral, not a finite implementation cost.

The script also checks 384 finite lower envelopes with rational arithmetic, compares quiet and first-warning matrices under coherent feedback, and tests the imbalanced two-visit calculation in [Probe](Probe.md). Passing a finite envelope only satisfies those particular inequalities. The separate [register test](mixed.py) uses costs 1 and 2 and enumerates reachable tags and within-tag pairs. It checks small dense Gram matrices and exhibits a collision for a failed alternative.

These calculations provide reproducible internal checks. No human participant, hardware observation or independent review is involved.
