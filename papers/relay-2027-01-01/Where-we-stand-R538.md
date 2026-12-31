# When can two records tell us more than one?

**Daniel John Murray · Bounded Observer R538 · 1 January 2027 · Local research edition**

[Try the 171 choices](R538-what-fits.html) · [Technical guide](Draft-R538/README.md) · [Paper](Draft-R538/Blind.md) · [Checks](R538-replay.txt)

The outside reader asked a useful question. What has to be true before people inside a world can establish a shared fact? This edition takes one small part of that question all the way to a test.

Suppose two instruments show the same three photographs. The instruments could have moved differently between pictures. A reader inside the experiment has to discover which explanation fits, without anyone giving it the missing speed.

## What the reader learned

We gave it two labelled signals and a list of possible ratios between their energy gaps. The same measurement works whichever ratio nature supplies in this model. It counts each kind of excitation separately. The ratio itself is absent from the instructions.

In one finite example, the correct ratio is 10 to 13. The reader has 171 choices. Watching through a three-tick cycle leaves 45. Adding a four-tick cycle leaves eight. Adding five leaves three. Adding seven leaves **one**.

Why seven? The gaps 10 to 1, 10 to 7 and 10 to 13 leave **identical averaged states** for every cycle up to six, with the random waiting counts discarded. Even a perfect reader cannot separate them under that protocol. The four cycles together separate every one of the 171 possibilities. This sharp threshold belongs to the stated list and timing rules. [Proof and assumptions](Draft-R538/Exchange.md) · [Lean arithmetic](Draft-R538/Steps.lean)

The interactive display shows the ideal comparisons. Real observations involve noise. The deliberately conservative pairwise simulation for that example used 362,936,320 pairs per run. This is a sufficient budget for one simple design, far from a hardware estimate or a minimum. [Simulation log](Draft-R538/exchange.txt)

## Why two identical-looking records can fail

In a second experiment each record can pass every check made on it alone. The reader's power changes when the records have a different shared past.

| Which two records are compared? | What the model predicts |
|---|---|
| Two blocks from one common random launch | Every candidate can look right. The reader should withhold judgment. |
| One intact block kept from each of two independently randomized launches | The same reader can recover the ratio under the rational promise. |
| The same stored blocks with their occupation coherence erased | The distinguishing signals disappear. |

Keeping an unmeasured record lets a reader change **which histories it compares**. A written report of the first comparison cannot supply that capability. This result is specific to the stated state preparation and allowed measurements. The [three-arm test](Draft-R538/Blind.md) includes the failure case where even the launches have a common timing history.

A numerical run covered nine possible truths. The rule recovered all nine with independent timing and declined to choose in all nine shared-time controls. It also checked the three comparisons above by direct matrix operations. [Numerical results](Draft-R538/blind.txt)

## The most important counterexample

Can a successful reading itself establish that the records came from independent histories? **No.** One source can advance three signals at rates one, two and three. With a random common offset, every pair of records has exactly the same complete quantum state as an independently timed pair. Comparing all three together can still expose the common origin.

In the worked model a particular yes result moves from **50% to 53.125%**. The difference survives even when the test conserves total energy. These are exact predicted probabilities for the two preparations, with no experimental data. The counterexample explains why an observer can get a physical ratio right while getting the history of the evidence wrong. [Three-record proof](R538-origin.md) · [Direct checks](R538-origin.txt)

The [copy-cost paper](Draft-R538/Cost.md) proves matching orders of growth for the two-block method and general measurements of the same supplied states under fixed block budgets. At fixed confidence, the balanced source requires order D² log D copies as the largest permitted sum D of the two reduced integers grows. A specially engineered source can reduce this to order D log D. Preparing that source has its own cost. The [reference design](Draft-R538/Ladder.md) solves a separate problem about distributing weight across a fixed number of levels.

## What the outside assessment got us to check

| Starting point | What is earned or still owed |
|---|---|
| Geometry | Neither test uses spatial coordinates. Neither derives a physical dimension, distance or gravity. |
| Time | The reader needs no absolute clock reading for the repeated-step test. It assumes stable operations, controllable delays and memory. A sampled phase alone can hide whole turns. |
| Distinguishability | Recognizing two kinds of excitation and counting them are inputs. The ratio is inferred. |
| Shared reality | Agreement alone cannot certify independent origins. The extra comparison assumes a physical way to preserve a record and vary its history. |
| Quantum structure | The [One Law theorem](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) obtains a finite matrix trace representation from the law on composable journeys with a reversal operation and complex weights. This edition uses specific quantum systems and controls. It does not derive the law from being finite. |
| This universe | Which interactions provide those capabilities, how their scale is fixed and which stable observers arise remain open. |

## The next decisive check

The missing physical resource has become more precise. Can a finite autonomous system produce independent comparison histories, keep a record coherent long enough to use it, and leave reliable evidence of the comparison? Count the memory, the initial preparation and every discarded timing label. Replaying the same closed cycle cannot by itself establish independence. A model that uses a hidden timing source to supply the answer would fail this test.

These are mathematical results and simulations. The [13 formal statements](Draft-R538/Questions.in) cover selected parts. The logical audit is useful regardless of how favorably an AI rates the programme. No independent physical confirmation or claim of priority is made.
