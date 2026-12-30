# Can more hidden memory replace speed?

**Daniel John Murray · Bounded Observer R449 · 30 December 2026 · Research draft for review**

[Plain-language overview](../Where-we-stand-R449.md) · [Replay](../R449-replay.txt) · [Earlier dimension calculation](../Draft-R448/Main.md)

A closed device has to imitate fresh phase changes throughout a unit duration. Choose its generator once. Can it handle a different subdivision of the experiment without being rebuilt?

| Paper | Result |
|---|---|
| [Lower bound and best worst-case error](Main.md) | A finite family of saved probes bounds the speed of any successful simulator, regardless of its private dimension. Unlimited control gives an exact worst-case threshold. |
| [One generator across time grids](Grid.md) | For a fixed budget and accuracy a single finite generator can handle all finite partitions. Its required speed has leading exponent one for informative tolerances. |

[Speed.lean](Speed.lean) · [Six statements](Speed-log.txt). These include the metric argument that a repeated step close to a pulse keeps the state close to the pulse's fixed subspace in the stated sense, and scalar consequences. The probability interpretation, asymptotic limits and upper bound are written mathematics for review.

[Saved probes](speed.py) · [Transcript](speed.txt). The script uses the same continuing private register in 360 numerical examples. For up to four blocks it compares the all-plus amplitude with explicit joint output storage. The probability of any minus is its complement.

[Unequal grids](partition.py) · [Transcript](partition.txt). The same finite generator in the single-event sector is tested with uniform, early, late and alternating intervals. The reference weights an event in the current interval by its duration. The profile and private launch stay fixed. The preparation and unitary controls are specified examples. The calculation checks the group composition and compares every prefix. No observed hardware data are used.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
