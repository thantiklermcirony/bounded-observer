# Reproduce R74

[Guide](README.md) · [Verification script](verify.py) · [Manifest](SHA256SUMS.txt) · [Previous checks](../R73/Checks.md)

From the extracted Inside-Cuts directory, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks file hashes, local link targets, all 712 pinned files from R73, and the outputs of six Python suites and the additional end-to-end replay. The second adds the offline JavaScript demonstration and all six new Lean files. The third separately replays R73. Earlier manifests continue the chain. The SHA-256 sidecar of the ZIP provides an external corruption check. These are reproducibility controls, with no assertion of third-party authentication.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and python-flint 0.9.0. The action calculation also uses mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. Runtimes and libraries are separate. The script compares trimmed transcripts exactly. Differences in versions, precision and formatting may require investigation.

| Chapter | Lean statements | Further checks |
|---|---:|---|
| [Action](Action/README.md) | 26 | [Variations of one cell and a strip](Action/results.txt) |
| [Wire](Wire/README.md) | 16 | [Rational ring, independent phases and deliberately misrouted channel](Wire/results.txt) |
| [Walk](Walk/README.md) | 13 | [Transfer, a directly evolved gate circuit and positive budgets](Walk/results.txt) |
| [Sharp](Sharp/README.md) | 19 | [Commutant kernels, exact counts and filters](Sharp/results.txt) |
| [Meter](Meter/README.md) | 24 | [Interval bounds, small Fourier test and a blind reference](Meter/results.txt) |
| [Experiment](Experiment/README.md) | 11 | [Word constraints and retuned failure](Experiment/results.txt), [80 integration runs](Experiment/arrival_results.txt) |
| **Total** | **109** | [Offline display tests](Demo/results.txt) |

Lean runs with warnings treated as errors. Every named theorem has an axiom report. The verifier rejects unfinished proof markers and checks permitted dependencies against propositional extensionality, classical choice and quotient soundness. The formal results include the classification of clock matrix entries given the moment equations, the counting law, and the inability to change a nonzero word under the exact integer constraint. The geometry, actual operator construction, derivation of the moments, causality of the full architecture, and interpretation of the source still include written arguments. The files do not constitute one top-level proof of the programme.

The Python checks include exact arithmetic, high-precision and interval calculations, and floating-point diagnostics. The integrated replay uses specific input branches. It checks a nominal 65,536-bin distribution at each of three meters for each of four field models. It does not evolve the exponentially large full operator. The analytic reduction of the clock to a string and its transfer law is essential.

[The demonstration](Demo/index.html) runs locally. [Its model](Demo/model.js) uses integer arithmetic for counts and collision equalities. The [JavaScript test](Demo/test.js) checks all 79 clock half lengths, the causal ordering of the 153 cells, selected probabilities, disturbance and the four collision controls. Manual display checks are separate from the automatic replay.

The previous edition is preserved byte for byte. Its own environment and proof coverage are described in [the previous guide](../R73/Checks.md).
