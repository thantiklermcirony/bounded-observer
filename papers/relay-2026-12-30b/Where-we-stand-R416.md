# What an observer must be able to check

**The Bounded Observer · Project through R416 · 30 December 2026 · Research for review**

[Programme map through R415](Where-we-stand-R415.md) · [New study](Draft-R416/README.md) · [Calculations and formal replay](R416-replay.txt)

Imagine two scientists comparing clocks. They agree on their average delay, the spread and five more timing statistics. One scientist always sees a light change. The other never does. Could they both be telling the truth?

Yes. For an ideal light that flips at every tick, one reader might look only after an even number of ticks and the other only after an odd number. Toss eight coins to choose the delay in ticks and sort the experiments by the parity of the number of heads. The two groups pass all seven moment checks exactly. The light gives opposite answers.

**Now reverse the reasoning.** Under the stated stationary binary measurement model, if the delays range from zero through eight ticks and those seven moments match, perfect disagreement forces every frequency the reading can see to reverse sign after one tick. The measured distinction returns after two. This is a statement about the dynamics that the record can detect. It leaves the invisible part undetermined. [Derivation and general case](Draft-R416/Clock.md).

## Where computing belongs

A programmer can do something that is usually impossible in nature. Keep an exact copy of the full history and compare it with what the running process remembers. That makes software a place to test the programme’s ideas about memory and calibration. The route goes both ways.

| What the observer needs | Computing example | Physical counterpart |
|---|---|---|
| Forget what has ceased to matter | Once all earlier data have expired, an old rounding error can still contaminate a new total. | A fresh preparation and a reused reference can have different [joint error patterns](Draft-R415/Reuse.md). |
| Keep the distinction a future action can reveal | A current mean may be right while the next expiration requires the order of individual entries. | A [joint reading](Draft-R413/Orientation.md) can distinguish clocks that every separate real reading misses. |
| Carry the record through the update | Two labels can suffice when the raw history remains available at each step. In the [three-history example](Computing-R415/carry.py), updating from those labels alone can require a third. | A [single reversible machine](Draft-R415/Apparatus.md) can make and copy a record. Keeping the answer ready has a [time and memory cost](Draft-R415/Visit.md). |
| Calibrate for the signals that actually occur | Agreement on every rising step to 1% can coexist with opposite answers on an alternating sequence. | [A two-level clock](Draft-R416/Context.md) supplies precisely that sequence. A [timing experiment](Draft-R416/Jitter.md) can test whether the clock carries one error through a run. |

The examples use different mathematical resources. A code count, a memory rank, an energy gap and an interval error cannot be exchanged freely. The common rule is to identify the next question, build a comparison that would expose a wrong answer, and include the means of performing it in the problem. [Public software branch at the previous edition](https://github.com/thantiklermcirony/bounded-observer/tree/92beb6727c08c0a0955a8c8864e81549dad15b58/branches/computing).

## What this brings closer

[R412](Draft-R412/README.md) asks how much history could certify a prediction under a specified bound. [R413](Draft-R413/README.md) reconstructs one class of future comparisons. [R414](Draft-R414/README.md) puts a price on distinguishing a direction. [R415](Draft-R415/README.md) builds a device and works backwards from a good record. R416 adds an exact way of asking which dynamics are forced when two calibrated observers disagree. None of these steps needs a spatial ruler to state the clock problem. All still assume a time variable, an allowed measurement and a model of evolution.

The outstanding physical question is whether the same world can provide the timing convention, source and independent comparison behind the inference. The proposed 48-run comparison distinguishes two prescribed timing-error models. It has not been run. Deriving a common dynamics for spacetime, matter, living observers and subjective experience remains open. A software correction can be valuable on its own terms, whatever happens to that larger goal.
