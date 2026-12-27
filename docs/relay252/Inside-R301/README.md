[Reading edition](../README.md) · [R301 overview](../R301.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R301/README.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R301/index.html)

# R301 · What does silence reveal?

Daniel John Murray · Bounded Observer · 27 December 2026 UTC · Research in progress

[Interactive model](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R301/index.html) · [Proof of the minimum](Silence.md) · [Other inputs](Complete.md) · [Full matrix example](../../../papers/relay-2026-12-28/Inside-R301/sample.py) · [Lean](../../../papers/relay-2026-12-28/Inside-R301/Record.lean) · [Replay](Checks.md)

The parallel draft *Who forgets must shine* found the least possible variation in the probability of a single emission. Its open question was whether one device could reach all those limits simultaneously.

**For the seven ways to emit light in the specified model, yes. Include the chance of emitting nothing and the answer changes to no.**

## How the missing information shows up

There are 252 possible independent input directions with no incoming light. Four of the outgoing channels together have space for only 220. This leaves at least 32 directions in which those channels never respond. In such a direction, if the other four outcomes all attained their individual limits, their probabilities could add up to at most $252/253$. A complete physical step must account for the remaining $1/253$.

If the seven emission channels all attain their limits, the probability of silence must vary with the starting state. Its mean is 24.901186%. The smallest possible standard deviation across uniformly sampled complex pure inputs is **0.014499 percentage points**. At the optimum the input space divides into 64 and 188 directions with different silence probabilities. [Change the state](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R301/index.html) to see the difference.

This is a statement about one finite unitary with specified sector averages and sizes. We allow arbitrary motion within the fixed total weight. The physical origin of those averages, locality, repeated emission and retrieval of the original state all remain separate questions. The result is a calculation for the parallel model. It says nothing quantitative about actual black holes without further physical evidence.

The [17 Lean statements](Checks.md) cover selected inequalities in the proof. A separate [calculation](../../../papers/relay-2026-12-28/Inside-R301/sample.txt) constructs a real orthogonal matrix of size 1,012 and tests every sector mean. No external publication or experimental result is implied.
