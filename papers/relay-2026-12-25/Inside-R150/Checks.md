# Replaying R150

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Coincidence-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Coincidence.lean](Coincidence.lean) checks nineteen steps including travel times, recovery, residuals, the midpoint bound, the weighted identity, the matched-delay polynomial test and calibration. [Common.lean](Common.lean) adds nine statements including the strict order contradiction for the chosen bracket, the simultaneous version and the two stationary inequalities. [Nine reports](Common-log.txt)

The derivation of the physical interpretation, general choice of bracket, reversible apparatus, coverage and sharp support arguments are written mathematics or computational tests. The Lean files do not derive the assumptions behind the signals, timing or moving bodies. A compiler check cannot validate a laboratory setup.

| Source | Output | Scope |
|---|---|---|
| [Travel](check.py) | [Transcript](check.txt) | 1,000 rational paired records, waits, overtaking and finite errors |
| [Earlier test](order.py) | [Transcript](order.txt) | Matched intervals, false positive with unequal delays, stationary comparisons |
| [Coverage](grid.py) | [Transcript](grid.txt) | Enumeration and sparse certificates for the grid |
| [Lattice](machine.py) | [Transcript](machine.txt) | Strict record, reversal and missing observations |
| [Resolution](phase.py) | [Transcript](phase.txt) | Exact alignment and margins, 13 reversible runs |

The [interactive test](index.html) recalculates the continuous example for integer choices of the added fast delay. The lattice replay implements one of those choices and its controls. An independent clock display in the interface can distort the time scale. The underlying model numbers stay visible.
