# How the supply changes the speed of a decision

**Daniel John Murray · Bounded Observer R425 · 30 December 2026 · Local research for review**

[Overview](../Where-we-stand-R425.md) · [Previous study](../Draft-R424/README.md) · [Replay](../R425-replay.txt)

[The main theorem](Bridge.md) gives the optimal order of waiting time for one observer to distinguish two continuous signal bands from a passive rank flag on a line. At a fixed error target of 44%, the scaling is $JT=\Theta(D^2/(1+\Delta D))$ for large distance $D$ and interior occupancy contrast $\Delta$. The lower bound allows interacting exchanges of finite range. The upper bound is a particular free line. All assumptions are in the statement.

1. [A graph inequality](Graph.md) bounds the fluctuation of a weighted particle count starting from a homogeneous product ensemble. It also gives a direct equilibrium distance estimate without finite-range controls if the allowed off-diagonal moves stay adjacent and the mark is passive.
2. [Can a mostly blank flag help?](Reader.md) A fixed randomized decision from the two flag labels gives a strict advantage over guessing, even at equal densities. A probability of crossing and a probability of a correct decision are different quantities.
3. [A single crossover law](Bridge.md) charges the number of initial sites whose preparation can affect a local readout by the deadline. The normal limit in [R424](../Draft-R424/Transition.md) and the [R423 locality estimate](../Draft-R423/Paths.md) are used together.

[Graph checks](ramp.py) · [Output](ramp.txt) · [Change-of-measure and horizon checks](crossover.py) · [Output](crossover.txt). The checks include time-dependent exchange amplitudes for the graph inequality. The crossover theorem as stated uses a time-independent generator. [Ramp.lean](Ramp.lean) and [its log](Ramp-log.txt) check twelve scalar steps in the fluctuation, contrast, scaling and decision inequalities. The operator, limit and localization arguments are written proofs. The scripts are synthetic tests. No laboratory data or universal bound on every kind of signal is claimed.

Use `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
