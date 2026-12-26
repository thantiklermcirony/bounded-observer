# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R216 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used NumPy 2.3.5. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R216/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## What the 44 formal statements cover

| File | Theorems | Scope | Saved dependencies |
|---|---:|---|---|
| [Band](Band.lean) | 9 | Scalar square, exact intensity fraction criterion, rate inequalities, cutoff | [Log](Band-log.txt) |
| [Pair](Pair.lean) | 9 | Overlap addition, saturation loss, cost decomposition, finite error, direction of amplification, inverse identity | [Log](Pair-log.txt) |
| [Radar](Radar.lean) | 10 | Time offsets, polarization, determinant factors, nine-setting polynomial identity, threshold and resource conversions | [Log](Radar-log.txt) |
| [Law](Law.lean) | 10 | Four-speed null and tolerances, interpolation, boundary inequalities and conditional budget equivalence | [Log](Law-log.txt) |
| [Local](Local.lean) | 6 | Bounds on the amplitude derivative, mass control, and negative vacuum test | [Log](Local-log.txt) |

Law216.budget_iff takes the transport and boundary cost estimates as hypotheses. The full argument for them is in [Law](Law.md). In particular, Band216.exact_band accepts the necessary spectral inequalities and a sufficient compactness implication as hypotheses. Radar216.nine verifies the exact polynomial test after reduction to a quadratic with zero constant term. None of the files formalizes the full field dynamics. Outside Lean are the analytical existence, elliptic and spectral arguments, variational compactness, orbital stability, pulse estimates, speed asymptotics, Fourier analysis and the interpretation of a phase as a rate. The [external spectral theorem](https://math.berkeley.edu/~tataru/papers/em4.pdf#page=3) used for necessity is identified in [Band §2](Band.md).

## Calculations and failure cases

- [bounds.py](bounds.py) · [results](bounds.txt) encloses the positive root of the fraction equation, uses rigorous square-root intervals and $\pi<22/7$ to bound the trial cost, and compares the finite-rate intervals using rational arithmetic. It checks selected numerical constants from the high-speed estimates. The integral of $x^4(1-x)^4/(1+x^2)$ on $[0,1]$ equals $22/7-\pi$ by polynomial division and is positive.
- [beats.py](beats.py) · [results](beats.txt) checks a quartic identity, strict polynomial positivity, an upper bound on the averaged residual and the improvement from two spatial frequencies, plus rational guards on the two single-wave ranges. The [middle-speed result](Beats.md) refutes an extrapolation even though that extrapolation works at both ends.
- [curve.py](curve.py) · [results](curve.txt) brackets the mixed-model stationary fraction with rationals, controls the finite-charge increase in rate, verifies binding, and separates the four-speed result from every quadratic rate law.
- [test.py](test.py) · [results](test.txt) evaluates the limiting rates, inverse and finite estimates. It generates directed pulse times by finding the positive transit root in an unknown coordinate frame, and uses round-trip and skew differences to reconstruct the quantities tested. It compares these with direct calculations from the original coefficients in 160 synthetic pairs of laboratories. A separate directional example passes eight exact settings and misses the ninth. These are algebraic checks in floating point. The script does not integrate the nonlinear field equations.
- [index.html](index.html) shows **ordinary** positive rate ratios. The paper [Band](Band.md) states its interval in **squared** ratios. The browser replay compares the graph controls with the Python predictions at 91 speeds, plus four presets and nine directional tests at four widths. Numbers are rounded for display. The cutoff button selects the mathematical edge where matched rates cease to be possible.

The [charging cost](Limit.md) and [two-wave test](Beats.md) use the mixed model. The [ratio window](Band.md) and [fixed-charge test](Pair.md) use the independent phases. The pulse calculation applies to both. A successful check in either model gives no evidence that the other model was realized.
