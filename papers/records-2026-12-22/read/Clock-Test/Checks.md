[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Test/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the clock and memory tests

[Guide](README.md) · [Verifier](../../collection/Clock-Test/verify.py) · [Manifest](../../collection/Clock-Test/SHA256SUMS.txt)

Extract all directories together and enter Clock-Test. The interactive page works offline. Tested on Windows with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Numba 0.63.1, llvmlite 0.46.0, python-flint 0.9.0 and mpmath 1.3.0. Set OPENBLAS_NUM_THREADS and OMP_NUM_THREADS to 2. For the formal checks use Lean 4.37.0-rc2 with Mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies on LEAN_PATH.

    python -m pip install numpy==2.3.5 scipy==1.17.0 numba==0.63.1 llvmlite==0.46.0 python-flint==0.9.0 mpmath==1.3.0
    python -B verify.py
    python -B verify.py --lean --full --previous

The default verifies the available manifest, links, two chart data sets, formal logs, and the first three calculations below. Full adds the four more expensive calculations, including the raw tick records, and reproduces one simulation stream of each type. It checks saved output exactly in the tested environment. Changes of processor, libraries or threading can change last digits or entire Monte Carlo sequences. The previous option runs the [Measurement verifier](../../collection/Measurement/verify.py) with its default checks. Earlier chapters retain their own tests and dependencies.

| Calculation | What it covers |
|---|---|
| [compare.py](../../collection/Clock-Test/compare.py) · [output](../../collection/Clock-Test/compare.txt) | 48 fresh charged streams and 32 spin streams. Reuses the earlier code and the original smaller and doubled rings as controls. Paired errors account for the common starting data. |
| [rotor.py](../../collection/Clock-Test/rotor.py) · [output](../../collection/Clock-Test/rotor.txt) | Coupled angular basis, state counts, symmetry, singlet control, angular quadrature, noncommuting matrix derivatives. |
| [rotation.py](../../collection/Clock-Test/rotation.py) · [output](../../collection/Clock-Test/rotation.txt) | Two-level thermal perturbation theory, pure-basis control, physical rotations, pressure-bound failure and repair. |
| [phase.py](../../collection/Clock-Test/phase.py) · [output](../../collection/Clock-Test/phase.txt) | Compare charge reconstruction against finite clock positions from the [coupled equations](../../collection/Clock-Test/coupled.py). |
| [release.py](../../collection/Clock-Test/release.py) · [output](../../collection/Clock-Test/release.txt) · [positions](../../collection/Clock-Test/ticks.txt) | Two metric transports, matched-rate cancellation, fourth derivative, forecast at a third speed, rounding, angular cutoff and integration sensitivity. [Reader](../../collection/Clock-Test/reader.py) |
| [register.py](../../collection/Clock-Test/register.py) · [output](../../collection/Clock-Test/register.txt) | Recompute both histories at fixed area with clock momentum variance included in stress. Includes the weaker energy-only bound and the real-coordinate Gaussian comparison. |
| [bit.py](../../collection/Clock-Test/bit.py) · [output](../../collection/Clock-Test/bit.txt) | Stronger bound using the spread, calibration at cutoff 7, memory evolution at 8 and 9, both orientations, no-pulse control, pulse timing and integration step. |

The [charge histograms](../../collection/Clock-Test/charge.txt) and [spin blocks](../../collection/Clock-Test/spin.txt) are JSON lines with the conventions in the [previous record guide](../Measurement/Checks.md). Generate every stream with [stretch.py](../../collection/Clock-Test/stretch.py) using new file names. Compare those files against the supplied records. The generators use independent seeds, except that a replay deliberately repeats the original seed. The model and earlier benchmarks were known before these analyses.

    python -B stretch.py charge fresh-charge.txt 6
    python -B stretch.py spin fresh-spin.txt 3

## Formal scope

* [Clock.lean](../../collection/Clock-Test/Clock.lean) and [its log](../../collection/Clock-Test/Clock-log.txt) contain eight statements on eliminating the Einstein constraint, the two-level spectrum, derivatives and the initial cubic separation. The hypotheses include the dynamical equations and regularity.
* [Tangent.lean](../../collection/Clock-Test/Tangent.lean) and [its log](../../collection/Clock-Test/Tangent-log.txt) contain five statements on the global cosine inequality and its finite weighted average. The proved range extends through π. The application uses the interval through π/2. The expectation argument for general momentum distributions follows by integrating the same pointwise bound.

The Lean option recompiles both files with warnings treated as errors. No formal proof covers the entire spin representation, numerical discretization, quantum discrimination formula, clock preparation or physical validity of the assumed couplings. The [written arguments](Field.md) and [cost calculation](Memory.md) state these separately.

A manifest protects the archived file contents against accidental changes. It gives no independent validation of the theory. Older archived papers may contain hypotheses superseded in this chapter. In particular, use the large-grid comparison only with the qualification in the [first section](Field.md).
