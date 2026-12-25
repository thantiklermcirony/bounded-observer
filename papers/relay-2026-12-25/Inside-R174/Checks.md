# What is checked

**R174** · [Guide](README.md) · [Verifier](verify.py) · [File digests](SHA256SUMS.txt)

## Formal scope

The 28 named declarations include supporting lemmas. They are conditional implications. The Lean files accept their structures and hypotheses explicitly.

| Module | Statements | Coverage | Report |
|---|---:|---|---|
| [Reassembly](Reassembly.lean) | 11 | Pair symmetry, finite routing, reversed companion, two reset paths, rack equality | [Log](Reassembly-log.txt) |
| [Holds](Holds.lean) | 5 | Sample limits, transfer of one measured derivative by comparison | [Log](Holds-log.txt) |
| [Spectrum](Spectrum.lean) | 4 | Integrated energy change on a leg, symmetry from a rectangle, shared shell | [Log](Spectrum-log.txt) |
| [Slice](Slice.lean) | 5 | Independent readings, Hessian index symmetry, linear factorization, scalar response, one shift identity | [Log](Slice-log.txt) |
| [Material](Material.lean) | 3 | Derivatives of unit-rate controls and current recovery at a reference preparation | [Log](Material-log.txt) |

[The top theorem](Spectrum.lean) is Spectrum.shell. Its legs include comparison data through Holds.Trial. A Hold requires a sequence of paired finite rack comparisons converging to the stated response. This is a substantial input. Reassembly.viaTwin supplies the paired path when the two physical return histories and local pooling exist. Lean does not verify that a particular device realizes those data, that the units measure physical energy or that the limiting experiment exists. The slope and velocity hypotheses are inputs.

The canonical field calculations, analytic existence, gravity classification, spin and gauge arguments, physical operations and error interpretation are written work. Only the indicated lemmas are formalized. No numerical results in this edition are measurements of nature.

## Calculations

| Script | Test | Record |
|---|---|---|
| [assembly.py](assembly.py) | Finite routing, reference transfer, rectangle, weighting and support | [Output](assembly.txt) |
| [slice.py](slice.py) | Rank on tensor derivatives, shift, sign and nonlinear cases | [Output](slice.txt) |
| [readings.py](readings.py) | Material clock gradients and loss of rank | [Output](readings.txt) |
| [gauge.py](gauge.py) | Gauge subspaces, mixed settings, nonlinear control | [Output](gauge.txt) |
| [charge.py](charge.py) | Compact twists, transverse fields and coupling tests | [Output](charge.txt) |
| [spin.py](spin.py) | Matrix systems, neutral tomography and lattice integral | [Output](spin.txt) |

## Reproduction

Run in the extracted directory using Python with assertions enabled. The first command checks the manifest, local Markdown links and saved dependency reports. The second adds the six standard-library calculations. The third also requires Playwright and an installed Chromium-family browser.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/browser"
```

The [offline page](index.html) has no network dependencies. The automated check covers 715 settings at each of four widths and compares both before and after positions to independent formulas. It also checks the displayed shifts, markers, presets, keyboard controls, links, page errors and overflow. Reference screenshots were inspected at 320 and 1180 pixels.

For Lean use the [pinned environment](https://github.com/thantiklermcirony/bounded-observer/tree/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/one-law-2026-12-17/formal) after building dependencies. Resolve Lean and its library paths from the verifier's working directory, using absolute paths if needed.

```text
lake env python -B "/absolute/path/to/Inside-R174/verify.py" --lean
```

The verifier builds to a temporary directory with warnings as errors. Printed dependencies are limited to propext, Classical.choice and Quot.sound. Lean and browser flags can be combined. Reference versions are Python 3.12.14, Playwright 1.66.1 and Edge, Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Floating-point formatting can vary. The manifest checks internal integrity. Use the separately recorded package digest to compare the downloaded archive.
