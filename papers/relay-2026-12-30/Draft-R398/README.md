# What a record forces and what it leaves undecided

**Daniel John Murray · Bounded Observer R398 · 30 December 2026 · Local research draft**

[Try the device offline](index.html) · [Whole programme](../Where-we-stand-R398.md) · [Previous study](../Draft-R397/README.md) · [Verification](verify.py)

A bit disappears from a sensor. Later a device restores a damaged qubit. Did the bit actually matter? In the model here, erase its only remaining copy halfway through the motion and **no recovery on the remaining system can restore more than half the original entanglement fidelity**. Leave it alone and the same fixed interaction restores the state perfectly.

The stronger result concerns what the task requires of the physical world. When arrival needs several transitions and a separate stage must show that repair is pending, the allowed energy range has a sharp lower bound. At equality the probabilities of the energy readings are fixed. No spatial ruler or prescribed spectrum enters the bound. A finite quantum system, time, allowed transitions, a choice of questions and the task itself are physical assumptions.

## The short route

1. [One motion, a record and a recovery](Strip.md) gives the combined result. [The coupled calculation](strip.py) checks [five systems](strip.txt).
2. [The propagation theorem](Copies.md) proves the spectral bound even without assuming periodic motion. [The price of high energies](Tails.md) shows why the choice of what to minimize matters.
3. [A blank sign that stays changed](Stay.md) explains how to rule out the simpler reconstruction from R397 for the very record being used. [What is a blank?](Encoding.md) gives a counterexample to extending the conclusion to every encoding.
4. [Perfect and reliable arrival](Front.md) shows why a finite observer's error tolerance changes the propagation limit. [The numerical examples](front.txt) separate a rational bound for an entire interval from samples.

## Assumptions, resources and alternatives

| Question | Derivation | Check |
|---|---|---|
| Does a reusable record require a clock? | [Repair](Repair.md) and [exact price](Price.md) | [Conditional recovery](repair.txt) |
| What if an occasional return is seen? | [Imperfect](Imperfect.md) | [Price calculations](price.txt) |
| Does the simplest four-state failure carry a bit? | [Four](Four.md) | [Correction and storage exhaustion](four.txt) |
| Can a phase on a different sign write a new bit? | [Challenge](Challenge.md) | [Finite thresholds](challenge.txt) |
| Can a coherent pair hide a writable bit? | [Encoding](Encoding.md) | [Parity and transcripts](encoding.txt) |
| Can repeated marks be achieved on a single line? | [Copies](Copies.md) | [Energy and moment tests](copies.txt) |

The ideal speed limit uses the full energy range on the sector being modelled. The thermodynamic bound prices the initial state against a supplied Gibbs reference. The correction example counts clean storage for a specific error model. These resources are distinct. The comparison with R397 is about particular physical questions, with a genuine exception for an encoded logical sign. Analysis of this device does not establish a universal dynamics, a universal signal speed, the emergence of life or a mechanism for felt experience.

## Proof scope

* [Steps.lean](Steps.lean) has seven named reports. Matrix powers vanish below the stated transition distance. Region support and commutation assumptions give the even and odd operator moments of the combined task.
* [Stay.lean](Stay.lean) has eight. It checks the sum of inner products, the retention bound given the Gram law, scalar inequalities and finite projection estimates.
* [Challenge.lean](Challenge.lean) has twelve. It checks the phase algebra, the score bound given the indicated expectation assumptions and a conditional trial estimate.

The **27 supporting statements** are a partial formalization. The spectral and free energy theorems, recovery arguments, asymptotic threshold and several-time optimization remain written mathematics for independent review. Eight synthetic calculation logs include exact rational checks, numerical matrix tests and examples of failure. There are no laboratory observations in this edition. No priority claim is made.

## Replay

Extract the whole edition, keeping the sibling folders and the programme overview. From this folder run the following commands in a trusted environment.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

[The verifier](verify.py) first checks [file digests](SHA256SUMS.txt), internal links and the declared Lean reports. The second command adds eight synthetic calculations with single-threaded numerical libraries. Each Python source has a same-name text log. For example, [the exact and numerical checks](copies.py) test [30 spectral distributions and chains, 16 interval witnesses and 48 high-energy examples](copies.txt). The last command recompiles all three Lean files with warnings as errors and compares each named report. Each Lean file has a corresponding log with the suffix -log.txt.

The reference environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Exact text comparisons may be sensitive to platforms and library builds. Use an already built checkout of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) at Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The verifier checks the pins and kernel sources. No network fetch is part of the calculation.
