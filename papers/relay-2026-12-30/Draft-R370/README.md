# R370 · Where does the detector begin?

**Daniel John Murray · Bounded Observer · 29 December 2026 · AI-assisted research draft**

[Read the paper](Boundary.pdf) · [One continuing observer](Histories.md) · [See four reconstructions](Inverse.md) · [Check the decision test](third.txt) · [Replay](verify.py)

## The question

A detector and the rest of the quantum network evolve together. We know which qubit has two control switches. We do not know where the detector acts. In a generic connected network with pair interactions we can recover the entire active Hamiltonian and the least region on which the measured projection acts, up to the equivalences on page 11. No spatial metric is used. A qubit decomposition, pairwise dynamics and specific interventions are inputs.

The paper compares a true Lüders instrument with arbitrary fixed rival instruments whose summed output on identity has full rank. Both preparations are full rank. Two forward waits have an unknown irrational true ratio under one time-independent generator. The count is the number of readings within each protocol, including any readings used to prepare another test.

| Available information | Sufficient depth | What follows |
|---|---|---|
| Every event tending to probability zero in the true model also tends to zero in the rival | Larger of 3 and the dimension divided by the smaller answer rank, rounded up | Active dynamics, timing and labelled detector. The count is sharp for this joint problem. All faithful initial states give the same exclusions. |
| Agreement of exact joint probabilities for all control words | 3 | Also the active initial state, hence all longer records. Two can fail for equal ranks. |
| A continuous trajectory under independent random settings | Same depth as the first row in each block | Under a recurrence assumption the fraction of tracial histories passing all limiting exclusions is an integer multiple of the ratio of dimensions. |
| One finite experiment on two specified detectors | 48 three-read blocks | Under the calibrated error model on page 13, a count of five or more hits selects A with each decision error below 1%. |

The first two rows concern complete tables across many possible protocols. The third uses infinite limiting frequencies. Only the last supplies a finite statistical test and it compares two particular models. All observations here are calculated or simulated.

## Where to check each argument

| Material | What to inspect |
|---|---|
| [Boundary.pdf](Boundary.pdf) · [Source](Boundary.tex) · [Figure](draw.py) | Pages 3–5 recover a matrix algebra. Pages 6–11 identify the dynamics and physical sites. Pages 12–14 give failure modes, a forward test and related work. |
| [Patterns](Patterns.md) · [Sidebands](Sidebands.md) · [Sectors](Sectors.md) | Respectively 13, 14 and 7 Lean statements. The signed-set lemma, the frequency obstruction and reduction of an invariant subspace have formal support. The full identification and trajectory theorems are written proofs awaiting external review. |
| [One history](Histories.md) · [Code](histories.py) · [Output](histories.txt) | Exact basis enumeration in dimensions four and eight, sector weights and finite decay of a hidden flag. |
| [Decision code](third.py) · [Output](third.txt) | Exact design, numerical verification on a matrix basis, binomial bounds and 256 perturbed Hamiltonians. |
| [Inverse calculation](Inverse.md) · [Code](inverse.py) · [Output](inverse.txt) | Blind two-qubit recovery from strictly positive probabilities, with a frequency window and thousands of word evaluations. |
| [Hiding a direction](Support.md) · [Code](support.py) · [Output](support.txt) | Storage and purity costs, near-erasure example, discontinuity between exact identification and finite observation. |
| [Reading a copy](Record.md) · [Code](record.py) · [Output](record.txt) | Which changes reveal spreading and which reveal a locally readable record. Uses additional operations and a different experimental question. |

### Reproduce

Keep the extracted sibling directories intact. Run in this folder from a trusted copy with assertions enabled. Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 were used. The no-argument check uses the standard library. The numerical option adds the other three computations. The final command recompiles all three proof files against a local pinned project.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean /path/to/formal
```

The reference environment uses Lean 4.37.0-rc2 and Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. The [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) supplies the environment. Only the three files in this folder are recompiled by the command. The verifier checks all file hashes, local Markdown targets, numerical dependencies and the saved axiom reports. The reports are compared word for word, apart from outer whitespace. Linear algebra can round differently across platforms.

To rebuild the paper, copy Boundary.tex and draw.py into an empty working folder. Run `python draw.py` with ReportLab and then run `pdflatex -no-shell-escape Boundary.tex` twice. The verifier checks the supplied PDF by digest. A local TeX rebuild can have different metadata.

[Earlier control proof](../Draft-R367/Port.pdf) · [One exposed detector](../Draft-R368/Detector.pdf) · [Independent detector motion](../Draft-R369/README.md) · [Previous overview](../Where-we-stand-R369.md)
