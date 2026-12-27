# R281 · One device, many tests

**Daniel John Murray · The Bounded Observer · Research draft · 27 December 2026 UTC**

[Interactive guide](index.html) · [Four preparations](Four.md) · [Release times](Collision.md) · [Reproduce the results](Checks.md)

Suppose you can give a source any preparation you like. Each time, a simple model explains the observation perfectly, including how often the detector fires. Does that mean one device of that kind can explain the whole experiment?

**In this example the answer is no.** The rival can mix free fermion states, create pairs and throw away high-energy events. It can fit every preparation separately. The obstruction appears when we insist that the same operation process all the preparations, without being told which one we chose. The decisive comparison uses three input paths and four preparations. Test each path alone, then send their equal coherent sum.

[Start with the four preparations](Four.md). For this specific example four is the smallest number of unassisted pure preparations that can exclude the rival at every positive common efficiency. An explicit number- and energy-conserving two-body interaction realizes the example on eight modes. The receiver can compare the outcomes with local measurements on the two arms.

[Read the wider construction](Joint.md) for the exact example, the measurement error bound and two ways to acquire the data. It identifies a relation that a bounded observer can lose by retaining only a list of successful fits. It also gives a negative result about a tempting shortcut. Looking only for one input where all lower outcomes vanish would miss this device.

## Follow the argument

| Question | Result |
|---|---|
| Could the detector produce the signal by discarding events? | [Two inequalities](Filter.md) characterize safe scalar energy filters for the recorded blocks. At a hard ceiling there is a sharp minimum missing probability. |
| How many controllable paths expose the problem? | [Four generic paths](Inputs.md) suffice for an exact cancellation in this finite source. Six give a Bell direction. Three with an injective lower map allow a common imitation at some positive efficiency. |
| What if every preparation passes? | [A fixed operation](Joint.md) must also satisfy a quadratic rank constraint. A stable test remains possible with small leakage. |
| Could a tiny source produce a real pair? | [One contact repeated twice](Collision.md) can release a Bell pair with certainty using one bank state per allowed energy. The complete timing table fixes a minimum interaction budget in this model. |
| What hardware matters? | [Changing the available controls](Controls.md) changes both the answer and its units. A two-pulse calculation has an exact algebraic certificate. |
| What would an experiment have to count? | [Sample designs](Protocol.md) separate claims about the precursor from claims about the accepted state, including a test without a shared spatial frame. |

## What has been checked

The package contains paper derivations, thirteen calculation replays, an offline interactive page and [56 selected Lean statements](Record.lean). Lean checks the core four-preparation contradiction for finitely many branches given the Gaussian identity and exact zero probabilities. The measurement reduction, finite-error bound and synthesis theorems also use paper proofs. The [verification guide](Checks.md) lists the formal subset, assumptions and failure cases. All counts are synthetic. No physical source or laboratory calibration has been tested.

The comparison starts with finite quantum systems, specific accessible modes, a coherent input interface and a stated set of rival operations. The energy model and the repeated-contact example are separate constructions. Neither has been derived as universal dynamics. The next physical question is whether a specified source and receiver can create and compare the necessary superpositions without leaving a record elsewhere. The calculation tells us exactly why that record matters.
