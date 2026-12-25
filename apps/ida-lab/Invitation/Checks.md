# Replaying the IDA invitation study

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Invitation-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Invitation.lean](Invitation.lean) checks eight statements. The first three compare an arbitrary finite probability rule against both constant choices, prove the lower bound and exhibit worst completions. The next three cover the quarter-width penalty and the single ambiguous group optimum when its balancing probability is feasible. The last two verify the example bound and its symmetric refinement. The sorting proof, sampling argument and decision interpretation are written in the [paper](Choice.md).

[choice.py](choice.py) uses rational arithmetic. It checks synthetic completions, interval cases, optimization and the stated refinement examples. See [transcript](choice.txt). The browser replay checks slider and button behaviour on four widths. The numbers are illustrative. No physiology, participant data, clinical inference or treatment is included.
