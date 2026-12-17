# Two short notes for outside experts

17 December 2026. Not peer reviewed. Nobody outside has read them yet, and that is why they were written.

Each note states one theorem in the usual language of its field, proves it on paper, says what was known before, and points to the Lean statement. Neither needs anything else in this repository. A reply of three lines helps, also if it is "this is well known, see there". Please write to the [issue page](https://github.com/thantiklermcirony/bounded-observer/issues).

| Note | For whom | The theorem, in words | Files |
| --- | --- | --- | --- |
| **Finite-dimensional traces from positivity on permuted copies** | Operator algebras, invariant theory, pseudocharacters | Take any function on a monoid with an involution. Let it act on several copies that may change places, one factor for each cycle. This is positive for every number of copies exactly if the function is the trace of a finite-dimensional \*-representation | [PDF, 5 pages](traces.pdf) · [source](traces.tex) · [numbers](check_traces.py) |
| **Operators generated along one vertex of a generic local circuit** | Quantum information, cellular automata, algebraic field theory | A circuit runs on a finite graph, with the same gate at every vertex. For an open and dense set of gates, the operators at one vertex during the steps −h to h generate all operators on the ball of radius h | [PDF, 3 pages](circuits.pdf) · [source](circuits.tex) · [numbers](check_circuits.py) |

## What we ask

1. Is the theorem known, or an immediate consequence of something known? Each note lists the nearest results that we found.
2. Does the Lean statement say what is printed? A machine has checked the Lean proofs. It cannot check what a statement means.

## What was checked, and what was not

- Both theorems are checked in Lean 4, in [the first library](../one-law-2026-12-17/formal/README.md) and [the second](../from-inside-2026-12-17/formal/README.md), with no `sorry` and no axiom beyond the three standard ones.
- The printed proofs are shorter than the proofs in Lean. The first note lists the steps of its printed proof that are checked by hand only.
- The two programs need numpy and run in a few seconds. They test the printed formulas in small cases and prove nothing.
- The first theorem is close to known results. If the trace property is assumed from the start, it follows from them in a few lines, and the note says how. We have not found the version in which that property comes out and does not go in.
- A language model read an earlier draft as a hostile referee. It found no error in the proof of the first theorem, and three false sentences round it. They are corrected. That is no substitute for a reader who knows the field.

The theorems came out of [a larger and speculative project](../../README.md). They are no evidence for it. The author set the questions and the direction. Claude, an AI system made by Anthropic, wrote the Lean proofs and the programs, searched the literature and drafted the text.
