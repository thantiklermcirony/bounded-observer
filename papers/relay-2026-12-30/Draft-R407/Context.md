# What is already known, and what to examine here

**Research notes for R407 · 30 December 2026**

The motivating question comes directly from existing work. The proofs in this folder are offered for scrutiny. Their validity can be checked without accepting the wider Bounded Observer programme. The list below is a targeted literature comparison. It does not establish priority.

## The precise problem

[Beyer, Link, Borjigin, Cao, Lee, Murch, Pikovski and Taranto](https://arxiv.org/abs/2611.17268) discuss channel snapshots at several times. Their [conclusion](https://arxiv.org/pdf/2611.17268#page=5) describes both tasks in going to higher order. One must rule out every common classical record on a chosen tuple and show that all shorter choices can actually be simulated. Their three-time analysis includes a superconducting-qubit experiment and their [supplement](https://arxiv.org/pdf/2611.17268#page=12) discusses extensions. Their measurements do not constitute evidence for our proposed four-time device.

The experiment uses one launch per reading. The quantum system can travel forward in a classical simulation. Only its additional memory must be classical. The history of labels may be arbitrarily large. [Taranto and colleagues](https://arxiv.org/abs/2307.11905) study classical memory in multi-time processes with intervention structure. A construction for dynamical maps does not establish the same separation under every possible sequence of intermediate interventions.

## Ingredients with prior results

* [Andrejic and Kunjwal, Corollary 8](https://arxiv.org/pdf/2003.00785#page=20) give planar qubit measurements that are incompatible as a full set yet compatible under every single deletion. Their result supplies the discrete questions. [Yoshino and colleagues, Theorem 1.3](https://arxiv.org/pdf/2609.38836#page=2) give the perimeter criterion for unbiased coplanar measurements. The direct perimeter proof in [Hierarchy](Hierarchy.md) is included to make the inference auditable. These measurement results already exist independently of R407.
* [Gregoratti and Werner, Quantum Lost and Found](https://arxiv.org/abs/quant-ph/0209025) study correction using environmental information. Their [classical feedback analysis](https://arxiv.org/abs/quant-ph/0403092) treats optimal correction for a fixed instrument. [Bäcker, Beyer and Strunz](https://arxiv.org/pdf/2603.17010#page=2) connect mixed-unitary dynamics and quantum memory. [Recurrence](Recurrence.md) spells out the optimization used here, with further references there.
* [Bocchieri and Loinger](https://doi.org/10.1103/PhysRev.107.337) give the quantum recurrence theorem. In our problem the significance is a restriction on how long an apparent hierarchy can remain invisible to pair tests. Recurrence can require times far exceeding the duration of a feasible experiment.

## What a referee should try to break

1. In [Hierarchy](Hierarchy.md), follow an arbitrary ordered list of at most n times through the first active operation. Check that the unknown input is never used as a classical label and that every later question can actually be answered in order.
2. In [Clock](Clock.md), verify that the initial state is common to all times and that a single fixed Hamiltonian gives the required weights throughout an interval. In [Rotor](Rotor.md), verify the compression of the environment on a subspace shared by both input basis states.
3. In [Contrast](Contrast.md), test the angular maximization and the attaining classical tree, including zero and unit displacement. Check the independent algebraic proof in [Design](Design.md) for the proposed four-time test.
4. In [Recurrence](Recurrence.md), check the maximization over Kraus lists, the use of a common late channel and the pure-point argument. A near return constrains normalized Choi distance. The dimension-independent conclusion does not extend to the worst input.
5. In [Costs](Costs.md), track the requirement of a quiet half-interval. It gives lower bounds on a particular switch, leaving general memory-size optimality open.

This folder contains no data from a new physical trial. The scalar Lean statements supplement the written arguments. A claim of experimental confirmation, a fundamental law or independent acceptance would require separate evidence.
