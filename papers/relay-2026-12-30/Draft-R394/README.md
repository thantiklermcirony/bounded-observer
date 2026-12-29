# What an observer can learn with a fixed number of contacts

**Daniel John Murray · Bounded Observer R394 · 29 December 2026 · Local research draft**

[Whole programme](../Where-we-stand-R394.md) · [Main result](Pairs.md) · [Previous theorem](../Draft-R393/Inside.md)

An observer has a memory, a connection to the system it studies and only so much time. Does a mathematical distinction between two possible worlds survive those restrictions? Start with [Pairs](Pairs.md). When the reader has one physical bit per clock, we obtain an exact answer as a function of the deadline. The experimenter can test the bound by inspecting one randomly selected pair per run. With little time it pays to give some clocks a substantial interaction and leave others alone.

This is a result about finite quantum models. No measurements of nature, independent scientific review or proof of a unique law of physics are reported.

## What each calculation settles

| Question | Answer and essential restriction | Evidence |
|---|---|---|
| [How much does a deadline hide?](Pairs.md) | Exact leading price with disjoint contacts. A local statistic enforces the bound against arbitrary rivals on the same qubits. The reading may involve a source bit. | [Full small systems and a proposed 64-pair test](pairs.txt) · [code](pairs.py) |
| [Can the earlier collective reader be built out of pairs?](Assembly.md) | The leading price survives at each fixed accuracy. The available site dimensions, degree and strengths may increase with the requested accuracy. | [Resource estimates](assembly.txt) · [code](assembly.py) |
| [Where are the clock and the program?](Machine.md) | Explicit reversible two-site computation, including the timing path, register, scratch and unused states. The program can be exponentially long. | [Small cases](machine.txt) · [code](machine.py) |
| [Is there a speed bound without geometric distance?](Speed.md) | A fixed bound on how many signs each interaction can change forces linear time for certain comparisons at fixed total coupling norm. | [Tilted propagation checks](assembly.txt) |
| [What if contact is across a thin boundary?](Spread.md) | A cut bound and a matching time scale on parallel chains. A warm spin mirror enforces the price. The graph and bonds are given. | [Spin tests](spread.txt) · [code](spread.py) |
| [How many distinctions fit a warm memory?](Storage.md) | Exact rate at sublinear preparation cost with product-basis-diagonal internal terms. Variational rate for general internal terms. The detector coupling can be collective. | [Thermal and phase checks](storage.txt) · [code](storage.py) |
| [What if the rival also has small interactions?](Source.md) | Two detector bits per launch and sharp worst-case repetition exponent for fixed order, time and contact strength. Calibrated access and independent starts are required. | [Coincidence tests](source.txt) · [code](source.py) |

The columns of this comparison cannot be combined as if one device met every condition. In particular a choice of inspection time, a whole interval for the first read, a physical energy record and a phase comparison give different powers. No apparatus here prepares and restores all its own resources.

## What Lean checks

* [Rank.lean](Rank.lean) and [reports](Rank-log.txt) contain nine statements. They prove the capacity, recovery and optimality of the layer encoding given ranks, including the binary case.
* [Pairs.lean](Pairs.lean) and [reports](Pairs-log.txt) contain six statements. They check the algebra combining entropy and energy into the observable certificate, the probability exclusion, the supporting-line allocation inequality, rounding and conditioning. Their explicit premises matter.

The trigonometric envelope, operator bounds, entropy inequalities, Hamiltonian construction, statistical design and asymptotic theorems are written mathematics. The 15 reports do not formalize those whole arguments. The finite scripts test individual consequences. A small instance cannot verify a limit.

## Reproduce

Extract the whole archive. From this folder with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 run

```text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

The [verifier](verify.py) checks the [file manifest](SHA256SUMS.txt), local links, theorem reports and exact printed logs. With the Lean flag it uses a freshly created output directory and a prepared [formal tree](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) with Lean 4.37.0-rc2 and pinned Mathlib. It checks the pins and the selected kernel sources before invoking Lean with warnings as errors. Floating-point formatting can differ across numerical libraries. A mismatch calls for inspection.

The two trial designs in [Pairs](Pairs.md) and [Spread](Spread.md) ask different questions. Their thresholds must stay with their own settings. The clock calculation uses the dispersion $2\cos\theta$ and the Bessel argument $2u$. An earlier numerical cross-check used $u$ and disagreed with direct evolution. The corrected independent formulas agree on the saved cases.
