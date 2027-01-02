# When a record can predict a different experiment

**Bounded Observer · R584 · 2 January 2027 · Local research edition**

[Try the three examples](R584-observers.html) · [Research guide](Draft-R584/README.md) · [Proof and calculation log](R584-replay.txt) · [Previous milestone](Where-we-stand-R583.md)

Imagine two sealed machines that charge you exactly the same amount, win exactly as often, and keep going for the same number of rounds in distribution. Even with unlimited records of their normal operation, you could never tell which one you had.

**Change the experiment and one can answer yes with certainty while the other answers no with certainty.** This happens in an explicit finite quantum model with one exposed switch. The protocol uses six waits and controlled phases. Both devices can be arbitrarily close to the best possible return. The closer they get, the longer the distinguishing test takes.

## What that means for the central question

The programme asks whether the conditions that allow observers to keep records can select the dynamics that produce those records. R584 gives a limited positive answer and a reason the obvious extrapolation fails.

**One contact.** Give an instrument a finite reserve. It pays to attempt a transfer, and a successful transfer replenishes some of that reserve. Assume fresh supplies, a stationary independent starting state, a restriction on work extraction and a limit on consecutive transfers. At the break-even price, lasting much longer on average than the initial reserve alone could support forces the instrument's average response toward a particular interaction. This includes responses to controls it never used to earn its keep. We did not specify a decision rule for the operator.

For a three-level memory in the worked example, the highest permitted chance of success on a first transfer is 85.71%. The most efficient design chooses **75.97%**. Trying to make it more reliable costs too much. On a retained test specimen that design has a **44.89%** chance of two successes in succession. That second probability is a prediction of the model. It has not been measured.

[Selection](Draft-R584/Pressure.md) · [Prediction](Draft-R584/Persistence.md) · [Two indistinguishable designs](Draft-R584/Drift.md) · [Finite fee in place of a strict cutoff](Draft-R584/Clipping.md)

**A limit in time.** If expected operating life grows like the square of reserve size, the break-even guarantee extends to tests much shorter than the square root of reserve size, in fixed model units. Tests at that scale can already distinguish designs with identical service histories. Achieving the best leading lifetime coefficient extends agreement through every fixed multiple of that duration. The inference averages over paid attempts and restarts. A single lucky run is a much weaker observation. In one example a conservative single-run guarantee at 99% confidence would require about 9.59 billion paid trials.

[The duration limit](Draft-R584/Drift.md) · [Single-run cost](Draft-R584/audit.txt) · [The value of feedback](Draft-R584/Second.md)

## The whole system changes the answer

What if every microscopic site in one system has to be just as good as the best separately designed contact? In our finite qubit model the exact local tables would force isolated, balanced pairs. But the efficient design favors one side. **The two ends cannot both get that advantage.** This remains a conflict even when the sites have different clock rates and biases. Two separate estimates show that approaching the local target is also obstructed for specified classes of interactions.

[Exact compatibility](Draft-R584/Network.md) · [Two-body interactions](Draft-R584/Pair.md) · [Fixed interaction order](Draft-R584/Local.md)

We then changed the task explicitly. Remove the limit on successive transfers. Protect the **whole system** against work extraction across a fixed number of copies. Test every site separately with a fresh specimen. Now the best average score and the best worst-site score converge to the same limit. One fixed Hamiltonian attains that limit asymptotically by changing which group of bits carries a label according to the total number occupied.

There is a substantial cost. At one-third occupation and a positive limiting optimum, typical direct transitions of the generator, weighted by their squared size at rest, must change about **two-thirds** of the bits. An interaction can also depend on unchanged bits. Including those brings the necessary size of the largest interaction term to **at least seven-ninths** of the system in the limit. We know the first fraction is sharp. Whether seven-ninths is attainable remains open.

This is an obstruction to using this optimization to explain why physical interactions appear local. A different resource model, restricted control, distinct roles for sensors and memories, or an independent route to locality is needed. The construction assumes a finite quantum state space and a Hamiltonian. It does not derive either from boundedness.

[One common law](Draft-R584/Common.md) · [Counting the unchanged bits](Draft-R584/Order.md) · [Finite calculations](Draft-R584/rotation.txt)

## The next experiment I would prioritize

**Keep the failure.** When the switch empties, reload it without resetting the hidden memory. Count the successes before the first failure, up to five. Two preparations that agree on every one-wait observation produce different distributions of this count. Here is how to read the record.

| Recorded end of one trial | Score |
|---|---:|
| Failure after 1 or 4 successes | +1 |
| Failure after 0 or 3 successes | −2 |
| Failure after 2 successes, or 5 successes reached | 0 |

At one-third resting occupation, every ideal stationary independent preparation has mean score at most zero. The proposed correlated alternative has mean score 21/93. With an independently justified error of at most one percentage point in total variation for the **entire recorded trial**, conditional on earlier records, run 2,400 trials and reject the null at a total score of 282 or more. False rejection is below 0.871% and the chance of missing this specific alternative is below 0.805%. At an allowance of 7/186 on each side, about 3.76 percentage points, the two explanations can give identical observed records. This threshold is exact.

With independently repeated ideal trials a different rule uses at most 900 specimens. Neither rule diagnoses the source of a violation on its own. A faulty reset, changing device or mistaken calibration could matter. There are no hardware observations yet.

[Exact laws](Draft-R584/Waiting.md) · [Error bounds and protocol](Draft-R584/Robust.md) · [Rational calculation](Draft-R584/robust.txt)

## A separate result about geometry

A station watching echoes from a moving reflector can infer a curvature profile in a specified static geometry. To halve the averaging length at fixed resolution in the fine-scale regime, the model's sampling requirement doubles and its frequency budget scales up by sixteen. A second result bounds hidden volume from a few transits given a focusing assumption. Removing that assumption allows arbitrarily large volumes to match particular finite data. The [clock paper](Draft-R584/Clock.md) states the geometric, regularity and timing assumptions separately.

## Where the programme stands

Fifteen Python calculations reproduce. Six Lean files verify 38 supporting declarations. The main optimization, asymptotic and geometry results are written proofs awaiting independent review. The [index](Draft-R584/README.md) distinguishes these levels. No part of the result establishes that nature optimizes this service, or selects the particle spectrum, gravity, cosmological history, life or subjective experience.

The next physical question is whether a **local** controller can supply the preparation, timing, renewal and readout used in the inference using the same dynamics and paying their actual resource costs. The highest priority for an experimental check is to bound the error in an entire sequence of reloads. A separate compiler audit of BO-QVC found that counting instructions before optimization cannot establish how many operations run. The two investigations share a calibration problem. Neither certifies the other.
