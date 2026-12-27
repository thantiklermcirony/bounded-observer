# Reproduce R279

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R279. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, CVXPY 1.7.5, Clarabel 0.11.1 and SymPy 1.14.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R279/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs eleven calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Source | Saved result and scope |
|---|---|
| [Record.lean](Record.lean) | [22 dependency reports](Record-log.txt) on the matrix embedding, spectral inequality, averaged upper certificate and binomial convolution |
| [charged.py](charged.py) | [425 comparisons](charged.txt) including full pointer matrices for the accessible tests |
| [history.py](history.py) | [Joint records](history.txt) with varying memory, reference word products and a restricted family |
| [gaps.py](gaps.py) | [81 exact certificates](gaps.txt), 243 mixed or pure checks, 135 local measurement checks, 90 numerical optima, 45 scale comparisons |
| [certify.py](certify.py) | [Hypothetical counts](certify.txt) and one-sided error allowance |
| [luders.py](luders.py) | [Ten chain sizes](luders.txt), deterministic half-diamond errors and witnesses |
| [herald.py](herald.py) | [Exact success models](herald.txt) checked against linear programs, including batch and online requirements |
| [rails.py](rails.py) | [Fermionic simulations](rails.txt) for passive detectors and 15 settings |
| [extra.py](extra.py) | [Four-gate circuits](extra.txt) with pair and triple marginal checks |
| [sphere.py](sphere.py), [frames.py](frames.py), [noisy.py](noisy.py) | R278 [orientations](sphere.txt), [exact fourth moments](frames.txt) and [imperfect omission](noisy.txt) |
| [bell.py](bell.py), [chart.py](chart.py) | Shared definitions and regeneration of the [offline experiment](index.html) |

The four device scripts include their detailed proofs in the opening source notes. The exact finite certificate arithmetic uses Python fractions. The conic comparisons reconstruct a trial vector and a weighted-matrix upper bound, checking agreement within 0.000003. The numerical instrument checks use floating point. Saved text is compared exactly in the reference environment. Platform, library and rounding differences may require inspection. Browser replay compares all 2,016 selectable gap and size combinations and 201 real overlaps at each of four widths against regenerated data.

The auxiliary R278 papers [Reader](Reader.md), [Every](Every.md) and [Optimum](Optimum.md) reproduce the underlying experiment with archive links adapted. The four shared Python files above from R278 are reused. Full R278 archive SHA-256 is 39cda495a3e4cef0242f275575e43bc39104257805f7492736d3f69f0226c1b4. The current Lean file concerns R279 only.

The formal proof gives the charge-conserving lift on its central band, adjoint and product, the weighted real quadratic loss identity, its upper-bound implication and the mirrored convolution floor with equality at long gaps. The charge indexing of each particular dual matrix, its recurrence, physical implementations, confidence statements, calibration assumptions, prior literature correspondence and device classifications are not formally verified end to end. No private correspondence or experimental data are included.
