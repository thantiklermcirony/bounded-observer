# Replaying R163

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](FourPaths-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

* [FourPaths.lean](FourPaths.lean) and its [report](FourPaths-log.txt) cover 14 statements, including the algebra from inverse-sum commutations to the overlap bound, and error inequalities.
* [Plane.lean](Plane.lean) and its [report](Plane-log.txt) cover eight further steps including double brackets under addition, the Clifford implication and scalar identities.
* [Four paths](witness.py) checks the permutations, the equality case and binomial tails. [Output](witness.txt)
* [Response](plane.py) checks 1,152 exact responses, 84 filter and spectrum cases and the three-row example. [Output](plane.txt)
* [Three readings](triple.py) checks 4,913 triples, 144 examples with two masses, boundary cases and probability budgets. [Output](triple.txt)
* [Preparation](shorter.py) checks example spans in 16, 32 and 64 dimensions. [Output](shorter.txt)
* [Direct matrices](display.py) independently implements both histories, including spectral projectors on the cycles. [Output](display.txt) The optional browser check compares every tick position with these matrices and checks the controls and rendered numbers at four widths.

The operator rescaling, representation theory, analytic arguments, physical interpretation and full statistical design are written mathematics. The Lean files do not formalize the whole argument. All examples are constructed. There are no laboratory observations in this edition.
