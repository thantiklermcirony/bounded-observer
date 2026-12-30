# How control sets the memory exponent

**Daniel John Murray · Bounded Observer R448 · 30 December 2026 · Research draft for review**

[Plain-language overview](../Where-we-stand-R448.md) · [Replay](../R448-replay.txt) · [Earlier bounds](../Draft-R447/Growth.md)

A qubit suffers rare phase changes over a fixed duration. A finite observer chooses when and how strongly to intervene. How many private dimensions does a closed device need to imitate this process under every permitted test?

| Paper | Contribution |
|---|---|
| [Main theorem](Main.md) | Determines the leading power of the private dimension for the independent phase process at tolerances strictly between successive Poisson tails. |
| [One clock per event](Clock.md) | Provides the upper bound with a single repeated unitary and a pure start. |
| [Which locations need care?](Mask.md) | Limits how much of the initial state can be near large control changes, without altering the actual device. |
| [Finite translation](Translation.md) | Controls the error of the finite clock independently of the laboratory size and number of visits. |
| [Circuits](Circuit.md) | Checks one and two events, including simultaneous events. A short clock fails under rapid control. |

[Scale.lean](Scale.lean) · [Seven statements](Scale-log.txt) check the scalar accumulation, sizing identities and error allocation. [One clock](wave.py) · [Results](wave.txt). [Two clocks](two.py) · [Results](two.txt).

The operator estimates, Fourier analysis and leading exponent are written proofs for review. The tests are synthetic. The result assumes a known time law, a pure independent preparation, prescribed controls and no warnings. It leaves open critical tolerances, lower order factors, physical implementation and the selection of a particular dynamics.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
