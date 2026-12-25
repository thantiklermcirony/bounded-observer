# Replaying R155

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Triples-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Triples.lean](Triples.lean) checks 22 statements. The proof of the main equivalence combines these with written arguments. In particular it does **not** have a single Lean theorem taking Hermitian matrices as input and returning the entire equivalence.

* **crossing** conserves momentum along the continuous path. **firstBound**, **slope**, **along**, **network**, **ranks**, **spreadBound** and **vanishing** cover the scalar estimates, path argument and multiplicity count.
* **scalarSquare**, **clifford** and **allRays** are reused from R146 with attribution here. They handle a supplied eigenbasis and extend scalar squares by polarization. **compressed**, **offset** and **mass** check algebraic steps for normalized compressions, removing an offset and squaring after anticommutation.
* **evenPart**, **fiveReadings**, **twoDiagonals**, **certify** and **fourthError** check the finite test in an abstract real inner product space and its first error bound. In particular **certify** proves that the specified pair sums of squared norms determine the entire vector quadratic to be constant when they take the reference values.
* **converse**, **exchange** and **noSurplus** give the final scalar implications. The spectral theorem, min–max estimates, sign split interpretation, trace and offset construction, variational pair threshold and identification of experimental channels remain written steps or physical inputs.

[check.py](check.py) uses exact rational traces and a floating point sign bracket. [local.py](local.py), [rate.py](rate.py) and [sky.py](sky.py) replay the three attached studies. Published measurements are transcribed benchmarks, with primary sources in [Sky.md](Sky.md). No event-level analysis or new observations are claimed. The browser replay checks all 19 settings and compares 364 slider pairs with an independent Python formula at each of four widths. The manifest verifies file consistency, not provenance.
