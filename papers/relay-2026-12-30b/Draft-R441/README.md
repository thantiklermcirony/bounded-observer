# Which observations keep costing memory?

**Daniel John Murray · Bounded Observer R441 · 30 December 2026 · Research draft for review**

[Plain-language overview](../Where-we-stand-R441.md) · [Replay](../R441-replay.txt) · [The calibration problem](../Draft-R440/README.md)

A device can quietly return a quantum system or give a permanent warning. Under the stated access conditions, only inputs that can avoid a warning with certainty determine the asymptotic memory rate at fixed nonzero tolerance. The information leaking to the environment on those inputs sets the rate. Even an unlikely quiet outcome can matter at much finer precision.

| Study | Result and scope |
|---|---|
| [The memory rate](Main.md) | Lower and upper bounds agree for a pure private start, unrestricted external references, fresh inputs from a specified subspace and full flagged records. |
| [The exponent](Exponent.md) | Determines the fastest possible exponential decay of the worst error at intermediate memory rates. Sometimes an earlier readout supplies the decisive lower bound. |
| [When the rate vanishes](Zero.md) | A uniform chance of warning gives linear dimension at fixed positive tolerance. When a perfectly safe subspace exists but carries zero exchange entropy, a polynomial bound holds. |
| [A different access model](../Draft-R439/Main.md) | What changes when the examiner has no fresh systems or outside record during the run. |

## Verification

[Tree.lean](Tree.lean) · [Report](Tree-log.txt). Thirteen statements on finite trees check first crossings, probability bounds and the number of retained words. [Closed device calculation](cutoff.py) · [Output](cutoff.txt). [Early warning and rare words](prefix.py) · [Output](prefix.txt).

The spectral optimization, quantum implementation, adaptive error argument and asymptotic converse are written proofs for review. The examples are synthetic. Earlier literature includes [Douglas on repeated channels](https://arxiv.org/abs/2609.18267) and [Bisio and coauthors on quantum networks](https://arxiv.org/abs/1006.1780). No priority or empirical confirmation is claimed.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
