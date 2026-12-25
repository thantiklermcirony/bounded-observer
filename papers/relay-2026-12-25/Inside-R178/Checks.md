# Reproducing R178

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Compiler log](PulseLaw-log.txt) · [Offline experiment](index.html)

Run from the extracted directory with assertions enabled. Use Python 3.12 for the reference replay. The first two commands require only the standard library.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
```

The portable check reads the dependency log, inventories the unmodified folder and checks local Markdown links. Default mode also runs all nine scripts and compares the text to the recorded runs. Use the saved precision to compare results if a different platform rounds the final digit differently. The optional compiler and browser checks may be combined.

## Formal scope

The compiler requires the [pinned Lean environment](https://github.com/thantiklermcirony/bounded-observer/tree/af74785e4d65fb474db332822057bc246c7a7e2e/papers/one-law-2026-12-17/formal) with Lean 4.37.0-rc2 on PATH, compiled dependencies on absolute LEAN_PATH entries and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The verifier compiles [PulseLaw.lean](PulseLaw.lean) in a temporary output directory with warnings treated as errors. It matches all 22 printed theorem dependencies and allows only propext, Classical.choice and Quot.sound. Reading a saved log alone does not rerun Lean.

| Statements in source order | Content |
|---|---|
| denominator through identify (5) | Positive denominators, finite interpolation, vanishing outside a candidate support and uniqueness of the weighted spectrum |
| switch through finiteEcho (10) | Mode identities, visibility algebra, response conversion, equal readings, the exact two-setting coincidence and a conditional finite-contrast bound |
| variance through boundedSpread (4) | Weighted variance, one-speed equality and spread bound |
| harmonicGap, threeSettings, finiteMargin (3) | Harmonic-mean identity, arbitrary finite sum with equality condition, and separation given the stated normalized error intervals |

The quantum dynamics, operation of the apparatus, functional limits, recovery from exact spectra, control of continuum tails and physical interpretations are written arguments with the indicated numerical checks. They are outside the Lean claim.

## Calculation index

| Paper | Source | Reference replay |
|---|---|---|
| [Three settings](Short.md) | [short.py](short.py) | [Exact margins and propagated covariance](short.txt) |
| [Uncalibrated modes](Blind.md) | [blind.py](blind.py) | [Spectral ambiguities and adaptive inversion](blind.txt) |
| [Work scan](OneScan.md) | [scan.py](scan.py) | [Propagators, integrals and truncation bounds](scan.txt) |
| [Interference](Pulse.md) | [pulse.py](pulse.py) | [Covariances, aliases and duration controls](pulse.txt) |
| [Finite drive](Drive.md) | [drive.py](drive.py) | [Transport, cutoff and read bounds](drive.txt) |
| [Energy meter](Meter.md) | [meter.py](meter.py) | [Uniform resource bounds](meter.txt) |
| [A visible bit](Budget.md) | [budget.py](budget.py) | [Inequalities and cutoff comparisons](budget.txt) |
| [Expansion](Expansion.md) | [expansion.py](expansion.py) | [Spectral integral and finite backreaction](expansion.txt) |
| [Scattering](Scattering.md) | [scattering.py](scattering.py) | [Exact algebra and angular quadrature](scattering.txt) |

The browser replay requires Python Playwright and an installed compatible Chromium browser. It checks the local file at widths 320, 390, 768 and 1200, with 330 work cases and 340 echo cases per width. The calculation of the displayed ratio is compared with an energy sum. Plotted markers, angle warnings, preset controls, keyboard changes, equal clock readings and local links are checked. The large autonomous tracks are bounded analytically. No simulation of every site, physical experiment or human observation is claimed.
