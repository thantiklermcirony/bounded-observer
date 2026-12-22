# What one interruption reveals

**Daniel John Murray · Bounded Observer · 23 December 2026 · R25 · Working paper**

[Read the 13-page paper](From-within.pdf) · [Explore the two devices](index.html) · [Proof guide](Checks.md) · [Combined theorem](Within.lean#L57) · [Reproduce](verify.py)

## Same record, different response

Imagine three indicators. Each has labels 0, 1 and 2. Choose two in secret. They can move together from 11 to 02 and back. In one device the third label makes no difference. In another it can reverse the motion. An internal observer reads how many indicators are at 1.

For the devices on page 9, **every sequence of ordinary projective count readings has exactly the same probabilities**. This includes changing the next delay in response to earlier counts. It requires a fair hidden sign that stays the same within each trial. Initial visible states can be arbitrary and independent of the hidden labels.

Now start at 111. Wait, swap 0 and 1 on the first site, wait again and count. A hit means exactly two labels are at 1.

| Ideal protocol | Pair only | Third site reverses the motion | Decision between these two devices |
|---|---:|---:|---|
| Two waits of π/4 each | 1/2 | 5/6 | Choose reversal at 29 or more hits in 42 independent trials |
| Independent exponential waits at rate 2 | 3/4 | 5/6 | Choose reversal at 407 or more hits in 512 independent trials |
| Same random waits, hidden sign refreshed at swap | 19/24 | 19/24 | The distinction disappears |

The coupling strength is one. The first two decision rules have less than 1% error under each of the two exact alternatives. Real calibration and memory errors change that calculation. [Integer tails](threshold.py) · [Rates](threshold.txt) · [Direct simulation](trial.txt)

A second setting adds a quarter turn after the swap. The two hit probabilities locate a point in a disk. Both timing protocols must put it at the same point. An independent random replacement has to agree with its horizontal coordinate. [Formula and limits](From-within.pdf) · [Six examples](family.txt)

## The larger result

In the preceding study, *What three waits can tell an observer*, every term was assumed to involve at most two visible sites. This paper lets the generator involve **all** sites. Under specified calibration, score and timing conditions, the response to replacing one random site measures how many sites participate in the instantaneous count change. Two forward waits suffice to extract it. A further test of permutations and phases checks whether different pairs interfere. The four general tests on pages 2–8 use one uniform starting ensemble. The special 111 comparison above is a separate illustration.

This gives a sufficient set of tests for the entire one-contact count law at arbitrary delay, including on coherent inputs within a fixed total and count. The same law can hold when the response test fails. This is a genuine distinction between a prediction of the record and a prediction of an intervention.

A second limit is quantitative. A branch seen in one run per million can carry half the squared instantaneous rate. Page 12 derives a bound on the part seen through the timers even with several frequencies. [Calculation](blur.py) · [Transcript](blur.txt)

## Where this fits

1. The [public exchange law](https://github.com/thantiklermcirony/bounded-observer/blob/f37e6b11d740dbf4be793412d338a82ace1d63e8/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) obtains finite matrices from positivity of exchanges.
2. [R20–R22](https://github.com/thantiklermcirony/bounded-observer/tree/f37e6b11d740dbf4be793412d338a82ace1d63e8/papers/memory-2026-12-23) study a count process, coherent cancellation and the cost of the apparatus. The subsequent local memory study shows why reusing a hidden label matters.
3. Here, a joint repeatable label test gives matrix units and a hidden multiplicity. A continuous reversible group of waits supplies a generator. Page 3 identifies the access assumptions. Phase control, time calibration, tracial preparation and the existence of those operations are inputs. No underlying spatial distances are assumed.

All examples are calculated within quantum mechanics. Physical selection of the instruments and dynamics, an end-to-end Lean reduction from raw outcomes and experimental confirmation remain open. This local study follows the published R22 cutoff.
