# R444 · How much randomness must already be inside?

Imagine a sealed instrument which has to behave as if it gets a fresh random sign on every visit. A warning can stop the experiment. Its examiner has limited space to remember what happened. The instrument gets no new memory during the run.

**There are two bills.** One is the size of the private register. The other is how widely the starting probability has to be spread across it. For a model that erases phase information completely on a quiet visit, we can calculate both. One laboratory can force the limits and there is a construction that reaches them in the long-run sense.

In an example where half the runs survive to the end and every event has to agree to within one percentage point, a clean start needs one private qubit per visit. A mixed start can use half that memory rate if it also carries about **0.294 bits of initial entropy per visit**. Below half, even rearranging the starting probabilities cannot save the device. This assumes a sufficiently capable examiner. Counting the system that purifies a mixed state changes the accounting.

1. [Move the budgets](Draft-R444/index.html) or [read the numbers](Draft-R444/Examples.md).
2. [See the theorem](Draft-R444/Main.md) and [the proof guide](Draft-R444/README.md).
3. [Try to distinguish fresh and reused signs](Draft-R444/Probe.md). A two-visit comparison balances unequal losses. This proposed test detects particular correlations. It cannot measure the whole private memory.
4. [Inspect the checks](R444-replay.txt) or [step back to a pure start](Where-we-stand-R443.md).

The 22 Lean statements cover finite rank arithmetic and entropy inequalities. The full result is written mathematics for review. The calculations use simulated examples. The question that remains for the programme is how the world supplies the initial states, clocks and interactions presupposed here.
