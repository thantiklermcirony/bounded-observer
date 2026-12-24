# Reproduce R84

[Study overview](README.md) · [File inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [R83 verification guide](../R83/Checks.md)

Extract to a short local path to allow for nested previous editions. Run these commands from the folder containing this document, with assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
~~~

The portable mode checks the inventory, relative links, inherited R83 pin and named theorem reports. The default adds ten Python replays. Full mode also rebuilds five dependencies from R82 and R83 and the nine current Lean files in a temporary directory. It treats Lean warnings as errors and requires saved results to match new ones. Node checks the numeric model behind the [offline display](Demo/index.html).

| Study | New Lean reports | Other verification |
|---|---:|---|
| [Speed](Speed/README.md) | [7](Speed/Lean-log.txt) | [Full spin blocks and speed deficit](Speed/results.txt) |
| [Graph](Graph/README.md) | [7](Graph/Lean-log.txt) | [All 64 graphs](Graph/results.txt) |
| [Clock](Clock/README.md) | [5](Clock/Lean-log.txt) | [Phase sums, acceptance and conditional accuracy](Clock/results.txt) |
| [Selection](Selection/README.md) | [10](Selection/Lean-log.txt) | [Six arbitrary couplings and both minimizing matrices](Selection/results.txt) |
| [Escape](Escape/README.md) | [6](Escape/Lean-log.txt) | [Finite-packet rational bounds](Escape/results.txt) |
| [Probe](Probe/README.md) | [6](Probe/Lean-log.txt) | [Equal-gap cancellation, cosine bounds and two meshes](Probe/results.txt) |
| [Cluster](Cluster/README.md) | [5](Cluster/Lean-log.txt) | [Three disjoint pairs, local contrast and product inputs](Cluster/results.txt) |
| [Pair](Pair/README.md) | [6](Pair/Lean-log.txt) | [Boundary waves, two- and three-body matrix identities](Pair/results.txt) |
| [Integer](Integer/README.md) | Written classification | [Exact finite exclusions and second scan](Integer/results.txt) |
| [Read](Read/README.md) | [5](Read/Lean-log.txt) | [Independent local measurements and six-term check](Read/results.txt) |

The 57 new reports include supporting algebra. Read each Lean theorem with its hypotheses. In particular [Escape.locked_minimum](Escape/Escape.lean) imports the R83 loss identity and uses the spectral constraints justified in the paper. [PairLaw.recovered](Pair/Pair.lean) connects the linear magnitude to the R83 calibration theorem and R82 classification. [Read.compare](Read/Read.lean) calculates the discrepancy between the two tests. The continuum dynamics, interpretation of spin sectors, matrix-to-scalar reductions, and statistical designs are not wholly formalized. Exact arithmetic, numerical calculations and written arguments have distinct roles. No script is an experimental validation.

The baseline contains 1,212 files, including its own manifest. Full mode compiles the dependencies of the new results. It does not replay every prior study. The inventory guards against accidental changes relative to this edition, without supplying external authentication.

Use Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, mpmath 1.3.0, Node 24.22.1 and Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies on LEAN_PATH. Runtimes are external. Small numerical discrepancies can be platform dependent. The JavaScript checks validate arithmetic and examples, not visual rendering. The source notes provide assumptions for every quantity.
