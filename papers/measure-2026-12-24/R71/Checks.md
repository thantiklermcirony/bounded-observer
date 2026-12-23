# Reproduce R71

[Research guide](README.md) · [Manifest](SHA256SUMS.txt) · [Runner](verify.py) · [Earlier edition](../R70/Checks.md)

From the extracted Inside-Probe folder, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command verifies hashes, path coverage, local links, all 582 pinned R70 files and six Python calculations. The second adds the offline display and six Lean files. The third replays R70. Earlier guides continue the chain. Runtime installations are separate.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0. R71 also uses SymPy 1.14.0. The older R62 replay additionally uses mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit `6ab08a033f29692d52a38863426c26b85ddbd89e` on LEAN_PATH. Installed runtimes and libraries are separate. Transcript comparison is exact after trimming, so investigate any difference in versions or formatting.

## Evidence by chapter

| Chapter | Lean statements | Additional work in the chapter |
|---|---:|---|
| [Inverse](Inverse/README.md) | 33 | A connected inverse theorem and the conditional implication of hyperbolic composition. Synthetic nonconstant geometry and finite-data obstruction. |
| [Rigidity](Rigidity/README.md) | 7 | One-sided weighted bound, finite register estimate and a smooth crossing example. |
| [Signal](Signal/README.md) | 15 | Reduced Hamiltonian, two finite quantum readers, Taylor enclosures, independent ODE and Fourier diagnostics. |
| [Source](Source/README.md) | 18 | Energy transfer, general curvature coefficient, uncertainty bands and polarization control. |
| [Control](Control/README.md) | 24 | Tidal measurement, half-circuit theorem, mixed-control calibration and hidden rank. |
| [Budget](Budget/README.md) | 16 | Mean local stress conservation and an obstruction to a proposed quantum power supply. |

The 113 statements are verified with warnings treated as errors. Each file prints theorem axioms. The verifier checks the names against source declarations, compares the saved output and permits only propext, Classical.choice and Quot.sound in those lists. The [central Lean file](Inverse/Inverse.lean) includes the actual interval measurement, the outward motion and the proof from records to equality of the radial scale. Its final statement assumes the ratio law for the reconstructed metric. The other files cover specified reductions and bounds. The proofs about quantum operators, geometry, dynamics, PDE estimates and finite-data alternatives also require analytic review. None of the chapters establishes empirical truth.

Results from Python include SymPy identities, outward-rounded Arb inequalities and ordinary floating-point diagnostics. The [offline demonstration](Demo/index.html) independently uses 2,400 Runge–Kutta steps and Simpson quadrature for each selected center. Its [logic test](Demo/test.js) checks the eight endpoints, 84 slider settings, the common reading and reset against [the saved output](Demo/results.txt).

No network service is required. Numerical transcripts are compared as text after trimming. Diagnostics that depend on library versions may differ in their last printed digits. Investigate such a difference before accepting the replay.
