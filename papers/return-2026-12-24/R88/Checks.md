# Reproduce R88

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [R87 dependencies](../R87/Checks.md)

Extract to a short path, then run from the folder containing this file with Python assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
python -B verify.py --lean --display --browser /path/to/chromium
~~~

The portable option checks hashes, the R87 baseline, file coverage, local links and the 30 saved axiom reports. The default includes six Python runs. Full verification rebuilds the original Tactics, Law and Einstein modules from the inherited R76 source and the four new files in a clean temporary directory. Lean warnings are treated as errors. The display flag runs the Node checks. The optional browser path runs Playwright on the offline page. Earlier studies have their own verification commands. Their individual tests are outside this replay.

| File or calculation | What is checked |
|---|---|
| [Horizon](Horizon/Horizon.lean) · [8 reports](Horizon/Lean-log.txt) | Counting and injection from all legal histories to the reversible machine. |
| [Sharp](Sharp/Sharp.lean) · [6 reports](Sharp/Lean-log.txt) | Permutation extension, arbitrary-horizon implementation and optimality. |
| [Ledger](Ledger/Ledger.lean) · [12 reports](Ledger/Lean-log.txt) | Population counts, invariant, inverse, additive step, original bounded law and horizon identification. |
| [ReturnMap](ReturnMap/ReturnMap.lean) · [4 reports](ReturnMap/Lean-log.txt) | Normality criterion, exact composition test and shear counterexample. |
| [Ledger replay](Ledger/results.txt) | Explicit permutations through horizon 12, exact ratios through 250 steps and 2,112 invertible matrices. |
| [Rate](Rate/results.txt) | Independent reverse-tree checks over 746 labelled systems. The asymptotic proof is written. |
| [Noise](Noise/results.txt) and [trial](Noise/trial.txt) | Rational numerical inequalities and a complete schedule with deliberately irreversible control. No hardware data. |
| [Room](Room/results.txt) | Finite wall, spectral and propagation constants. Analytic operator estimates are written. |
| [Spin](Spin/results.txt) | Sector algebra, spin amplitudes, measured-copy counterexample and finite error budgets. No radial PDE simulation. |
| [Display](Demo/checks.txt) and [layout](Demo/layout.txt) | Node tests of logic, exact rounding and controls. Local browser script tests widths 390 and 1220. |

The verifier scans the new files for prohibited proof shortcuts and checks axiom reports against propext, Classical.choice and Quot.sound. It does not establish the physical relevance of the premises. The general information-theoretic and Hamiltonian arguments have no Lean certificate in this edition.

Versions used include Python 3.12.14, NumPy 2.3.5, Node 24.22.1, Lean 4.37.0-rc2 and mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. Local browser checks use Playwright and Chromium-based Edge. Runtimes are external. Saved console output is compared exactly, so another numerical stack may require inspection of rounding differences. Original source and licensing information are preserved with the earlier research.
