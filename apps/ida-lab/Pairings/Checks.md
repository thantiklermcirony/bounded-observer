# Replaying IDA Pairings

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Choice-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

The [scoring code](choice.py) enumerates the rules and checks the fixed aggregate file. The [matching code](match.py) constructs complete artificial joint tables with the given margins, checks the cut bounds, and independently verifies the two binary bounds for every rule. The [witness script](witness.py) verifies both saved pairings and computes sensitivity to minimum correct counts. The verifier checks embedded data in the interactive version, all margins and the qualifying fractions without relying on the matching solver. Cite the [original study and data sources](Analysis.md) when reusing the analysis.

* [Scoring transcript](choice.txt) · [Compatibility transcript](match.txt) · [Pairing transcript](witness.txt)
* [Lean source](Choice.lean) · [Limits of the proof](README.md)

The original individual-level study data are not included. The numerical replay starts at the existing six group tables, and checks the digest of that input. Recreating those counts from the underlying source is a separate step described in [the original aggregation](https://github.com/thantiklermcirony/bounded-observer/blob/671b44c19c806fe5b37699ba8fda2af55510eed9/apps/ida-lab/Return/check.py). The two artificial tables have no individual records.
