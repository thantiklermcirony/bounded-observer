# Replaying R156

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Linear reports](Turn-log.txt) · [Word reports](Words-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

This package contains 21 Lean statements in two files and a written proof. The full experimental implication is not a single Lean theorem.

* [Turn.lean](Turn.lean) reuses the vector polynomial argument of R155 through **Turn.certify**. The vector used here is the centered squared generator multiplied on the right by the square root of the preparation. **Turn.swap** propagates a local relation through a word. **Turn.liftInv**, **liftConstant**, **liftSq** and **liftMixed** check invariance and extension to the final layer under the coverage hypothesis. Other lemmas treat cyclic inclusion, spans and the variance of a mixture on two values.
* [Words.lean](Words.lean) checks the sorting and first-letter argument. Use **Words.leading** with the preferred spatial index numbered zero and its parameter d equal to the number of other spatial letters. Its predicate is membership of the state in the proposed sum of two subspaces. An additional combinatorial lemma **all_words** records an earlier longer bound for a generator with a root polynomial. The final proof does not need that bound.
* The preparation support, identification with operator products, assembly of these steps, normal form and lower-bound model are written mathematics. Independent review is open.

[check.py](check.py) uses integer amplitudes and exact rational probabilities. It checks the anticommutators of the toggles, every short generator word on a finite menu, the selected sequence, and the uniform mixture by summing the contributions at the highest reachable degree. See the [transcript](check.txt). The browser reproduces the three-dimensional formulas for 80 control combinations at each width. These are synthetic calculations.
