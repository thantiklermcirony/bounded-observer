# R270 · A clock changes sides

**Daniel John Murray · The Bounded Observer · 27 December 2026 UTC · Ongoing research**

[Try the seven examples](index.html) · [Main paper](Rays.md) · [Walk proof](Delays.md) · [Lean](Record.lean) · [Reproduce](Checks.md)

Two sources send out signals. The recorder remembers whether the signals came together, passed one site apart or never registered. Repeat with a signal that swaps sides. Four phase durations can then test a geometric assumption without feeding a time or position log into the calculation.

**The test.** Add up the middle signal's two durations. If that sum exceeds the two outer durations combined, no ordinary norm in any dimension can measure all three as lengths with the same transported unit. A symmetric quadratic fit on the observed plane has one positive and one negative direction. The fit predicts a fourth reading. A rival clock with the same limiting speed passes the first test and fails the fourth.

## Read in this order

| Question | Result | What it needs |
|---|---|---|
| [Can geometry be tested from inside?](Rays.md) | Triangle obstruction, fitted interval and independent fourth signal | Repeated separation, straight propagation, reusable clock rates |
| [Can a detector supply the durations?](Delays.md) | Two-gap timing law with unequal launch times, tested by [direct simulation](flights.txt) | Specified discrete quantum walk, stable launch parity, narrow packets and late collection |
| [Can agreement force the rates?](Rates.md) | Three placements and three equal-contact comparisons fix a quadratic rule at sampled rays, barring degeneracy | Contact law in a velocity chart, stable rates and exactly matched contact probabilities |
| [What if clocks have different gains?](Gains.md) | Two contrasting rows calibrate their ratio. Other pairs can leave opposite signs possible | Constant multiplicative errors and calibrated yields |
| [What if rays are mixed?](Mixtures.md) | A single monotone equation and a paired-trial repair for shared losses | Known exposure or repeatable hidden settings with conditionally independent trials |
| [What can finite counts tell us?](Estimates.md) | Sign certificates from two settings, with explicit failure cases | Specified probability model and error bounds |

The [simulation](flights.py) gives a strict excess of 1.254 at size 48 against 1.333 in the ideal calculation. Its withheld reading is 1.794 against 1.852 predicted from the other finite readings. The difference remains visible. The [independent implementation](sparse.py) tests the propagator at small sizes. [Synthetic checks](rays.txt) include 3,000 examples and different forms of selection.

## What has been proved

The [21 Lean statements](Record-log.txt) include the norm obstruction, scalar identities and selected steps of the other arguments. The detector limit, statistical estimates, inverse results and full rigidity arguments are paper mathematics. The computations test implementations and examples. They supply no physical observation. The largest assumption still shared by the different tests is that the same preparations, steps and clocks can be transported across trials. The signal dynamics already use a line and a common step. This result does not derive the substrate or general relativity.

The [earlier contact calculation](Meet.md), [renewal calculation](Contact.md), [parity proof](Parity.md), [local calibration](Counts.md), [archive](Archive.md) and [synchronous result](Survey.md) provide the background needed to inspect the derivation. See [Checks](Checks.md) for provenance and limitations.
