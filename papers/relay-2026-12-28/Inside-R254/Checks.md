# Reproduce R254

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R254. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 and its standard library. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R254/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs five calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

* [Record.lean](Record.lean) and [compiler output](Record-log.txt) check 24 steps. These cover reversal and echo algebra, boost coefficients, the contraction constant, the plane trace and rotation identities, the three-coordinate expansion conditional on the directional square identities, mixed returns, duration bounds and the secant identity. The proof of symmetry generation, support separation, limiting matrix argument, global decomposition, finite mesh estimate and survey construction remain written mathematics.
* [boost.py](boost.py) and [output](boost.txt) use fractions for matrix interpolation, inverse, commutator and rotation identities. The seven shrinking commutator examples report squared Frobenius distance. The analytical proof instead bounds the norm induced by the travel gauge.
* [routes.py](routes.py) and [output](routes.txt) compare triangle and mixed returns, including a rational bisection enclosure for the hidden rival. The polyhedral alternative agrees on 144 leg times in floating point. Section 1 of [Finite](Finite.md) proves existence for arbitrary finite menus.
* [cover.py](cover.py) and [output](cover.txt) enumerate the 3,458 proposed directions and test three synthetic response laws. A rational inequality checks the tolerance of 0.57%. No such data were measured.
* [mesh.py](mesh.py) and [output](mesh.txt) compute the alternative bound for hypothetical inputs. The script checks counts for small grids and 1,200 secants including a norm with corners. A first test incorrectly assumed that all coordinate axes in the stretched example had unit norm. The third axis has norm two. The script now checks the stronger step bound directly in the true norm. The coordinate estimate in the paper explicitly normalises each axis.
* [rails.py](rails.py) and [output](rails.txt) replay 96 complete forward and backward experiments and the port controls. The paper states which faults and storage are covered. A reversible update on a graph does not implement the continuous moving relay postulates.
* The [browser test](index.html) covers both velocity bodies, both motion directions and rest, the mixed return ratio and the survey size. The simulation solves moving arrival by iteration and displays differences smaller than 0.00000000001 as ties.

The replay compares printed outputs after stripping leading and trailing whitespace. Numerical differences should be investigated. Matching these examples does not certify the paper proofs.
