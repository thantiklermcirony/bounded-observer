# Will a later observer find the same record?

**Daniel John Murray · Bounded Observer R451 · 30 December 2026 · Research draft for review**

[Plain-language guide](../Where-we-stand-R451.md) · [Replay](../R451-replay.txt) · [The R450 detector](../Draft-R450/Main.md)

A pair of flips can leave a sign unchanged. Can an internal observer still tell that something happened? We construct an alarm, bound the cost, and show how the wrong spectrum lets the act of reading create a false signal.

| Argument | Calculation and saved result |
|---|---|
| [Start here](Main.md) · A flag readable over a finite interval, with all the inspections included | [Tests](readers.py) · [Results](readers.txt) |
| [First reading](First.md) · A sharp leading probability of missing an event given limits on pointer size and energy range | [Checks](window.py) · [Results](window.txt) |
| [Guaranteed response](Window.md) · How short a delay can a detector promise after one flip? | [Grid checks](window.py) · [Results](window.txt) |
| [False alarms](Closed.md) · What protects a closed device when read repeatedly? | [Calculation](false.py) · [Results](false.txt) |
| [Failure at a revival](Revival.md) · Repeated inspections can trigger a signal with no injected flips | [Calculation](revival.py) · [Results](revival.txt) |
| [A line of neighbours](Local.md) · Read one end of a chain | [Calculation](chain.py) · [Results](chain.txt) |
| [One detector activates the next](Relay.md) · Two separate physical records with no scheduled copy | [Calculation](relay.py) · [Results](relay.txt) |

[Record.lean](Record.lean) · [Seven checked statements](Record-log.txt). These cover transport of a norm error through contractions, a sequence of readings, the projection onto failed transcripts, the scalar invariant in the repeated-drive calculation, a bound on loss of norm, a capped square estimate and event separation. The dynamics, spectral and probability estimates, asymptotics, local construction and interpretation are written arguments for review. All numerical data are synthetic. Timing and physical costs of the final inspections are supplied.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
