# Reproduce the two-lab experiment

[Guide](README.md) · [Interactive line](../00-REUSE.html) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Earlier checks](../Inside-Returns/Checks.md)

Extract the complete archive to a short directory. Keep the folders together. Open 00-REUSE.html locally. No connection is needed to use the page. From Inside-Reuse run

    python -B verify.py

The verifier checks all archived files except the manifest itself against the SHA-256 list. It resolves new local links, runs six scripts and compares their complete transcripts. Compare the archive hash with a trusted copy before relying on the manifest. Each of the 2,149 files from Bounded-Observer-Inside-Returns.zip was compared byte for byte on assembly. Its SHA-256 is f6198b336a581d2795425bbaf22a41e0a772966299d58f5f40619db9dfb01aa2.

## Calculations

Use Python 3.12.14 with assertions enabled and NumPy 2.3.5 as tested on Windows. Last printed digits may vary between machines. Inspect the tolerances in each calculation if text differs. Figures near one are rounded for display.

| Program | Transcript | Scope |
|---|---|---|
| [apparatus](apparatus.py) | [results](apparatus.txt) | Four rivals, reversible work, initialized and nonblank inputs, three-bit reuse |
| [principle](principle.py) | [results](principle.txt) | Speed optimum, signed exceptions, stability and alternative budgets |
| [composite](composite.py) | [results](composite.txt) | Product excess, marginal inconsistency, memory cost and composition |
| [route](route.py) | [results](route.txt) | Sparse gate simulation, both inputs and signs, endpoint, independent control and all-pulse recurrence |
| [signals](signals.py) | [results](signals.txt) | Reciprocal symmetry, graph colouring, spectral pairing and arbitrary positive weights |
| [bounds](bounds.py) | [results](bounds.txt) | Exact rational floors, binomial tails, complex hidden sectors and perturbations |

## Machine-checked mathematics

Use leanprover/lean4:v4.37.0-rc2 with built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. See [original setup](../One-Proof/Checks.md) and [license](../One-Proof/LICENSE). To request a recursive rebuild from the supplied project sources run

    python -B verify.py --rebuild

This invokes the [previous chain](../Inside-Returns/Checks.md) followed by the 17 modules below. Use --lean for only these 17 with earlier compiled dependencies already on LEAN_PATH. Use --previous for earlier numerical suites which need [additional dependencies](../Inside-Comparison/Checks.md). Keep unrelated supplementary directories off LEAN_PATH.

| Module | Axiom audit | Statements | What Lean checks |
|---|---|---:|---|
| [PairMotion](PairMotion.lean) | [log](PairMotion-log.txt) | 8 | Product criterion and two-use excess |
| [LocalMeter](LocalMeter.lean) | [log](LocalMeter-log.txt) | 8 | Real inner products and projector bounds |
| [TwoLabs](TwoLabs.lean) | [log](TwoLabs-log.txt) | 6 | Four clean columns, second amplitudes and probabilities |
| [RemoteRead](RemoteRead.lean) | [log](RemoteRead-log.txt) | 7 | Endpoint meter, product silence and signal |
| [TwoRotors](TwoRotors.lean) | [log](TwoRotors-log.txt) | 6 | Unitary reflected realization with two selected modes |
| [Copies](Copies.lean) | [log](Copies-log.txt) | 6 | Amplification, rational comparison and convergence |
| [PathTime](PathTime.lean) | [log](PathTime-log.txt) | 6 | Support growth and exact lower bound on depth for a single input sign |
| [WholeSign](WholeSign.lean) | [log](WholeSign-log.txt) | 9 | Parity and the invariant two-column code on finite sign systems |
| [ReaderPair](ReaderPair.lean) | [log](ReaderPair-log.txt) | 8 | Two labs, composite codes, simultaneous replicas and matching first amplitudes |
| [PaidStep](PaidStep.lean) | [log](PaidStep-log.txt) | 4 | Independent and joint motions with the same first block |
| [CostLaw](CostLaw.lean) | [log](CostLaw-log.txt) | 3 | Instantiating the contrast test on each graph from the preceding construction |
| [MirrorBand](MirrorBand.lean) | [log](MirrorBand-log.txt) | 5 | Reciprocal matrix pairing for binary conditional redraw |
| [EndToEnd](EndToEnd.lean) | [log](EndToEnd-log.txt) | 6 | Timing, approximation obstruction and integration of earlier hypotheses |
| [PhaseTest](PhaseTest.lean) | [log](PhaseTest-log.txt) | 12 | Exact elimination of hidden overlaps by two sign contrasts |
| [SignedRead](SignedRead.lean) | [log](SignedRead-log.txt) | 8 | Operational score, locality, all active modes and timing |
| [OnePair](OnePair.lean) | [log](OnePair-log.txt) | 5 | Single-pair bound, benchmark, realization and integration |
| [EveryPulse](EveryPulse.lean) | [log](EveryPulse-log.txt) | 6 | All integer times, first-silent prediction and combined theorem |

The 113 statements in these 17 modules were recompiled in a fresh temporary directory against the earlier dependencies with warnings treated as errors. The verifier compares the printed dependency report for every theorem and permits only the standard Lean foundations propext, Classical.choice and Quot.sound or no axioms. It checks for placeholder declarations in these modules. The packaged copies of the modules, logs and verifier were compared by hash to this run. The additional paper arguments are identified in [the guide](README.md). The new checks do not repeat all past computations or constitute an independent physics review.
