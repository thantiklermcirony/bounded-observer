# R392 · What can a bounded observer afford to measure?

**Daniel John Murray · Bounded Observer · 29 December 2026 · Local research edition**

[Programme overview](../Where-we-stand-R392.md) · [Network theorem](Network.md) · [Interaction test](Compare.md) · [Main limitation](Scale.md)

The previous [measurement theorem](../Draft-R391/Rigidity.md) required a common calibration state, invisible parts of the instrument included. The first question here is how such calibration could arise in a physical process. The second asks whether pricing calibration selects a dynamics. There is a conditional positive answer and a serious failure of the proposed price as a universal principle.

## The short route

1. [One history](History.md) derives the common calibration on the recurrent support of one continuing record when an observer can repeat measurements reliably and has no sustained extra entropy outlet. It supplies a link to the earlier identification proof.
2. [Network](Network.md) minimizes the initial free energy of a calibrated system at given directional rates. It derives Pauli pairs, stationarity and an interacting Hamiltonian. At two sites the temperature and the two measured rates fix a coupling without a separate coupling parameter. Minimization is a hypothesis.
3. [Four schedules](Compare.md) distinguish the interaction from a mixture of independent fields that passes all local two-reading tests. A different signal path through uncounted apparatus can still defeat the interpretation.
4. [Scale](Scale.md) tests the minimum as the number of clocks grows. A fixed initial rate can become almost invisible in every ordinary finite-time reading. A bounded initial price at fixed identical rates requires exponential energy range.
5. [Range](Range.md), [Ticks](Ticks.md) and [Both](Both.md) each change one part of the question. Bounding the energy range can still leave the observer with an unreadable clock. Requiring a finite reading changes the selected Hamiltonian. For the specified equal slopes and quarter turn the two individual limiting prices add.

## What a competing explanation would have to supply

* [Price](Price.md) bounds how much initially available memory or additional entropy capacity is needed to reproduce a sequence of incompatible readings with two jointly measurable probes. There is a separate bill for erasing the common answer tape.
* [A single finite tape](Tail.md) gives a decision rule that permits dependence on hidden memory throughout the run. Its budget counts initial purity and how strongly the unread operations can concentrate a uniform state. This differs from a heat measurement.
* [Minimal](Minimal.md) obtains exact dimension and energy-width thresholds for commuting sharp probes imitating a moving qubit, with resets unconstrained.
* [Clock](Clock.md) shows how a genuine qubit can be encoded across a system and its reader. It gives a reference-size and entanglement tradeoff for relative phase under an additive conserved charge.
* [Selection](Selection.md) starts with a single directional difference at a specified time. The minimum stored free energy then forces a two-level rotation. A commuting quartet can duplicate its quarter-turn histories on one time grid while paying more at setup.

These comparisons use distinct controls, null hypotheses and costs. They cannot be combined into an unconditional claim that a measured system must be quantum or that nature picks the cheapest initial state. Temporal test design builds on [Fritz](https://arxiv.org/abs/1005.3421), [memory costs of temporal correlations](https://arxiv.org/abs/1902.06517) and [quantum trajectory averages](https://arxiv.org/abs/quant-ph/0406213). For related work on the physical resource, see [thermal nonequilibrium states](https://arxiv.org/abs/1111.3882). No priority claim is made.

## Reproduction map

| Calculation | Saved result |
|---|---|
| [Motion and repeat entropy bounds](price.py) | [Output](price.txt) |
| [Continuous histories and a reset imitation](history.py) | [Output](history.txt) |
| [Finite decision with memory](tail.py) | [Output](tail.txt) |
| [Minimum dimensions and bandwidth](minimal.py) | [Output](minimal.txt) |
| [Clock and reference](clocktest.py) | [Output](clocktest.txt) |
| [Single-response cost](selection.py) | [Output](selection.txt) |
| [Network, deficit and minimum range](network.py) | [Output](network.txt) |
| [Four-schedule interaction contrast](compare.py) | [Output](compare.txt) |
| [Large networks and imposed energy caps](scale.py) | [Output](scale.txt) |
| [Optimal phase representatives](ticks.py) | [Output](ticks.txt) |
| [Joint price and rare-state lift](both.py) | [Output](both.txt) |

[Price.lean](Price.lean) checks five real inner-product, scalar and telescoping steps. [Tail.lean](Tail.lean) checks six identities and inequalities in the repeated-score proof. [Network.lean](Network.lean) checks five finite information, variational and coefficient calculations. The optimality lemma there uses the equal weighted log moments that an affine density has against any competitor sharing the linear constraints. [Price report](Price-log.txt) · [Tail report](Tail-log.txt) · [Network report](Network-log.txt). The general quantum reductions, selection theorems, large-system limits and physical interpretations remain written arguments. No outside review or experimental observation is claimed.

## Replay

Extract the full archive and keep the surrounding folders and overview in place. Use Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 with assertions enabled. For the third command use the [pinned environment](../Draft-R383/README.md). From Draft-R392 run

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
~~~

The [verifier](verify.py) checks the [manifest](SHA256SUMS.txt), relative links and saved dependency reports. The second command reruns all eleven scripts. The third additionally recompiles the three Lean modules in a temporary directory with warnings as errors. The historical kernel digest checks the environment. The new modules import only Mathlib.
