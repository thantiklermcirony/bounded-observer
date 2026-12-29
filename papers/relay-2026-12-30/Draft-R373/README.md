# R373 · How many clocks does matter need?

**Daniel John Murray · Bounded Observer · Local research draft · 29 December 2026**

[Paper](Witness.pdf) · [Finite rejection rule](Four.md) · [Previous physical question](../Draft-R372/One-reading.md) · [Programme overview through R372](../Where-we-stand-R372.md)

Imagine a device whose particles are visible but whose clock is hidden. Can we infer from the particles alone whether a single rate governs their motion and interactions? The paper gives a decision in a finite class, a pair of indistinguishable rivals at low particle counts, and a separate test of whether the rate stays fixed.

## Choose a route

| Question | Result | Where to check |
|---|---|---|
| Where does the founding law enter? | A positive comparison of two orders vanishes exactly when their represented sums agree. | Page 3, [Lean explanation](LawPair.md) |
| Can the observer infer the physical energy direction? | Under the measurement, support and timing hypotheses, two binary readings per setting suffice to find the conserved space. A separate algebra check distinguishes a common rate from an accidental conservation law in the unique case. | Pages 4–7, [proof for an open chain, error and access bounds](Algebra.md) |
| How many particles are needed? | With coherent preparations and short-time data, counts one and two suffice with hopping. Purely diagonal interactions can require three. Three suffice in the stated model. | Pages 8–12 |
| Can a finite experiment reject this model? | Four settings and a protected reference can reject the common-rate family under explicit bounds. Eight million trials in the conservative numerical example. | Page 13, [derivation](Four.md) |
| Must the rate stay fixed? | Conditional evolution can disturb the rate. An echo tests for that under the stated assumptions. | Page 14 |
| Can a controller conceal energy exchange? | One thermal state can miss a complete exchange. Two temperatures and an entropy bound on the returning apparatus give a quantitative test. | [Thermodynamic result and sharpness argument](Heat.md), [one-bit prediction theorem](Thermal.md) |
| Can the observer be built into a device? | Two finite static Hamiltonians implement specific energy comparisons. The second accepts an unknown interaction. | [Autonomous models](Autonomy.md) |

Each route has its own inputs. In particular the autonomous examples measure a supplied energy. The main inference of an unknown energy direction assumes access to calibrated operations. A single apparatus supplying all of these resources from the founding law remains open.

## Verification

| Material | Scope |
|---|---|
| [LawPair](LawPair.lean) · [Log](LawPair-log.txt) | 14 Lean theorems. Imports the founding law, proves the discrepancy identity, representation independence and restrictions imposed by the preparation. |
| [Thermal](Thermal.lean) · [Log](Thermal-log.txt) | 19 Lean theorems. Binary score loss, jump bounds, affine identity and thermal slope. |
| [Exact](exact.py) · [Report](exact.txt) | Integer elimination on complete pair spaces, comparing counts one and two with all counts for three sizes and four models. |
| [Pairs](pairs.py) · [Report](pairs.txt) | Calculates the three sign-product tables for five models. Cross-checks selected joint probabilities. |
| [Blocks](blocks.py) · [Report](blocks.txt) | Reconstructs the projected maps from binary probabilities. Tests overlapping hopping references and 768 exact-model diagonal cases in floating point. |
| [Four](four.py) · [Report](four.txt) | Generates counts from binomial distributions, checks the analytic thresholds and tests 80 hidden apparatus examples. |
| [Echo](echo.py) · [Report](echo.txt) | Checks 250 additional examples against full matrix evolution. |
| [Heat](heat.py) · [Report](heat.txt) | Includes 360 complex unitary tests and finite examples approaching bounds. The limiting construction remains on paper. |
| [Autonomy](autonomy.py) · [Report](autonomy.txt) | Propagates clock and meter examples, including unsuccessful arrivals. |

The operator classification, experimental designs, stability and entropy arguments are written proofs for independent review. The 33 Lean statements check the listed steps. There are no hardware results in this release.

[Editable paper](Witness.tex) · [Vector figure](draw.py). Copy both to an empty build directory. Run `python draw.py` with ReportLab, followed by `pdflatex -no-shell-escape Witness.tex` twice. A rebuild may differ in metadata.

### Reproduce

Keep the sibling study folders in place for the cross-references. Use Python with assertions enabled. The reference run used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. The first command uses the standard library. The latter commands add the numerical checks and then strict Lean compilation.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean /path/to/formal
```

The [verifier](verify.py) checks file hashes, local Markdown links, declaration counts and saved axiom reports. The Lean option recompiles these two modules and checks their output using Lean 4.37.0-rc2 with warnings treated as errors and Mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e in the [pinned project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal). Numerical output is compared as text and can depend on the numerical libraries.

AI-assisted research. The local calculations are reproducible checks of examples and hypotheses. No equipment was operated and no experimental counts were collected.
