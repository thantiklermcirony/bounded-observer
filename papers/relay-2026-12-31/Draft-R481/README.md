# R481 · The six-step return

**Daniel John Murray · 31 December 2026 · Research draft**

[Start in plain language](../Where-we-stand-R481.md) · [Main paper](Main.md) · [Try the two devices](Six.html) · [Review index](../R452-R481.md) · [Replay record](../R481-replay.txt)

A term that detects whether two relative motions commute also contributes to the survival of a qubit. Work through the experiment first, then examine what changes when the reader loses a clock or a whole sequence of actions.

## Papers and calculations

| Question | Argument | Reproduction |
|---|---|---|
| How does a closed path enter the memory score? | [Exchange memory](Six.md) | [Matrices and word search](six.py) · [Log](six.txt) |
| How can a forward experiment read the path? | [Protocol and precision](Trial.md) | [Trial budgets](trial.py) · [Log](trial.txt) |
| How many messages and qudits survive hidden operations? | [Algebra and capacity](Capacity.md) | [Six examples](capacity.py) · [Log](capacity.txt) |
| What is guaranteed at arbitrary age? | [Spectral bounds and drift](Worst.md) | [Model checks](worst.py) · [Log](worst.txt) |
| What does a two-state clock add? | [Generic thresholds and tuning](Clock.md) | [Rank checks](clock.py) · [Log](clock.txt) |
| Does the launch state change the answer? | [All pure spins in the walk](Spin.md) | [Polynomial checks](spin.py) · [Log](spin.txt) |
| How often can the operation succeed? | [Enclosures and sensitivity](Rate.md) | [Exact bounds](rate.py) · [Log](rate.txt) |

## Formal scope

| Lean source and axiom report | Statements | What the file checks |
|---|---:|---|
| [Cycle](Cycle.lean) · [Report](Cycle-log.txt) | 9 | Tensor permutations and the matrix traces they contract |
| [Return](Return.lean) · [Report](Return-log.txt) | 12 | Reconstruction from the original law, reversible words and the measured contraction |
| [Exchange](Exchange.lean) · [Report](Exchange-log.txt) | 5 | The six-term matrix sum from the original law, ending in `law_to_score` |
| [Balance](Balance.lean) · [Report](Balance-log.txt) | 10 | Score conversions, error estimates and the separation margin |
| [Capacity](Capacity.lean) · [Report](Capacity-log.txt) | 7 | Dimension inequalities, averaging and clock arithmetic |

The operator arguments for the encoding, measurement and recovery procedures are written proofs. The Lean files verify the listed parts. Numerical checks use synthetic devices. No laboratory observation or outside review is claimed.

## Replay

Extract the entire archive, retaining the neighbouring [R480](../Draft-R480/README.md) sources. In this directory run `python -B verify.py` to check the [manifest](SHA256SUMS.txt), local links and saved axiom reports. Add `--numeric` to replay seven transcripts. To compile the Lean files as well, run `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL` with [the prepared tree](../Draft-R452/README.md) and its built InsideKernel.Law module.

The [verifier](verify.py) checks the kernel sources and toolchain pins. It builds the five files in dependency order in a temporary directory. The reference environment uses Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, one BLAS thread, Lean 4.37.0-rc2 and pinned Mathlib. Floating-point or seeded simulation transcripts can vary across installations.
