# Reproduce R76

[Guide](README.md) · [Verification script](verify.py) · [Manifest](SHA256SUMS.txt) · [Previous checks](../R75/Checks.md)

From the extracted Inside-History directory, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks file hashes, local link targets, all 804 pinned files from R75, and the outputs of eight Python suites. The second adds the offline JavaScript demonstration and all eight new Lean files plus the imported sources. The third separately replays R75. Earlier manifests continue the chain. The SHA-256 sidecar of the ZIP provides an external corruption check. These are reproducibility controls, with no assertion of third-party authentication.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and python-flint 0.9.0. The earlier baseline replay also uses mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. Runtimes and libraries are separate. The script compares trimmed transcripts exactly. Differences in versions, precision and formatting may require investigation.

| Chapter | New Lean statements | Additional checks |
|---|---:|---|
| [Meter](Meter/README.md) | 11 | [Full transfer bounds and smaller exact matrix constructions](Meter/results.txt) |
| [Pair](Pair/README.md) | 14 | [144 trials, reversals, rivals and sample sizes](Pair/results.txt) |
| [Bridge](Bridge/README.md) | 10 | [Exact odds, direct dynamics and graph data](Bridge/results.txt) |
| [Relay](Relay/README.md) | 7 | [Projection error and rank simulations](Relay/results.txt) |
| [Contact](Contact/README.md) | 15 | [Reflections, noncommuting operators and gaps](Contact/results.txt) |
| [Selection](Selection/README.md) | 22 | [Order bounds and hidden sign controls](Selection/results.txt) |
| [Symmetry](Symmetry/README.md) | 23 | [Reversal and reference preparation](Symmetry/results.txt) |
| [Flat](Flat/README.md) | 19 | [Path tags, spectral defects and two phase settings](Flat/results.txt) |
| **Total** | **121** | [Offline settings](Demo/results.txt) |

The Lean replay builds the original [Tactics](Bridge/BoundedObserver/Tactics.lean), [Law](Bridge/BoundedObserver/Law.lean) and [Einstein](Bridge/BoundedObserver/Einstein.lean) modules under their original names. The local checkout at be1fad6e40dbe25b524e06bca1401be8d64fb842 supplies these three unchanged files and the [license](Bridge/BoundedObserver/LICENSE). The dependency chain from R75 is Orientation → Geometry → Streams. The chain continues through Meter → Pair → Bridge. Relay imports Meter. A fresh temporary directory holds the compiled local modules for the duration of the check.

The verifier treats warnings as errors, compares each of the 121 named statements and 31 imported R75 statements with their compiler transcripts and checks permitted axioms against propositional extensionality, classical choice and quotient soundness. The three older foundation files are compiled separately. The reported count of new statements excludes them and all R75 work. The linked results have explicit premises. The Hilbert-space implementations, reduction of the dynamics, error arguments, physical interpretation and experimental protocol also use written proofs or assumptions.

[The display](Demo/index.html) is an ideal model. [The Python bridge suite](Bridge/check.py) recomputes 2,706 entries of its [data table](Demo/curves.js) by symmetric diagonalization and compares with a tolerance of two billionths. [The JavaScript checks](Demo/test.js) exercise 8,118 combinations including signs, timing and the three rival rules. The curves omit the small momentum tilt. The quantitative bounds on that omission are computed separately for the declared feedback design and time. Visual inspection is separate from the scripted replay.

The state-count argument and norm estimates avoid forming the full clock matrix. The earlier file tree and its original claims remain available [inside the baseline](../R75/README.md). No external review or physical data are certified by this archive.
