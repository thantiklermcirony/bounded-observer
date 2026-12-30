# What changes when a record can influence the motion?

**Daniel John Murray · Bounded Observer R426 · 30 December 2026 · Research draft**

[Overview](../Where-we-stand-R426.md) · [Previous study](../Draft-R425/README.md) · [Replay](../R426-replay.txt)

The [previous experiment](../Draft-R425/Bridge.md) timed how soon a single binary reading of a marked particle could distinguish two bands of a signal. Here the instrument can influence what happens. Read the middle paper first for the central result.

| Paper | Physical change | What follows |
|---|---|---|
| [A controller](Active.md) | A finite register can steer local motion. The rank label stays passive. | The waiting order survives a fixed number of active bits. The bound also quantifies what a larger, partially mixed controller can contribute. |
| [Several origins](Origins.md) | Local motion can respond to the mark itself. One apparatus serves many nearby launches. | The optimal order survives for a uniform launch or a requirement to work from every start. A finite inequality bounds the number of favourable starts. |
| [Arbitrary motion within ranks](Blocks.md) | Allow a single origin and a nonlocal generator. | Counting gives a sharp logarithmic advantage in box size, even with the signal and timing requirements. The construction gives no local speedup. |

The unresolved case combines a locally sensed mark with a precisely fixed starting site. The proofs track a true rank flag in a line with no overtaking and fixed binary decision rules.

## Reproduce

* [Controller comparison](active.py) and [output](active.txt)
* [Launch comparison](origins.py) and [output](origins.txt)
* [Counting and signal check](blocks.py) and [output](blocks.txt)
* [Starts.lean](Starts.lean) and [axiom report](Starts-log.txt) cover nine supporting results, including the finite weighted event inequality, rank split, purity bound and decision margins. Local propagation, asymptotics, counting and the main physical comparisons are written arguments.

The numerical checks use synthetic examples. No physical observations or independent peer review are claimed. Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
