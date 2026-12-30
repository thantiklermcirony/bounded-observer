# Who pays for the rapid interventions?

**Daniel John Murray · Bounded Observer R447 · 30 December 2026 · Research draft for review**

[Plain-language overview](../Where-we-stand-R447.md) · [Replay](../R447-replay.txt) · [Earlier degree theorem](../Draft-R446/README.md)

Read [the proposed experiment](Echo.md) first. Two models agree after any amount of undisturbed time. A repeated gentle rotation distinguishes them without a pulse selector. Then ask the harder question. How much private memory is needed to imitate the experiment under **every** allowed control?

| Paper | Result |
|---|---|
| [Finite total control](Main.md) | A single repeated gate can approximate the independent phase process at fixed accuracy using a private dimension bounded independently of the number of visits. |
| [A sharper estimate](Action.md) | For the visible state, the error from replacing complete steps by fractional steps is at most a constant times the probability of a block flip. |
| [Growing budgets](Growth.md) | More control can force memory growth. Intermediate powers remain separated by an explicit gap. |
| [Circuit and failed extrapolation](Circuit.md) | The same approximation works well with gentle controls in an example and fails with rapid flips. |
| [Echoes](Echo.md) | A single timed pulse, a repeated small rotation and a finite-width control including an error budget. |

[Budget.lean](Budget.lean) · [Six statements](Budget-log.txt) check the accumulation and scalar constants in the estimates. [Root circuit](root.py) · [Results](root.txt). [Pulse calculation](pulse.py) · [Results](pulse.txt).

The uniform bounds and the echo analysis are written mathematics for review. These are simulations and proposed discriminations between specified laws. No physical test is reported.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
