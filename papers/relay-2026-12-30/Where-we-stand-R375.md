# When do our records force an explanation?

**Daniel John Murray · The Bounded Observer · Programme overview through R375 · 29 December 2026**

[Read the paper](Draft-R375/Carry.pdf) · [Seven settings](Draft-R375/Turn.md) · [Proof and calculation guide](Draft-R375/README.md) · [Verification report](R375-replay.txt) · [Programme map through R374](Where-we-stand-R374.md) · [Public overview through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The result in plain language

Imagine a world where one instrument gives you a light and a bell. You can look at the light when the bell rings. You never see the underlying machinery or a stopwatch. The question is when the record of the light forces a particular kind of motion.

In a specified finite quantum model, **one exact relationship between seven pairs of readings forces the measured part of the device to behave as a rotating quantum bit**. At a stationary state that gives every physical direction a chance to appear, just two pair correlations suffice. The rest of the apparatus can still lose information. The proof distinguishes those two parts.

| Waiting rule | Chance the next sign agrees with the last |
|---|---:|
| One ring at the reference rate | 75% |
| Two rings at that rate | 50% |
| One ring at twice the rate | 90% |
| Two rings at twice the rate | 74% |

These are the predicted consequences of the exact relationship. An observer who had established the relationship could predict the probabilities of every later string of signs under the specified operations, given the first sign. Two rounded percentages on their own cannot establish that the relationship holds exactly.

The starting assumptions include quantum operations, a reproducible sharp reading, time-homogeneous evolution of the full system, and a specific independent distribution of delays. A geometric choice of preparation steps can replace the assumption of an initially full-rank state on the accessible part. Those steps have finite mean length and no preset maximum. This is a conditional route from records to a law of motion. The choice of physical premises is still part of the theory we need to explain.

## One experiment, two different questions

**What can we establish with finite evidence?** The [short test](Draft-R375/Bell.md) uses 2,400 pairs to distinguish two specified timing behaviours with either error below 0.92% under the stated conditions. A different [three-schedule comparison](Draft-R375/Turn.md) contrasts the predicted qubit with a pre-existing sign path that is unaffected by reading. With 24,000 choices its one-sided error bound is 0.824% after rounding up. An invasive classical apparatus is outside that comparison. These are proposed experiments.

**When is the visible law completely identified?** With extra phase controls, the [reconstruction proof](Draft-R375/Observer.md) provides a test based on finitely many exact probabilities. At closure it fixes the accessible algebra, its time evolution and the marked controls. Even [a larger rival allowed to lose information](Draft-R375/Dissipation.md) must preserve the part certified by the test under the stated assumptions. A single continuing history can recover limiting frequencies in one accessible component. The observer cannot infer which other components were never visited.

In the [exact calculation](Draft-R375/learn.txt), the learner used 855 simulated record probabilities at one clock rate. It then predicted every one of the 32 five-sign records for a sequence of four changed rates. All matched direct calculation exactly. The learner was not told how many levels the simulator had. This was an internal mathematical check on a model chosen for the test. No physical readings were collected.

## The route back to matter and gravity

The [previous study](Where-we-stand-R374.md) showed that adding one extra site can reveal a difference between two hidden mechanisms. That calculation depended on the connection leaving the hidden reference alone. R375 gives a [test for the connection](Draft-R375/Link.md). When the same unknown turn acts at each transfer, four consecutive particle counts can certify that the turn leaves the relevant site coefficients unchanged. Including a count-dependent energy offset and the hidden drift can require six counts.

But two different moving references can conceal [two versus four physical influences](Draft-R375/Rivals.md) for any prescribed finite range. The observer may correctly reconstruct the entire accessible dynamics and still have more than one microscopic way to realize it. This is why the programme must say which distinctions could ever affect anything an observer can build or remember.

| Part of the programme | What is better understood | What remains open |
|---|---|---|
| Quantum structure | The founding return rule has a finite representation. A specific pattern of timed readings can now select a rotating qubit inside a broader quantum model. | Derive the time rule, measurement update and available interactions from fewer physical inputs. |
| Matter and motion | A finite observer can identify an active generator in units of a clock rate and test a proposed interaction form. | Select the actual matter, masses, couplings, energy scales and dynamics. |
| Spacetime and gravity | Clock and source experiments show which comparisons can distinguish some rival couplings. | Derive common geometry, its source, the dynamics of gravity and the observed cosmic history. |
| Living and conscious observers | Records have physical requirements. One history can be informative even without resetting the system. | Explain the origin and persistence of living observers and the relationship between records and subjective experience. |
| Physical confirmation | The study offers testable limits, synthetic checks, explicit error bounds and failure cases. | Independent review and physical experiments discriminating viable explanations in nature. |

## The next question for a theory of everything

The observer is still being given an independent bell. The same averaged readings on a finite device can arise from different distributions of waiting times. There is consequently a risk of attributing a property of a clock to the world it measures.

The highest-value next step is to put the timing source, the detector and the record inside the dynamics together. Can an observer compare two clocks made of the same physical matter and check the needed timing assumptions without appealing to an outside time standard? If absolute certification is impossible, which predictions survive every compatible clock?

The package includes 82 Lean statements across six modules and six computational reports. The complete mathematical arguments are written proofs for review. This is a local research draft. The public edition remains R362. The programme has no defensible percentage of overall completion.
