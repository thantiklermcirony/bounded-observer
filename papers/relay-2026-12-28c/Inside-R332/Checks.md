# Reproducing R332

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py)

Extract the archive. Run the commands below in the Inside-R332 directory with assertions enabled.

```sh
python -B verify.py --portable
python -B verify.py
```

The first checks file integrity, local links and saved axiom reports. The second also replays the seven numerical reports. Use Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 for the reference environment. The verifier runs single-threaded numerical kernels and compares printed reports. Platform rounding can affect a text comparison. Read the assertions before interpreting a discrepancy. The included [R331](R331/README.md) directory is a preserved copy with a separate [replay guide](R331/Checks.md).

| Calculation | Reproduction | What it checks |
|---|---|---|
| Response | [shares.py](shares.py) · [report](shares.txt) | 500 synthetic positive triples, derivatives, insertion, two-frequency retrieval and a broken calibration loop |
| Intervention | [ports.py](ports.py) · [report](ports.txt) | Optimal widths, exhaustive small reachability, brute-force feasibility and growth examples |
| Prospective tests | [trial.py](trial.py) · [report](trial.txt) | Fixed-score discrepancy, paired binomial decision and finite error bound |
| Static limits | [neutral.py](neutral.py) · [report](neutral.txt) | Eliminated responses, degree cost, determinant and a counterexample |
| Energy | [flip.py](flip.py) · [report](flip.txt) | Signed contrasts and controls on a triangulated torus |
| Relaxation | [relax.py](relax.py) · [report](relax.txt) | Local updates with tolerance and reversal of stored histories |
| Observer | [lab.py](lab.py) · [report](lab.txt) | Probe dynamics, mark, passive and disturbed schedules and decision bounds |

The numerical graph routines use [web.py](web.py) and [packing.py](packing.py) adapted from R331. The finite wave calculation checks the block dynamics and the mark. It does not allocate the exponentially large program tape or the entire 24-step register. The closed controller and full horizon shift are algebraic constructions.

## Formal review

Use Lean 4.37.0-rc2 and Mathlib in the [prepared project environment](https://github.com/thantiklermcirony/bounded-observer/tree/065563740ce7f47e6f6043f13812611d0a21fc14/formal). From that project run **lake env lean -j4 -DwarningAsError=true PATH_TO_FILE** on each absolute path. Compare with the logs below. Alternatively use **python -B verify.py --lean** within that configured environment.

| File | Statements | Scope |
|---|---:|---|
| [Bound.lean](Bound.lean) · [log](Bound-log.txt) | 7 | Linear passive dimension bound from label filters |
| [Sector.lean](Sector.lean) · [log](Sector-log.txt) | 7 | Demand within any set of readout labels |
| [Build.lean](Build.lean) · [log](Build-log.txt) | 14 | Exact classical lower bound, attaining permutation, simultaneous optimality for each sector |
| [Share.lean](Share.lean) · [log](Share-log.txt) | 13 | Three-site balance, curl and derivative algebra with differential identities as premises |
| [Choice.lean](Choice.lean) · [log](Choice-log.txt) | 13 | Algebraic implications for response families, sign obstruction and failure of unequal fixed-score splits |

The count of 54 excludes the earlier R331 files. The calculus, functional classification, insertion arguments, active-control recurrence, entropy and physical assumptions are not fully formalized. An axiom report does not verify that the hypotheses are true of nature.

## Interactive check

[Open the display](index.html) locally. The [browser check](browser.py) uses Python Playwright and Chromium. Run **python -B verify.py --browser PATH_TO_CHROMIUM**. The optional environment variable BROWSER_PYTHON selects a second Python installation for Playwright. The saved [four-width report](browser.txt) checks keyboard operation, no horizontal overflow, corner shares, tangencies, a separate grid search for the rival fit, equal settings and reset. It does not validate the underlying physical assumptions.
