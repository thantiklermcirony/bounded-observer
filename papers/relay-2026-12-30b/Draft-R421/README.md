# What can a finite observer leave for the next reader?

**Daniel John Murray · The Bounded Observer · R421 · 30 December 2026 · Research for review**

[Programme overview](../Where-we-stand-R421.md) · [Previous study](../Draft-R420/README.md) · [Replay](../R421-replay.txt)

A clock hand can point north for an instant. A note can still say “north” when someone comes by later. Is the difference between the hand and the note just an engineering detail?

**It changes what can be measured in a specific finite model.** Give the observer any finite quantum device in which an offset enters linearly. Require the answer to be available whenever the visitor arrives during a fixed window. Allow the device to grow as the accuracy improves. Exactly the continuous probability responses with a common limit at both extremes of the offset are uniformly attainable. For a smooth detector required to distinguish the two extremes with certainty, the best worst-case error is one half.

## Three routes through this study

| Question | Start | What follows |
|---|---|---|
| Which responses survive an uncertain arrival? | [The reading window](Window.md) | A lower bound for every finite device in the class. [Two fixed drives](Drives.md) attain the full class without a timing measurement. [A writing clock](Record.md) can leave a sign for later readers. |
| Could the way we stop an experiment change the result? | [An exact failure and repair](Tilt.md) | The ordinary preparation hides a change in the stopping rule. A second preparation reveals it. [Distance](Distance.md) gives the strongest possible single-use comparison with a proposed rate. |
| Can a real sample tell us which clock we have? | [A proposed 2,000-launch test](Test.md) | [A scan](Angle.md) gives a more expensive bound. [Paired readings](Wait.md) test the shape of the wait law. [Hidden dependence](Blind.md) shows how much these experiments can miss. |

These are distinct models. The window theorem is conditional on finite unitary evolution with a fixed affine generator. The rate test assumes exponential waiting **within** hidden conditions. The clock-shape test allows arbitrary waits but needs control over the calibration mode and independent repeats. The writer programs effective durations. The natural origin of a clock and stable records remains open.

## Reproduce

| Calculation | Record |
|---|---|
| [Window average, failed launch and channel approximation](window.py) | [Output](window.txt) |
| [Two fixed strengths and count experiment](drives.py) | [Output](drives.txt) |
| [Hamiltonian and archive](record.py) | [Output](record.txt) |
| [Pointer, distance and nearest model](tilt.py) | [Output](tilt.txt) |
| [Wait-law checks and discrete alternative](wait.py) | [Output](wait.txt) |
| [Finite count risks](test_rates.py) | [Output](test_rates.txt) |
| [Two detunings and scan](angle.py) | [Output](angle.txt) |
| [Hidden distributions](blind.py) | [Output](blind.txt) |

[Window.lean](Window.lean) checks nine scalar steps on the common tail bound, two probes and circle coordinates. [Report](Window-log.txt). [Tilt.lean](Tilt.lean) checks eight statements including the exact finite common-rate criterion. [Report](Tilt-log.txt). [Pair.lean](Pair.lean) checks eight algebraic steps for paired readings and bounded rates. [Report](Pair-log.txt). The classification, dynamics, channel analysis, characteristic functions and statistical designs are written proofs. No new physical data or outside review are claimed.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` for the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep the adjacent R418 to R420 study folders, overview and receipt. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
