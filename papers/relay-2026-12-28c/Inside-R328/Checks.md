# Checking R328

[Research guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py)

Extract the archive and run the following from the study folder with assertions enabled. Python 3.12.14 and NumPy 2.3.5 were used for the reference reports.

```sh
python -B verify.py --portable
python -B verify.py
```

The first command verifies file hashes, local links and the list of saved proof reports without additional packages. The second also recomputes the numerical reports. Output is compared as text. Minor platform-dependent rounding can affect printed results. Review the assertions if a report differs.

## Calculations

* [phase.py](phase.py) · [Report](phase.txt)
* [source.py](source.py) · [Report](source.txt)
* [controller.py](controller.py) · [Report](controller.txt)
* [energy.py](energy.py) · [Report](energy.txt)



## Lean

* [Ledger.lean](Ledger.lean) · [5 statements](Ledger-log.txt)
* [Return.lean](Return.lean) · [13 statements](Return-log.txt)
* [Energy.lean](Energy.lean) · [8 statements](Energy-log.txt)
* [Hold.lean](Hold.lean) · [18 statements](Hold-log.txt)

Use Lean 4.37.0-rc2 and Mathlib in the [pinned project environment](https://github.com/thantiklermcirony/bounded-observer/tree/065563740ce7f47e6f6043f13812611d0a21fc14/formal). From the prepared Lean project run **lake env lean -j4 -DwarningAsError=true PATH_TO_FILE** for each file above, substituting the full path. Return.lean also imports InsideKernel.Law. Use the [One Law project](https://github.com/thantiklermcirony/bounded-observer/tree/dc9726d12532a99372050cae0b67f54ad4112e5e/papers/one-law-2026-12-17/formal) after running **lake build InsideKernel.Law** there for that file. Compare with the linked log. Alternatively use **python -B verify.py --lean** with Lean and its Mathlib dependencies already on the environment paths.

These checks verify selected mathematical implications and model calculations. They establish neither the physical premises nor an experimental result.
