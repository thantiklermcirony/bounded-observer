# Can random visits catch a hidden event?

**Daniel John Murray · R409 · 30 December 2026 · Research draft for review**

A camera that looks at unpredictable times seems harder to fool. It still misses a sufficiently brief event. The real question is what else the camera can do.

1. [An event between visits](Pulse.md) constructs finite hidden clocks, with increasing size, which can conceal a full reset and return from any one finite adaptive observation protocol. The device is chosen after the protocol is specified. [Calculation](pulse.py) · [Output](pulse.txt)
2. [A random wait](Random.md) proves a sharp factor of three between worst and average failure of a joint return. This experiment requires access to the launch state. [Calculation](random_wait.py) · [Output](random_wait.txt)
3. [Two visible readings](Stationary.md) replace that access with a calibration assumption or a bound on occupied energies. This changes what a small disagreement rate can establish. [Calculation](stationary.py) · [Output](stationary.txt)
4. [Context](Context.md) places the mathematics against prior work. [Lean](Lag.lean) and its [report](Lag-log.txt) cover the finite averaging, contact budget, selection of one hidden alternative and squared scalar consequence. The operator constructions, continuous estimates and physical assumptions are written arguments.

Run `python -B verify.py --numeric` with Python 3.11 and NumPy 2.3.3. Add `--lean PATH` for the prepared One Law formal directory. [Manifest](SHA256SUMS.txt) · [Replay](../R409-replay.txt) · [Programme](../Where-we-stand-R409.md). All numerical examples are synthetic.
