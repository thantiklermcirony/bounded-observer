# Reproducing R355

[Guide](README.md) · [Paper](Measure.pdf) · [Source](Measure.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract the full study archive. Keep the nineteen reference directories beside Inside-R355. Use assertions. The verifier checks the manifest, archive references, local links, formal declarations, logged dependencies and selected executions. The recorded environment is Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. Numerical text is compared directly after stripping outer whitespace. Library differences may change last digits.

| Command from Inside-R355 unless specified | What it runs |
|---|---|
| **python -B verify.py --portable** | Four standard-library calculations. |
| **python -B verify.py** | All eight calculation reports, including the four numerical matrix studies. |
| **python -B verify.py --browser PATH** | Also use Playwright with a Chromium executable at PATH. BROWSER_PYTHON can point to an interpreter containing Playwright. [Viewer test](check_view.py) · [Output](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [reference Lean project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), replace PATH with the absolute Inside-R355 directory. First build InsideKernel.Law with Lake. Recompile the five study files in dependency order with warnings treated as errors. |

The reference project uses Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The formal reference, its dependencies, Python libraries and browser are external to the archive. For an offline replay install those first. The portable check requires only Python. It inspects saved Lean reports without recompiling them.

## What is formal

These five modules give 150 named results including supporting lemmas. The verifier matches the names and checks the recorded dependency lists against propext, Classical.choice and Quot.sound. Use the Lean command to rebuild in the order shown.

| Source and log | Count | Scope |
|---|---:|---|
| [Blind](Blind.lean) · [Log](Blind-log.txt) | 60 | Equal-split no-propagation criterion, paired inputs, passive histories and the phase intervention for initial changes. |
| [Clock](Clock.lean) · [Log](Clock-log.txt) | 74 | Endpoint rigidity, robustness estimates, exact class weights, explicit calibration and simultaneous finite optima. |
| [Threshold](Threshold.lean) · [Log](Threshold-log.txt) | 8 | Phase identities, threshold counts and equality of both maps from cosine calibration. |
| [Bridge](Bridge.lean) · [Log](Bridge-log.txt) | 2 | Joins the calibrated plan theorem to the two conditional maps, including spectator indices. |
| [Pace](Pace.lean) · [Log](Pace-log.txt) | 6 | Scalar support discrepancy, the minimizing mean and exact pair cost. |

The two branches of Bridge are restricted to the specified centered implementation. The spectral packet bound, geometry, conversion from continuous dynamics to clock control, asymptotic and infinite-series arguments, coherent implementation costs, statistical design, local operator decomposition, passive fields and consistency equations include written arguments outside Lean. These modules do not derive the physical premises from the programme's founding law.

## Calculations

| Study | Code and replay text |
|---|---|
| Passive packet and phase control | [local.py](local.py) · [Output](local.txt) |
| Two surfaces and their intrinsic area bounds | [traces.py](traces.py) · [Output](traces.txt) |
| Clock plan and threshold equality | [delays.py](delays.py) · [Output](delays.txt) |
| Exact prospective binomial design | [trial.py](trial.py) · [Output](trial.txt) |
| Joint propagation and threshold controls | [ride.py](ride.py) · [Output](ride.txt) |
| Rate fit and reconstructed links | [pace.py](pace.py) · [Output](pace.txt) |
| Spin and oscillator response | [field.py](field.py) · [Output](field.txt) |
| Consistency on full local algebras | [star.py](star.py) · [Output](star.txt) |

The last four use NumPy. Ride also uses SciPy and imports traces and delays. The star and field studies are distinct. The browser checks all three input settings and every level spacing across ten screen widths. No observations of nature or independent laboratory calibrations are included.
