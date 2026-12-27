# Reproduce R250

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R250. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R250/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs six calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Replay | Scope |
|---|---|
| [Formal file](Record.lean) · [Log](Record-log.txt) | 22 statements, with the precise assumptions visible in the types. |
| [Programmed launch](reuse.py) · [Output](reuse.txt) | Unitarity, transverse range, fresh blocks, five widths, prefix comparison, alternative input and position totals. |
| [Outward arithmetic](bounds.py) · [Output](bounds.txt) | Exact integer and fraction bounds for the three constructions and one-axis case, selected minimum rates and statistical decisions. Standard library only. |
| [Monitoring](monitor.py) · [Output](monitor.txt) | 660 random complex networks, a counterexample to general sharpness and the compact device's monitored rate. |
| [Two-step tester](bench.py) · [Output](bench.txt) | Matrix exponential of a three-position clock with a reversible dump. All ordered distinct choices of the two hidden axes for each budget. |
| [Resolution](resolution.py) · [Output](resolution.txt) | Limiting integral, 400 perturbation checks and small-sample thresholds. |
| [Inverse test](reverse.py) · [Output](reverse.txt) | Tagged coherent preparation, negative control, Fourier measurement, 200 random complex unitaries and conservative costs. |

The interactive display uses double precision for the chart, rounded launch data from the simulation and no external dependencies. Use the rational certificate for confidence thresholds. The verifier tests the controls against the saved numerical targets. The local archive does not bundle Python, Lean, Mathlib or a browser.

## Lean coverage

The file proves the matrix recursion for the surviving covariance given the hidden row identities, the trace relation and the coarse dimension bound given probability accounting. It checks an exponential tangent inequality, weighted summation by parts, the flattened bound from the needed log prefixes and the resulting lower return estimate. It also verifies scalar overlap and reset identities, the independent-trial comparison, local rotation and pairing algebra, two small overlap bounds, the exact two-mode fraction, propagation of a detector bound, geometric-sum cancellation and the final coherent tail comparison.

The derivation of quantum descriptions from the programme's earlier law is not used as a Lean premise. The file imports that project for compatibility. It does not verify the operational identification of the blocks, program synthesis, SVD or exterior-volume argument, grouped projection construction, the Klyachko correspondence, the interval program, calibration stability, asymptotics or the complete circuit. Those are analytical arguments, dependencies or checks in the accompanying text. The R249 clock factor is inherited and not replayed here.

## How to challenge this package

1. Test the inverse-image volume argument for complex, noncommuting contractions. Keep the ordering of right singular directions and prefixes explicit.
2. Check the group trace and per-coordinate slot limits in [the construction](Sharp.md). The simpler claim that every pooled spectrum is attainable is false.
3. Change a single assumption. In particular, compare tagged and untagged settings, an unobserved wave and a sequence of projections, or slow routes and rails carried alongside the front.
4. Rebuild the two-step circuit independently. The trial denominator includes late starts. State which degrees of freedom the tester uses and whether any of them can feed the device.

The 5% thresholds apply to the specified ideal procedures. The bound on capacity is conditional on the model and on correct detector calibration. Verification is local and internal. No independent expert or laboratory validation is implied.
