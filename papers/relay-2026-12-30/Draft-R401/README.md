# Between the ticks

**Daniel John Murray · Bounded Observer R401 · 30 December 2026 · Local research draft**

[Programme overview](../Where-we-stand-R401.md) · [Interactive comparison](index.html) · [Previous study](../Draft-R400/README.md)

At the agreed time two devices are indistinguishable. Each reader has the right answer and a second visit finds both back at the start. Between visits one device gives both readers the answer 37.5% of the time. Another gives it 47.625% of the time. The difference can be tested without assuming a complete list of the possible frequencies.

**Start with the [finite experiment](Return.md).** Its most important failure is also there. When two different states can count as the same answer, independent readers can reach 56.79% and still return perfectly. A theory of the observer has to say what its readout actually distinguishes.

## What is proved on paper

| Question | Result | Replay |
|---|---|---|
| [What stays written?](Main.md) | Sharp initial entropy deficit for a blank recorder inspected at an independent time. Keeping the source can raise the cost. | [Inspection](inspection.txt) |
| [What if it always answers?](Answers.md) | Sharp bound for uniform occupied subspaces, including incompatible projectors, and a separate exact schedule cost. | [Inspection](inspection.txt) |
| [Who else can read it?](Copies.md) | Disjoint readers reduce to one real optimization. A perfect schedule has an exact rank cost. | [Copies](copies.txt) |
| [Can local interactions match a direct one?](Mediator.md) | A strict penalty at finite width. The leading power is attained for two readers with a shared fully mixed intermediary. | [Mediator](mediator.txt) |
| [Can this be tested in a finite interval?](Return.md) | A two-probability test against static mixtures of independent local motions. Includes the detector counterexample. | [Return test](return_test.txt) |
| [Can the record tell the time?](Prefix.md) | Under a prescribed tape and inspection grid, a noisy reader at minimum preparation cost contains an exact sequence of distinct stages. | [Prefix](prefix.txt) |
| [Could apparent randomness come from finite memory?](Drift.md) | A finite rotating register reproduces every test up to a horizon. A simple later comparison attains the optimal distinction against that construction. | [Drift](drift.txt) |
| [Can a station identify its route?](Mirror.md) | One parity return identifies an extremal exchange chain given exact data. A weak extra link defeats uniform inference from noisy data. | [Mirror](mirror.txt) |

The first five notes share the inspection question. The final three test different assumptions about scheduling, memory and geometry. They use different models. No single Hamiltonian achieving all these results has been derived. The joint tests distinguish mechanisms within finite quantum theory. No new experimental result, independent peer review or complete physical theory is claimed.

## What Lean checked

* [Budget](Budget.lean) gives the row volume, entropy and supporting line argument, [four declarations](Budget-log.txt).
* [Dual](Dual.lean) turns the Bessel bound into the projection inequality for finite lists, [three declarations](Dual-log.txt).
* [Loss](Loss.lean) checks the variance estimate and scalar speed penalty, [four declarations](Loss-log.txt).
* [Return](Return.lean) checks the product inequality, chord, finite mixture and numerical decision cutoff, [five declarations](Return-log.txt).

The quantum reductions, time integrals, moment argument, speed estimates, constructions and operational assumptions remain written arguments. All seven computational checks use synthetic examples. The exact binomial inequalities concern a proposed experiment.

## Replay

Extract the whole edition, keeping the sibling folders and the programme overview. From this folder run the following commands in a trusted environment.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

[The verifier](verify.py) first checks [file digests](SHA256SUMS.txt), internal links and the declared Lean reports. The second command adds seven calculations with single-threaded numerical libraries. Each Python source has a same-name text log. The last command recompiles all four Lean files with warnings as errors and compares each named report. Each Lean file has a corresponding log with the suffix -log.txt.

The reference environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Exact text comparisons may be sensitive to platforms and library builds. Use an already built checkout of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) at Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The verifier checks the pins and kernel sources. No network fetch is part of the calculation.
