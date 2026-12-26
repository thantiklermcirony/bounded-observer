# Reproducing R206

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all six calculations, using NumPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R206/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.

## What is formalized

The 68 checked declarations cover parts of the proofs. The main statements combine them with mathematical arguments in the papers. Every file prints the dependencies of every theorem. The verifier permits only propositional extensionality, classical choice and quotient soundness.

| Lean source and dependency output | Count | Scope |
|---|---:|---|
| [Arc](Arc.lean) · [log](Arc-log.txt) | 8 | Phase monotonicity, finite weighted arc overlap and conditional score, critical rapidity equivalence |
| [Products](Products.lean) · [log](Products-log.txt) | 21 | Telescoping unit phases, occupied subsets, spectator cancellation, orthogonality and finite mixtures |
| [Cost](Cost.lean) · [log](Cost-log.txt) | 17 | Inverse variation, number and coherence budgets, parity costs, trigonometric inequality, averaging and scalar threshold |
| [Energy](Energy.lean) · [log](Energy-log.txt) | 6 | Square-root inequality for a nonnegative phase over the full real half-line |
| [Strategy](Strategy.lean) · [log](Strategy-log.txt) | 7 | Common phase cancellation, overlap bound from per-step gains, conditional score bound, feasible memory overlap and aligned reduction |
| [Budgets](Budgets.lean) · [log](Budgets-log.txt) | 4 | Finite energy averaging, hyperbolic invariant, fixed-storage comparison and pass threshold. Imports Energy |
| [Triples](Triples.lean) · [log](Triples-log.txt) | 5 | Two-body uniqueness of the gap, matched triple invariant, odd-power obstruction and hyperbolic product identity |

The field constructions, transfer theory, local code approximation, trace-distance arguments, infinite-dimensional and continuum steps, phase optimization, joint reservoir representation, Gram isometry and full protocol attainability remain mathematical arguments on paper. None is being certified by printing the axiom lists. The examples rely on the cited field-theoretic existence results. A shared physical controller for two different field theories is not derived.

## Computations

| Calculation and recorded output | What is tested |
|---|---|
| [family.py](family.py) · [results](family.txt) | All pair factors on discrete logical branches, finite displacements, label ambiguity, inverse calibration, 240 nondiagonal control experiments including unequal test-vector costs |
| [bound.py](bound.py) · [results](bound.txt) | Phase variation, mixed and entangled states, parity, fixed counts, examples with ten readers |
| [energy.py](energy.py) · [results](energy.txt) | Scalar inequalities, full mean curve, random Fock distributions, high-energy limits and exact cancellation at packet centers |
| [adaptive.py](adaptive.py) · [results](adaptive.txt) | Common unitary controls, per-world charging, perturbed phases and effective cluster phases |
| [storage.py](storage.py) · [results](storage.txt) | Center of momentum, continuous reduction of phase, reservoir slack, minimum passes and storage scaling |
| [triples.py](triples.py) · [results](triples.txt) | Matched triple kinematics, invisible functions, odd orders and finite quadrature |

These runs validate finite examples and calculations. They do not simulate an interacting continuum quantum field. The [interactive page](index.html) works offline. Browser mode compares all 1,351 energy settings to an independent scalar optimization, checks 360 label and path choices, 750 matched triple comparisons, all 64 storage settings and local navigation at four viewport widths. The first numerical expectation about unequal costs failed for the two-mode tests. [Adaptive §5](Adaptive.md) explains the corrected result.

The integrity manifest covers every package file except itself. Its purpose is to detect changes relative to this edition. It does not establish provenance or external peer review.
