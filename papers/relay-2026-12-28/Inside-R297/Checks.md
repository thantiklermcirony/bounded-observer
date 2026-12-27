# Reproduce R297

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R297. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and mpmath 1.3.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. Record.lean imports only Mathlib. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R297/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs four calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

The 29 [Lean declarations](Record.lean) and [saved dependencies](Record-log.txt) cover the scalar reset law, two-length theorem, quantitative gain bounds, pooled expansion, tree fixed-point equations, finite signed-sum support test, and paired implication given moment assumptions. The formal proof does not construct random trees, derive statistical sampling conditions, formalize the quadrature rule or prove the full physics of the device.

| Calculation | Source | Saved result |
|---|---|---|
| Exact scalar examples, mixture inequalities and quadrature at 130 decimal digits of working precision | [split.py](split.py) | [Results](split.txt) |
| Forward, reversed, stirred and monitored transitions | [balance.py](balance.py) | [Results](balance.txt) |
| Collective and serial rules, energy shells and symmetry counts | [together.py](together.py) | [Results](together.txt) |
| Order interference, two-copy comparison and random rotations | [order.py](order.py) | [Results](order.txt) |

The [interactive comparison](chart.py) sets differences known to vanish analytically to zero after checking the numerical residual below 1e-80. Other simulated differences shown in the page data are strictly positive. The page is checked against recalculated arrays at every displayed setting, with four browser widths. The script results are synthetic. Mathematical arguments for all model sizes are separate from numerical examples.
