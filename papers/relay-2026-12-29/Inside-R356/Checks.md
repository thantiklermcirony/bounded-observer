# Reproducing R356

[Guide](README.md) · [Paper](Return.pdf) · [Source](Return.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract the full study archive. Keep the twenty reference directories beside Inside-R356. Use assertions. The verifier checks the manifest, archive references, local links, formal declarations, logged dependencies and selected executions. The recorded environment is Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. Numerical text is compared directly after stripping outer whitespace. Library differences may change last digits.

| Command from Inside-R356 unless specified | What it runs |
|---|---|
| **python -B verify.py --portable** | Five standard-library calculations. |
| **python -B verify.py** | All ten calculation reports, including the five using NumPy. |
| **python -B verify.py --browser PATH** | Also use Playwright with a Chromium executable at PATH. BROWSER_PYTHON can point to an interpreter containing Playwright. [Viewer test](check_view.py) · [Output](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [reference Lean project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), replace PATH with the absolute Inside-R356 directory. First build InsideKernel.Law with Lake. Recompile the four study files in dependency order with warnings treated as errors. |

The reference project uses Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The formal reference, its dependencies, Python libraries and browser are external to the archive. For an offline replay install those first. The portable check requires only Python. It inspects saved Lean reports without recompiling them.

## What is formal

These four modules give 117 named results including supporting lemmas. The verifier checks the recorded dependency lists against propext, Classical.choice and Quot.sound. The Lean command rebuilds all four from the supplied source under the reference project.

| Source and log | Count | Scope |
|---|---:|---|
| [Hidden](Hidden.lean) · [Log](Hidden-log.txt) | 7 | Real masked path recurrence, support and invisibility of an energy at depth d through order 2d+1. |
| [Window](Window.lean) · [Log](Window-log.txt) | 8 | Finite-dimensional return words, invariant spans, inverse closure, and agreement of the implicit generator and switch words given the averaged linear representation. |
| [Interfere](Interfere.lean) · [Log](Interfere-log.txt) | 57 | Oriented endpoint phases, two-flight isolation and limits, connected reconstruction of weights and diagonal differences, a conditional link to the finite law and a triangle error bound. |
| [Rank](Rank.lean) · [Log](Rank-log.txt) | 45 | Sign-corner certificate, singularity distance, memory bound and concentration. The 2.4% and 3.9% results assume the specified inverse certificates and independent bounded trials in each cell. |

The particular inverse matrices and numerical sign-corner maxima are checked by rational Python. The continuous-time meaning of masked derivatives, the one-detector upper reconstruction, integral of the waiting law, reachable dimension, Lie algebra, classification of ordered changes, travel laws and self-coupling example include arguments outside Lean. In particular the full joint criterion in [Symmetry](Symmetry.md) is a written result. The theorem in Interfere has stronger apparatus access than the one-detector problem.

## Calculations

| Study | Code and replay text |
|---|---|
| Local changes and full-space extension | [order.py](order.py) · [Output](order.txt) |
| Two successive derivative fits | [curve.py](curve.py) · [Output](curve.txt) |
| Exact control and history dimensions | [symmetry.py](symmetry.py) · [Output](symmetry.txt) |
| Two-site register test | [witness.py](witness.py) · [Output](witness.txt) |
| Seven histories and seven continuations | [triangle.py](triangle.py) · [Output](triangle.txt) |
| Restricted controls and star weights | [sector.py](sector.py) · [Output](sector.txt) |
| One-detector learner and sharp path tests | [signs.py](signs.py) · [Output](signs.txt) |
| Reconstruction from unobserved waiting times | [events.py](events.py) · [Output](events.txt) |
| Random position readings and interference | [travel.py](travel.py) · [Output](travel.txt) |
| Field response and assigned energies | [self.py](self.py) · [Output](self.txt) |

The last five use NumPy. Triangle imports witness and events imports signs. Run from the extracted directory. The browser replays all 49 triangular probabilities against the reference to reported precision, 37 loop phases, 16 diamond patterns and 40 rates at ten widths. The scripts generate model predictions. No physical observations are included.
