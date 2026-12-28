# Reproducing R359

[Guide](README.md) · [Paper](Contact.pdf) · [Source](Paper.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract the full study archive. Keep the twenty-four reference directories beside Inside-R359. Use assertions. The verifier checks the manifest, archive references, local links, formal declarations, logged dependencies and selected executions. The recorded environment is Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. Numerical text is compared directly after stripping outer whitespace. Library differences may change last digits.

| Command from Inside-R359 unless specified | What it runs |
|---|---|
| **python -B verify.py --portable** | Three standard-library calculations. |
| **python -B verify.py** | All ten calculation reports, including seven using NumPy and some using SciPy. |
| **python -B verify.py --browser PATH** | Also use Playwright with a Chromium executable at PATH. BROWSER_PYTHON can point to an interpreter containing Playwright. [Viewer test](check_view.py) · [Output](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [reference Lean project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), replace PATH with the absolute Inside-R359 directory. Recompile the five study files in dependency order with warnings treated as errors. |

The reference project uses Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The formal reference, its dependencies, Python libraries and browser are external to the archive. For an offline replay install those first. The portable check requires only Python. It inspects saved Lean reports without recompiling them.

## What is formal

Five modules contain 41 named results including supporting lemmas. The verifier checks every declaration in the reports for reliance on at most propext, Classical.choice and Quot.sound. Lean mode rebuilds all five modules.

| Source and log | Count | Scope |
|---|---:|---|
| [Contact](Contact.lean) · [Log](Contact-log.txt) | 7 | Four surviving cases, scalar saturation, uniform moments, product and angular constraints and the sign-change count. |
| [Ceiling](Ceiling.lean) · [Log](Ceiling-log.txt) | 9 | Sixteen cases, product upper bounds, feasibility, norm compensation, the attaining masses and hidden example. |
| [Joint](Joint.lean) · [Log](Joint-log.txt) | 9 | Norm and covariance bounds, sign control, stability and the attaining population inequalities. |
| [Batch](Batch.lean) · [Log](Batch-log.txt) | 8 | Finite-weight optimization, joint flag covariance and independence thresholds. |
| [Record](Record.lean) · [Log](Record-log.txt) | 8 | Parity, sector weights, guessing accuracy and elementary ratio estimates. |

The operator and channel reductions, assumptions connecting the laboratory to the model, entropy and recovery results, continuous-time bound, finite-sample reasoning and battery construction include written arguments outside Lean. The checks do not amount to a complete formalization of the papers. No new laboratory data or independent physical review are claimed.

## Calculations

| Study | Code and replay text |
|---|---|
| Exact statistical certificates, scorer fixtures and polynomial proof | [trial.py](trial.py) · [Report](trial.txt) |
| Common spectra and incomparable examples | [supply.py](supply.py) · [Report](supply.txt) |
| Simultaneous preparation and population ratios | [batch.py](batch.py) · [Report](batch.txt) |
| Uniform controls and slot assignments | [slots.py](slots.py) · [Report](slots.txt) |
| Single-reader trajectory and exact binomial tests | [record.py](record.py) · [Report](record.txt) |
| Borrowing orientation and feedback | [reuse.py](reuse.py) · [Report](reuse.txt) |
| Observable covariance, exact examples, failed averaging | [joint.py](joint.py) · [Report](joint.txt) |
| Independent linear optimization and paired channel constructions | [ceiling.py](ceiling.py) · [Report](ceiling.txt) |
| Uniform replacement, singular counterexample and interaction bounds | [contact.py](contact.py) · [Report](contact.txt) |
| Finite clock, energy shell and paired settings | [drive.py](drive.py) · [Report](drive.txt) |

The first three reports require only Python. Keep all scripts together for local imports. The browser check covers ten widths, 1,029 control combinations, all 144 cells of a counterexample under two conventions, keyboard navigation and both supply states. Numerical runs are synthetic examples. The scorer functions take aggregate counts and cannot verify an experiment’s acquisition protocol.
