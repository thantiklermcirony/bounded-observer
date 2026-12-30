# What does a lasting record cost?

**Daniel John Murray · Bounded Observer R438 · 30 December 2026 · Local research draft**

[Plain-language overview](../Where-we-stand-R438.md) · [Replay](../R438-replay.txt) · [When an error is detectable](../Draft-R437/README.md)

A warning can be available to one visitor, remain readable to many visitors, or preserve enough information for someone to run a different experiment. Those are different physical requirements. In one model the first two need logarithmic and linear Hilbert-space dimension at fixed nonzero error. In a second model, reproducing a full quantum operation under interventions can increase a linear requirement to an exponential one.

| Read | What it establishes | Check |
|---|---|---|
| [The cost of retention](Main.md) | A dimension lower bound even with spare quiet levels. An exact construction for a specified contraction. An error bound for repeated inspection | [Device](flag.py) · [Output](flag.txt) |
| [One visitor or many](Looks.md) | One chosen reading versus uninterrupted success at every tick, including a 65,535-tick example | [Integer certificate](clock.py) · [Output](clock.txt) |
| [A different next experiment](Process.md) | Exact minimum for a stationary closed implementation of a specified quiet operation with a lasting warning, for arbitrary interventions on a port | [Five examples](process.py) · [Output](process.txt) |
| [Earlier work](Context.md) | Finite power dilations, monitored returns and recurrence | [Direct comparison](Main.md) |

## Formal coverage

* [Flag.lean](Flag.lean) · [Report](Flag-log.txt). Eight statements on the orthogonality of different ages in a retained subspace, and the exact rank lower bound under the specified launch and retention assumptions.
* [Energy.lean](Energy.lean) · [Report](Energy-log.txt). Six statements proving a finite matrix trace identity, positivity and the capacity and retention bounds given the block identity and survival estimates.

The constructions, discrimination between experimental contracts, entropy arguments, phase estimates, operational interpretation and full process dimension theorem are written mathematics. The checks are finite synthetic examples. No empirical validation or attribution of subjective experience is claimed.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
