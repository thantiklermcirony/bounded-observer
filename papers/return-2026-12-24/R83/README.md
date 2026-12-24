# R83 · Can the interaction make its own records?

Daniel John Murray · Bounded Observer programme · Working research · 24 December 2026

[Try the three tests](Demo/index.html) · [The proof](Calibration/README.md) · [Combined Lean theorem](Calibration/Calibration.lean) · [Reproduce](Checks.md) · [Previous study](../R82/README.md)

A pair of spins has a binary property. It can be in a singlet or triplet sector. Can the rule governing the spins also leave that label on two separate pairs, and how would someone inside the experiment know the record is reliable?

**The answer depends on which encounters are possible.** Four straight paths, with a single encounter at each crossing, cannot make two perfect records on the original pairs in this model. Let the same spins meet again in a controlled order and the same interaction writes the label exactly onto a singlet blank. It can disturb the triplet orientation. The ability to repeat encounters and the condition of the blank are both physical inputs.

## A laboratory question with three yes rates

Prepare four separate spins. Measure each individually after the device operates. Count a yes when the first two agree with each other and the last two agree with each other. The two pairs need not give the same sign.

| Preparation along z | Read along | Coherent writer | Independent random swaps | Deliberately faulty writer |
|---|---|---:|---:|---:|
| L · One down in the first pair | x | 12.50% | 25.00% | 12.50% |
| R · One down in the second pair | x | 37.50% | 25.00% | 37.50% |
| H · One down in each pair | z | 25.00% | 35.89% | 50.00% |

Average uniformly over the possible down positions within each row. These are **predicted** rates for the sixteen-pulse schedule. No experimental measurements were used. All three rules have identical isolated swap probabilities. The faulty version passes both x tests while getting the singlet case wrong three times out of four. The third row catches it.

Under the spin and stability assumptions in the [derivation](Calibration/README.md), $1+6H-10(R-L)$ bounds the sum of the two conditional probabilities of writing the wrong label to at least one pair. Zero certifies both labels. A large bound can be inconclusive. The [calculator](Demo/index.html) distinguishes the three predictions and allows separate entry of measured counts. It includes sampling uncertainty.

## What was established

| Question | Answer in the specified model |
|---|---|
| [What actually writes the label?](Copy/README.md) | Nine positive partial swaps or sixteen at one fixed argument suffice. A completely mixed blank gives each output half the original singlet contrast, optimal for simultaneous calibrated records under a four-spin unitary. |
| [Can a single pass do the same job?](Geometry/README.md) | No. A conserved operator forces the endpoint orders. A second invariant excludes them, including the limits of near-coincident speeds. The best achievable success on straight paths is still unknown. |
| [Can the writer be checked from ordinary inputs?](Calibration/README.md) | A three-rate bound holds even for correlated pulses if the environment carries no spin and the same channel is tested. The independent-noise model has an additional coherence test. |
| [Can those preparations recover the R82 interaction test?](Calibration/Recovery.md) | Two randomized product ensembles replace the entangled source **for estimating rates**. Two measured detector controls replace an assumed gain if their contrast is nonzero. The combined Lean theorem imports the earlier classification. |
| [How is memory reused?](Fuel/README.md) | Resetting an arbitrary pair at fixed ports takes one fresh singlet. With minimum blank supply it takes four finite positive exchange gates in two layers per pair, parallel across pairs. The discarded spins retain the old information. |

## What is still supplied

An exchange rule by itself does not specify which spins meet again, who sets the sequence or how a supply of low-entropy pairs is maintained. Exact recording requires a physical blank even though the proposed *test* needs no entangled input. The preparation axes, readout, clock, routing and isolation remain external. The inverse result retains the exchange channel assumptions and exact all-gap condition of [R82](../R82/Synthesis/README.md).

The next problem is to replace the external schedule by an explicit autonomous physical process. It must route the correct pairs, keep their records separate long enough to read them, and transfer used information to a counted sink. A strong test would compare its raw three rates, including clock errors and failed trials, against independent observations.

Exchange-based spin control and readout have substantial prior work. Relevant examples include [Nakajima et al. on repeated readout](https://arxiv.org/abs/1904.11220), [Medford et al. on exchange-only tomography](https://arxiv.org/abs/1302.1933) and [Langrock and DiVincenzo on the reset-if-leaked sequence for encoded spin qubits](https://arxiv.org/abs/2012.09517). These concern related tasks with different encoded systems. They do not validate these numerical predictions. No research-priority claim is made.

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
