# What does it cost to prepare an observer's record?

**Daniel John Murray · Bounded Observer R424 · 30 December 2026 · Local follow-up for review**

[Overview](../Where-we-stand-R424.md) · [R423](../Draft-R423/README.md) · [Replay](../R424-replay.txt)

[One marked particle](../Draft-R423/Flow.md) made a counting question visible on a flag. Its initial supply was perfectly ordered. This study asks what happens when particles are missing from one side and can come back from the other.

## Read in order

1. [An imperfect supply](Supply.md). In the specified free line with interior occupancies and contrast $\Delta=p-q>0$, optimal waiting time grows as $D/\Delta+\log(1/\epsilon)/\Delta^2$ in units of inverse strength. A fixed marked site works even though its rank is unknown. [Many visitors](Visitors.md) extends the order to any finite schedule of ideal copies, allowing specified changes to the launch.
2. [The direction of the current](Exchange.md). The net count preserves the full likelihood ratio of forward and reversed occupation records in the unforced comparison. A link to failure of the marked reader needs a further condition. [A sharp equilibrium limit](Symmetry.md) proves a failure floor for the free model.
3. [A finite calculation](Finite.md) computes a noisy marked count by diagonalizing one matrix. [Where reliability disappears](Transition.md) gives a normal limit, the best placement of the mark and the sharp exponential rate in a different scaling regime.
4. [A counterexample](Pairing.md). Stationarity alone does not force the error floor. [Five qubits](Five.md) restore the uncertain signal and reading window. [Two common interactions](Degree.md) also meet the original local resource bounds. The latter is the strongest finite separation here. This comparison changes the dynamics while retaining the question of net transfer at distance one.

## What was checked

| Study | Calculation | Result |
|---|---|---|
| Random launch | [supply.py](supply.py) | [240 tag comparisons](supply.txt) |
| Direction and equilibrium | [exchange.py](exchange.py) | [Conditional transfer and pairing](exchange.txt) |
| Finite law and crossover | [transition.py](transition.py) | [162 full distributions and five horizons](transition.txt) |
| Three common terms | [five.py](five.py) | [Uniform arithmetic and 13,332 numerical comparisons](five.txt) |
| Two common terms | [degree.py](degree.py) | [Uniform arithmetic and 13,332 numerical comparisons](degree.txt) |

[Supply.lean](Supply.lean) checks nine scalar implications for insertion, threshold margins, entropy, equilibrium and distance. [Log](Supply-log.txt). [Edge.lean](Edge.lean) checks five optimization steps including the constrained optimal threshold. [Log](Edge-log.txt). The operator, fluctuation, concentration and limit proofs are written mathematics for review. Lean does not check the numerical libraries, experimental preparation or these full proofs. The results use no laboratory observations.

The finite enumeration initially allocated bins even to pairs of configurations of different particle counts. Those pairs have zero probability. The test now asserts this before excluding them and comparing the entire probability vector. Both five-qubit comparisons have separate analytic bounds on the full intervals. A grid alone would not suffice.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep the preceding study, overview and receipt alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
