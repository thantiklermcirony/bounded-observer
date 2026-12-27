# Reproduce R273

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R273. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R273/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs seven calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Source | Check |
|---|---|
| [passive.py](passive.py) | [114 branch identities and 342 filtered ratios](passive.txt) |
| [majorana.py](majorana.py) | [252 comparisons of the separate parity protocol](majorana.txt) |
| [swap.py](swap.py) | [44 direct flights and the vacuum remedy](swap.txt) |
| [tape.py](tape.py) | [16 complex examples, swap separation and rank refusal](tape.txt) |
| [guard.py](guard.py) | [Ignored records, two filters, label permutation and algebra growth](guard.txt) |
| [chain_test.py](chain_test.py) | [14 realizations and 336 future values](chain_test.txt) |
| [shots.py](shots.py) | [Finite-count power, flagged losses and controls](shots.txt) |
| [Record.lean](Record.lean) | [24 selected formal deductions](Record-log.txt) |

The full occupation evolution uses ordered creation signs. The complex-mask simulator contracts the resulting output rows with the desired measurement bras. Direct physical rotations are implemented separately for the signed pairs and the two swaps. The guard simulation compares full Fock propagation with a recursion that sums the ignored outcomes. The finite-count simulations use ideal branch probabilities and sampled multinomial counts. No experimental data enter these files.

The Lean file checks the mixed commutator identity, the normal nilpotent argument for matrices, linear mask cancellation, the scalar isolation and recurrence steps, the two-sided null property and dimension plateau steps, gain and exchange identities, a scalar least-squares bound and the deterministic implication of simultaneous probability bounds. It does not formalize the complete apparatus, the representation and quotient theorems, the chain construction, statistical coverage or any physical hypothesis. Assertions on simulated outputs are numerical checks only.

If downloaded as loose files, preserve LF line endings for archive verification. Opening [index.html](index.html) directly from a local browser needs no server or network.
