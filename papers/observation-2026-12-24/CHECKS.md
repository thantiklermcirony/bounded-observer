# Reproduce R102–R116

[Reading order](README.md) · [Portable verifier](verify.py) · [Original inventory](COLLECTION-SHA256.txt) · [Edition inventory](SHA256SUMS.txt) · [Cumulative ZIP](../Bounded-Observer-R102-R116.zip) · [Checksum](../Bounded-Observer-R102-R116.zip.sha256)

The primary Lean sources have **278 saved dependency reports**. A dependency report concerns one formal statement under its hypotheses. Several support a single calculation. Nested Source directories retain exact copies of earlier inputs for standalone replays and contribute no additional reports to this count. Each study describes the rest of the argument and its physical assumptions.

| Instructions | Formal record | Reproduction files |
|---|---|---|
| [R102](Inside-R102/README.md) | [6 reports](Inside-R102/Clock-log.txt) · [Lean](Inside-R102/Clock.lean) | [Verifier](Inside-R102/verify.py) · [Replay log](R102-checks.txt) · [Files](Inside-R102/SHA256SUMS.txt) |
| [R103](Inside-R103/Checks.md) | [15 reports](Inside-R103/Bridge-log.txt) · [Lean](Inside-R103/Bridge.lean) | [Verifier](Inside-R103/verify.py) · [Replay log](R103-checks.txt) · [Files](Inside-R103/SHA256SUMS.txt) |
| [R104](Inside-R104/Checks.md) | [18 reports](Inside-R104/Bridge-log.txt) · [Lean](Inside-R104/Bridge.lean) | [Verifier](Inside-R104/verify.py) · [Replay log](R104-checks.txt) · [Files](Inside-R104/SHA256SUMS.txt) |
| [R105](Inside-R105/Checks.md) | [15 reports](Inside-R105/Bridge-log.txt) · [Lean](Inside-R105/Bridge.lean) | [Verifier](Inside-R105/verify.py) · [Replay log](R105-checks.txt) · [Files](Inside-R105/SHA256SUMS.txt) |
| [R106](Inside-R106/Checks.md) | [23 reports](Inside-R106/Bridge-log.txt) · [Lean](Inside-R106/Bridge.lean) | [Verifier](Inside-R106/verify.py) · [Replay log](R106-checks.txt) · [Files](Inside-R106/SHA256SUMS.txt) |
| [R107](Inside-R107/Checks.md) | [22 reports](Inside-R107/Bridge-log.txt) · [Lean](Inside-R107/Bridge.lean) | [Verifier](Inside-R107/verify.py) · [Replay log](R107-checks.txt) · [Files](Inside-R107/SHA256SUMS.txt) |
| [R108](Inside-R108/Checks.md) | [28 reports](Inside-R108/Bridge-log.txt) · [Lean](Inside-R108/Bridge.lean) | [Verifier](Inside-R108/verify.py) · [Replay log](R108-checks.txt) · [Files](Inside-R108/SHA256SUMS.txt) |
| [R109](Inside-R109/Checks.md) | [22 reports](Inside-R109/Bridge-log.txt) · [Lean](Inside-R109/Bridge.lean) | [Verifier](Inside-R109/verify.py) · [Replay log](R109-checks.txt) · [Files](Inside-R109/SHA256SUMS.txt) |
| [R110](Inside-R110/Checks.md) | [23 reports](Inside-R110/Bridge-log.txt) · [Lean](Inside-R110/Bridge.lean) | [Verifier](Inside-R110/verify.py) · [Replay log](R110-checks.txt) · [Files](Inside-R110/SHA256SUMS.txt) |
| [Follow-up](Next-observation/README.md) | [4 reports](Next-observation/Window-log.txt) · [Lean](Next-observation/Window.lean) | [Calculation](Next-observation/window.py) · [Log](Next-observation/window.txt) · [Files](Next-observation/SHA256SUMS.txt) |
| [R111](Inside-R111/Checks.md) | [22 reports](Inside-R111/Bridge-log.txt) · [Lean](Inside-R111/Bridge.lean) | [Verifier](Inside-R111/verify.py) · [Replay log](R111-checks.txt) · [Files](Inside-R111/SHA256SUMS.txt) |
| [R112](Inside-R112/Checks.md) | [13 reports](Inside-R112/Bridge-log.txt) · [Lean](Inside-R112/Bridge.lean) | [Verifier](Inside-R112/verify.py) · [Replay log](R112-checks.txt) · [Files](Inside-R112/SHA256SUMS.txt) |
| [R113](Inside-R113/Checks.md) | [14 reports](Inside-R113/Bridge-log.txt) · [Lean](Inside-R113/Bridge.lean) | [Verifier](Inside-R113/verify.py) · [Replay log](R113-checks.txt) · [Files](Inside-R113/SHA256SUMS.txt) |
| [R114](Inside-R114/Checks.md) | [17 reports](Inside-R114/Bridge-log.txt) · [Lean](Inside-R114/Bridge.lean) | [Verifier](Inside-R114/verify.py) · [Replay log](R114-checks.txt) · [Files](Inside-R114/SHA256SUMS.txt) |
| [R115](Inside-R115/Checks.md) | [14 reports](Inside-R115/Bridge-log.txt) · [Lean](Inside-R115/Bridge.lean) | [Verifier](Inside-R115/verify.py) · [Replay log](R115-checks.txt) · [Files](Inside-R115/SHA256SUMS.txt) |
| [R116](Inside-R116/Checks.md) | [17 reports](Inside-R116/Bridge-log.txt) · [Lean](Inside-R116/Bridge.lean) | [Verifier](Inside-R116/verify.py) · [Replay log](R116-checks.txt) · [Files](Inside-R116/SHA256SUMS.txt) |
| [R116 timing](Inside-R116/Physical/Precision.md) | [5 reports](Inside-R116/Physical/Time-log.txt) · [Lean](Inside-R116/Physical/Time.lean) | [Clock test](Inside-R116/Physical/README.md) · [Verifier](Inside-R116/verify.py) |

## Verify the files

From a repository checkout use Python 3.10 or newer with its standard library.

~~~text
python -B papers/observation-2026-12-24/verify.py --portable
~~~

This compares the directory byte for byte with the cumulative ZIP and its SHA-256 receipt. It checks the file lists, component ZIPs, local links and saved theorem names and dependencies. It does not contact external sites, compile Lean, run numerical work or operate the browser. The ZIP keeps the original research tree. The surrounding README, this guide, edition manifest, attributes and portable verifier belong to the repository edition.

## Rerun a result

Open the instructions for the study in the table. Work from its Inside directory, preserving its entire structure. For example, after installing the dependencies listed for R116, run the following in Inside-R116.

~~~text
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser /path/to/chromium
~~~

The original R102 verifier compares a Windows-sorted file list. On systems with a different sort order use the portable check above for file identity. For numerical replay in Inside-R102, run **python -B check.py** and compare against [results.txt](Inside-R102/results.txt). For Lean use **lean -j4 -DwarningAsError=true Clock.lean** in the [documented environment](Inside-R102/README.md).

Use the [paired follow-up ZIP](R110-with-window-test.zip) for the two-window check. It expects Next-observation next to Inside-R110. The cumulative archive also has this layout. The [window script](Next-observation/window.py) verifies its source inputs before computing the bounds.

Agreement with a saved run checks reproducibility in that environment. Assess empirical claims separately from the conditional proofs and simulations.
