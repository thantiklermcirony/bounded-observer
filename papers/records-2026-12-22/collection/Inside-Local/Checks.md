# Reproduce the distance and interaction tests

[Guide](README.md) · [Interactive line](../00-LOCAL.html) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Earlier checks](../Inside-Reuse/Checks.md)

Extract the complete archive to a short directory. Keep the folders together. Open 00-LOCAL.html locally. No connection is needed to use the page. From Inside-Local run

    python -B verify.py

The verifier checks all archived files except the manifest itself against the SHA-256 list. It resolves new local links, runs five scripts and compares their complete transcripts. Compare the archive hash with a trusted copy before relying on the manifest. Each of the 2,207 files from Bounded-Observer-Inside-Reuse.zip was compared byte for byte on assembly. Its SHA-256 is 2ab5cb60b9ab30c5b9b02208a2e25e24c1254bd03a46e4bc6e4fdeb841b6ffb1.

## Calculations

Use Python 3.12.14 with assertions enabled and NumPy 2.3.5 as tested on Windows. Last printed digits may vary between machines. Inspect the tolerances in each calculation if text differs. Figures near one are rounded for display.

| Program | Transcript | Scope |
|---|---|---|
| [counter](counter.py) | [results](counter.txt) | Joint correlations before a readable signal, with 78 sparse simulations |
| [interaction](interaction.py) | [results](interaction.txt) | Phase circle, disk and cost with 480 random cases, five endpoint cases and 12 hidden mixtures |
| [loops](loops.py) | [results](loops.txt) | Equal cycles at the limit and one link beyond, 32 sizes and 81 additional orbit checks |
| [leak](leak.py) | [results](leak.txt) | Weak transfer on three chains, finite-time bounds and 384 two-input tests |
| [charge](charge.py) | [results](charge.txt) | 72 initial circuits, 32 boundary cases and both signs of the forward variance defect |

## Machine-checked mathematics

Use leanprover/lean4:v4.37.0-rc2 with built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. See [original setup](../One-Proof/Checks.md) and [license](../One-Proof/LICENSE). To request a recursive rebuild from the supplied project sources run

    python -B verify.py --rebuild

This invokes the [previous chain](../Inside-Reuse/Checks.md) followed by the eight modules below. Use --lean for only these eight with earlier compiled dependencies already on LEAN_PATH. Use --previous for earlier numerical suites which need [additional dependencies](../Inside-Comparison/Checks.md). Keep unrelated supplementary directories off LEAN_PATH.

| Module | Axiom audit | Statements | What Lean checks |
|---|---|---:|---|
| [ConeOrbit](ConeOrbit.lean) | [log](ConeOrbit-log.txt) | 11 | Support growth in both directions around a fixed state |
| [LocalCycle](LocalCycle.lean) | [log](LocalCycle-log.txt) | 2 | Reduction of all powers to a centered window of localized representatives |
| [TwoCycles](TwoCycles.lean) | [log](TwoCycles-log.txt) | 4 | Independent evolution of the two preparations beyond the distance limit |
| [FarRead](FarRead.lean) | [log](FarRead-log.txt) | 3 | Factorization and the absence of a local message |
| [LagTest](LagTest.lean) | [log](LagTest-log.txt) | 3 | Equivalence of return data and recurrence, followed by the distance test |
| [FiniteRange](FiniteRange.lean) | [log](FiniteRange-log.txt) | 4 | Two exact isolated returns and the receiver with a stable component |
| [SiteLaw](SiteLaw.lean) | [log](SiteLaw-log.txt) | 3 | Calibrated columns and the restriction on a localized realization |
| [ReachLaw](ReachLaw.lean) | [log](ReachLaw-log.txt) | 3 | Realization, rounded distance inequality and combined theorem |

The eight new modules were compiled in order with warnings treated as errors against previously built dependencies. The 33 theorem audits use only propext, Classical.choice and Quot.sound. The verifier checks the logs, counts theorem declarations and rejects explicit proof gaps or added axioms in these modules. This edition did not repeat a recursive build of all predecessors.

## Interpretation

The Lean checks cover the stated algebraic implications. The choices of graph, support, physical clock, implementable gates and inputs are part of the modelling. The speed optimizations, phase analysis, construction attaining the bound and finite-precision estimates include written proofs and numerical tests. Those further arguments have no Lean certification in this edition. The simulations describe idealized devices. No physical measurements were made here.
