# What must a memory forget?

**Daniel John Murray · Bounded Observer · R378 · 29 December 2026 · Local research edition**

[Read the 12-page paper](Memory.pdf) · [Main quantum theorem](Quantum.md) · [Uniqueness](Unique.md) · [The finite reservoir](Room.md) · [Test without restarts](Eight.md)

Five measurements agree. How can the observer know whether anything new was learned after the first one? This study compares three physical ways of answering that question, constructs an autonomous reader and asks how much information can survive a universal reliability requirement.

For the spin reversal of a two-level memory, maximum entanglement fidelity under the strict all-positive bound is one quarter. From three votes onward the optimal channel is uniquely complete replacement. For ordinary conjugation the maximum is one half and different channels attain it. These conditional results concern a particular class of paired instruments and a maximally mixed input. They assume both quantum theory and the reversal rule.

## Reading and reproduction guide

| Question | Written argument | Implementation and saved result |
|---|---|---|
| Why can two complementary signs work where either alone fails? | [Five starts](Cross.md) | [Code](cross.py) · [Exact counts](cross.txt) |
| How many ticks are sufficient with a known renewal law? | [Waiting](Restart.md) | [Code](restart.py) · [Schedules](restart.txt) |
| What could be learned without a fresh preparation? | [Earlier four-dimensional test](Probes.md) | [Code](probes.py) · [Checks](probes.txt) |
| How far can a single uninterrupted trial go? | [Sharp seven versus eight result](Eight.md) | [Code](eight.py) · [Certificate](eight.txt) |
| Could a physical reversal pulse do the job? | [Classical controls](Pulse.md) | [Code](pulse.py) · [Checks](pulse.txt) |
| What if the clock, reader and source all evolve together? | [Two autonomous machines](Machine.md) | [Code](machine.py) · [Costs and errors](machine.txt) |
| What is the optimal quantum guarantee? | [Proof](Quantum.md) · [Numerical audit](Audit.md) | [Code](quantum.py) · [Checks](quantum.txt) |
| Does the optimum determine the operation? | [Two votes versus three](Unique.md) | [Code](unique.py) · [Perturbations](unique.txt) |
| What if every fresh operation has to come from a finite device? | [Exact and approximate service](Room.md) | [Code](room.py) · [Spectra and clocks](room.txt) |

The 98,999-event test uses a known response dimension bound. The five-block test instead uses independent starts, a renewal model or a suitable control. The quantum ceiling addresses the risk under a reversible hypothesis. It gives no power guarantee against an unspecified alternative. The supply theorem asks for an even stronger property, independent operations under arbitrary fixed-order interventions. These tasks have different costs.

## Formal scope

| Lean module | Statements | Checked part |
|---|---:|---|
| [Parity](Parity.lean) · [Log](Parity-log.txt) | 5 | Reversal pairing and selected risk comparisons |
| [Wait](Wait.lean) · [Log](Wait-log.txt) | 3 | Balancing exchange and two wait thresholds |
| [Speed](Speed.lean) · [Log](Speed-log.txt) | 8 | Weighted traversal inequalities, including the telescoping argument |
| [Bridge](Bridge.lean) · [Log](Bridge-log.txt) | 6 | Factorized Hilbert space contraction, including different gaps |
| [Fidelity](Fidelity.lean) · [Log](Fidelity-log.txt) | 5 | Scalar fidelity bounds, tensor conflict, purity and rank arithmetic |

The operator factorization, finite frame and Choi arguments, experimental reductions, stochastic bounds, uniqueness proof and reservoir constructions require human mathematical review. The modules above verify selected steps. No complete formal derivation of the paper or a physical law is claimed.

## Run the checks

Use a trusted extracted copy of this directory and keep assertions enabled. The recorded environment used Python 3.11.9 and NumPy 2.3.3. The standard library run checks file hashes, note links, theorem lists, reported dependencies and six computation logs. The numerical option adds three NumPy reports. The Lean option needs a built copy of the programme's [formal workspace](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) matching the pins in [the verifier](verify.py), with Lean and Lake on PATH. Recorded dependencies and tool versions are checked separately from the proofs.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_WORKSPACE
```

[Checksums](SHA256SUMS.txt) cover the other files in this directory. Exact replay compares stdout, including formatted floating-point results. Library differences can require inspecting a numerical discrepancy. Rebuild the figures and paper in a separate temporary folder with copies of [draw.py](draw.py) and [Memory.tex](Memory.tex). Run the drawing program with ReportLab installed, followed by two passes of pdfLaTeX with Latin Modern and the packages listed in the source. The figure PDFs are intermediate files.

## What would count as a failure?

A single paired instrument violating the stated bound for the proposed optimal channel would disprove the mathematical construction. A second skew optimum at the strict ceiling and three votes would refute uniqueness. A lower-dimensional exact closed device meeting the full intervention test would contradict the rank argument. A discrepancy in a laboratory could instead expose an incorrect preparation, reversal assignment, measurement model or independence premise. Each needs a separate check.

These are constructed examples and proposed tests. There are no observed laboratory outcomes, external referee reports or publication priority claims for this paper.
