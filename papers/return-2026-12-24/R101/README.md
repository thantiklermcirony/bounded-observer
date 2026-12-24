# R101 · What can a record tell us about the world that made it?

**The Bounded Observer · Daniel John Murray · 24 December 2026 · Ongoing research**

[Explore two experiments](Explore/index.html) · [Run the checks](Checks.md) · [Previous study](../R100/README.md)

Give a reader a table of numbers with the labels removed. Can it work out which events were neighbours, which happened first, and how its own clock could run in that world?

We can now ask the question in both directions. Starting with a record, recover a pattern of contacts under a specified circuit design. Starting with a candidate law, build a clock into the matter described by that law and calculate what the reader will see. The first test uses measurements from an existing device. The second is a construction in mathematical physics.

## Start with the experiment

We took **2.6 million archived shots** from [Google Quantum AI](https://zenodo.org/records/11403595). In each of 13 layouts we mixed round measurements and final data readings, then shuffled all 421 fields. The estimator knew the design family and which entries belonged to the same shot. It inferred the chain, the rounds and the order of the two contact layers. We scored its answers against the published circuits.

| Reconstruction | Result |
|---|---:|
| Terminal contacts with pair comparisons given the terminal fields | 507 / 520 |
| Terminal contacts using triples | 520 / 520 |
| Timing errors with the first correction, final six layouts | 4 / 2,400 |
| Timing errors with the revised comparison, final six | 0 / 2,400 |
| Agreement of the reconstructed addresses | 421 / 421 on every layout |

The revised rule uses changes on neighbouring tracks to decide which event came immediately before another. The inferred direction survived on held rows. **A second prediction failed.** An independent-switch model predicted zero correlation in the reverse direction. We found positive reverse correlation across the layouts.

The inference is retrospective and allowed development on earlier layouts of one apparatus. A fresh acquisition would give a stronger test. The [study and controls](Map/README.md) explain why the known design matters and how two different schedules can yield identical passive records.

## Start with a proposed law

1. [Port](Port/README.md) counts independent amplitudes across a cut in an ordered ladder of states. With translation symmetry, one channel and decay, the hopping strengths have a geometric tail. A family of expansion curves survives the common low-density limit. The tail ratio $q$ remains free.
2. [Choice](Choice/README.md) asks whether the complete gravitational operator obeys the same restriction. For the square of symmetric first-order transport, two neighbouring cuts force $q=0$. An alternative order of operators admits the whole family.
3. [Engine](Engine/README.md) builds an eight-position clock, a signal, a phase standard and a reader into the matter term of one homogeneous constraint. This reader can wait for a clue and still beat an ideal early measurement, even counting unfinished trials as losses. The spectral construction supplies a timing bound. [The linked theorem](Link/Link.lean) shows how that bound enters the score.
4. [Return](Return/README.md) asks whether the same reader is ready for a second experiment. A returned reference can look unchanged on average yet carry correlations with the previous result. Checking it separately for each outcome is stronger.

At a density fraction $\mathrm{sech}^2\pi$ the seven-step reader wins **71.36%** of completed trials for all three curves. Its chance of completing is 100% for zero tail, 10.54% for $q=-1/3$ and 0.21% for $q=+1/3$. The distinction vanishes if we inspect only completions. These figures are conditional calculations. No cosmological measurements were fitted.

## Can the reader move?

[Cone](Cone/README.md) derives a Dirac form under continuous homogeneous unitary propagation, strict finite speed, irreducibility, interference and a requirement that one designated binary distinction survive every allowed prior journey and port reading. Removing assumptions gives counterexamples. The mass scale remains free. This argument is analytic, with finite numerical checks.

[Link](Link/README.md) compares two models with identical clock energies at rest. In one, recording the exit port cuts optimal recovery of a phase sign from 100% to **69.74%**. The other keeps it at 100% but uses sector-dependent energy offsets. One can preserve a label and lose the clock reading encoded between labels.

**Which information must a moving clock keep?** Exact protection of every possible question may impose more than good timekeeping. A useful next calculation is the best attainable accuracy for a continuous phase after recording a port.

The [proof guide](Checks.md) separates 20 new Lean statements, seven reused statements, written derivations, model calculations and a reanalysis of measurements. A common microscopic dynamics for the clock, signal and gravitational field remains to be derived. Recovery of a known circuit cannot validate a cosmology.

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
