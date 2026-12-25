# Replaying R149

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Recoil-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, NumPy 2.3.5, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Recoil.lean](Recoil.lean) has eleven statements. They check additivity, both standard calibrations, the parent transfer, sign and equal-gain implications, exclusion in a gap, disjointness for separated settings, finite counting, a weighted sum bound, the numerical coefficient and the strengthened count excluding a diagonal transition. The application of the strengthened count to quantum projections, finite resolution, physical assignment of the charges, the graph of allowed transitions and the three additional controls are written arguments. No instrument or experiment has validated these assumptions.

| Source | Transcript | Coverage |
|---|---|---|
| [Finite store](check.py) | [Results](check.txt) | Exact balances and numerical finite swaps, including conserved totals |
| [Scales](loop.py) | [Results](loop.txt) | All assignments, analytic lower bounds, examples attaining them and gain swaps |
| [Moving target](mover.py) | [Results](mover.txt) | Symmetric subspace diagonalization and exact rational recoil checks |
| [Repeated challenge](walk.py) | [Results](walk.txt) | Finite recurrence, termination and coherent control tests |

The browser check covers 35 request and capacity choices at four widths. Exact transcript comparison can reveal harmless variation in floating point output between installations.
