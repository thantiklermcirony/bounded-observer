[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R115/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Reproduce R115

[Working paper](README.md) · [Verifier](../../../papers/observation-2026-12-24/Inside-R115/verify.py) · [File digests](../../../papers/observation-2026-12-24/Inside-R115/SHA256SUMS.txt) · [Lean source](../../../papers/observation-2026-12-24/Inside-R115/Bridge.lean) · [Dependency reports](../../../papers/observation-2026-12-24/Inside-R115/Bridge-log.txt)

Extract into a short path, enter Inside-R115 and run with assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser /path/to/chromium
~~~

Portable mode checks digests, local Markdown targets, mathematics delimiters, theorem names and the saved dependencies. Default mode compares ten R115 transcripts and reruns the earlier finite packet calculation used here. Python 3.12 and its standard library suffice. The floating-point output can depend on the platform. Check numerical tolerances and differences if a transcript changes. Lean mode needs Lean 4.37.0-rc2 and mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. Browser mode adds Playwright and a local Chromium-family executable. It tests four viewport widths, both demonstrations and a grid covering the parameter ranges.

## Audit by result

| Source | Output | What is checked |
|---|---|---|
| [Isotropic rival](../../../papers/observation-2026-12-24/Inside-R115/Mask/check.py) | [Replay](../../../papers/observation-2026-12-24/Inside-R115/Mask/results.txt) | Exact launch margins, mismatch orders and a numerical reconstruction |
| [One direction](../../../papers/observation-2026-12-24/Inside-R115/Shear/check.py) | [Replay](../../../papers/observation-2026-12-24/Inside-R115/Shear/results.txt) | Exact series inversion including the stopped launch |
| [Directional clocks](../../../papers/observation-2026-12-24/Inside-R115/Instrument/check.py) | [Replay](../../../papers/observation-2026-12-24/Inside-R115/Instrument/results.txt) | Algebra, stiffness and error estimates |
| [Finite ambiguity](../../../papers/observation-2026-12-24/Inside-R115/Finite/check.py) | [Replay](../../../papers/observation-2026-12-24/Inside-R115/Finite/results.txt) | Exact kernel calculation and numerical controls |
| [Elastic response](../../../papers/observation-2026-12-24/Inside-R115/Elastic/check.py) | [Replay](../../../papers/observation-2026-12-24/Inside-R115/Elastic/check.txt) | Numeric evolution with and without the compensating energy |
| [Repeated runs](../../../papers/observation-2026-12-24/Inside-R115/Twins/check.py) | [Replay](../../../papers/observation-2026-12-24/Inside-R115/Twins/results.txt) | Rational constrained solutions and the lower-order ambiguity |
| [Meter](../../../papers/observation-2026-12-24/Inside-R115/Weak/bounds.py) | [Bounds](../../../papers/observation-2026-12-24/Inside-R115/Weak/bounds.txt) | Exact bounds used in the two-phase estimate |
| [Wave evolution](../../../papers/observation-2026-12-24/Inside-R115/Weak/drive.py) | [Replay](../../../papers/observation-2026-12-24/Inside-R115/Weak/drive.txt) | Numerical trajectories, missed mass, prescribed metric, variable law and blind controls |
| [Spatial flux](../../../papers/observation-2026-12-24/Inside-R115/Flux/check.py) | [Replay](../../../papers/observation-2026-12-24/Inside-R115/Flux/results.txt) | Exact nonuniform wave and local failure |
| [Polynomial laws](../../../papers/observation-2026-12-24/Inside-R115/Law/check.py) | [Replay](../../../papers/observation-2026-12-24/Inside-R115/Law/check.txt) | Exact ranks, invisible alternatives and an unused preparation |
| [R113 packet](../../../papers/observation-2026-12-24/Inside-R115/Source/Inside-R114/Source/Inside-R113/Read/check.py) | [Replay](../../../papers/observation-2026-12-24/Inside-R115/Source/Inside-R114/Source/Inside-R113/Read/results.txt) | Tail bound and truncated preparation |

The 14 Lean statements include the integrated one-mode equation with a boundary term, the sum over modes, identification and error inequalities, the compatibility of elastic values and gradients, algebraic cancellation for pressure and repeated launches, a two-parameter rank test and polynomial uniqueness under supplied derivative data. The proofs of the action reduction, admissibility of the competing materials, implicit function arguments, higher-order expansions, apparatus design and experimental conditions are outside that formalization. Read the statements to see their inputs.

The original [R114 tree](../Inside-R114/README.md) is included intact. Its earlier papers have separate verifiers. This replay checks their file identities and reruns only the indicated earlier packet calculation.
