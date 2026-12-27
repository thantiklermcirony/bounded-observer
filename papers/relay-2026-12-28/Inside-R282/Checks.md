# Reproduce R282

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R282. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R282/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs nine calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Subject | Program and output | Coverage |
|---|---|---|
| Three records | [gram.py](gram.py) · [log](gram.txt) | 1,609 marker triples, edge decompositions, explicit exclusion measurements, product analyzer and tomography |
| Same information, different task | [information.py](information.py) · [log](information.txt) | A binary readout with more information than the exclusion minimum that cannot exclude perfectly |
| Physical instrument | [rates.py](rates.py) · [log](rates.txt) | 28 generators, arbitrary three-rail binary effects, recursive Gaussian rotations, 54 marker decompositions and 12 additional trees |
| Flagged outcomes | [tail.py](tail.py) · [log](tail.txt) | 45 examples at two attainable boundaries, all input matrix units and the analytic budget obstruction above 80% |
| Simultaneous evolution | [dynamics.py](dynamics.py) · [log](dynamics.txt) | 165 configurations, charge conservation, 16 compressions, 140 realizing instruments and 100 recovery checks |
| Dimension and action | [cap.py](cap.py) · [log](cap.txt) | 2,128 attaining examples, 1,064 arbitrary measurement trials, one-dimensional edge case and two controlled Hamiltonians |
| Sequential design | [watch.py](watch.py) · [log](watch.txt) | Gaussian examples, exact small evidence comparisons and propagation of first-crossing probabilities |
| Noise on four preparations | [robust.py](robust.py) · [log](robust.txt) | Local score, two leakage bounds, counterexamples to better exponents, synthetic fixed-size confidence calculations |
| Historical comparison | [optics.py](optics.py) · [log](optics.txt) | Calculation from extracted figure heights. Optional source check below. |
| Offline display | [chart.py](chart.py) · [interactive page](index.html) | Browser checks recalculate embedded arrays and exercise sliders, preset buttons, layouts and readouts |

## Optional source extraction

Use [Clarke et al., arXiv v2](https://arxiv.org/pdf/quant-ph/0008028) and pdfplumber 0.11.9. The file digest is pinned in the program. The paper itself is outside the archive. The default offline replay uses the extracted vector heights. To check the extraction separately, run

~~~console
python -B optics.py --source "/absolute/path/to/clarke.pdf"
~~~

This option was checked against the source. The comparison involves a different experiment on optical polarization. Its printed chart is detection-normalized, and the plotted bar heights cannot support a test based on the total number of source starts. No other numerical data in this study are laboratory observations.

## Formal scope

[Record.lean](Record.lean) and [compiler log](Record-log.txt) cover 44 statements. The named results include the branch polynomial obstruction, the full real budget equivalence including its zero cases, the half-overlap threshold, scalar identities for the two-outcome instrument, hidden-mass bounds, the finite scalar exclusion inequality, the direct complex Bell-amplitude inequality and its sum over finite branches. Dependency checking permits only propext, Classical.choice and Quot.sound, with no added axioms or unfinished declarations.

The equivalence between marker measurements and sparse decompositions, physical implementation of the branches, mode calibration, quantum speed bound, statistical stopping argument and robust matrix estimates also use paper proofs. The analytic proofs appear in the Markdown papers and opening comments of the calculation files. Tests sample these claims, with numerical tolerances for rank and endpoints. They cannot establish that nature realizes this Hamiltonian.

## Review notes

The marker formula has a separate one-dimensional case. The realizing measurement effects at fewer levels than labels are scaled rank-one effects. Tomography at common attenuation recovers the scaled Gram matrix before normalization. In the tail simulation, an exact zero residual once became a spurious tiny branch after subtraction of floating-point probabilities. The benchmark endpoints now use their analytic remainders. The test of the rejected 0.80001 point is an inequality check, not an independent search over instruments. At partial retention a fixed evidence factor can have negative mean log growth despite a positive population violation. The supplied comparison includes a strategy tuned to a prespecified retention.
