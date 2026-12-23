# Reproduce R75

[Guide](README.md) · [Verification script](verify.py) · [Manifest](SHA256SUMS.txt) · [Previous checks](../R74/Checks.md)

From the extracted Inside-Metric directory, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks file hashes, local link targets, all 756 pinned files from R74, and the outputs of seven Python suites and the additional end-to-end replay. The second adds the offline JavaScript demonstration and all seven new Lean files. The third separately replays R74. Earlier manifests continue the chain. The SHA-256 sidecar of the ZIP provides an external corruption check. These are reproducibility controls, with no assertion of third-party authentication.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and python-flint 0.9.0. The earlier baseline replay also uses mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. Runtimes and libraries are separate. The script compares trimmed transcripts exactly. Differences in versions, precision and formatting may require investigation.

| Chapter | Lean statements | Further checks |
|---|---:|---|
| [Orientation](Orientation/README.md) | 12 | [Signed response, phase, counterexamples](Orientation/results.txt) |
| [Geometry](Geometry/README.md) | 8 | [Small operator and exchange counts](Geometry/results.txt) and [120 traversals and receiver](Geometry/receiver_results.txt) |
| [Streams](Streams/README.md) | 11 | [Transport in both orders, energy and decoding](Streams/results.txt) |
| [Feedback](Feedback/README.md) | 10 | [Endpoint obstruction and timing bounds](Feedback/results.txt) |
| [Barrier](Barrier/README.md) | 19 | [Limits of independent and diagonal sensors](Barrier/results.txt) |
| [Noise](Noise/README.md) | 23 | [Shift discrimination and residual disturbance](Noise/results.txt) |
| [Resolution](Resolution/README.md) | 32 | [Refinement, interval inversion and withheld fourth reading](Resolution/results.txt) |
| **Total** | **115** | [Offline receiver replay](Demo/results.txt) |

The external Lean dependencies must already be built. The verifier builds the imported R75 modules in a new temporary directory, starting with [Orientation](Orientation/Orientation.lean), followed by [Geometry](Geometry/Geometry.lean) and then [Streams](Streams/Streams.lean). Each file runs with warnings treated as errors. The script rejects unfinished proofs, checks each theorem name against its axiom report, allows only propositional extensionality, classical choice and quotient soundness in those reports, and compares the output with the saved transcript.

The formal calculations prove the stated lemmas from their explicit hypotheses. The choice of interaction, construction of the clock and consistent sectors, graph arguments, estimates of operator norms, experimental interpretation and some limit arguments still rely on written work. In particular the composition in Streams has premises about the web and its potential. There is no formal derivation of the world from observer limits here.

The calculations combine integer and rational checks, interval estimates and floating-point diagnostics. A smaller clock is evolved directly. For the 36-slope clock the argument uses symmetry, counting and bounds. The simulation does not store the full matrix. The [receiver replay](Geometry/Receiver.md) checks 120 traversals and encloses 140,429,805 combinations by monotonicity. The [offline display](Demo/index.html) and its [test](Demo/test.js) use the nearest-bin version. The 17,408 cases have equal weight for the purpose of this regression test. The separate analytic failure bound uses the meter distribution and includes absence of a report.

The [previous guide](../R74/Checks.md) describes replay and proof coverage for R74. Its 756 files are included byte for byte.
