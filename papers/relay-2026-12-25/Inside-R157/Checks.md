# Replaying R157

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Port-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Port.lean](Port.lean) has 23 checked theorems. The verifier checks their names, dependency reports and file digests. A compiler replay uses Lean with warnings treated as errors. The dependencies reported are standard Lean principles.

* The file defines block evolution and eliminates the arms. The **Guide** hypotheses express a source recursion while earlier relations hold, separation by vertex and the positive leading term modulo earlier columns. The prefix and all-power equivalences follow in Lean. The local mixed and square steps and transfer from the penultimate layer are checked too.
* **Port.portLaw** assembles the power criterion on the reachable space assuming the guide, wiring equivalence, span, reachability and sorting hypotheses. In the notation of the paper, place the test vector at its vertex, using zero for negative degree. The mixed scalar in the Lean rule is twice the paper's $b_i$. Hermitian spaces can be restricted to real scalars. The particular tree, polynomial recursion, sorting argument and identification with analytic time evolution are written proofs. The full result has no end-to-end Lean formalization here.
* **Port.ratioGrowth** verifies strict ordering of two anchored gap ratios under equal positive squared increments. The inverse offset identity and scalar error arguments are also checked. The embedding, spectral decomposition, clock construction, interval interpretation, geometric reconstruction and experimental assumptions are written arguments.

## Replays

| Script | What its transcript checks |
|---|---|
| [check.py](check.py) | [Powers and probabilities](check.txt) use exact sparse integer arithmetic and a rational truncation allowance before decimal rounding. |
| [bench.py](bench.py) | [Compression and controls](bench.txt) use exact coordinates for the invariant space and separate numerical readouts. |
| [motion.py](motion.py) | [Moving instrument](motion.txt) uses the reduced matrix in bench.txt, numerical diagonalization, selected line checks and exact rational intersections for the printed input boxes. The verifier also regenerates bench.txt in memory and checks agreement. |
| [shell.py](shell.py) | [Three levels](shell.txt) check a rounded ordering and numerical reconstruction from synthetic crossings. |
| [apparatus.py](apparatus.py) | [Finite clock](apparatus.txt) checks resource choices and illustrative expectations. |
| [limit.py](limit.py) | [Hidden branch](limit.txt) checks the near-invisible examples under the alternative measurement menu. |

The [browser](index.html) embeds the computed spectrum and overlap table for offline use. Replay compares two probability curves and two ratios to the Python calculation, tests controls and checks layout at four widths. Passing tests establish consistency of these computations. They do not establish feasibility, priority, experimental verification or a complete theory of nature.
