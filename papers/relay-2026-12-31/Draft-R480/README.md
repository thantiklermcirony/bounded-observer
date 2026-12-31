# R480 · What survives a missing clock?

**Daniel John Murray · Bounded Observer · 31 December 2026 · Local research draft**

[Start with the paper](Main.md) · [Explore two experiments](Threshold.html) · [Plain-language overview](../Where-we-stand-R480.md) · [Replay record](../R480-replay.txt)

## Reading routes

| Question | Argument | Calculation and saved output |
|---|---|---|
| What survives any unknown age distribution? | [One measurement and a joint symmetry](Invariant.md) | [Moments](invariant.py) · [Rank](invariant.txt) |
| What can three display settings identify? | [Turning source](Turn.md) | [Moments](turn.py) · [Log](turn.txt) · [All widths](every.py) · [Log](every.txt) |
| Does the physical matrix agree? | [Step and full output](Cut.md) | [320-component simulation](motion.py) · [Log](motion.txt) |
| How many copies do two alternatives require? | [Trial budgets and optimality](Short.md) | [Integer and interval checks](short.py) · [Log](short.txt) |
| How do dimension and hidden preparation set a limit? | [General theorem](Dimension.md) | [Rank tests](dimension.py) · [Log](dimension.txt) |
| What is the sharp cutoff here? | [The last possible age](Cut.md) · [Every spin](Spin.md) | [Ranks](cut.py) · [Log](cut.txt) · [Optimum](best.py) · [Log](best.txt) · [Polynomial minors](spin.py) · [Log](spin.txt) |
| What if the source never turns? | [Blind arrays](Flag.md) · [Finite estimates](Finite.md) | [Checks](finite.py) · [Log](finite.txt) |
| What if the times are linked? | [Surviving coherence](Relation.md) · [Optimal recovery](Restore.md) | [Bounds and comparison](relation.py) · [Log](relation.txt) |

## Formal scope

The eight files include **115 selected statements**. The analytical proofs and physical reductions in the papers remain available for review. The calculation scripts supply the concrete rank witnesses and probability bounds. The synthetic numerical demonstrations test implementations of the model.

| File | Selected statements | Scope |
|---|---:|---|
| [Invariant](Invariant.lean) · [Report](Invariant-log.txt) | 14 | Symmetry factorization, sign ambiguity and cancellation algebra |
| [Cut](Cut.lean) · [Report](Cut-log.txt) | 28 | [Linear recovery criterion](CutLean.md), including the stronger every-age test |
| [Dimension](Dimension.lean) · [Report](Dimension-log.txt) | 7 | Rank consequences, generic threshold arithmetic and certainty bound |
| [Turn](Turn.lean) · [Report](Turn-log.txt) | 9 | Moments, inversion, spectral and sampling bounds given estimates |
| [Flag](Flag.lean) · [Report](Flag-log.txt) | 29 | Phase selection through the joint output under the stated local hypotheses |
| [Finite](Finite.lean) · [Report](Finite-log.txt) | 7 | Finite averaging estimates |
| [Relation](Relation.lean) · [Report](Relation-log.txt) | 9 | Determinants, coherence gain and tradeoff inequalities |
| [Restore](Restore.lean) · [Report](Restore-log.txt) | 12 | Quadratic rigidity, branch labels, coefficient and fidelity bounds |

## Replay

Extract the entire archive. Run `python -B verify.py` here for the [manifest](SHA256SUMS.txt), links and saved axiom reports. Add `--numeric` to replay all eleven calculations. For full verification run `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL` with [the prepared tree](../Draft-R452/README.md). The [verifier](verify.py) runs installed dependencies. The reference environment uses Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, one BLAS thread, Lean 4.37.0-rc2 and pinned Mathlib. Keep the neighbouring earlier directories in place. In particular the full simulation uses the [R478 physical step](../Draft-R478/direct.py). Numerical and random transcripts may differ on other installations.

These are mathematical and synthetic checks. There are no hardware measurements, clinical observations or claims of outside validation in R480.
