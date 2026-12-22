[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Reuse/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the two-lab experiment

[Guide](README.md) · [Interactive line](../../collection/00-REUSE.html) · [Verifier](../../collection/Inside-Reuse/verify.py) · [Manifest](../../collection/Inside-Reuse/SHA256SUMS.txt) · [Earlier checks](../Inside-Returns/Checks.md)

Extract the complete archive to a short directory. Keep the folders together. Open 00-REUSE.html locally. No connection is needed to use the page. From Inside-Reuse run

    python -B verify.py

The verifier checks all archived files except the manifest itself against the SHA-256 list. It resolves new local links, runs six scripts and compares their complete transcripts. Compare the archive hash with a trusted copy before relying on the manifest. Each of the 2,149 files from Bounded-Observer-Inside-Returns.zip was compared byte for byte on assembly. Its SHA-256 is f6198b336a581d2795425bbaf22a41e0a772966299d58f5f40619db9dfb01aa2.

## Calculations

Use Python 3.12.14 with assertions enabled and NumPy 2.3.5 as tested on Windows. Last printed digits may vary between machines. Inspect the tolerances in each calculation if text differs. Figures near one are rounded for display.

| Program | Transcript | Scope |
|---|---|---|
| [apparatus](../../collection/Inside-Reuse/apparatus.py) | [results](../../collection/Inside-Reuse/apparatus.txt) | Four rivals, reversible work, initialized and nonblank inputs, three-bit reuse |
| [principle](../../collection/Inside-Reuse/principle.py) | [results](../../collection/Inside-Reuse/principle.txt) | Speed optimum, signed exceptions, stability and alternative budgets |
| [composite](../../collection/Inside-Reuse/composite.py) | [results](../../collection/Inside-Reuse/composite.txt) | Product excess, marginal inconsistency, memory cost and composition |
| [route](../../collection/Inside-Reuse/route.py) | [results](../../collection/Inside-Reuse/route.txt) | Sparse gate simulation, both inputs and signs, endpoint, independent control and all-pulse recurrence |
| [signals](../../collection/Inside-Reuse/signals.py) | [results](../../collection/Inside-Reuse/signals.txt) | Reciprocal symmetry, graph colouring, spectral pairing and arbitrary positive weights |
| [bounds](../../collection/Inside-Reuse/bounds.py) | [results](../../collection/Inside-Reuse/bounds.txt) | Exact rational floors, binomial tails, complex hidden sectors and perturbations |

## Machine-checked mathematics

Use leanprover/lean4:v4.37.0-rc2 with built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. See [original setup](../One-Proof/Checks.md) and [license](../../collection/One-Proof/LICENSE). To request a recursive rebuild from the supplied project sources run

    python -B verify.py --rebuild

This invokes the [previous chain](../Inside-Returns/Checks.md) followed by the 17 modules below. Use --lean for only these 17 with earlier compiled dependencies already on LEAN_PATH. Use --previous for earlier numerical suites which need [additional dependencies](../Inside-Comparison/Checks.md). Keep unrelated supplementary directories off LEAN_PATH.

| Module | Axiom audit | Statements | What Lean checks |
|---|---|---:|---|
| [PairMotion](../../collection/Inside-Reuse/PairMotion.lean) | [log](../../collection/Inside-Reuse/PairMotion-log.txt) | 8 | Product criterion and two-use excess |
| [LocalMeter](../../collection/Inside-Reuse/LocalMeter.lean) | [log](../../collection/Inside-Reuse/LocalMeter-log.txt) | 8 | Real inner products and projector bounds |
| [TwoLabs](../../collection/Inside-Reuse/TwoLabs.lean) | [log](../../collection/Inside-Reuse/TwoLabs-log.txt) | 6 | Four clean columns, second amplitudes and probabilities |
| [RemoteRead](../../collection/Inside-Reuse/RemoteRead.lean) | [log](../../collection/Inside-Reuse/RemoteRead-log.txt) | 7 | Endpoint meter, product silence and signal |
| [TwoRotors](../../collection/Inside-Reuse/TwoRotors.lean) | [log](../../collection/Inside-Reuse/TwoRotors-log.txt) | 6 | Unitary reflected realization with two selected modes |
| [Copies](../../collection/Inside-Reuse/Copies.lean) | [log](../../collection/Inside-Reuse/Copies-log.txt) | 6 | Amplification, rational comparison and convergence |
| [PathTime](../../collection/Inside-Reuse/PathTime.lean) | [log](../../collection/Inside-Reuse/PathTime-log.txt) | 6 | Support growth and exact lower bound on depth for a single input sign |
| [WholeSign](../../collection/Inside-Reuse/WholeSign.lean) | [log](../../collection/Inside-Reuse/WholeSign-log.txt) | 9 | Parity and the invariant two-column code on finite sign systems |
| [ReaderPair](../../collection/Inside-Reuse/ReaderPair.lean) | [log](../../collection/Inside-Reuse/ReaderPair-log.txt) | 8 | Two labs, composite codes, simultaneous replicas and matching first amplitudes |
| [PaidStep](../../collection/Inside-Reuse/PaidStep.lean) | [log](../../collection/Inside-Reuse/PaidStep-log.txt) | 4 | Independent and joint motions with the same first block |
| [CostLaw](../../collection/Inside-Reuse/CostLaw.lean) | [log](../../collection/Inside-Reuse/CostLaw-log.txt) | 3 | Instantiating the contrast test on each graph from the preceding construction |
| [MirrorBand](../../collection/Inside-Reuse/MirrorBand.lean) | [log](../../collection/Inside-Reuse/MirrorBand-log.txt) | 5 | Reciprocal matrix pairing for binary conditional redraw |
| [EndToEnd](../../collection/Inside-Reuse/EndToEnd.lean) | [log](../../collection/Inside-Reuse/EndToEnd-log.txt) | 6 | Timing, approximation obstruction and integration of earlier hypotheses |
| [PhaseTest](../../collection/Inside-Reuse/PhaseTest.lean) | [log](../../collection/Inside-Reuse/PhaseTest-log.txt) | 12 | Exact elimination of hidden overlaps by two sign contrasts |
| [SignedRead](../../collection/Inside-Reuse/SignedRead.lean) | [log](../../collection/Inside-Reuse/SignedRead-log.txt) | 8 | Operational score, locality, all active modes and timing |
| [OnePair](../../collection/Inside-Reuse/OnePair.lean) | [log](../../collection/Inside-Reuse/OnePair-log.txt) | 5 | Single-pair bound, benchmark, realization and integration |
| [EveryPulse](../../collection/Inside-Reuse/EveryPulse.lean) | [log](../../collection/Inside-Reuse/EveryPulse-log.txt) | 6 | All integer times, first-silent prediction and combined theorem |

The 113 statements in these 17 modules were recompiled in a fresh temporary directory against the earlier dependencies with warnings treated as errors. The verifier compares the printed dependency report for every theorem and permits only the standard Lean foundations propext, Classical.choice and Quot.sound or no axioms. It checks for placeholder declarations in these modules. The packaged copies of the modules, logs and verifier were compared by hash to this run. The additional paper arguments are identified in [the guide](README.md). The new checks do not repeat all past computations or constitute an independent physics review.
