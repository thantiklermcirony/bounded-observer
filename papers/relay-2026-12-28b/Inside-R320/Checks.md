# Checking R320

[Research guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py)

Extract the archive and run the following from the study folder with assertions enabled. Python 3.12.14 and NumPy 2.3.5 were used for the reference reports.

```sh
python -B verify.py --portable
python -B verify.py
```

The first command verifies file hashes, local links and the list of saved proof reports without additional packages. The second also recomputes the numerical reports. Output is compared as text. Minor platform-dependent rounding can affect printed results. Review the assertions if a report differs.

## Calculations

* [pattern.py](pattern.py) · [Report](pattern.txt)
* [exact.py](exact.py) · [Report](exact.txt)
* [contrast.py](contrast.py) · [Report](contrast.txt)
* [timed.py](timed.py) · [Report](timed.txt)
* [pulse.py](pulse.py) · [Report](pulse.txt)
* [gap.py](gap.py) · [Report](gap.txt)

The [browser test](browser.py) requires Python Playwright and an installed Chromium executable. Use **python -B verify.py --browser PATH_TO_CHROMIUM**. [Browser report](browser.txt)

## Lean

* [Slice.lean](Slice.lean) · [20 statements](Slice-log.txt)

Use Lean 4.37.0-rc2 and Mathlib in the [pinned project environment](https://github.com/thantiklermcirony/bounded-observer/tree/065563740ce7f47e6f6043f13812611d0a21fc14/formal). From the prepared Lean project run **lake env lean -j4 -DwarningAsError=true PATH_TO_FILE** for each file above, substituting the full path. Compare with the linked log. Alternatively use **python -B verify.py --lean** with Lean and its Mathlib dependencies already on the environment paths.

These checks verify selected mathematical implications and model calculations. They establish neither the physical premises nor an experimental result.
