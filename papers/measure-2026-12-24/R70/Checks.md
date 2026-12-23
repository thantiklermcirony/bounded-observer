# Reproduce R70

[Research guide](README.md) · [Manifest](SHA256SUMS.txt) · [Runner](verify.py) · [Earlier edition](../R69/Checks.md)

From the extracted Inside-Carrier directory, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks the file list, SHA-256 digests, local links, all 529 pinned R69 files and nine new Python calculations against their transcripts. The second adds the offline display under Node and nine Lean files. The third replays R69. [The earlier verification guide](../R69/Checks.md) continues the chain.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0. R70 also uses SymPy 1.14.0. The older R62 replay additionally uses mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit `6ab08a033f29692d52a38863426c26b85ddbd89e` on LEAN_PATH. Installed runtimes and libraries are separate. Transcript comparison is exact after trimming, so investigate any difference in versions or formatting.

## What is checked

| Chapter | Lean statements | Other checks |
|---|---:|---|
| [Clock](Clock/README.md) | 12 | Energy bounds, odd signals, pilot inversion and acceleration |
| [Front](Front/README.md) | 14 | Scalar tails, spinor phases, finite support and pressure diagnostics |
| [Letters](Letters/README.md) | 13 | Sign thresholds, codes, Gram matrices and parity sectors |
| [Light](Light/README.md) | 18 | Maxwell stress, propagation thresholds and detector response |
| [Quantum](Quantum/README.md) | 12 | Detector variance, coherent pulses and high-frequency tails |
| [Residue](Residue/README.md) | 16 | Transport gates and joint restoration bounds |
| [Twin](Twin/README.md) | 10 | Independent four-dimensional curvature check, pilot identities and failed control |
| [Wave](Wave/README.md) | 9 | Four-dimensional curvature, profile normalization, delay and drift |
| [Window](Window/README.md) | 11 | Radial averages, causal support, drift removal and wrong-law controls |

The **115 statements** are local mathematical steps. Each Lean file lists its theorem dependencies. The runner compiles with warnings as errors, compares the transcript, checks theorem names and counts, and checks the printed axioms against propext, Classical.choice and Quot.sound. These checks cover the algebra stated in those files. The analytic PDE, geometry, quantum field, coding and physical arguments require separate review. Python tests distinguish symbolic work, interval enclosures and floating-point diagnostics. Agreement between two numerical methods alone cannot prove a continuum claim.

The [offline demonstration](Demo/index.html) uses fourth-order Runge–Kutta integration of the two order-zero Bessel waves from the midpoint and Simpson quadrature. The [test](Demo/test.js) checks both integrals against the analytic result, the energies and 162 sign changes. [Results](Demo/results.txt) are saved. No network service is required.
