# Reproduce R271

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R271. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R271/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs four calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Calculation | Independent check or output |
|---|---|
| [edge.py](edge.py) | [Circuit reconstruction](edge.txt) with complex transpose check, three random seeds and all 16 mean values |
| [slots.py](slots.py) | [Exact linear programming](slots.txt), explicit isometries and 1,274 spectra |
| [entropy.py](entropy.py) | [480 permutations](entropy.txt), entropy identities and two-defect examples |
| [bridge.py](bridge.py) | [The same circuits under different resource bounds](bridge.txt), including the explicit 1,024-level witnesses |
| [Record.lean](Record.lean) | [17 dependency reports](Record-log.txt) |

The formal subset covers a Gram transpose identity, the diagonal projective bound and witness, scalar reset and filter bounds, parts of the rank and memory arguments, the finite log-sum inequality and the entropy lower bound on an event diagonal. It does not formalize the entire circuit, spectral optimization, dephasing, saturation or physical interpretation. Scripts use numerical linear algebra except for the optimization on small integer-weight lists, which uses rational arithmetic with floating-point witness checks.

The HTML comparison uses rounded means and an analytic two-defect example. All three seeds use specific wire and gate choices. No data are read from a private draft during replay. Rounding of spectral tails may depend on the numerical libraries. Read [Context](Context.md) before interpreting these examples.
