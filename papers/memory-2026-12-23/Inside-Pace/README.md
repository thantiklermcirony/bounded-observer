# Can time reveal an invisible swap?

**Daniel John Murray · Bounded Observer · 22 December 2026 · R17 · Working paper**

[All three studies](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/memory-2026-12-23/README.md) · [Try the experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Pace/index.html) · [Nine-page paper](Invisible-swap.pdf) · [Proof index and reproduction](Checks.md) · [Combined statement](PaceLaw.lean) · [Numbers](pace.txt)

Imagine rearranging a deck in a way that leaves every possible reading of its prepared state unchanged. If we let a clock run before the exchange in one branch and after it in another, can we detect a difference? The control comparing the two branches gives the observer access to relative phase. The marginal state of the deck alone cannot reveal that phase.

## One sharp example

Take three independent copies of a three-level system. Give the levels probabilities 25/61, 20/61 and 16/61. Exchange [seven pairs of strings](SevenSwaps.lean) of equal probability. In both models the reference stays exactly the same. The first energy gap is set to one and the wait is π.

| Energy levels | Minus outcome on the control |
|---|---:|
| 0, 1, 2 | 0% |
| 0, 1, 3 | 50.4007% |

These are calculated outcomes. The second model is a valid finite quantum system and a counterexample to identifying every stationary distribution with a thermal clock. No hardware trials have been run.

## The condition that selects a law

Choose a reference state ρ with strictly positive eigenvalues. Require that **an exchange changing the reference by a vanishing amount cannot produce a persistent signal in a vanishing free waiting time**, even when increasing the number of independent copies. The paper proves that for finite closed systems with the stated coherent access this condition holds exactly when

$$
H=bI-c\log\rho .
$$

The equivalence uses arbitrary copy counts, additive energies, product references, a fixed generator and a specific comparison of orders. The proof rules out noncommuting generators first. The Lean development proves the scalar criterion for repeated two-word exchanges in spectral coordinates, the uniform spectral estimate, product calibration and the example. The remaining operator and asymptotic arguments are written mathematics.

This replaces the earlier energy-ordering assumption with a different experimental question. With one strictly oriented gap the two conditions are equivalent. They cannot be counted as independent empirical evidence. The sign and scale of c need calibration, and b fixes an unobservable energy origin. Two separate nonuniform references satisfy the joint condition on their independent product exactly when their slopes agree.

## The part to challenge

The physical reference must be specified independently. Any proposed finite Hamiltonian can pass if we fit the reference from that Hamiltonian. The test therefore selects dynamics **relative to a given reference**. It does not derive the actual reference of the universe. The universal physical claim remains open.

In particular the postulate counts free waiting time. It does not cap the time or work needed to implement the exchange. If allowed exchanges all commute with the Hamiltonian, the signal is identically zero regardless of the weights. If an external device supplies the missing energy coherence, it has entered the physical premises. A closed observer model must account for that device. At any fixed maximum number of copies, continuity at zero wait is automatic and cannot select a generator.

The [previous published edition](https://github.com/thantiklermcirony/bounded-observer/tree/edeebeec5e6f75697b6bf6f3f7f13ff74cb2db9f) supplies the formal dependencies through R15. The separate R16 protocol note bounds the error of ignoring an exterior under a thermal assumption. This study asks what would select that assumption. The earlier protocol note is not a proof dependency.

## Additional test

For a commuting reference and Hamiltonian the weighted mean-square residual after fitting the energy levels by an affine function of log probability equals the leading coefficient of the optimal short-time signal in a specified order of limits. Pages 7–8 prove upper and lower bounds. The construction pairs count classes of nearly equal per-word weight. The example on page 9 uses an exact count comparison through 256 copies. This limiting argument awaits independent mathematical review.

No fitted spatial distance or Euclidean embedding enters the selection criterion. Its hyperbolic cosine is an identity for probability ratios. The result says nothing by itself about spatial curvature.
