# Reproducing R177

[Paper](README.md) · [Lean source](QuietSector.lean) · [Dependency report](QuietSector-log.txt) · [Exact calculations](quiet.py) · [Results](quiet.txt)

Use Python 3.12 with assertions enabled. The first two options require only its standard library.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
```

Portable mode compares files to the [inventory](SHA256SUMS.txt), checks local links and reads the dependency report. Default mode reproduces 400 speed choices, three-component flux calculations, matrix recovery and probes that miss a direction. The optional compiler replay requires the [Lean environment](https://github.com/thantiklermcirony/bounded-observer/tree/af74785e4d65fb474db332822057bc246c7a7e2e/papers/one-law-2026-12-17/formal) with absolute paths for dependencies. Reference versions are Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e.

Nine Lean statements are included. The first three check speed range, realization and inversion. Invisible and separates check the rank-one test on orthogonal and parallel vectors. Spanning proves linear identification by a spanning set. Polar recovers a mixed response from three quadratic values. Projector checks the inverse action. Flux is the elementary coupling cancellation for one contribution.

The continuum field variation, physical interpretation, existence assumptions and dimension lower bounds are written arguments. There is no claim of a quantum extension. Reproducing the examples checks their consistency and supplies no experimental evidence.
