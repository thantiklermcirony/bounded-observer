# Replaying R148

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Doppler-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Doppler.lean](Doppler.lean) checks thirteen statements. The first five give the initial shares, conversion from the balance equation, shift, strict gap and exclusion from a set with an empty gap. The next five give the maximum distance bound, midpoint gain, uniqueness, tolerance triangle and exact values for two gains. The final three relate a measured energy ratio to the available spacing and the original balance.

The combinatorial count, limits at small momentum, error model for unmatched energy and momentum, interpretation of the reported lines, availability of observers and experiments, and link to R146 are written arguments or physical assumptions. A proof of the algebra cannot certify the catalogue. No experiment was conducted.

[check.py](check.py) uses only the Python standard library. It enumerates 1,749 finite catalogues and 5,440 split tests. It checks the four-line example, sharp tolerance, three failure controls, and a consistent change of catalogue under a shear. The [interactive view](index.html) has four presets and 111 slider settings. The replay independently checks the discrepancy of every setting with and without reassignment on four display widths.
