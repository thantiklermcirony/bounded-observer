# Can two clocks discover their own law?

**Daniel John Murray · The Bounded Observer · 23 December 2026 · R30 · Working paper**

[Read the 18-page paper](Inside-engine.pdf) · [Explore the clocks](index.html) · [Proof and replay guide](Checks.md) · [Central Lean result](ClockLaw.lean) · [Finite detector certificate](certificate.txt)

## The experiment

Two copies of the same clock start together, with one secretly moved ahead by a whole number of ticks. You have no time of day. Given both clocks, can you recover the difference?

The preceding paper *Can one question reveal a memory?* showed that the same sign question at integer times can identify a register while leaving different continuous motions possible. Here two explicit motions agree on every one of those sign operators. The comparison uses additional coherent access to the clock packets constructed from the sign in the paper. One clock by itself has no information about the offset.

| Eight tick states | Best probability with unknown uniform origin | First return of the ray |
|---|---:|---:|
| Regular spectrum, positive lines 1, 3, 5, 7 | 67.1875% | 8 ticks |
| Sparse spectrum, positive lines 7, 11, 17, 19 | 32.8125% | 8 ticks |
| Triple speed, positive lines 3, 9, 15, 21 | 67.1875% | 8/3 ticks |
| 24 occupied directions, same eight orthogonal ticks | 95.3603% | 8 ticks |

Lines are given in units of π/8 and each has a negative partner. The secret offset is uniform. If the origins are independent, all of these clocks fall to 12.5% success.

## What determines the answer?

Take a clock whose n orthogonal ticks span its entire orbit. List every ordered pair of occupied energies. For each different sum count how many times it occurs, square the count and add. Divide by n cubed. This is the best probability of recovering the offset. The count is known in mathematics as additive energy.

The maximum occurs exactly at equal spacing. Near the maximum a finite score gap lets us select that spacing using only a lower bound for the success rate. If n ticks are the first full cycle, the step is fixed too. For the symmetric sign orbit this gives precisely the previously derived least-speed curve. It fixes the action on the observable algebra and leaves invisible dynamics undetermined.

Extra directions can beat the ceiling. A swap measurement between two clocks with independent origins tests the required capacity. A common origin with a random integer offset cannot substitute for this calibration. See pages 8–9 for the noisy case.

## How a physical reader can do it

One time-independent interaction uses only the common tick labels and the same phase convention in both devices. The clocks' own energy gaps distinguish the motions. The pointer starts in a blank state and has 1,025 possible states. Its path can eventually return and disturb the answer.

* Under the stationary common-origin preparation the regular model scores at least 66.7044% throughout the interval from 131,072 through 262,144 model ticks. The sparse model cannot exceed 32.8125%. A blank counts as a failure.
* With weaker coupling the prediction holds for every common starting phase, including a single product packet. The bounds become at least 66.7612% and at most 32.9133%, respectively, throughout the interval from 4,194,304 to 8,388,608 ticks.
* With independent trials and either of the two specified alternatives, classify 24 or more hits out of 47 as regular. The probability of the wrong classification is below 1% under either ideal model. This decision cannot by itself certify an unknown spectrum among all possible clocks.

These are mathematical predictions. No laboratory data have been collected. Finite quantum mechanics, coherent packet preparation, the interaction, output access and the ready pointer are inputs. Why observers would optimise this score and how an apparatus can repeatedly supply its own order are still open. The [public research guide through R22](https://thantiklermcirony.github.io/bounded-observer/records.html) describes the earlier results on internal clocks.
