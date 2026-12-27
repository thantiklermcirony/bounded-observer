# Reproduce R267

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R267. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R267/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs sixteen calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

The first seven scripts are the new calculations. The remaining nine are included from the R266 dependency chain and are replayed as well.

| Script | Subject | Log |
|---|---|---|
| [counts.py](counts.py) | Reconstruction and two-tick joint test | [counts.txt](counts.txt) |
| [parity.py](parity.py) | Position-only two-carrier records | [parity.txt](parity.txt) |
| [precision.py](precision.py) | Trial budgets and crossover | [precision.txt](precision.txt) |
| [cost.py](cost.py) | Free-flight parity response | [cost.txt](cost.txt) |
| [exchange.py](exchange.py) | Comparison preserving species counts | [exchange.txt](exchange.txt) |
| [charge.py](charge.py) | Conserved pulse and actuator loophole | [charge.txt](charge.txt) |
| [noise.py](noise.py) | Approximate agreement at three speeds of propagation | [noise.txt](noise.txt) |
| [stay.py](stay.py) | Earlier calibrated stay step | [stay.txt](stay.txt) |
| [beat.py](beat.py) | Earlier angle clock | [beat.txt](beat.txt) |
| [contact.py](contact.py) | Earlier weak single-clock experiment | [contact.txt](contact.txt) |
| [twin.py](twin.py) | Earlier four clock outcomes | [twin.txt](twin.txt) |
| [implementation.py](implementation.py) | Earlier matched-derivative comparison | [implementation.txt](implementation.txt) |
| [scale.py](scale.py) | Earlier rate tests | [scale.txt](scale.txt) |
| [three.py](three.py) | Earlier three-carrier comparison | [three.txt](three.txt) |
| [meet.py](meet.py) | Base spectral law | [meet.txt](meet.txt) |
| [archive.py](archive.py) | Base finite detector | [archive.txt](archive.txt) |

The browser pass tests every integer angle on the first panel against direct two-body propagation, checks selected velocity and strength combinations against the interval formula, and compares the budgets against the saved table. It checks for overflow at 320, 390, 800 and 1280 pixels. No remote scripts are required by the interactive page.

## Formal scope

[Record.lean](Record.lean) has [28 dependency reports](Record-log.txt). The first theorem applies the one-law reconstruction for a finite web with identity weights two. It derives the local dimensions and the trace expression for pairwise echoes. The file also checks interference terms of the two-step matrices, the three remaining product branches, recovery of the count parameters, sign propagation on a connected relation, the obstruction to three orthogonal vectors in two dimensions, phase and interval identities, and the bound used to choose the reference.

The onsite block in the formal inner-product calculations has its common factor of the imaginary unit removed. Both alternatives have one stay, so the factor cancels. The complex tensor formula uses unnormalized traces. Dividing them by the input dimensions gives the probability convention of [Counts](Counts.md).

The graph interpretation, model selection, unitary normal form, all-history argument, spectrum and limit, statistical cost estimates and physical access assumptions include paper arguments. Replaying a finite simulation does not establish convergence, and checking a derived identity in Lean does not prove its assumptions hold physically.

## Dependencies

[Meet](Meet.md), [Archive](Archive.md), [Stay](Stay.md), [Beat](Beat.md), [Scale](Scale.md), [Three](Three.md), [Contact](Contact.md) and [Implementation](Implementation.md) are retained as preceding studies. Their guide links return to this edition. [Basis](Basis.md) links the original formal project and references on unitary support and equivalence. The main results and the numerical work remain available for outside review.

## Earlier Lean sources

For the inherited papers this archive also includes [R266 formal work](Record266.lean) with [its 29 dependency reports](Record266-log.txt). Lean replay checks these separately. They are excluded from the new statement count.
