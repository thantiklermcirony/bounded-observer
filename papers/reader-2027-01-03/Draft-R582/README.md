# R582 · How fast can a passive world carry a message?

[Programme overview](../Where-we-stand-R582.md) · [Interactive comparison](../R582-clocks.html) · [Replay transcript](../R582-replay.txt) · [Earlier draft](../Draft-R581/README.md)

A clock reconstructed from many observers, a clock inferred from equilibrium and a clock that can actually send a message must pass different tests. Here the differences become measurable in a finite quantum model.

## Start with the message

1. **[Transfer](Transfer.md)** proves the exact energy span times duration needed to transmit through a passive product preparation when the two endpoints may interact directly. A three-cell example distinguishes stationarity, two-copy passivity and complete passivity in a receiver test. [Analytical checks](transfer.txt) and [ideal Aer replay](message.txt) include [the independent clock](still.qasm) and [the transmitting clock](moving.qasm).
2. **[Speed](Speed.md)** asks how many spectator preparations can witness the price. It solves every contiguous range of tested excitation counts and gives a perfect-bit control that erases coherence. [Integer searches](speed.txt)
3. **[Route](Route.md)** requires nearest-neighbor hopping and a correct occupation for every string. One endpoint observation forces full mirror inversion of occupations in this class. The exact optimum changes with the allowed diagonal interactions. [348 exact tests and 3,060 numerical columns](route.txt)

## How to tell what clock you have

4. **[Duration](Duration.md)** recovers a time coordinate from reproducible short intervals without requiring finite total variation. [Examples](duration.txt)
5. **[Common](Common.md)** uses mixed products to decide whether the local clocks have one fixed joint generator. [Rational reconstruction](common.txt)
6. **[Exchange](Exchange.md)** uses actual transfers to recover an additive ratio, then tests it against a hidden correlation. [Checks](exchange.txt)
7. **[Weights](Weights.md)** asks if the preparation really supplies that generator. A two-copy observable detects a discrepancy missed by the local weight ratio. [Checks](weights.txt)

## What information is lost when laboratories overlap?

8. **[Overlap](Overlap.md)** bounds the disagreement between global and corrected local clocks by conditional mutual information. [Checks](overlap.txt)
9. **[Window](Window.md)** uses one calibrated setting to test the possibility of an exact Markov completion. [Checks](window.txt)
10. **[Signal](Signal.md)** turns communication into a lower bound on missing information when log weights generate time. The product example gives an exact exclusion. A correlated thermal chain shows why the model class matters. [Checks](signal.txt)

## Evidence and reproduction

The papers are written derivations. Three Lean files check **15 supporting declarations**, specifically a matrix derivation from table relations in [Common.lean](Common.lean), a trace identity and zero criterion in [Weights.lean](Weights.lean), and the scalar bandwidth inequalities in [Bandwidth.lean](Bandwidth.lean). See [Common log](Common-log.txt), [Weights log](Weights-log.txt), [Bandwidth log](Bandwidth-log.txt). The full physical interpretation, spectral proofs, channel optimizations, and chain recursion remain outside Lean. The transfer experiments are ideal circuit simulations, separate from BO-QVC. No physical equipment was used.

Use Python 3.11 with NumPy. For the QASM test use Qiskit 2.6.3, Aer 0.18.4 and qiskit-qasm3-import 0.6.0. Set QISKIT_PYTHON to that interpreter if different. Use a built Mathlib checkout at 6ab08a033f29692d52a38863426c26b85ddbd89e with Lean 4.37.0-rc2. Run the first command here, the second from the configured Mathlib project with the actual path substituted.

~~~text
python -B verify.py --strict
lake env python -B /path/to/Draft-R582/verify.py --strict --qiskit --lean
~~~

[Verifier](verify.py) · [Source and transcript hashes](SHA256SUMS.txt). Strict replay checks transcript equality, including numeric formatting. Differences in floating-point libraries and sampling implementations can change the last digits. Omit the strict flag to see those differences while retaining the scripted assertions and hash checks. Each calculation has a same-named Python source and text output. Preserve the adjacent draft folders to follow historical links.
