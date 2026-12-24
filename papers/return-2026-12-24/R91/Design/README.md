# What does a complete test cost with fresh finite references?

[Overview](../README.md) · [Error theorem](../Certificate/README.md) · [Reference spectrum](../Reference/README.md) · [Proof by integer bounds](check.py) · [Output](results.txt)

The nuisance in an actual test is that even a perfect storage device can make mistakes because its measuring apparatus is finite. This changes the best choice of stopping rule. Here we solve one explicit design problem including that cost.

## Design fixed before taking data

Use the 17 energy and 17 Fourier labels, chosen uniformly at random on independent trials. Before access to the memory, supply a fresh independent reference with the same span of $L$ consecutive unit-spaced levels each time and remove access to the common time origin. Treat this entire input map, its memory and the delivered reference as **one** effective channel on the original logical state. Score errors after handoff, including failures. There are no omitted trials. The receiver has the within-sector controls in [Reference](../Reference/README.md). The source has to generate the relative phase preparations. No hidden reference or shared randomness is available beyond the one charged.

Choose integer $n,L,k$ and accept when at most $k$ of $n$ guesses are wrong. Demand both of these.

* The recovery theorem's binomial test must have false acceptance at most 5% for normalized diamond recovery error above 1%.
* When storage is perfect and the only errors come from the reference, the best permitted preparation and measurement must achieve at least 95% acceptance.

Minimize **$nL$**, the sum of the numbers of fresh reference levels supplied. This counts one particular resource. It is neither the total Hilbert dimension nor an energy, labor or time law. The result would change for a reusable reference, a priced switching time, a different preparation class, or a different test.

## Optimum in this class

| Allowed errors | Minimum trials | Minimum levels at that count | Total fresh level count |
|---:|---:|---:|---:|
| 0 | 10,183 | 4,842 | 49,306,086 |
| **1** | **16,125** | **2,311** | **37,264,875** |
| 2 | 21,401 | 1,753 | 37,515,953 |

Allowing one error reduces this cost by about 24.4% compared with accepting only perfect records. The number of trials rises. Perfect joint preparation at fixed total energy has different requirements and can instead have zero readout error with 17 complementary levels. That solution supplies a correlation absent from this model.

## Proof of global optimality over integer thresholds

Write $B(n,k,p)$ for the binomial probability of at most $k$ errors at error rate $p$, and $`p_*=1-\sqrt{1699/1700}`$. The first constraint is $`B(n,k,p_*)\le0.05`$. Let $q_L$ be the minimum two-basis mean error from the reference eigenvalue problem. The second constraint is $B(n,k,q_L)\ge0.95$. This is a power calculation under an ideal-storage alternative. A rejection need not identify which physical component failed.

For fixed $k$ both probabilities decrease with $n$, so the smallest $n$ meeting the first constraint is always best. The two constraints jointly require $`q_L<p_*`$. Exact enclosures show $`q_{626}>p_*>q_{627}`$, and $q_L$ cannot increase with $L$ by zero padding. Therefore $L\ge627$. For $k\ge11$, at least 61,893 trials are needed. Already $61{,}893\cdot627>37{,}264{,}875$.

For each $k=0,\ldots,10$ the [checker](check.py) verifies the smallest qualifying $n$ by two adjacent inequalities. For the first three thresholds it proves the smallest qualifying $L$ by the same method. For each remaining $k$, even the largest $L$ at the proposed winning budget fails the second constraint. All binomial comparisons use rational enclosures with directed rounding. The eigenvectors are found numerically but certified by the rational row ratios in the reference calculation.

The design optimizes a sufficient recovery certificate. Better recovery inequalities could change it. No experimental counts were used.
