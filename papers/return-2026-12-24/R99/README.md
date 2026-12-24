# What an observer can learn from a record

**Daniel John Murray · Bounded Observer programme · R99 · 24 December 2026**  
Working research · Ongoing · [Interactive figures](Explore/index.html) · [Verification](Checks.md) · [R98](../R98/README.md) · [R57–R94 index](../R95/History/index.html)

A good average prediction can miss the most informative part of a measurement. R99 follows one such discrepancy from a forecast of real superconducting-qubit measurements to a direct test of what a qubit can carry. A second, theoretical study asks what a physical observer could learn by retaining a correlation.

## The result worth checking first

Of 159,744 trials with no preparation pulse and an intermediate measurement at long delays, **4,179 reported one**. In that group the final zero rate averaged **41.40%** over delays and later tests, against **50.30%** for idle controls. Even allowing the qubit description and calibration to change at every delay, a common qubit readout cannot account for the selected branch across the long window under the stated sampling assumptions. The result is retrospective. We supply a fresh test and its scoring code.

[Read the conditional test](Rare/README.md) · [Inspect all counts](Rare/results.txt) · [See the proof](Rare/Rare.lean) · [Score a replication](Rare/replicate.py)

The [original experiment](https://arxiv.org/pdf/2103.03008#page=4) and [released data](https://zenodo.org/records/5146074) are by Rudinger and colleagues. They discovered a large short-delay problem and reported small overall errors at longer waits. Our test isolates a rare outcome across settings. Those statements can coexist. The counts alone cannot establish independence of shots, identify a particular hidden system or verify a universal theory. [Attribution and license](../R98/Hardware/README.md).

## From the starting law to an experiment

| Read in order | What we can conclude | What remains |
|---|---|---|
| [1 · Original law](../R96/Origin/README.md) and [laboratory interface](../R98/Foundation/README.md) | The formal positivity rule for returns is equivalent to a finite quantum representation with a trace. | Tensor splits, preparations, actual dimensions and the conversion to outcome frequencies need justification. |
| [2 · Minimum record](Minimum/README.md) | At 500 ns six linear coordinates including normalization are necessary and sufficient inside the stated confidence region. The lower bound also excludes a qubit with one extra rank-one correction. | A nonlinear phase can use several linear coordinates. Rank alone cannot locate a memory. |
| [3 · Two physical realizations](Construct/README.md) | A three-level system and a qubit with a route flag can give the same six later readings. The minimum compatible Hilbert dimension at 500 ns is three under a single quantum record. | These are marginal fits with effects set per delay. A fresh route test could distinguish them. |
| [4 · Forecast](Device/README.md) | Parameters fitted on four early settings predicted 4,480 settings across 128 circuits at 35 other waits. Final-frequency RMS error was 1.411 percentage points. | A static comparison won on the long block. Four conditional cells missed nominal bands, including one overprediction of 14.11 percentage points. |
| [5 · Timing](Device/Alternation.md) | Even with no later pulse a monotone conditional evolution fails the stated paired-count test. | Pulse scheduling, detector effects and acquisition order can mimic dynamics. The off-grid test is unrun. |
| [6 · Conditional boundary](Rare/README.md) | The discrepancy survives a check against arbitrary conditional qubit inputs with common later operations. | Replication must test independence, leakage, readout context and possible selection effects. |

**The sharp distinction.** The common readout in Minimum allows a newly fitted state for every delay. Construct holds the channels fixed but changes the readout with the delay. Device models the schedule as a controlled input and forecasts unseen settings. A success in one category cannot certify the others.

## What happens when the observer is part of the experiment?

These results concern a specified model, separately from the hardware analysis.

* [7 · Two indistinguishable interactions](Dynamics/README.md). Opposite interaction signs agree under every allowed sequence of unital probe controls with discarded results. In a tuned example, keeping one intermediate result makes their ideal outcomes perfectly distinguishable. We derive how the size of a hidden register and purity of an intervention limit this ability.
* [8 · From two local readings to a global return](Pair/README.md). In a phased exchange, the first complex correlation predicts an entire sequence of normalized whole-system returns. [Lean](Pair/Pair.lean) checks every even power and the cancellation of a common phase.
* [9 · The observer's own memory](Capacity/README.md). A fully mixed two-level register suffices with an initially polarized probe, reversible storage and two specified echoes. Neither marginal contains the sign. Their relation does. An exact formula describes how the optimum changes with the register's spectrum and dimension.

## Three ways to challenge the work

1. **Replicate the rare branch** using the fixed 26-delay [protocol](Rare/README.md). Acquire 1,118,208 fresh shots in randomized order and audit correlations between repeated trials.
2. **Break the timing ambiguity** by varying wait and detector phase. At 670 ns two fixed continuations predict 94.88% and 96.84% for the same conditional rate. The [calibration sensitivity](Device/README.md) shows why both might miss.
3. **Try to read the route** with 8,192 new trials and a blinded later choice of measurement. The [test](Construct/README.md) applies the known three-level random-access-code bound. A high enough result would exclude that size of quantum record under the protocol.

All three are proposals. No hardware run has been claimed. This edition constrains observer models and shows how an observation can discriminate otherwise indistinguishable dynamics. Selection of the actual microscopic dynamics, particles and couplings, the continuum limit, gravity and cosmology, biological emergence and subjective experience still require independent arguments and evidence.

[Reproduce the work](Checks.md) · 25 new Lean reports · 7 computational replays including a synthetic replication check · [Previous proof inventory](../R98/Checks.md)

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
