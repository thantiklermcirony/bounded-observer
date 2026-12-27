# Reproduce R257

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R257. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R257/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs five calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

* [Record.lean](Record.lean) and [compiler dependency output](Record-log.txt) cover 20 selected statements. These include completing the square, scalar signs and denominator identities, numerical margins in the block estimates, the transfer penalty, finite sums controlling the filtered signal and two noncommuting block identities. The bundle arguments, operator constructions, spectral projections, paths and topology remain on paper.
* [graph.py](graph.py) and [log](graph.txt) check 200 regular twists, all eight corners, the exact residue, and the earliest differing moments through a 32-edge extension.
* [charge.py](charge.py) and [log](charge.txt) check 500 resolvent pairs and the eight local charges for each system and orientation. The numerical octahedron tests check conventions. The continuous index is derived separately.
* [zero.py](zero.py) and [log](zero.txt) use the full occupation bases in sectors 1, 2 and 3. These suffice for the canonical one-particle Green function around the charge-two ground state. The proof of the gap covers all sectors.
* [transfer.py](transfer.py) and [log](transfer.txt) check the two-fermion sector at 72 settings including all eight corners. Higher-sector bounds use min-max inequalities.
* [listen.py](listen.py) and [log](listen.txt) test filtered signals and observation bounds. The page embeds the calculated port energies and weights at the origin, rounded to twelve decimal places. All corners have the same port spectrum there by elimination of the outer blocks. Browser tests exercise both orientations, all corners, recording times from 0 through 80 and the available delays.

All matrices are finite. Numerical diagonalization uses floating point. No recorded signal came from an external experiment.
