# Replaying IDA Asking

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Asking-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

The seven results in [Asking.lean](Asking.lean) verify sharp bounds on the joint probability in a single group including feasibility of the inputs. The statistical design, study replay and two-group interpretation are explained in the [research note](README.md). The calculator treats specified probabilities as exact. Default checks replay [all small tables](check.txt). The separate [published-data replay](study.txt) requires the authors' data and is optional. No participant records are bundled.

For the optional comparison use the [published OSF file](https://osf.io/download/m9k8b/?view_only=e521db50368b4295a939c66ce1db2162) and run the command at the end of the research note. The output is the concatenation of check.txt and study.txt. Compressed SHA256 is 2caa9f7fc9076fdcce1ba03481077942f490fc29abd7aa760435f99c64d8f13b.
