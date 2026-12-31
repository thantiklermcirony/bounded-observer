# Proof and replay inventory

**R523 · What can be checked independently?**  
[Guide](README.md) · [Integrity list](SHA256SUMS.txt) · [Runner](verify.py)

## Scope of the 26 Lean declarations

The central matrix calculation is [Clock.charge](Clock.lean). Set $s=r-1$, $q=3^{t+1}$, $n=q3^s$, $w=\omega$. It takes two matrices over an arbitrary field with the two coarse power equations and the absence of a $3^{s+1}$-st root of $w$. It proves **both** divisibility of the common block dimension by $q$ and vanishing trace on at least one block. No assumptions on diagonalizability, reality or unitarity enter this calculation. The specialized four-level result directly concludes that the field contains a cube root of $w$.

| File | Statements | What is verified |
|---|---:|---|
| [Sparse](Sparse.lean) | 6 | Divisors of the obstructed power polynomial have only exponents divisible by $q$. Uses Mathlib's odd prime power irreducibility theorem. |
| [Device](Device.lean) | 2 | Matrix power identity implies characteristic polynomial divisibility. Sparse characteristic polynomial implies dimension bound and zero trace. |
| [Clock](Clock.lean) | 4 | Choice of obstructed block, sparse characteristic polynomial, combined implication and four levels. |
| [Program](Program.lean) | 3 | Scalar overlap obstruction for a nonscalar cross matrix, orthonormal cardinality, strict return-score gap. |
| [Relations](Relations.lean) | 5 | Group coordinates, support under a transported law, factorization of certain readouts and path consistency. |
| [Lines](Lines.lean) | 3 | Transport through fixed effects, invariant orbit sums, matrix action of the relative decoder from a dual basis. |
| [Digits](Digits.lean) | 3 | One ternary update, existence of a complete relative index by recursion and uniqueness given modular cancellation. |

The calibration, field embeddings, unitary and spectral interpretations, orthogonal orbit, programme optimization, physical circuits, experiment and approximation bounds are written mathematical arguments. In particular the probability transport in Relations is an input there. Lines checks a finite matrix implication. The identification of the entire physical family with those inputs is explained in [Shared.md](Shared.md). No universal dynamics, empirical result or human review follows from the kernel checks.

## Reproduction

Extract to a clean folder. Use Python 3.11 with assertions enabled, from this directory. Only the standard library is needed for these six scripts.

~~~sh
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The first command checks the file inventory, links and saved reports. The second also reproduces six exact text transcripts, including numerical examples with displayed rounding. The third rebuilds the Lean sources, compares the reported axiom dependencies and runs the additional checks. It needs an existing trusted Lean project at PATH_TO_FORMAL with toolchain leanprover/lean4:v4.37.0-rc2, Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e and its compiled dependencies. The comparator also expects leanexport, con-leche and con-ron beside the Lean executable. Run from a short path where operating-system path lengths are limited.

[Questions.in](Questions.in) is a statement-only template derived from the sources. The [comparator](compare.py) fills its empty proof slots only in a separate temporary challenge. No such template is imported into the solutions. The two kernel tools compare the exported answers to the challenge. For a negative control the requested conclusion of fourLevels is reversed and con-leche must reject the pair. This tests statement identity, not whether the question represents the right physics. These are reproducibility checks on locally authored statements.

## Computational checks

| Source and report | What the calculation checks |
|---|---|
| [orbit.py](orbit.py) · [results](orbit.txt) | Exact root sums, decoder entries, triples, complete polygons under scalar twists, counter constructions and the failed determinant converse. |
| [digits.py](digits.py) · [results](digits.txt) | Integer exponents for the controlled ternary probe, relative correction, shift wraps and every pair through $q=81$ at selected sizes. |
| [transfer.py](transfer.py) · [results](transfer.txt) | Lost ordering, phase superpositions, the two symmetry sectors and randomized basis predictions. |
| [optimal.py](optimal.py) · [results](optimal.txt) | Dyadic reduction, sign patterns and exact products for six compiled words. |
| [word.py](word.py) · [results](word.txt) | Commuting pulse optimum, a missed intermediate step, finite calibration and a failed compilation. |
| [readout.py](readout.py) · [results](readout.txt) | Bounds, aliases, perturbed examples, resource counts and shared line readout. |

All calculations simulate specified models. Future observations would need separate data, controls and a documented noise budget.
