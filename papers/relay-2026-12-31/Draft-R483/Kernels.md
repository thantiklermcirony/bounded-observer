# Six questions checked separately from the solutions

**Daniel John Murray · R483 · 31 December 2026 · Local reproducibility record**

[Why separate the questions?](Langlands.md) · [Read the questions](Questions.in) · [Target list](comparator.json) · [Replay code](compare.py) · [Build guide](README.md)

The anonymous Langlands release and [Sutherland's check](https://math.mit.edu/~drew/gln/) motivated a practical change to this project. Six statements are written down separately, with the result types and supporting definitions visible before any proof is loaded. Our specification copies the selected target types from this project's own sources and freezes them in the review archive. A reader can now challenge the wording, submit an alternative proof or detect a changed target. This is a retrospective specification. It is not independent human selection of the claims.

| Name | What the target actually asks |
|---|---|
| InsideKernel.Reconstruction.one_law_iff_quantum | For a monoid with reversal, does positivity of all the stated exchange mixtures hold exactly when a finite complex matrix representation reproduces the return by trace? |
| Order483.law_to_link | Does that same representation turn the three contractions for two triples of histories and an identity triple into the displayed product of two order differences? |
| Scale483.threshold | Given the scalar Gram and reverse-trace inequalities, does the specified pair sum force a positive difference? |
| Marks483.exactClass | Over the two-element field, are the invisible linear sign changes precisely the span of the station rows? |
| Marks483.reference | Is membership in a reference subspace equivalent to vanishing under every linear functional that vanishes there? |
| Switch483.criterion | For real edge labels, does equality on every closed walk coincide with changing signs at vertices? |

The first target imports the earlier definitions of a trip comparison and a matrix representation through InsideKernel.Currency and InsideKernel.Leftover. Its specification restates the law. The questions do not import the six solution theorems. The schematic proof positions in the question template are filled with temporary holes only in the comparison directory. The answer module imports only the actual proof sources, separately from the questions. All six solution dependency reports list just propext, Classical.choice and Quot.sound.

## Kernel results

Two export files were built locally under Lean 4.37.0-rc2, with all transitive dependencies of the selected declarations included. These figures are from the initial local replay. Checkers can be rerun on regenerated files.

| Export | Bytes | SHA-256 |
|---|---:|---|
| Questions | 37,264,015 | `27f59a2b3a617f97a0a3ca1152d4522c2aa5394f6ce62741e41fe8894815155d` |
| Answers | 498,986,423 | `bd7c7b930a755d7b4110bbd63cac3fe6cc2d32eaeef1871cf678905744ee06b2` |

| Procedure | Local result |
|---|---|
| con-leche in verified comparison mode | 62,436 solution declarations accepted, all six question targets justified |
| con-ron in verified comparison mode | 62,436 solution declarations accepted, all six question targets justified |
| con-leche with a deliberately altered threshold | Rejected the changed type of Scale483.threshold |
| Lake comparator | No verdict on this Windows host. Its sandbox requires Linux namespaces. |

The negative control replaces the premise $`D^2+2<S`$ by $`D^2+1<S`$. The correct solution fails to match that stronger claim. The checker detects a different type. A mathematical reason it is false is the [zero-response witness](Calibration.md) at $S=D^2+2$. This separates checking the statement from finding a counterexample.

The full local script reproduced the two acceptances and the negative control. The [replay script](compare.py) uses the names in the configuration, checks the axiom reports, regenerates both exports and the control, and invokes the two verified comparisons. The exports themselves are omitted to keep the collection compact.

These are local checks by separate proof-checking programs using the same toolchain installation, formal library and source definitions. They lack the isolated machines and separate operator of the MIT exercise. They also leave a human question of interpretation. In particular the exchange theorem requires its input operations and positivity, the sign theorem requires the model of [physical access](Class.md), and the threshold proof starts with two scalar inequalities. No claim of laboratory verification or external peer review follows.
