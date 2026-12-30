# Same undisturbed observations, different memory costs

**Daniel John Murray · Bounded Observer R446 · 30 December 2026 · Research draft for review**

[Plain-language overview](../Where-we-stand-R446.md) · [Replay](../R446-replay.txt) · [Earlier entropy law](../Draft-R445/README.md)

If you have time for one calculation, read [Identical decay curves](Echo.md). The processes agree at every undisturbed time, then give answers separated by 43.23 percentage points after a simple control. For a specified accuracy the private space needed to imitate one stays bounded. The other requires fourth-power growth.

| Study | Role |
|---|---|
| [Time](Time.md) | Joining durations constrains an undisturbed survival law and a sign average. What does this leave open? |
| [Degree theorem](Main.md) | Exact polynomial order for a pure closed device reproducing independent rare sign changes and warnings. |
| [Device](Device.md) | Allocate a clock only on runs which need a warning, with no free reset. |
| [Witness](Witness.md) | A single permutation on a rotating register forces the degree. |
| [Sharp finite costs](Sharp.md) | An entangled laboratory gives exact dimensions at particular tolerances. |
| [Two processes](Echo.md) | A second process with the same decay curve and an explicit separating experiment. |

[Tail.lean](Tail.lean) · [Six statements](Tail-log.txt) on the finite stopping recursion and its probability bounds. The full theorems are written mathematics for review. The calculations are synthetic.

* [Private columns and visible matrices](device.py) · [Transcript](device.txt)
* [Averaging over all small rotating tables](offsets.py) · [Transcript](offsets.txt)
* [Event tails, support and limits](degree.py) · [Transcript](degree.txt)
* [A finite phase register and the echo](echo.py) · [Transcript](echo.txt)

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
