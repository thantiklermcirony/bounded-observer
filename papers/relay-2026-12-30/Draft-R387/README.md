# What can a bounded observer infer about the order of events?

**Daniel John Murray · R387 · 29 December 2026 · Local research edition**

[Begin with the proof](Order.md) · [The return experiment](Returns.md)

Start with a finite system that can change one mark at a time. The observer wants to know what has to happen before something else can happen. No arrangement in space has been chosen. The laws of finite quantum evolution, a clock variable, distinguishable binary marks and a connected set of moves have been chosen.

**Three different levels of explanation emerge.**

1. Under a strong test of how the mean count accelerates, all possible records and moves must come from an order of prerequisites. Under an additional test comparing recorded and unrecorded routes, each mark acquires one transition strength. This recovers precisely the [R386 model](../Draft-R386/Count.md). Neither test has been established as a universal physical law.
2. Counting from blank alone can leave the entire order hidden. With an appropriate set of phase controls, a final yes-or-no detector can learn it. Verifying the hypotheses of the theorem is a separate experiment requiring more access than learning an order promised to belong to the class.
3. Even learning every legal move can leave distinct physical interaction graphs. A line and a triangle can give identical ordinary records. A phase-sensitive intervention outside the ordinary histories separates them.

## Reading order

| Question | Paper | Reproduction |
|---|---|---|
| Where do prerequisites enter? | [When does a count force an order of events?](Order.md) | [Code](returns.py) · [Log](returns.txt) |
| What must the observer control? | [How many controls reveal the hidden order?](Returns.md) | [Code](returns.py) · [Log](returns.txt) |
| What follows without measuring pairs? | [One mark at a time](Singles.md) | [Code](singles.py) · [Log](singles.txt) |
| Can a short sequence of rotations expose direct prerequisites? | [Rectangular clocks](Rectangle.md) | [Code](rectangle.py) · [Log](rectangle.txt) |
| Which neighbours are physically necessary under a specified encoding? | [Physical implementation](Boundary.md) | [Code](boundary.py) · [Log](boundary.txt) |

The proofs are written arguments for review. The numerical examples are calculated predictions. No experimental result, priority claim or independent scientific endorsement is implied.

## What Lean checks

* [Shape.lean](Shape.lean) imports the next two modules. The single theorem [Shape387.classify](Shape-log.txt) starts with a nonempty connected family of subsets of a finite set. Each bit varies. Directed steps preserve inclusion and add at most one bit. The up and down square conditions are supplied. It derives empty and full records, the exact lower sets of the implication relation, every permitted addition, and separation of distinct marks. This also gives antisymmetry since mutual implication makes two bits inseparable. Reflexivity and transitivity follow from implication. No geometry or numerical weights occur in this theorem.
* [Diamonds.lean](Diamonds.lean) proves the path and step implications used in that theorem, plus the nonzero-product implication for one square. [Five reports](Diamonds-log.txt)
* [Records.lean](Records.lean) checks closure of a finite family under the implication description, the withheld-mark scan and a reversible query. [Six reports](Records-log.txt)
* [Routes.lean](Routes.lean) checks the interference deficit for real aligned amplitudes, equality, strength comparison, a lower bound, the phase identity and cancellation of a balanced mask. [Six reports](Routes-log.txt)

The derivation from the quantum acceleration observable to the square equations, gauge choice, full physical characterization, control cost estimates, individual-trace reconstruction, compression bounds and interaction-graph proofs remain written mathematics. The compiler reports cover 18 named formal statements. They do not certify every sentence in the papers.

## Replay

Extract the whole edition. Keep the sibling folders referenced by the papers, including Draft-R365, Draft-R366, Draft-R383 and Draft-R386. The calculation imports the R386 exact solver. The verifier checks that source against its recorded digest. Use Python 3.11.9 and NumPy 2.3.3 for the numerical logs. The full formal replay needs the pinned [environment described in R383](../Draft-R383/README.md). Run inside Draft-R387 with assertions enabled.

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
~~~

[Verifier](verify.py) · [File digests](SHA256SUMS.txt). The first command checks source and saved report consistency. The second also runs the four calculations. Only the last command recompiles all four Lean modules, including the combined proof, in a temporary build directory. The receipt is produced after the replay.
