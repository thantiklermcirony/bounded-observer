# Replaying R152

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Channels-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, SymPy 1.14.0, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

The eight statements in [Channels.lean](Channels.lean) check a determinant identity, elimination, duplicate cases, equal rows or columns, the two-row curve, the transposed equation, **fiveOfSix** and a counting inequality for general degrees. The inputs already include normalized secant equations, distinct row and column scale factors and the two determinant tests. The conclusion at six states is a nonzero bilinear coefficient on five points. The continuum theorem, general interpolation, positivity, signal interpretation, instrument models and noise bounds remain written proofs.

* [Main checks](check.py) use SymPy for exact arithmetic, including cancelled interpolation sites, asymmetric rank caps, the five-state obstruction, the six-state exception and all interactive examples. [Expected output](check.txt)
* [Instrument checks](channels.py) enumerate the finite coins and compute exact ranks. [Expected output](channels.txt)
* [Precision checks](noise.py) test identities and finite bounds with rational inputs. [Expected output](noise.txt)
* [The demonstration](index.html) uses integer arithmetic for ranks. It samples equally spaced X values strictly inside (1,2). One-site mode raises the second Y by the squared X spacing divided by 32. The replay checks 24 settings at each of four screen widths. It computes the rounded ranks independently with SymPy.

These programs use invented examples. Running them cannot verify the physical assumptions.
