# A detector that runs by itself

**Daniel John Murray · Bounded Observer R450 · 30 December 2026 · Research draft for review**

[Plain-language overview](../Where-we-stand-R450.md) · [Replay](../R450-replay.txt) · [Earlier pulse experiment](../Draft-R449/Main.md)

| Read | Question |
|---|---|
| [A constant detector](Main.md) | Can the observer distinguish a source of fresh flips from a closed bounded generator without any timed interventions? |
| [An energy limit](Energy.md) | How large a source must support the reference law if the detector can have a large energy gap? |
| [Calculation](detector.py) · [Output](detector.txt) | 126 density evolutions, 20 two-jump integrals and 960 closed tests. The closed checks optimize over the private start by the operator norm for each sampled Hamiltonian. |
| [Lean](Detector.lean) · [Seven statements](Detector-log.txt) | Conservation of the generator norm used for the departure bound, conversion of an assumed gap to a squared estimate, period bracketing, accuracy and energy inequalities. |

Lean assumes the evolution preserves norms, commutes with the total generator as specified, and satisfies the displayed spectral gap inequality. The Fourier integral, probabilistic argument, asymptotic minimax statement and physical interpretation are written mathematics for review. The calculations use artificial parameters. No laboratory readings or independent referee verdict are claimed.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
