# R581 · Which records can settle the question?

**Local Bounded Observer research edition · 2 January 2027**  
[Overview](../Where-we-stand-R581.md) · [Strict replay](../R581-replay.txt) · [R580](../Draft-R580/README.md)

## Quantum measurement

* [Jitter](Jitter.md) finds the first depth where uniform sampling with the angles discarded is insufficient for the proposed null model. The targeted angle survives, with a shrinking tolerance.
* [Resolution](Resolution.md) gives an optimal bound for a particular two-step detector. A second detector uses two coherent modes to access something otherwise hidden. It also gives a controlled failure in the presence of a relative phase. See [calculation](price.txt), [ideal circuits](interference.txt) and [selected Lean identities](Fold.lean).

## Clocks and geometry

* [History](History.md) models a meeting with two counters and a comparison made without reversing the receiver's evolution.
* [Events](Events.md) gives a rank test that can identify matched powers from irregular counts. Distinct roots can still give the same matched observations.
* [Clock](Clock.md) reconstructs one continuous generator given local homogeneity, mixing and finite variation. [Lean](Balance.lean) checks the matrix core of a separate test against the record weight.
* [Transport](Transport.md) compares outward and return journeys. One intermediate pulse can separate a specified pair of geometries. No fixed finite set resolves all interiors in this model.

## Reproduce

Use Python 3.11 with NumPy. To include the ideal QASM checks, use Qiskit 2.6.3, Aer 0.18.4 and qiskit-qasm3-import 0.6.0, optionally pointing QISKIT_PYTHON at that interpreter. For Lean, run under a built Mathlib environment with Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e.

~~~text
python -B verify.py --strict
lake env python -B /path/to/Draft-R581/verify.py --strict --qiskit --lean
~~~

These checks concern the local research models, **separate from the failed BO-QVC v2.0 baseline replay**. No experimental hardware result is claimed. Proofs beyond the specified matrix and scalar identities are mathematical arguments on paper.
