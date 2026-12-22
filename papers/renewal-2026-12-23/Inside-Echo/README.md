# Can one question reveal a memory?

**Daniel John Murray · The Bounded Observer · 23 December 2026 · R29 · Working paper**

[Read the 17-page paper](Inside-echo.pdf) · [Try the experiment](index.html) · [Proofs and reproduction](Checks.md) · [One-bit bound](Recovery.lean)

## Try it with four bits

Read one binary question at ticks 0 and 8. The answers are always opposite. In a new trial read the same question at ticks 0, 1 and 8. Ignore the answer at tick 1. How often are the first and last answers opposite?

| Ideal trial | Four independent slots | Four two-level sectors |
|---|---:|---:|
| No middle reading | 100% | 100% |
| Middle reading at tick 4 | 50% | 50% |
| Middle reading at tick 1 | **50%** | **75%** |
| Recall of a single sign with the pulse protocol | 100% | 100% |
| Recall at a random address after a random four-bit word | **100%** | **62.5%** |

The two models agree on every two-reading distribution at every real delay with a maximally mixed reset. The rival passes even the one-bit memory test. Its different addresses under the specified protocol overwrite the same sign. These are calculated probabilities.

## What the timing forces

Assume finite complex quantum mechanics, time-independent evolution, a sharp question with the Lüders state update and a calibrated clock. At a perfect reversal after 2m ticks, try each interior delay from 1 to m on a separate preparation. If every interrupted end correlation vanishes, the 2m tick observables mutually anticommute. Pairing observations m ticks apart produces m independent binary slots. Dimension is a multiple of 2 to the power m. No spatial graph or tensor division was supplied.

A bare history of readings identifies relationships among the questions, yet cannot recover the stored words in the selected model. A phase turn on the same port, timed feedback and a clean detector per definite sign make the register usable. The entropy removed from the system has to go somewhere.

With imperfect returns the one-bit bound still applies. An uninterrupted mean at most −0.999 and a midpoint mean at least −0.005 certify at least 99.5% correct recall after one return, assuming the reset and controls. Use population values or simultaneous confidence bounds. The many-slot theorem has stronger requirements.

## What time still hides

A faster system can agree exactly on any fixed subdivision of the tick. Under exact reversal a continuously random lag estimates how much spectral weight is hidden above the lowest band. Zero such weight selects the least mean square frequency. In that case the same visible evolution has an Ising path and a number-preserving hopping path. Their first tags have overlap √(3/63) ≈ 0.218 for four slots. The two forms of a generator alone do not identify which question a physical observer reads.

This supplies a route back to the chain in the preceding study *How long can one bit remember?* with different couplings and a different tag. There is no automatic transfer of its prepared physical source. The order can now be written from an initially mixed register at an explicit cost in clean detectors. Supplying all the operations autonomously while preserving the test statistics remains open. The [public research guide through R22](https://thantiklermcirony.github.io/bounded-observer/records.html) gives the earlier internal-clock setting.

These are model theorems and proposed comparisons. The observation rules, timing law and controls are assumptions. The study supplies no laboratory observations or proof of a universal dynamics.
