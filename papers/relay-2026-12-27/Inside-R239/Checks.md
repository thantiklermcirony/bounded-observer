# Reproduce R239

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Interactive experiment](index.html)

Extract the ZIP into a fresh directory and work inside Inside-R239. Use Python with UTF-8 and assertions enabled. The inventory mode needs only the standard library. The calculation replay used Python 3.12.14, NumPy 2.3.5 and SymPy 1.14.0. Browser tests use Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies available for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R239/verify.py --lean
~~~

Combine the two optional flags for the full test. The verifier compares file hashes, links and dependency reports. In full mode it also compares the printed outputs with the saved transcripts. The optional Lean pass recompiles with warnings treated as errors. The optional browser pass checks four viewport widths and sweeps the controls against the formulas. Floating-point results are rounded for comparison. Inspect differing outputs when running with different library versions.

## What the 41 Lean statements check

[Source](Record.lean) · [Axiom reports](Record-log.txt)

* 1–7 give coefficient extraction, consequences of metric compatibility and the flat ambient obstruction after supplying the covariant derivative identities.
* 8–12 check Ricci substitutions, an exponent and a null-crossing identity.
* 13–18 check the expansion cost, square inequality, optimization and deadline. Statement 26 proves the continuous duration inequality from differentiable real paths and their stated differential laws, by monotonicity.
* 19–25 check orientation symmetry, exact gain, the two-sign readout, average error and an error bound.
* 27–29 give the finite chord and Gauss estimates after the bounds from differentiation and integration are supplied.
* 30–37 cover the two-rate floor, exact selection, the odd part of a residual, balanced errors, the clock split, curvature sign test and transverse stress obstruction.
* 38–41 verify the projected determinant at light speed, the faster root, impossibility of real axial frequency and the resulting incompatibility under the stated necessary conditions.

The full tensor derivations, Euler–Lagrange variations, functional analysis, existence statements and interpretations are written proofs for review. Lean does not certify these whole manuscripts. The verifier rejects proof placeholders and checks the printed dependency reports against the usual classical Lean axioms.

## Replay map

| Manuscript | Calculation | Saved result |
|---|---|---|
| [Rigidity](Rigidity.md) | [Tensor identities, general map and moving observers](geometry.py) | [geometry.txt](geometry.txt) |
| [Receiver](Receiver.md) | [Eight-component unitary propagation, energy cost, flat embeddings](turns.py) | [turns.txt](turns.txt) |
| [Forms](Forms.md) | [Maxwell stress, rate intervention, clock reversal](forms.py) | [forms.txt](forms.txt) |
| [Material](Material.md) | [Anisotropic Ricci, winding averages and principal modes](shear.py) | [shear.txt](shear.txt) |
| [Limits](Limits.md) | [Sideways and forward propagation](limits.py) | [limits.txt](limits.txt) |
| [Memory](Memory.md) | [Kernel, inverse, moment observer and deadlines](memory.py) | [memory.txt](memory.txt) |
| [Control](Control.md) | [Rotor and clock propagation](control.py) | [control.txt](control.txt) |
| [Network](Network.md) | [Autonomous transport and error bounds](network.py) | [network.txt](network.txt) |
| [Delay](Delay.md) | [Geometric timing and late record bounds](delay.py) | [delay.txt](delay.txt) |

The eight-state numerical propagation uses finite time slices and twice continuously differentiable turns. Its overlapping-copy examples are approximate. The early and late nonoverlapping cases have exact analytical answers. The speed example uses $A=0$ and thus ordinary station proper time. The page displays ideal algebraic predictions for knobs defined in the manuscripts. It contains no measurements of physical observers.
