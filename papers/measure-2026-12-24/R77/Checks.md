# Reproduce R77

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Previous checks](../R76/Checks.md)

From the extracted Inside-Scale directory, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks every file against the manifest, the local targets of documentation links, the 859 files pinned from R76 and the seven Python calculations. The second adds the offline demonstration tests and the Lean source replay. The third separately replays R76. Earlier releases retain their own verifiers. The ZIP sidecar is a corruption check. Independent authentication would require a trusted source for the digest.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and python-flint 0.9.0. The earlier baseline replay also uses mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. Runtimes and libraries are separate. The script compares trimmed transcripts exactly. Differences in versions, precision and formatting may require investigation.

| Chapter | New Lean statements | Calculation transcript |
|---|---:|---|
| [Covariance](Covariance/README.md) | 20 | [Deletion tests, calibration and hidden mixtures](Covariance/results.txt) |
| [Refinement](Refinement/README.md) | 12 | [Endpoint bounds and refined dynamics](Refinement/results.txt) |
| [Residence](Residence/README.md) | 22 | [Tag signal, disturbance and directional test](Residence/results.txt) |
| [Gauge](Gauge/README.md) | 28 | [Two-setting rivals and coherent control](Gauge/results.txt) |
| [Frequency](Frequency/README.md) | 12 | [Mixed response and exact opposing pairs](Frequency/results.txt) |
| [Inverse](Inverse/README.md) | 11 | [Visible rank, exact alternatives and gain bounds](Inverse/results.txt) |
| [Port](Port/README.md) | 15 | [Six-state preparation, inversion and interval checks](Port/results.txt) |
| **Total** | **120** | [Offline demonstration checks](Demo/results.txt) |

The Lean replay creates a fresh temporary module directory. It builds the [original three foundation files](../R76/Checks.md) from the baseline and then R75 Orientation, Geometry and Streams followed by R76 Meter, Pair, Bridge and Relay. Their 73 named statements plus the 120 above give 193 checked theorem reports. Frequency and Refinement import Relay. Inverse imports Frequency. Port imports Bridge and uses the original bounded addition theorem. Gauge, Covariance and Residence use Mathlib directly.

The verifier requires warning-free compilation, matching names and compiler transcripts, and checks each reported dependency list against propositional extensionality, classical choice and quotient soundness. These are counts of statements with explicit premises. They do not constitute a single formal derivation of the physical model. Read the end of each chapter for the boundary between formal algebra, written matrix proofs and assumptions.

The determinant, rational and symbolic calculations use exact arithmetic where specified. Arb calculations use intervals under the stated input and truncation bounds. Floating-point examples and finite differences provide implementation checks. The [display model](Demo/model.js) evaluates the analytic port equations, then estimates parameters from its probability tables. The [Node test](Demo/test.js) exercises 615 parameter settings and checks reference readings. The [Python port suite](Port/check.py) separately solves the full six-state systems. Browser layout checks are separate. There are no experimental traces in these transcripts.
