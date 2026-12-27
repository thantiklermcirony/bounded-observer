# Reproduce R260

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R260. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R260/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs five calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

* [Record.lean](Record.lean) and [compiler log](Record-log.txt) cover 46 statements. These include anchor and slope estimates, shell algebra, the mass comparison, layer and charge inequalities, the smooth four-station theorem from the differential inequality, selected dust and travel bounds, and polynomial estimates for the sharpened constant. The replay rejects missing reports, proof placeholders and dependencies beyond the standard Lean axioms.
* [support.py](support.py) and [results](support.txt) check the exact test redshift, shell jumps, pressure limits and support propagation. The 240 test stacks include 1,481 dust sheets. A separate junction grid accepts 4,028 cases. The last control exceeds the assumed outer pressure limit.
* [layers.py](layers.py) and [results](layers.txt) compare the exact continuous family to successively finer sheets, retain a failed midpoint construction and check 140 extra parameter choices.
* [basis.py](basis.py) and [results](basis.txt) check the exact finite dimer spectrum and charge transfer, plus numerical energies of the radial mode. See the [analytic argument](Binding.md) for the continuous system.
* [hidden.py](hidden.py) and [results](hidden.txt) check equal mass, moments, signal speeds, collapse and the backwards null ray in six sizes with sampled cells. Complete sign enumeration is confined to eight and twelve cells. The [paper argument](Hidden.md) treats arbitrary sizes.
* [echo.py](echo.py) and [results](echo.txt) compare three four-station readings with independent quadrature of their stress and radial terms. They include 60 more station arrays and 6,144 uncertainty corners. The interval formula in [Echo](Echo.md) covers the entire stated error box. The browser replay checks the two controls against the Python calculations at four widths.

## Limits

The compiler checks selected deductions from explicit hypotheses. It does not formalize the Einstein equations from observer assumptions, all junction conditions, evolution of the dust spacetime, global event-horizon structure or the release of a supported load. Those arguments are on paper. Numerical tests use generated examples. No independent human review or physical detection is claimed.
