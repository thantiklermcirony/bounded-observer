# Reproduce R73

[Guide](README.md) · [Verification script](verify.py) · [Manifest](SHA256SUMS.txt) · [Previous checks](../R72/Checks.md)

From the extracted Inside-Gravity directory, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks file hashes, local link targets, all 666 pinned files from R72, and the outputs of six Python suites including three additional programs for the full ring, measurement gates and smooth refinement. The second adds the offline JavaScript demonstration and all six new Lean files. The third separately replays R72. Earlier manifests continue the chain. The SHA-256 sidecar of the ZIP provides an external corruption check. These are reproducibility controls, with no assertion of third-party authentication.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and python-flint 0.9.0. The older R62 replay additionally uses mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. Runtimes and libraries are separate. The script compares trimmed transcripts exactly. Differences in versions, precision and formatting may require investigation.

| Chapter | Checked Lean statements | Other evidence |
|---|---:|---|
| [Audit](Audit/README.md) | 22 | [Momentum counterexamples and staggered dynamics](Audit/results.txt) |
| [Diamond](Diamond/README.md) | 7 | [Alternative edge laws](Diamond/results.txt) |
| [Record](Record/README.md) | 19 | [Uniform bounds](Record/results.txt), [5,120 whole rings](Record/ring_results.txt), [coherent sector](Record/gate_results.txt) |
| [Ray](Ray/README.md) | 24 | [Continuum interval bounds](Ray/results.txt) |
| [Bridge](Bridge/README.md) | 8 | [Coupled error budget](Bridge/results.txt), [refinement diagnostic](Bridge/smooth_results.txt) |
| [Clock](Clock/README.md) | 16 | [Autonomous program and counterlimits](Clock/results.txt) |
| **Total** | **96** | [Offline display tests](Demo/results.txt) |

Lean is invoked with warnings as errors. Each theorem name is matched to its axiom report. The verifier permits no dependencies or only propositional extensionality, classical choice and quotient soundness. Formal coverage varies. The selection proof includes derivative, monotonicity, contraction and normalization arguments in Lean, with the geometric reduction written separately. The [record gates](Record/Gate.md) and smooth convergence proof use analytic arguments supported by checks of particular identities. No one Lean theorem imports and proves this entire edition.

The Python suites combine exact identities, ball arithmetic and floating-point consistency tests. The last category includes [the whole ring](Record/ring.py), [the two scale checks for the quantum matrices](Record/gate.py), [the refinement study](Bridge/smooth.py) and tests of sample clock dynamics. A floating-point sample agreement is distinct from a uniform enclosure. The conditional error probabilities are design bounds, not observed frequencies.

The [offline demonstration](Demo/index.html) simulates the past triangle using the full embedded recurrence, nearest-bin writing and ideal final readings. It uses no network resources. [The JavaScript test](Demo/test.js) checks all four nominal rows against the separate ring implementation and exercises the matching and static controls.

The previous edition and its earlier linked releases are included as historical evidence. In particular, the local obstruction in Audit qualifies any extrapolation of the earlier averaged gravity calculation. No earlier files have been rewritten.
