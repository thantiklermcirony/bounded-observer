# How a closed system leaves a record

**Daniel John Murray · Bounded Observer · R383 · 29 December 2026 · Local research draft**

[Read the illustrated paper](Record.pdf) · [How the reader works](Reader.md) · [The field comparison](Parity.md) · [What the simpler experiment detects](Turn.md)

## The main results

An observer can miss a distinction at every free clock tick and recover it by leaving a fixed coupling in place. We build the energy source, junction and memory into a closed finite device for the two chains of R382. Its formation time has the best possible order in chain length for the stated access.

Separately, a fast and a slow field can agree on a calibrated static reading. A controller can separate them with a binary record. How much of the medium it must touch depends on whether a collective rotation counts as evidence. The lower bounds allow coherent controllers and the constructions give matching powers of system size under stated preparation, strength and time budgets.

## Reading order and checks

| Question | Paper argument | Calculation and log |
|---|---|---|
| Can a fixed local connection write a reliable answer? | [Reader](Reader.md) | [reader.py](reader.py) · [Results](reader.txt) |
| Which energy condition makes that impossible? | [Reference](Reference.md) | [reference.py](reference.py) · [Results](reference.txt) |
| What changes if many people have to read the same record? | [Cost](Cost.md) | [cost.py](cost.py) · [Results](cost.txt) |
| Is the rapid field response possible with a bounded spin at each site? | [Waves](Waves.md) | [waves.py](waves.py) · [Results](waves.txt) |
| Can one retained bit distinguish the two responses? | [Parity](Parity.md) | [parity.py](parity.py) · [Results](parity.txt) |
| How much of the field must be accessible? | [Volume](Volume.md) | [volume.py](volume.py) · [Results](volume.txt) |
| What can a less extensive measurement see? | [Turn](Turn.md) | [turn.py](turn.py) · [Results](turn.txt) |

**Keep the hypotheses separate.** Reader has a localized writer and longevity estimate. The field tests supply a distributed coherent control and a time window. The unbalanced test distinguishes the prepared backgrounds. Using it to infer propagation speed would confuse two different physical effects. Cost and Reference address separate optimization problems with their own preparation and bandwidth conventions. In particular the logarithmic correction in Cost is a written asymptotic argument requiring specialist review. Repeated measurements on the same device are different from fresh independent trials.

### Formal coverage

| Module | Selected declarations | What is covered |
|---|---:|---|
| [Reader.lean](Reader.lean) · [Report](Reader-log.txt) | 8 | Cancellation, propagation of error, scalar loss and repeated-size estimates, integral iteration for finite-speed comparison |
| [Phase.lean](Phase.lean) · [Report](Phase-log.txt) | 5 | Weighted spread, bilinear optimization and finite-time threshold implications |
| [Volume.lean](Volume.lean) · [Report](Volume-log.txt) | 5 | Lifting quadratic bounds, event contrast, contact scaling and pin arithmetic |
| [Turn.lean](Turn.lean) · [Report](Turn-log.txt) | 2 | Continuous error comparison and final readout implication |

The full physical interpretations, Hamiltonian and kernel calculations, reflection proof, cost asymptotics and phase estimates remain written mathematics. Numerical tests include explicit small matrices and evaluations of analytic bounds. No simulation at the large spin cube sizes, experimental results or independent human referee conclusions are claimed. The earlier programme has a [public research edition](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md).

## Reproduce

Extract this directory first. With a trusted Python environment and assertions enabled, run

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

[Verifier](verify.py) · [Checksums](SHA256SUMS.txt). The first command checks files, local links and axiom reports. The second also reruns the seven calculation logs. The third also compiles the Lean modules with warnings treated as errors. The reference numerical environment is Python 3.11.9 with NumPy 2.3.3 and one BLAS thread. The verifier compares exact printed results and flags differences for inspection. The [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) should be built locally with Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The check also compares a digest of the companion kernel sources. The modules in this folder import Mathlib directly.

For the paper, copy [Record.tex](Record.tex), [draw.py](draw.py) and [reader.py](reader.py) to a scratch directory. With ReportLab and NumPy installed run `python -B draw.py` and then `pdflatex -no-shell-escape Record.tex` twice there. The paper uses Latin Modern, AMS, microtype, TikZ, geometry, xcolor, fancyhdr, booktabs and hyperref. Checksums establish identity relative to a trusted copy.
