# Reproduce R283

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R283. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R283/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs nine calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Source | Saved checks | What is checked |
|---|---|---|
| [walk.py](walk.py) | [Results](walk.txt) | 196 exact population optima and independent linear programs, plus 24 sequential preparations |
| [pure.py](pure.py) | [Results](pure.txt) | 67 rational upper and lower enclosures for the optimal pure return |
| [bridge.py](bridge.py) | [Results](bridge.txt) | 225 optimal output constructions, 68 exact finite lifetime tests including the remainder |
| [cycle.py](cycle.py) | [Results](cycle.txt) | Sequential symmetric outputs through seven copies, exact marginal and covariance through 64 |
| [range.py](range.py) | [Results](range.txt) | All paths for 126 small cases and exact thresholds |
| [channel.py](channel.py) | [Results](channel.txt) | All-input budgets, variances, conserving dilations and width example |
| [dilation.py](dilation.py) | [Results](dilation.txt) | Fermion signs, all input units, tag propagation and resonant failure |
| [compare.py](compare.py) | [Results](compare.txt) | Two-copy phase, two per-copy filters and fixed-length noise plans |
| [pairs.py](pairs.py) | [Results](pairs.txt) | Random pair proof with projected spin and parity calculations |
| [chart.py](chart.py) | [Display](index.html) | Recompute every embedded array, inspect controls and layout at four widths with the browser option |

The proofs for the three-rail variance bounds and their limiting construction, donor transfer, phase comparison and random pair constants are in the opening documentation of their respective scripts. Read these sections for the precise assumptions. A successful numerical demonstration alone would not prove the general results.

## Formal scope

[Record.lean](Record.lean) contains 40 selected statements. The [dependency report](Record-log.txt) lists the compiler dependencies for each. The file proves a general finite certificate for minimum population change given a transition, a lifetime function and a sharp witness. It checks the visit-column normalization argument, a pure-overlap dual bound, arithmetic for the single-step walk and the saturated branch, ladder bookkeeping, an adjacent covariance identity, the equivalence between a feasible offset and the range bound, the path multiplicity difference, and the finite survival sum with remainder.

The formal file does not construct the quantum instruments, prove the spin gap, establish the convergence of the infinite series, derive every input from the one-law project or certify a physical theory. Those general arguments here use the written assumptions. The use of Python and Lean in this package is complementary. There is no experiment or external referee endorsement.

The companion R282 local archive has SHA-256 9ddbf9799e5ef969723377ab0e3ee3a192362d844543bd88ac02b6179b1a9a1a. Its Records.md and Instrument.md explain the Gaussian comparison class. This package replays independently.
