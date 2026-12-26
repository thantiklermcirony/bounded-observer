# Reproducing R204

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all nine calculations, using NumPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R204/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.



## What is formalized

These 27 declarations formalize parts of the arguments. In particular the analytic continuation, quantum field examples, Jordan decomposition, group classification, realization of instruments and inferences from an actual device remain on paper or are assumptions.

| File | Count | Statement scope |
|---|---:|---|
| [Scores](Scores.lean) · [log](Scores-log.txt) | 6 | Finite-coordinate separation, equality of closed convex probability sets and the unique linear dictionary for separating records, with nested restrictions |
| [Order](Order.lean) · [log](Order-log.txt) | 5 | Transport by separation, commutator signs, eliminating mixed order given the split and limits, and the time direction obstruction |
| [Triple](Triple.lean) · [log](Triple-log.txt) | 4 | Scalar inversion and Gram arguments for Jordan recovery given the pure-state identities |
| [Gap](Gap.lean) · [log](Gap-log.txt) | 5 | Scalar bounds for the common centralizer, contraction, dimension and metric estimates |
| [Mass](Mass.lean) · [log](Mass-log.txt) | 4 | Kinematic gap, nearby shell, lower threshold and finite precision margins |
| [Probe](Probe.lean) · [log](Probe-log.txt) | 3 | Density outside one kernel, outside countably many kernels and existence below every positive norm budget |

Every dependency report uses at most the standard Lean axioms propext, Classical.choice and Quot.sound. The replay also checks each theorem has a corresponding printed dependency report. Counts refer to declarations in this package, with no claim of independent physical laws or historical priority.

## Calculations and data

| Replay | What it checks |
|---|---|
| [data.py](data.py) · [output](data.txt) | Two exploratory qubit tables, contrasts, conditioning and uncertainty |
| [runs.py](runs.py) · [output](runs.txt) | Ten tables with the indices and rules in the [plan](Plan.md), including eight later comparisons |
| [three.py](three.py) · [output](three.txt) | Pure-state reconstruction, phase sweep and prospective binomial test |
| [precision.py](precision.py) · [output](precision.txt) | Matrix errors and the cost of losing a preparation flag |
| [axes.py](axes.py) · [output](axes.txt) | Preferred rays, group dimensions, scale and minimum twist |
| [lift.py](lift.py) · [output](lift.txt) | Generator ranks, a failed cone and the scalar cohomology calculation |
| [gap.py](gap.py) · [output](gap.txt) | Integer matrix identities for the three-frame stability proof |
| [mass.py](mass.py) · [output](mass.txt) | Two free spectra, probability bounds, instrument signs and grid stability |
| [spectrum.py](spectrum.py) · [output](spectrum.txt) | Spectral sign tests, finite errors, aliasing and a blind detector |

The first two analyses use published experimental frequencies. All other replays are mathematical or synthetic. To check against the original ten no-wait tables, place the files zzzGPTrun1.csv through zzzGPTrun10.csv from the [pinned author repository](https://github.com/Albert-Aloy/NonclassicalityTests/tree/c77c91db0f1814416136d39b4157416a20c1060e/Data) in a separate directory, preserving the original bytes, then run

~~~console
python -B runs.py --original /absolute/path/to/tables
~~~

This optional command checks file hashes, all frequency grids, the selected entries and the initial row selection. The offline package contains the [120 selected frequencies](runs.csv) used by the [display](index.html). The methods, attribution and source discrepancies appear in [Data](Data.md). The browser check compares plotted positions, differences and summary values for ten runs, seven tasks and two scoring rules, then checks all 601 phase settings against the cubic, at four viewport widths.
