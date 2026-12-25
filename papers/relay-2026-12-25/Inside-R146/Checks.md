# Replaying R146

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Stability-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Stability.lean](Stability.lean) has eleven statements. The opening and protectedCost statements assume a continuous energy path and a strict upper endpoint. The next four steps propagate costs and inequalities through a graph. The crossing and unresolved statements give the linear root and a finite tolerance implication. Scalar square uses a supplied real eigenbasis. Clifford polarization is a ring identity. The allRays result carries a square constraint in a linear subspace from axes and their pair sums to arbitrary linear combinations.

The identification of a physical emission process, limits as momentum goes to zero, complete spectral coverage, balance of signs, reduction of a gapped symbol, interpretation of characteristic velocities, relation to moving clocks and optimality of the sample count remain written arguments or premises. No experiment was run.

[check.py](check.py) checks 119 omissions from the proposed designs, 400 shared and 400 split spectra, 324 rational recoil examples, four nonlinear corrections and a nonquadratic norm. The site replay checks 37 slider settings at four widths. The two wave fronts are synthetic. In the illustration each line is symmetric under momentum reversal.
