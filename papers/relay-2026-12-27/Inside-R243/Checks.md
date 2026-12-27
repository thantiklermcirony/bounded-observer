# Reproduce R243

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R243. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5 and SymPy 1.14.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R243/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs eight calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

[Record.lean](Record.lean) imports the project's exchange law. [Record-log.txt](Record-log.txt) lists the dependencies of each of its 26 theorems. The verifier rejects any listed axiom beyond propext, Classical.choice and Quot.sound. Reading a saved report checks its format and contents. Choose --lean to reproduce it.

| Lean declarations | Scope |
|---|---|
| whole_blind, full_visibility, loop_phase, fine_phase, finite_scan, response_obstruction | Cyclicity, saturation and the finite obstruction for the unweighted law, including a positive lower bound on gain |
| determinant_join, read_coefficient, finite_tilt, no_surplus, measured_contact | Two by two algebra and the interior contact implication given positivity, a ceiling and concavity |
| gibbs_tangent, spectral_bound, aggregate_cost, path_cost, missing_weight, visible_cost | Entropy and leakage inequalities given the stated scalar, spectral or moment bounds |
| packet_ratio, parity_balance, pulse_test | Inversion, cancellation condition and separation of supplied interval endpoints |
| scan_slip, shifted_loss | Scalar losses in phase scans |
| all_trips, excursion_count | Induction on permitted words from the order law, and counting the extra levels assuming shifted membership |
| seven_directions, recurrence_window | Contradiction from the supplied numerical bounds, and propagation given a linear recurrence |

The continuous field calculations, extraction of the shift law from frequencies, spectral path and trace estimates, and the filter leakage proof are arguments in the notes. They would require further formalization to certify the entire result in Lean.

## Calculations

| Argument | Computation | Saved output |
|---|---|---|
| [Dual](Dual.md) | [Isolated twist, on-shell amplitudes and kinematic domain](dual.py) | [dual.txt](dual.txt) |
| [Exchange](Exchange.md) | [Gravity, packet and frequency checks](exchange.py) | [exchange.txt](exchange.txt) |
| [Packets](Packets.md) | [Mode evolution, finite packets and gain changes](packets.py) | [packets.txt](packets.txt) |
| [Tilt](Tilt.md) | [Rational enclosures on a clock background](tilt.py) | [tilt.txt](tilt.txt) |
| [Geometry](Geometry.md) and [Pulse](Pulse.md) | [Frame changes, retarded kernel and reflection](pulse.py) | [pulse.txt](pulse.txt) |
| [Observer](Observer.md) and [Cost](Cost.md) | [Phase scans, Gibbs weights, moments and entropy](observer.py) | [observer.txt](observer.txt) |
| [Journeys](Journeys.md) | [Ranges, exact and perturbed words, grade sets](journeys.py) | [journeys.txt](journeys.txt) |
| [Finite](Finite.md) | [Integer filter, rational certificate and matrix checks](finite.py) | [finite.txt](finite.txt) |

The [example](example.csv) and [control](control.csv) are synthetic lower bounds. To run them individually use

~~~console
python -B finite.py example.csv
python -B finite.py control.csv
~~~

The first excludes dimensions one through six under the specified assumptions. The second is inconclusive. For observations, lower bounds would need to hold simultaneously and include calibration and control errors. The program cannot infer such bounds from counts.
