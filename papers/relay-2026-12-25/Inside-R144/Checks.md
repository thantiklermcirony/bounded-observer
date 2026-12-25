# Replaying R144

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [String reports](Echo/SpinEcho-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the three calculations and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope of the replay

* [SpinEcho](Echo/SpinEcho.lean) proves three commutator identities, their finite sum over active bonds, cancellation of cross terms for a weighted finite anticommuting family and a scalar readout bound. The relations apply only to the indices used. The Pauli representation and the argument about speed are written mathematics.
* [Spin calculations](Echo/check.txt) compare 100 small full-matrix trials and check the reduction over longer distances. [Background](Background/check.txt) tests 860 exact moment orders and 20 small preparations against full qubit calculations. [Chart](Echo/chart.txt) checks every displayed spin probability, time and midpoint bound within absolute tolerance 1e-9.
* The browser exercises both controls and checks local links. All probabilities are model calculations. No experimental measurements enter the paper.
