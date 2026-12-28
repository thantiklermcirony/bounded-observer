# Reproduce R309

[Study guide](README.md) · [Exact source inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Try the two laws](index.html)

Use Python with assertions enabled. Run the following commands from this folder.

```sh
python -B verify.py --portable
python -B verify.py
```

The first checks hashes, local links and saved proof reports using the standard library. The second replays six calculations and checks the saved outputs. The original environment used Python 3.12.14 and NumPy 2.3.5. A numerical library can print a different last decimal. See the assertions inside each script before interpreting that difference.

* [Reciprocal devices](motion.py) · [Output](motion.txt)
* [Sign histories](corners.py) · [Output](corners.txt)
* [Exact integer thresholds](threshold.py) · [Output](threshold.txt)
* [Rotation estimates](stability.py) · [Output](stability.txt)
* [Finite quiet watches](blanks.py) · [Output](blanks.txt)
* [Traffic on a conserved shell](kinds.py) · [Output](kinds.txt)

Run **python -B verify.py --browser PATH_TO_CHROMIUM** with Python Playwright and an installed Chromium executable. The [browser checks](browser.py) exercise four sizes, the preset numbers, the threshold extremes and the case of two identical laws. [Output](browser.txt)

For a fresh Lean replay, first activate an environment containing Mathlib and Lean 4.37.0-rc2. Use the [project toolchain](https://github.com/thantiklermcirony/bounded-observer/tree/065563740ce7f47e6f6043f13812611d0a21fc14/formal) with its dependencies installed. From the Mathlib-enabled project directory run the following with the absolute path to this file.

```sh
lake env lean -j4 -DwarningAsError=true PATH_TO_THIS_FOLDER/Corner.lean
```

Compare with [Corner-log.txt](Corner-log.txt). Alternatively use **python -B verify.py --lean** if Lean already sees Mathlib. The [Lean file](Corner.lean) verifies the abstract projection argument. Its statements do not formalize the whole physical setup, the matrix classification, the stability estimate for the rotation or the identification of the population distribution with a laboratory sample.

The numerical inputs are specified examples. The 57-trajectory threshold is an advance calculation. There are no human subjects or experimental observations in this package.
