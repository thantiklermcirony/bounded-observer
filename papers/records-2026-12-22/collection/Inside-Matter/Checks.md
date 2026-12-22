# Reproducing the matter and memory results

[Guide](README.md) · [Run all checks](verify.py) · [Manifest](SHA256SUMS.txt) · [Earlier checks](../Internal-Paths/Checks.md)

Extract the entire ZIP. Open 00-MATTER.html at the root. Paths in the cumulative manifest are relative to this root. Every file in the prior Internal Paths bundle (SHA-256 8ba76ed9196c07457a7ab09fe661b96e293b0b0bd6aab5a4c69565b2859d25e9) is preserved byte for byte. This edition adds the new entrance and Inside-Matter folder. The manifest omits itself and is unsigned. No credentials, private manuscript PDFs or execution caches are needed.

## Numerical checks

From the Inside-Matter directory run

    python -B verify.py

The script checks the cumulative hashes, local document links in this addition and the nine new output transcripts. Tests used Windows, Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0 with assertions on. Last printed digits may differ across platforms. Investigate discrepancies with the assertions, rational checks and explicit tolerances in the individual files.

| Recalculate | Values | What to look for |
|---|---|---|
| [calibrate.py](calibrate.py) | [log](calibrate.txt) | Exact binomial sums, conservative calibration design and crossed-pair state transfer |
| [renewal.py](renewal.py) | [log](renewal.txt) | Exact timeout tails, deadline bias, joint error and restoration budget |
| [reader.py](reader.py) | [log](reader.txt) | Sparse full paired-sector Hamiltonian, energy, clock reduction, port bias and swaps |
| [source.py](source.py) | [log](source.txt) | Matter weights, anomaly sums and Pauli tests |
| [plaquette.py](plaquette.py) | [log](plaquette.txt) | Torus sums, rational crossing bracket, indistinguishable endpoints and failed-return test |
| [dynamic.py](dynamic.py) | [log](dynamic.txt) | Energy margins, rational evolution bounds and a wrong-sign case |
| [electric.py](electric.py) | [log](electric.txt) | Joint Casimirs, sector reduction, binding approximation and statistics |
| [filter.py](filter.py) | [log](filter.txt) | Finite coherent clock, truncation and timing record failure |
| [jets.py](jets.py) | [log](jets.txt) | Published fit summaries with their covariances, model curve and sensitivity |

The jet inputs are transcribed in [Jets.md](Jets.md). All other data for the new calculations are mathematical constructions or simulations. A successful verification checks reproducibility, not nature.

## Lean

Use leanprover/lean4:v4.37.0-rc2 with built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH as described in [the prior build instructions](../One-Proof/Checks.md). From Inside-Matter run

    python -B verify.py --rebuild

This rebuilds the 17 public modules, WholeLaw, ten Internal-Paths modules and these twelve modules in a temporary directory. The [pinned public kernel](https://github.com/thantiklermcirony/bounded-observer/tree/c6bf12fe34bd38f21261844b8117775915718c28/papers/one-law-2026-12-17/formal) and its [notice](../One-Proof/LICENSE) are included. With the entire prior dependency tree already compiled on LEAN_PATH use --lean to compile just these twelve. The optional --previous also reruns earlier numerical tests, which have [additional dependencies](../Internal-Paths/Checks.md).

| Source | Audit | Theorems | Formal scope |
|---|---|---:|---|
| [Crossing](Crossing.lean) | [log](Crossing-log.txt) | 13 | Finite frame, independent rotations, scalar commutant, isometric link and sharp rank bound |
| [Motion](Motion.lean) | [log](Motion-log.txt) | 6 | Matrix exponential reduction and conditional terminal probability |
| [Swap](Swap.lean) | [log](Swap-log.txt) | 3 | Fresh reference pair for any incoming wave |
| [Reuse](Reuse.lean) | [log](Reuse-log.txt) | 6 | Overlap, two-projector recovery and failed-state norm |
| [Stream](Stream.lean) | [log](Stream-log.txt) | 5 | Exact Gram matrix of every finite agreement history |
| [Ports](Ports.lean) | [log](Ports-log.txt) | 3 | Biased outlet gain and reversed product |
| [Sign](Sign.lean) | [log](Sign-log.txt) | 6 | Projection histories, singlet contractions and two-turn statistic |
| [Spectrum](Spectrum.lean) | [log](Spectrum-log.txt) | 7 | Signs derived from arbitrary two- and three-dimensional unitary matrices |
| [Visible](Visible.lean) | [log](Visible-log.txt) | 2 | Every full reversible list above size one includes a nonscalar trip |
| [Observables](Observables.lean) | [log](Observables-log.txt) | 4 | Eliminations given mixtures, spectral forms and defining colour factors |
| [Counter](Counter.lean) | [log](Counter-log.txt) | 5 | One-pass reversible threshold lower bound and empty-history power inequality |
| [Matter](Matter.lean#L68) | [log](Matter-log.txt) | 3 | Joint conditional implications of one exchange law |

All 63 theorem audits must report only propext, Classical.choice and Quot.sound. The verifier treats warnings as errors on the new modules and rejects proof placeholders. The logs count dependencies and intermediate steps. There are not 63 independent physical discoveries. The design of the apparatus, the physical assumptions of the Casimir calculation, the upper construction for the counter, infinite-dimensional field estimates, experimental interpretation and numerical simulations are outside these formal proofs.
