# What was checked

**R466 · [Main theorem](Main.md) · [Lean file](Census.lean) · [Axiom reports](Census-log.txt)**

The written paper states the statistical and operator results. Lean verifies 21 scalar and finite-sum statements used within them. Each is checked with warnings as errors and the listed foundational axioms. The following groups describe exactly where the formal work stops.

| Lean statements | Role in the written proof |
|---|---|
| tick_loss, translation_loss | Global errors of the tick response and the displacement factor |
| coefficient_range, six_trace, six_reconstruct | The six direction measurements, their total and their interpolation on a single spatial term |
| stop_interval, stopping_slack | A weighted sum of nonnegative deficits and the numerical stopping margin |
| first_hit_bound, radius_bound | Algebra for the early event and the radius after the weakest channel is observed |
| hidden_repair, tent_product, trace_interval | One-axis rescaling, products of three contractions and the midpoint bound |
| completion_bound, equality_cap | Scalar domination and the cap after mixing |
| response_deriv, response_concave, fair_pair, response_increases, trial_envelope | Derivative as a chord slope, concavity and the exact scalar bound for the two-setting trial |
| strict_gap_at_equality, two_alternatives | Strict separation after shrinking the original response and probability arithmetic for two alternatives |

The incidence reduction, positive cone, tent integral, confidence events, indistinguishability argument, statistical stopping theorems and physical interpretation are written arguments. The exact rational comparison in [trial.py](trial.py) is a separate calculation. It assumes the displayed analytic identities and series bounds. A successful replay verifies reproducibility under the pinned tools. It cannot establish physical validity or independent priority.

## Limitations relevant to the programme

The specified law includes interference, probabilities, translation labels, kinetic normalization and controllable phases. The proof does not derive those from the mere existence of observers. The geometric conclusion is about the leading long-wave term. It need not imply identical short-wave dynamics, full Lorentz symmetry or gravity. Every successful discrimination requires explicit information that limits what an unseen path can do. A hardware test needs an independent way to justify that information as well as reset, phase and detector calibration.
