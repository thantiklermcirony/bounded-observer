# Reproduce R265

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R265. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R265/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs ten calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Claim | Calculation | Saved result |
|---|---|---|
| Two ticks and later paths | [common.py](common.py) | [common.txt](common.txt) |
| Bright and dark arrivals | [ports.py](ports.py) | [ports.txt](ports.txt) |
| Winding and early arrivals | [wind.py](wind.py) | [wind.txt](wind.txt) |
| Aligned transport error | [stability.py](stability.py) | [stability.txt](stability.txt) |
| Optimal messages | [readout.py](readout.py) | [readout.txt](readout.txt) |
| Frequency and residue controls | [phase.py](phase.py) | [phase.txt](phase.txt) |
| Different axes | [axes.py](axes.py) | [axes.txt](axes.txt) |
| Seven old outputs | [sectors.py](sectors.py) | [sectors.txt](sectors.txt) |
| Two-wave law | [meet.py](meet.py) | [meet.txt](meet.txt) |
| Finite detector | [archive.py](archive.py) | [archive.txt](archive.txt) |

[reference.txt](reference.txt) is a stored export of the R264 calculation. Its eight subset means supply the matched separate-delivery curve. The full R264 replay is in that earlier archive. This verifier checks the plot data against the export and freshly computed sector scores using [recovery.py](recovery.py). It also tests both clock settings, angles, timing bits and ring sizes.

## Formal scope

[Record.lean](Record.lean) has 37 selected statements. They cover ordered products on a grid, vanishing squared matrix norms, branch separation, local cancellation, winding arithmetic, scalar tensor constraints, gain algebra, projective group cancellation in the three histories, storage and arbitrary finite direction lists, inverse consistency and error inequalities. The [saved report](Record-log.txt) is checked against the source and its axiom list.

The projective group calculation takes the faithful product map as a hypothesis. The application to unitary channels, the preparation of the three histories, the estimates from Bell fidelity, the spectral limits, channel coding results and numerical comparisons include paper arguments outside this Lean file. Printed decimals are numerical checks. No physical observations or external referee verdict are reported.

## Reading and provenance

[Clock](Clock.md), [Traffic](Traffic.md), [Readout](Readout.md) and [Phase](Phase.md) identify relevant precedents and their roles. [Meet](Meet.md) and [Archive](Archive.md) are included from R263 with updated navigation. The R264 recovery routines were adapted for odd-dimensional blocks.
