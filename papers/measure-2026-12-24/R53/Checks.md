# Reproducing R53

[Research guide](README.md) · [Verifier](verify.py) · [SHA-256 manifest](SHA256SUMS.txt)

Run in the extracted directory with Python and NumPy. Keep assertions enabled.

```text
python -B verify.py
python -B verify.py --display
python -B verify.py --display --lean
```

The last command includes all checks. Versions used here were Python 3.12.14, NumPy 2.3.5, Node 24.22.1, Lean 4.37.0-rc2 and Mathlib commit `6ab08a033f29692d52a38863426c26b85ddbd89e`. No download is performed. For the Lean run put that toolchain on PATH and make the Mathlib and dependency build directories available on LEAN_PATH. Alternatively run each Lean file in an existing matching Mathlib project via `lake env lean -DwarningAsError=true path/to/File.lean`. The two offline displays can be opened directly. Keep the Field folder with its samples.js file.

## What is verified

The verifier checks the file set and digests, resolves local Markdown and HTML links and runs all eight calculations. It reports any transcript differences, which can reflect numerical library changes. It regenerates the field display data in a temporary copy and checks numerical agreement. Each calculation runs its own assertions. With the display option, Node checks the [two-lab controls](test.js) and [spatial curves](Field/test.js). The two displays were also inspected in Chrome at desktop and phone widths.

| Calculation | Main check | Saved run |
|---|---|---|
| [Finite device](check.py) | Exact moments and inequalities, then separate root integration and state amplitudes | [Output](results.txt) |
| [Independent timing](Timing/check.py) | Polynomial integrals, pulse and pressure tolerances, light horizon | [Output](Timing/results.txt) |
| [Passive redshift](Passive/check.py) | Two protected signs with three redshift powers | [Output](Passive/results.txt) |
| [Exterior](Exterior/check.py) | Adaptive instruments, classical labels and limits of scalar clocks | [Output](Exterior/results.txt) |
| [Regrouping](Cells/check.py) | Variance, interference and loss of initial data | [Output](Cells/results.txt) |
| [Linear response](Field/check.py) | Spatial and temporal refinement, mean and endpoint cancellation | [Output](Field/results.txt) |
| [Visibility](Visibility/check.py) | Two finite profiles, oscillator normalization, endpoint and tail estimates | [Output](Visibility/results.txt) |
| [Stored memory](Visibility/meter.py) | Rational control and displacement bounds over all harmonics | [Output](Visibility/meter.txt) |

## Scope of formal proofs

With the Lean option, the verifier compiles the three listed sources with warnings treated as errors, checks declaration counts and matches the reported dependencies against the compiler transcripts. The allowed axioms are propext, Classical.choice and Quot.sound.

| Lean source | Statements | Content |
|---|---:|---|
| [Gate](Gate.lean) · [Log](Lean-log.txt) | 8 | Root identities, error bounds, ideal read algebra, minimax discrepancy and pressure slope |
| [Rigidity](Rigidity/Rigidity.lean) · [Log](Rigidity/Lean-log.txt) | 13 | Affine stability and uniqueness, short quadrature test and strict concavity on an energy rectangle |
| [Field](Field/Response.lean) · [Log](Field/Lean-log.txt) | 12 | Pointwise identities for the constraints, pressure source, wave reduction, quadratic response and cone flux |

The 33 statements prove selected mathematical steps. They do not formalize the entire continuum derivation, wave existence, the quantum representation, spacelike preparation assumptions or feasibility of the devices. There is no experimental dataset. All numbers are synthetic evaluations of stated laws.

A probability smaller than machine precision in [the finite example](Switch.md) is bounded by the analytic inequalities. The numerical replay only checks normalizations, phase conventions and behavior across the design range. Near-zero residuals in the spatial replay do not replace the [support proof](Field/README.md). The nearby interference estimates use time refinement and mode bounds, without a validated interval enclosure of the full numerical time evolution.
