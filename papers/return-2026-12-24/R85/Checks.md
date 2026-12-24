# Verify the R85 edition

[Overview](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Baseline guide](../R84/Checks.md)

Extract into a short local path to accommodate earlier editions. From the folder containing this document, use Python with assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
~~~

Portable mode checks the inventory, pinned [R84 edition](../R84/README.md), internal links and named Lean reports. Default mode also reruns the six current Python scripts. Full mode rebuilds three Lean files with warnings treated as errors, compares the axiom reports, and checks the model and control events of the interactive page with Node fixture elements. It does not test browser rendering or replay all earlier editions.

| Study | Verification performed | Lean reports |
|---|---|---:|
| [Contact](Contact/README.md) | [Rational identities and finite shell examples](Contact/results.txt) | Written proof |
| [Interpolation](Interpolation/README.md) | [Exact rational grids and resonance counts](Interpolation/results.txt) | Written proof |
| [Rate](Rate/README.md) | [Single-pole and mixed-contact checks](Rate/results.txt) | [6](Rate/Lean-log.txt) |
| [Rival](Rival/README.md) | [Interval error and finite factorizations](Rival/results.txt) | Written proof |
| [Delay](Delay/README.md) | [Continuation identities, quadrature and timing](Delay/results.txt) | [7](Delay/Lean-log.txt) |
| [Flight](Flight/README.md) | [Rational margins, complex amplitudes and packets](Flight/results.txt) | [6](Flight/Lean-log.txt) |
| [Interactive comparison](Demo/index.html) | [Events and numerical examples](Demo/checks.txt) | None |

These 19 Lean reports check the specific reductions in each file, including the Gram estimate, two possible determinant eliminations, paired two-bit score and clock bounds. They do not formalize the full analytic proof or the physical measurement assumptions. The general interpolation construction, complex analysis, extremal orders, quadrature and scattering interpretation rely on the written arguments. A consistent calculation alone cannot demonstrate that the physical world realizes a model.

The current checks use Python 3.12.14, mpmath 1.3.0, Node 24.22.1 and Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies on LEAN_PATH. Use the [baseline instructions](../R84/Checks.md) for earlier work. Runtimes and mathlib are external. Exact text comparison of floating point reports can be platform sensitive. The inventory detects accidental changes relative to this local edition. No external signature or independent scientific review is implied.
