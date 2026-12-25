# Replaying R141

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Lean output](Delay/RelayGap-log.txt) · [Browser data](bars.py)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the six calculations and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

* [Carrier](Carrier/check.txt) builds local configurations and checks both signs. [Delay](Delay/check.txt) independently integrates the two spectra, checks 90 fixed inspections and examines the two limit orders. The numerical zero-frequency cutoff is 1e-12 on the displayed cases. The disjointness proof is exact.
* [Limits](Limits/check.txt) compares the two-measurement density calculation with rational formulae on 338 cases plus six displayed lengths. Its accuracy column uses the theorem. [Comparison](Comparison/check.txt) tests the first unequal matrix powers with integer arithmetic.
* [Evidence](Evidence/check.txt) repeats arithmetic from manually read plot positions. It does not download, digitize or fit experimental data. [Bars](bars.txt) verifies every embedded delay. Browser tests cover four widths and both controls.
* The formal statements take the recurrence as a hypothesis. The local model construction, determinant expansion, spectral averages, disturbance bound, exact availability, walk and symmetry arguments are written mathematics. No clinical claim or inference about human memory follows from these checks.
