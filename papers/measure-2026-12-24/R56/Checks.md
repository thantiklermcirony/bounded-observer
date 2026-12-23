# R56 reproduction guide

[Start here](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Baseline requirements](Base/requirements.txt)

Run these from the extracted directory. Keep assertions enabled and preserve the exact files and line endings.

```text
python -B verify.py
python -B verify.py --lean --display
python -B verify.py --lean --display --base
```

The first two commands check this edition. The third also runs the included R55 verifier with matching flags. The R56 Python calculations use the standard library. R55 additionally needs python-flint 0.9.0. Here the versions were Python 3.12.14, Node 24.22.1, Lean 4.37.0-rc2 and Mathlib at `6ab08a033f29692d52a38863426c26b85ddbd89e`. Put the Lean toolchain on PATH and the built Mathlib and dependency libraries on LEAN_PATH. The package includes the source and compiler transcripts. It makes no downloads and omits dependencies and toolchains.

## Checks and limits

The verifier checks the file list, the SHA-256 digest of every listed file and local link targets. It reruns the nine scripts and reports any text differences. Mathematical assertions are checked independently of decimal formatting. The [display test](Selection/test.js) compares [the two-region demonstration](Selection/index.html) with direct formulas over 9,100 cases, as well as all 493 slider positions one axis at a time. The [dust display test](Shear/test.js) checks the [dust example](Shear/index.html) at all 91 settings by numerical integration.

| Computation | Scope | Output |
|---|---|---|
| [Selection](Selection/check.py) | Enclosures for false distant responses, cubic coefficient, susceptibility counterexample | [Report](Selection/results.txt) |
| [Two readings](Selection/pool.py) | Effective phase and rate, elapsed time, precision obstruction on positive rational rates | [Report](Selection/pool.txt) |
| [Shear](Shear/check.py) | Mode weights, inverse and exact example | [Report](Shear/results.txt) |
| [Plane-symmetric dust](Shear/planar.py) | Symbolic calculation of the Einstein tensor | [Report](Shear/planar.txt) |
| [Curvature test](Shear/local.py) | Hyperbolic radial integrals and error margins | [Report](Shear/local.txt) |
| [Carrier spread](Spread/check.py) | Orbital recursion, variation at boundaries, overlaps, aggregate moments, spectral leakage | [Report](Spread/results.txt) |
| [Field momentum](Field/check.py) | Coherent momentum moments, tails, ideal success from the supplied finite sums | [Report](Field/results.txt) |
| [Joint budget](joint.py) | Projection, bounds at the first scale, recoil, root and record | [Report](joint.txt) |
| [Separate clock](Time/check.py) | Derivative bounds, negative momentum leakage, gain of clock momentum and a failed alternative | [Report](Time/results.txt) |

The main [proof](Bounds.md) supplies the scaling exponents and analytic estimates. The calculations use constants from one another and from [the R55 derivation](Base/Checks.md). The field calculation reads the included interval values as fixed inputs. Use the baseline replay to regenerate them. No trial integrates a Hilbert space of this size numerically.

## 51 new Lean statements

| Source | Count | Formal content | Report |
|---|---:|---|---|
| [Selection](Selection/Selection.lean) | 10 | Cancellation implication, rate law, stability, secant formula and alternative response | [Log](Selection/Lean-log.txt) |
| [Pooling](Selection/Pooling.lean) | 6 | Common-weight coverage, affine relation, derivative and integrated rate selection | [Log](Selection/Pooling-log.txt) |
| [Shear](Shear/Shear.lean) | Mode algebra and dust identities | [Log](Shear/Lean-log.txt) |
| [Local test](Shear/Local.lean) | Inequalities, residual bounds and constant-curvature formula | [Log](Shear/Local-log.txt) |
| [Branch](Branch.lean) | 11 | Spectral scalar estimates, sharp cubic remainder and two-region identities | [Log](Lean-log.txt) |
| [Field](Field/Recoil.lean) | 5 | Fourth-moment algebra, independent centered sums, recoil inequalities | [Log](Field/Lean-log.txt) |

The compiler treats warnings as errors. The verifier compares theorem names, axiom reports and compiler output. The reported axioms are confined to `propext`, `Classical.choice` and `Quot.sound`. The 48 previously checked statements in [Base](Base/Checks.md) are counted separately. Neither set formalizes the complete chain from physical assumptions to the final probability. In particular the geometric identities and integrations, spectral-theorem step, operator comparison, response assumptions, closure of domains, physical meaning of the reference body and admissibility of local interventions are not certified by the Lean checks. There is no new observational evidence in this edition.
