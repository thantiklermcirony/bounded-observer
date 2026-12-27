# R292 · What would have happened without the reader?

Daniel John Murray · Bounded Observer research programme · 27 December 2026 UTC · Local working edition

[Interactive experiment](index.html) · [Main proof](Reading.md) · [300-run test](Trial.md) · [Reproduce](Checks.md) · [Lean](Record.lean) · [Dependency report](Record-log.txt)

**A compulsory record can leave enough information to reconstruct the probability of an experiment that was never run.** Which questions the observer can ask determines whether this is possible. The device can carry fully coherent memory between readings.

Imagine a lamp at the end of a route. We want its chance of lighting if nobody stops the signal. At each checkpoint we must ask a yes-or-no question. With three paths, privately choose one at random and ask if the signal is there. Give that answer a minus sign and the other a plus. Multiply all these signs by the lamp sign. Each reading divides the average signed signal by three. The proof gives an exact converse, even against adaptive choices. With only two paths a compulsory sharp reading can leave no way to recover the answer.

## What the observer can infer

1. [A sharp question at every checkpoint](Reading.md). The entire worst-case decision problem reduces to a biased coin. At three paths, distinguishing always lit from always dark with 95% accuracy takes 23, 219 or 1,971 runs with one, two or three compulsory readings respectively.
2. [A gentler measurement](Instruments.md). In one two-level family, after seven compulsory readings, devices which would give opposite certain answers can have identical observed statistics. A second measurement strength restores identifiability.
3. [The control requirement](Span.md). A finite linear test decides whether the permitted instruments can recover the undisturbed probability for every device. A matching construction gives the exact worst-case amplification of statistical discrepancies. The [trial plan](Trial.md) retains a case where quietly recording finer details gives the wrong prediction.

## What the tables say about motion

4. [Before choosing coordinates](Order.md). Two labeled calibration tables determine precisely which linear endpoint averages are fixed under complete uniform sampling with unrestricted finite hidden width. A scrambled five-cycle recovers a signed step up to reversal. Complete support leaves no extra fixed linear mean.
5. [A comparison without a ruler](Match.md). If the largest agreement allowed by one positive path distribution is C, uninterrupted unitary motion achieves at most 2C − C² under the matching premises. Two levels attain the full curve. A proposed 675-run comparison is a version of a Leggett–Garg test.
6. [Two stages of a clock](Flow.md) and [stronger bounds](Bounds.md). The two stage laws cap progress without knowing an energy budget. One exact pair of tables allows 81.25% by a joint path model and 83.80% by an explicit coherent construction, with an 84.65% upper bound. The exact optimum is open.

## Scope and status

The first part needs calibrated instruments and private settings. It does not require resetting hidden memory between checkpoints. The second uses separate calibrations on the complete uniform population, including hidden states. These are different access conditions. A record is an instrument output. No conscious witness is assumed.

The finite trace representation enables this work. It does not by itself select the preparations, dynamics, measurements or private controls. These are conditional mathematical results within quantum theory. Novelty and independent assessment remain open. All calculations use models. Neither a hardware test nor a physical derivation of the full framework is claimed.

[The evidence map](Checks.md) identifies the 45 selected statements checked by Lean and the remaining paper arguments.
