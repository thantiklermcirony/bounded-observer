# Reproduce R82

[Overview](README.md) · [Verifier](verify.py) · [Inventory](SHA256SUMS.txt) · [R81 verification](../R81/Checks.md)

Extract Inside-R82 under a short path because the previous studies are nested. Run with assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
~~~

The first command uses the Python standard library to check hashes, local links, the R81 manifest pin and proof reports. The second also executes nine Python checks. The third additionally compiles eight Lean files in a temporary directory and runs the offline Node model tests. All saved reports must match after line-ending and surrounding whitespace normalization. Network access is unnecessary once dependencies are installed. The program rejects unlisted files except Python bytecode caches.

| Study | Lean statements | Other checks |
|---|---:|---|
| [Bridge](Bridge/Bridge.lean) | 11 | [Full three-spin matrices](Bridge/results.txt) |
| [Null](Null/Null.lean) | 5 | [Density matrices and memory counterexample](Null/results.txt) |
| [Mirror](Mirror/Mirror.lean) | 6 | [All sign choices and packet tags](Mirror/results.txt) |
| [Synthesis](Synthesis/Synthesis.lean) | 3 | [History sum and error budgets](Synthesis/results.txt) |
| [Meter](Meter/Meter.lean) | 14 | [Seven spins](Meter/results.txt) and [local readouts](Meter/local.txt) |
| [Packet](Packet/Packet.lean) | 13 | [Wave packets and three-body effects](Packet/results.txt) |
| [Rival](Rival/Rival.lean) | 14 | [Alternative symmetries](Rival/results.txt) |
| [Cross](Cross/Cross.lean) | 21 | [Scale and delays](Cross/results.txt) |

Synthesis imports Bridge, Mirror and Null. Each file has an accompanying compiler report with the axioms of its named theorems. The verifier rejects gaps, new axioms, native decisions and unrecognized axiom dependencies. It compares the reports and recompiles with warnings treated as errors in the full run. The number 87 counts these new theorem reports, including supporting algebra.

Tested environment inherited from R81 uses Python 3.12.14, NumPy 2.3.5, SymPy 1.14.0, mpmath 1.3.0, Node 24.22.1 and Lean 4.37.0-rc2 with mathlib at commit 6ab08a033f29692d52a38863426c26b85ddbd89e and its compiled dependencies on LEAN_PATH. The package contains sources and saved results. Runtimes and libraries are external. Numerical reports may vary with machine or package versions. Inspect differences before drawing conclusions.

[The interactive model](Demo/index.html) runs locally. [Node checks](Demo/checks.txt) verify the plotted decomposition against direct spin calculations. Its adjustable gains illustrate a calibrated instrument. The seven-wire realization uses the particular fixed tuning in Meter.

The full check pins all 1,134 R81 files under Baseline. It does not rerun the inherited research. Use the verification instructions inside each earlier edition to replay it. The exact matrix, real scalar, numerical and analytic arguments have distinct scopes, stated next to each result. No recorded output is physical data.
