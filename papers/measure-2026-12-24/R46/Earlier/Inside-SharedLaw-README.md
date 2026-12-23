Earlier programme note · Inside-SharedLaw/README.md · Links to omitted assets shown as archive paths.

# What a fresh experiment cannot tell you

**R42 · Daniel John Murray · 23 December 2026 · Working research**

Read the 18-page paper (archive file `Shared-law.pdf`) · Try the experiment (archive file `index.html`) · Check the arguments (archive file `Checks.md`) · Replay the calculations (archive file `verify.py`) · [Earlier public clock paper](https://thantiklermcirony.github.io/bounded-observer/records/Inside-SharedMotion/Shared-motion.pdf)

## Two devices, one question

Can you decide whether two operations take place on the same hidden qubit? In this example two fixed five-qubit devices have identical energy spectra and final operations. Every possible experiment consisting of preparation, one uninterrupted wait and a measurement on the accessible qubits agrees at every time, even with a reference. Any number of fresh repetitions has the same limitation.

Keep the memory between two half waits. Flip the third visible bit at halfway. On the specified input the same final sign test now gives opposite results with certainty.

| One run, same sign test | Separate hidden sites | Shared hidden site |
|---|---:|---:|
| Uninterrupted | 100% | 100% |
| Flip with a fresh memory between waits | 50% | 50% |
| Flip with the same memory | 0% | 100% |

The percentages are theoretical chances of obtaining the minus sign. The first row gives a certain outcome and no evidence about the device label. This distinction is the point of the test.

## What has been established in the model

1. **Reconstruct the fresh predictions.** A single full channel at quarter time suffices given a known global finish and spectral width below 5/2 turns. Two channels, at a quarter and halfway, suffice below 3 turns without the finish. Explicit alternatives defeat each schedule exactly at its threshold. With stationary, full-rank memory and unbounded width, a particular triple of times suffices and any pair of times can fail. These are exact inverse results for the family in equation (1).
2. **Infer the hidden relation.** If every interaction touches at most two qubits, the compatible conditional operations must act on one hidden qubit each. The retained-memory test reports whether they share that qubit. More general hidden sites allow intermediate outcomes.
3. **Optimize the observer.** For two fixed waits a and b and equal priors, even with an extra reference and an arbitrary intervening operation, the best identification probability is (1 + sin²(πa) sin²(πb)) / 2. For a combined half run the best is 62.5%. A full run, split equally, gives certainty.
4. **Narrow the earlier clock question.** Below two turns with a full operator finish and the interaction restrictions on page 12, every accessible history has an explanation as an initial fixed choice of data dynamics. The two clock scores cannot both be 21/32. The largest attainable smaller score is 9/16. This improves the earlier exclusion below 3/2. The four-score question at higher widths stays open.

## Limits and next work

The paper assumes quantum measurement, a fixed time-independent generator, supplied controls and a memory starting independently of the input. The inverse arguments require a full-rank memory. Exact channels require many settings. A large frequency can pass the three-stop test to high precision and still give a very different fresh reading elsewhere. No hardware data or independent review is claimed.

The result connects two programme targets, reconstructing the motion and determining what a record lets an observer do. An external halfway operation remains a resource. The next question is whether an autonomous controller can implement it with the same resource accounting and a verifiable retained record. No spacetime geometry, matter parameters or universal dynamics have been derived here.

See the proof and reproduction guide (archive file `Checks.md`) for the exact division between written proofs, checked Lean steps and numerical stress tests.
