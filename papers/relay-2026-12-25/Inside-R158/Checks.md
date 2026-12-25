# Replaying R158

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Ray-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

* [Ray.lean](Ray.lean) contains 11 checked theorems. They cover the two inverse identities, numerator factorizations, comparisons in the curvature proof, the chord gap and the contradiction between an interior reading and a constant log difference. The latter implication takes continuity and positivity of the adjusted second derivative as hypotheses. The log cancellation is checked separately. The full derivation of the differential identity, its application to the measurement and strict positivity on the domain are written arguments. A machine-checked proof of every step is still open.
* [check.py](check.py) and its [transcript](check.txt) use exact rational arithmetic for the quartic and root predictions, then floating point for 500 reconstruction and curvature examples and one failed candidate.
* [finite.py](finite.py) and its [transcript](finite.txt) verify interval exclusions using rational arithmetic on decimal reports. The finite translation model and common reference examples are floating consistency checks.
* [The browser example](index.html) displays curves from the two approximate solutions. Its error slider assumes the first readings are exact. The finite calculation in the paper allows error on all readings.

The examples are synthetic. The code never queries a clock, spectrometer or physical apparatus.
