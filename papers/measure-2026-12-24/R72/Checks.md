# Reproduce R72

[Guide](README.md) · [Verification script](verify.py) · [Manifest](SHA256SUMS.txt) · [Previous checks](../R71/Checks.md)

From the extracted Inside-Station directory, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks file hashes, local link targets, all 623 pinned files from R71, and the outputs of six Python suites including a separate full-ring calculation. The second adds the offline JavaScript demonstration and all six new Lean files. The third separately replays R71. Earlier manifests continue the chain. The SHA-256 sidecar of the ZIP provides an external corruption check. These are reproducibility controls, with no assertion of third-party authentication.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and python-flint 0.9.0. The older R62 replay additionally uses mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. Runtimes and libraries are separate. The script compares trimmed transcripts exactly. Differences in versions, precision and formatting may require investigation.

| Chapter | Lean statements | Other evidence |
|---|---:|---|
| [Limit](Limit/README.md) | 12 | [Exact collision via interval bounds](Limit/results.txt), limiting equations and [4,032 full-ring trials](Limit/ring_results.txt) |
| [Cone](Cone/README.md) | 14 | [Arrival ranges](Cone/results.txt), Gaussian proof and quantum error arithmetic |
| [Station](Station/README.md) | 12 | [Taylor enclosures](Station/results.txt) and scalar collisions |
| [Launch](Launch/README.md) | 19 | [Continuum estimates and simulations](Launch/results.txt) |
| [Read](Read/README.md) | 16 | [Charge tests, timing estimates and transfer trials](Read/results.txt) |
| [Ruler](Ruler/README.md) | 33 | [Clock bounds and reconstruction](Ruler/results.txt) |
| Total | **106** | [Offline demonstration checks](Demo/results.txt) |

The Lean run uses warnings as errors. It checks the actual printed dependencies of every listed theorem, allowing no axioms or only the usual propositional extensionality, classical choice and quotient soundness. The numerical and analytic arguments remain distinct from the Lean statements. For example the Lean causal induction takes the one-step premise, the circuit proof supplies it, and interval arithmetic gives the tolerance numbers. The Cauchy estimates, limiting passage and operator inequalities are written arguments.

The [display](Demo/index.html) uses a full ring simulation for its upper controls and a separate leading-path recursion for the lower comparison. It reads no network data. The [test](Demo/test.js) also checks its embedded decision ranges against the Python output. The diagnostic output for the radial counterfeit in [Cone](Cone/results.txt) uses midpoints of enclosing intervals. The displayed exact-trigonometry example can differ in its final digits. All examples are synthetic.
