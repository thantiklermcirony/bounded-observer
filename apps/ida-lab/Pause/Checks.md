# Replaying the IDA pause demonstration

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Quiet-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## What was checked

* [Quiet.lean](Quiet.lean) verifies the exact population interval for an arbitrary disagreement allowance, the unrestricted case, a separation criterion and the five-point arithmetic. It assumes the supplied first interval. Population constructions and causal interpretations are written arguments.
* [strata.py](strata.py) checks the earlier group interval and cap calculation on small invented populations. See the [transcript](strata.txt).
* [check.py](check.py) checks the four offline routes on four screen widths. See [browser results](check.txt). No one was enrolled. These checks yield no estimate of benefit.
