# A short question sampled from a long calculation

**Daniel John Murray · Bounded Observer R433 · 30 December 2026 · Research draft**

[Overview](../Where-we-stand-R433.md) · [Previous study](../Draft-R432/README.md) · [Replay](../R433-replay.txt)

[The prediction theorem](Paths.md) bounds every later active trace response by one averaged deficit. The constant is sharp beyond the sampling window. A randomized path through a proposed pair law estimates the deficit using single-spin observations following signed parity preparations. The actual generator may be any finite Hamiltonian, including arbitrary couplings to hidden systems.

[Two integers and no saved timestamps](Record.md) changes the waiting distribution. Each trial contributes a sign or zero, even though the wait itself must still be sampled from a specified continuous law. At one choice of the window the expected number of sites involved in the input parity is at most 1.443 per scheduled trial. Some settings can involve many more sites. This additional capability matters when comparing with R432.

[Python check](walk.py) · [Results](walk.txt). The calculation sums short paths on a three-site proposal, checks the result against direct evolution with a spectator, tests sharpness and compares conservative sufficient trial budgets at the same prediction tolerance. The trials themselves were not run on a device.

[Path.lean](Path.lean) and [its axiom report](Path-log.txt) check nine statements including admissible probability mass, cancellation of the factorial in the path expansion, the single-path weight, the bound on the geometric sampler and its expected depth plus one. The operator expansion, spectral bound, shifted waiting probabilities, statistical guarantees and physical interpretation are on paper.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
