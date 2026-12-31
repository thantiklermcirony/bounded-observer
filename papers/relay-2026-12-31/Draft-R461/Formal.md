# What Lean checked

[Source](Shared.lean) · [Axiom report](Shared-log.txt) · [Replay](README.md)

The source imports Mathlib. There are 26 named theorems with individual axiom reports. The pinned build treats warnings as errors. The names below identify exactly where the formal boundary lies.

| Declarations | Scope |
|---|---|
| dilution, budget, combine | The two-branch scalar inequality, conversion to a capacity budget, summation of already supplied component bounds |
| rowCost, oneLong | Splitting the row cost, existence of a retained row when total cost falls below length |
| pairStep, pairExact, allOrders | The real inequalities combining exceptional probabilities with the cited finite estimates |
| meanVariance | The covariance inequality given positivity of the sum variance |
| twoLevels, wordWeights | The two-level Hermitian purity inequality in coordinates, nonnegative integer numerators of the six-bit law |
| mixtureSign, sixMoment, afterOne | The nonnegative cubic, observed rational moment and conditional sign calculation |
| matchQuadratic, thirdQuadratic | Two nonnegative ternary quadratic forms by completed squares, the third follows by relabelling |
| motzkin, violation | Nonnegativity of the separating form and the negative evaluation divided by any positive normalizer |
| sixCubic, sixBound, sixScore, decisionMargin | The iid six-bit count inequality and the expected score and margins for the test |
| crossTolerance, crossZero, firstCrossing, perturbation | Mixed-branch scalar bounds and arithmetic used in the sharp width argument |

The operator and representation results in [Main](Main.md), the extremal construction and distance formulas in [Rare](Rare.md), the full proof in [Width](Width.md), the infinite extension and the moment representation theorems are written mathematics. Lean does not establish those steps here. The numerical filters, probability simulations by exact counting and test tail calculations are Python checks. No physical measurement has been performed.
