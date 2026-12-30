# Both sides of a finite experiment

**Daniel John Murray · Bounded Observer R443 · 30 December 2026 · Research draft for review**

[Plain-language overview](../Where-we-stand-R443.md) · [Replay](../R443-replay.txt) · [Earlier survival model](../Draft-R442/README.md)

A reversible device must imitate fresh noise and a permanent warning. Its examiner must operate with finite storage, a clock and no external supply during a run. How much of the whole room must remain private?

| Read in order | What is established |
|---|---|
| [Main result](Main.md) | Sharp asymptotic private dimension rate for a pure launch under specified dephasing, survival, catalogue and precision assumptions. |
| [One laboratory](Code.md) | A reversible finite control and a terminal projection force a matching lower bound, even with nonorthogonal records. |
| [A short list](Sample.md) | A finite empirical average controls every start and every terminal effect in the catalogue. |
| [A reversible warning](Room.md) | A single repeated unitary contains the clock, script, warning time and private evidence needed to prevent interference. |
| [Read the answer inside](Inside.md) | A separate schedule can write a chosen decision into a pointer. An explicit two-visit test distinguishes two named noise mechanisms. |

[Sample.lean](Sample.lean) · [Report](Sample-log.txt). Eleven statements establish the exact finite weighted mean-square error and its upper bound. [Room checks](room.py) · [Results](room.txt). [Pointer checks](inside.py) · [Results](inside.txt).

The rate theorem, operator construction, concentration argument and physical interpretation are written mathematics for review. The circuits are synthetic examples. There is no claim that the framework derives the noise distribution or selects these controls.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
