# Reproduce R291

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R291. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R291/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs nineteen calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

[Record.lean](Record.lean) and the [compiler log](Record-log.txt) cover 36 selected statements. The formal portion includes decision inequalities, sign barriers for transfer, the width consequence under moment assumptions, bounds with moment defects, transport estimates, the divisibility step from polynomial factors, binary leakage inequalities and numerical consequences for the 12-reading test. The operator reductions, approximation duality, asymptotics, circuit optimization arguments, spectral realization, phase winding and interval proof are paper arguments. The entire research claim has not been formalized.

| Evidence | Source | Saved result |
|---|---|---|
| First possible decision deadline | [first.py](first.py) | [first.txt](first.txt) |
| Twelve-call construction and lower bound from R290 | [bare.py](bare.py) | [bare.txt](bare.txt) |
| Seven calls plus a known reader | [seven.py](seven.py) | [seven.txt](seven.txt) |
| Exact eight-call program and reader costs | [load.py](load.py) | [load.txt](load.txt) |
| Combined call lower bounds | [cost.py](cost.py) | [cost.txt](cost.txt) |
| Compressed energy grids and timing tests | [spectral.py](spectral.py) | [spectral.txt](spectral.txt) |
| High-probability transfer construction and proof | [edge.py](edge.py) | [edge.txt](edge.txt) |
| Rational approximation certificates | [cert.py](cert.py) | [cert.txt](cert.txt) |
| Full clock and device evolution | [apparatus.py](apparatus.py) | [apparatus.txt](apparatus.txt) |
| Integer proof for the rounded 96-link table | [integer.py](integer.py) | [integer.txt](integer.txt) |
| Endpoint trial probabilities | [trials.py](trials.py) | [trials.txt](trials.txt) |
| Transport resources and missing couplings | [locality.py](locality.py) | [locality.txt](locality.txt) |
| Full dimension theorem and constructions | [multiplicity.py](multiplicity.py) | [multiplicity.txt](multiplicity.txt) |
| Independent arithmetic and explicit even clocks | [ledger.py](ledger.py) | [ledger.txt](ledger.txt) |
| Stronger Hermitian and positivity obstructions | [nextwidth.py](nextwidth.py) | [nextwidth.txt](nextwidth.txt) |
| Winding proof and sharpness examples | [nearclock.py](nearclock.py) | [nearclock.txt](nearclock.txt) |
| Binary subset check | [binary.py](binary.py) | [binary.txt](binary.txt) |
| Interval estimates and dense counterexample | [block.py](block.py) | [block.txt](block.txt) |
| Mean advance trial probabilities | [advance.py](advance.py) | [advance.txt](advance.txt) |

The source files include proof details in their opening comments. [chart.py](chart.py) regenerates the data for the [interactive experiment](index.html). Browser mode compares them with the embedded data and exercises the controls. The graph uses floating point. Use the [integer certificate](integer.txt) for the reference prediction at 115.2. The [link table](links.csv) uses integer numerators divided by the indicated denominator.

[The interval test](Window.md) and [the endpoint test](Trial.md) are separate proposals with different assumptions, samples and thresholds. Neither has been run on hardware. All computational checks concern stated finite models.
