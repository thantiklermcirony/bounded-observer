[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Cycles/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Verification and scope

[Guide](README.md) · [Verifier](../../collection/Inside-Cycles/verify.py) · [Manifest](../../collection/Inside-Cycles/SHA256SUMS.txt) · [Earlier checks](../Inside-Matter/Checks.md)

Extract the complete ZIP and open 00-CYCLES.html locally. The page works offline. The Inside-Matter archive with SHA-256 ada6f89984d86d9d74d04f1c06708dc389229446a68f28ddf8fc996ae129a851 is the baseline. All 1,846 of its files are preserved. The new unsigned manifest covers all files except itself, with names relative to the extraction root. It detects changes against a trusted copy of the manifest.

## Numerical checks

From Inside-Cycles run

    python -B verify.py

This checks cumulative hashes, local document links in the addition, selected source line targets and all eleven new transcripts. Tested with assertions on, Windows, Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. Some calculations use only Python's standard library. Last floating-point digits can vary across platforms. If they do, inspect the tolerances and exact certificates in the individual scripts. No network access is required for these checks.

| Run | Transcript | Test |
|---|---|---|
| [bench.py](../../collection/Inside-Cycles/bench.py) | [results](../../collection/Inside-Cycles/bench.txt) | Complete matrix exponentials, decoded wave, imbalance impostor, calibration against jitter, ratio drift and unrestricted thermal trace |
| [probe.py](../../collection/Inside-Cycles/probe.py) | [results](../../collection/Inside-Cycles/probe.txt) | Pointer built from exchanges, occupied source blocks, inactive weight and separate calibrations for 16 size combinations |
| [meter.py](../../collection/Inside-Cycles/meter.py) | [results](../../collection/Inside-Cycles/meter.txt) | Full basis configurations, neutrality, sharp gap example and neutral Gibbs calculation through four pairs and four colours |
| [phase.py](../../collection/Inside-Cycles/phase.py) | [results](../../collection/Inside-Cycles/phase.txt) | Exact rational clock weights, promised discrimination, restoration and out-of-list errors |
| [recovery.py](../../collection/Inside-Cycles/recovery.py) | [results](../../collection/Inside-Cycles/recovery.txt) | Recovery coefficients and circuit on the promised list |
| [thermal.py](../../collection/Inside-Cycles/thermal.py) | [results](../../collection/Inside-Cycles/thermal.txt) | Entropy cost of legible histories, count, erasure and timeout |
| [compress.py](../../collection/Inside-Cycles/compress.py) | [results](../../collection/Inside-Cycles/compress.txt) | Reversible streaming count, query count and finite-list compression |
| [neutral.py](../../collection/Inside-Cycles/neutral.py) | [results](../../collection/Inside-Cycles/neutral.txt) | Multiplicities by Young paths, determinant recurrence and rational brackets for the signs |
| [scaling.py](../../collection/Inside-Cycles/scaling.py) | [results](../../collection/Inside-Cycles/scaling.txt) | Finite thresholds through 32 colours and 512 pairs, comparison to the asymptotic law |
| [lab.py](../../collection/Inside-Cycles/lab.py) | [results](../../collection/Inside-Cycles/lab.txt) | Digitized Qiao spin trace, numerical controls, failure cases and rational tolerances |
| [mixing.py](../../collection/Inside-Cycles/mixing.py) | [results](../../collection/Inside-Cycles/mixing.txt) | Rational convergence bounds and computed collision channels across three contact lists |

Only the spectral reanalysis in [Lab.md](Lab.md) uses experimental data in this addition. That note includes attribution, limitations and optional re-extraction instructions. The other new numbers are predictions, calculations or simulations.

## Lean

Use leanprover/lean4:v4.37.0-rc2 with built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. See [the pinned setup](../One-Proof/Checks.md) and [notice](../../collection/One-Proof/LICENSE). From Inside-Cycles run

    python -B verify.py --rebuild

The build order is the 17 public modules, WholeLaw, ten Internal-Paths modules, twelve Inside-Matter modules and the nine modules below. The rebuild uses a fresh temporary directory and the bundled project sources. With the whole prior dependency chain already built on LEAN_PATH use --lean for the nine additions. The optional --previous reruns earlier numerical tests recursively with [further dependencies](../Inside-Matter/Checks.md).

| Source | Audit | Statements | What is formalized |
|---|---|---:|---|
| [Rigidity](../../collection/Inside-Cycles/Rigidity.lean) | [log](../../collection/Inside-Cycles/Rigidity-log.txt) | 6 | Polynomial behaviour of the specified operations and a constant-record criterion |
| [Diagrams](../../collection/Inside-Cycles/Diagrams.lean) | [log](../../collection/Inside-Cycles/Diagrams-log.txt) | 4 | Loop normalization, reconnections and the finite return grammar |
| [Dual](../../collection/Inside-Cycles/Dual.lean) | [log](../../collection/Inside-Cycles/Dual-log.txt) | 8 | Placement reduction, Hermiticity, controlled exchange and full matrix exponential |
| [Balance](../../collection/Inside-Cycles/Balance.lean) | [log](../../collection/Inside-Cycles/Balance-log.txt) | 4 | Necessary and sufficient off-diagonal coefficients within the given span |
| [Duration](../../collection/Inside-Cycles/Duration.lean) | [log](../../collection/Inside-Cycles/Duration-log.txt) | 3 | Three cosine moments, sharp lower bound and four-point witness |
| [Bath](../../collection/Inside-Cycles/Bath.lean) | [log](../../collection/Inside-Cycles/Bath-log.txt) | 2 | Real identities for given odds, unrestricted sign and log weight |
| [Neutral](../../collection/Inside-Cycles/Neutral.lean) | [log](../../collection/Inside-Cycles/Neutral-log.txt) | 3 | Contraction and neutral row operator |
| [ChargeTest](../../collection/Inside-Cycles/ChargeTest.lean) | [log](../../collection/Inside-Cycles/ChargeTest-log.txt) | 10 | Adjoints, positive total residual, equivalence to vanishing charges |
| [Cycle](../../collection/Inside-Cycles/Cycle.lean#L182) | [log](../../collection/Inside-Cycles/Cycle-log.txt) | 10 | Direct action, readable ratio, identical swaps, decoded scalar, internal probe algebra, responding weight, common integer theorem |

Each of the 50 new statements is audited with #print axioms. The verifier requires precisely propext, Classical.choice and Quot.sound, rejects proof placeholders and treats new warnings as errors. It compares against the stored output for every source. The total counts supporting lemmas as well as conclusions.

The general five-factor support bound, two-pair pointer design, representation-to-apparatus interpretation, equivalence of group and infinitesimal invariance, physical completeness of a circuit grammar, noise estimates, charge gap, probability bounds, collision dynamics, thermal trace derivation and asymptotics are outside these Lean files. Their arguments, assumptions and tests appear in the linked papers. The results do not prove the experimental premises or select a unique physical universe.
