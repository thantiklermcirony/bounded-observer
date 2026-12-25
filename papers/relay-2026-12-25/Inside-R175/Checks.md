# Reproducing the one-clock result

**R175** · [Guide](README.md) · [Verifier](verify.py) · [Checksums](SHA256SUMS.txt)

## What Lean checks

There are 25 declarations including supporting lemmas. Their hypotheses and conclusions are in the linked source. Counts measure checks performed, without weighting the difficulty or physical significance.

| File | Count | Scope | Report |
|---|---:|---|---|
| [Transverse](Transverse.lean) | 3 | Twenty specializations of the transverse Hessian test, the full quadratic shape and the converse | [Log](Transverse-log.txt) |
| [Curvature](Curvature.lean) | 5 | Polynomial interpolation coefficient, sectional contraction, plane identities and scaling | [Log](Curvature-log.txt) |
| [LocalRate](LocalRate.lean) | 4 | Constant products, zeros of affine components and a continuity step | [Log](LocalRate-log.txt) |
| [Feedback](Feedback.lean) | 7 | Controller derivative, circulation obstruction in a chosen component, critical exponent and residual estimate | [Log](Feedback-log.txt) |
| [Match](Match.lean) | 6 | Two-sided linear factor for the response rank, vanishing derivative of a circulation, isolation and calibration comparison | [Log](Match-log.txt) |

For example, Transverse.rigid derives equality of all 21 symmetric Hessian coefficients to a one-parameter family from its probe predicate. Feedback.necessary uses the directional derivatives given in the paper. Neither result verifies the passage from a physical measurement to those hypotheses. The general field analysis, local existence, analytic induction, controllability and interpretation are outside the formal files. There is no single formal theorem of physical closure here.

## Numerical and algebraic checks

| Replay | Scope | Results |
|---|---|---|
| [data.py](data.py) | Curvature symbols, principal matrices, compatibility on 64 curved jets | [Output](data.txt) |
| [planes.py](planes.py) | Polynomial restrictions and 480 sectional coefficients computed three ways | [Output](planes.txt) |
| [local.py](local.py) | Metric symbol spans through fourth order, affine and restricted controllers | [Output](local.txt) |
| [freedom.py](freedom.py) | Homogeneous profiles, ranks, curl condition and neighborhood exceptions | [Output](freedom.txt) |
| [curl.py](curl.py) | Regular Hamiltonian exceptions, partial derivatives, tilts and signs | [Output](curl.txt) |
| [feedback.py](feedback.py) | Controller slopes, rank factors, direct finite differences, compact dipole integral at three resolutions | [Output](feedback.txt) |

## Reproduction

Run in the extracted directory using Python with assertions enabled. The first command checks the manifest, local Markdown links and saved dependency reports. The second adds the six standard-library calculations. The third also requires Playwright and an installed Chromium-family browser.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/browser"
```

The [offline page](index.html) has no network dependencies. The automated check covers 830 settings at each of four widths and compares the current and weighted profiles at five positions to independent formulas. It also checks the displayed errors, markers, presets, keyboard controls, links, page errors and overflow. Reference screenshots were inspected at 320 and 1180 pixels.

For Lean use the [pinned environment](https://github.com/thantiklermcirony/bounded-observer/tree/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/one-law-2026-12-17/formal) after building dependencies. Resolve Lean and its library paths from the verifier's working directory, using absolute paths if needed.

```text
lake env python -B "/absolute/path/to/Inside-R175/verify.py" --lean
```

The verifier builds to a temporary directory with warnings as errors. Printed dependencies are limited to propext, Classical.choice and Quot.sound. Lean and browser flags can be combined. Reference versions are Python 3.12.14, Playwright 1.66.1 and Edge, Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Floating-point formatting can vary. The manifest checks internal integrity. Use the separately recorded package digest to compare the downloaded archive.
