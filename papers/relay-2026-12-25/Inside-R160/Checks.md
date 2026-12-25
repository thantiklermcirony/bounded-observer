# Replaying R160

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](ReturnBand-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[ReturnBand.lean](ReturnBand.lean) checks twelve statements. **doubleTime** and **exact** concern the moment equality. **equalParts**, **twoSigns** and **equalCounts** cover the finite variance and sign arguments. **loss**, **width** and **ifSmall** give scalar implications used in the finite width estimate. The last four steps cover scalar calibration, the alternative decoder, the contrast factor and the effect of counting leakage. The phase cancellation, optimality proof, trace identity, averaging kernels, perturbation estimates and full equivalence are written proofs.

[return_test.py](return_test.py) verifies the doubled identity exactly on 500 rational phase lists, compares 800 finite time sums with the gap formula, checks a split invisible at a fixed late time and constructs 50 aliases for undersampled clocks. Aside from the rational identities these numerical examples use floating point. The browser uses direct sums over delays. The separate check uses the gap formula. [untagged.py](untagged.py) enumerates 16,320 phase vectors with Gaussian integer arithmetic, checks the two decoders and evaluates contrast factors. The two sector blocks in each example have summed squared Frobenius norm at most one after scaling. They can therefore be completed with a leakage channel. [Transcript](untagged.txt). No physical samples were acquired.

The pencil theorem is self-contained. The finite-web extension relies on the pinned R159 papers linked from the text. They are not required by the executable checks.
