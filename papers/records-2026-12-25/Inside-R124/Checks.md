# R124 verification guide

[Research overview](README.md) · [Interactive experiment](index.html) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Unzip into a clean directory. From **Inside-R124**, with assertions enabled, choose one run.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The standard-library run checks file digests, local Markdown targets, the theorem inventory and saved reports. The default adds all eleven Python transcripts. The third recompiles the nine Lean files with warnings treated as errors. The last also checks the offline page at widths 320, 390, 768 and 1200 with Python Playwright and an installed Chromium-family browser. No network connection or earlier research folders are needed during the replay.

Reference environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, Lean 4.37.0-rc2 and precompiled mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Include mathlib and the compiled library paths of its dependencies in LEAN_PATH. Logs compare as text. Differences in numerical libraries or printing can affect final digits. Check any difference before accepting a replay.

## Formal checks

The nine files contain **215 named theorems** with one printed dependency report per name. The verifier checks the inventory and limits the printed dependencies to the usual Lean logical axioms. This count includes elementary steps. The mathematical results in the papers extend beyond what these files formalize.

| Lean source | Reports | Checked steps |
|---|---|---|
| [Merge](Shape/Merge.lean) | [31](Shape/Merge-log.txt) | Summary trees, optimum and error, finite capacity, identities and chord steps. |
| [Chords](Shape/Chords.lean) | [10](Shape/Chords-log.txt) | Centered slopes and finite-difference error estimates. |
| [Shape](Shape/Shape.lean) | [42](Shape/Shape-log.txt) | Common prices, negative type, local midpoints, tolerance, finite obstruction and coordinates. |
| [Split](Shape/Split.lean) | [31](Shape/Split-log.txt) | Hidden independent flags, inconsistency budgets, uniform logarithmic law and finite Shannon formula under explicit hypotheses. |
| [Cap](Shape/Cap.lean) | [20](Shape/Cap-log.txt) | Necessary Gibbs error, finite spectral bounds, common optimum and uniform error transfer. |
| [Move](Move/Move.lean) | [28](Move/Move-log.txt) | Probability overlaps, perfect recovery conditions, movement inequalities and discrete dual bounds. |
| [Cycle](Cycle/Cycle.lean) | [16](Cycle/Cycle-log.txt) | Period and lap identities, sine bounds, returns and selected load inequalities. |
| [Reference](Reference/Reference.lean) | [17](Reference/Reference-log.txt) | Matched load, visibility, reference cost and pulse relations. |
| [Axis](Axis/Axis.lean) | [20](Axis/Axis-log.txt) | Minimax and symmetry steps, energy relations, reader error, reference bounds. |

Written mathematics includes the passage to a global Hilbert representation, extension of the chord rule to all mixtures, finite averaging on quantum states, bounded matrix optimization, the finite-report covering argument, full channel constructions and the gravitational reduction. The scalar bounds in Lean do not constitute an end-to-end proof of any physical model. The web links in the papers give sources and context. The proof checker only checks local links.

## Numerical replays

* [Capacity](Shape/capacity.py), [phase and geometry examples](Shape/check.py), [recoverability](Shape/split.py), [bounded cost](Shape/cap.py). The last two include 1,054 rational refinements, 60 quantum averaging tests, 420 quantum ensembles, 25 independent constrained optimizations and 75 shared-report examples.
* [Reader](Move/check.py), [compact clock](Cycle/check.py), [finite lines](Lines/check.py) with [load](Lines/load.py), [irregular levels](Lines/window.py), [paired reference](Reference/check.py), [reporters](Axis/check.py).
* [Retrospective clock fit](Lab/check.py) reads the [72 digitized centers](Lab/figure3.csv) locally. Optional [extraction](Lab/extract.py) takes a separately obtained original PDF and checks its SHA-256 before reading the figure with pdfplumber 0.11.9. The source PDF is excluded. The offline replay starts at the CSV. See [source, caption and interpretation](Lab/README.md).

The corresponding text outputs are alongside the scripts. Random examples have fixed seeds. Numerical optimization and plotted means alone do not certify inequalities or establish physical confirmation. The archive checksum is recorded beside the archive. Its internal manifest covers every other file in this folder.
