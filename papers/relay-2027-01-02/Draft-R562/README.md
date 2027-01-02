# R562 · Three different ways a record disappears

**Bounded Observer · Local research edition · 2 January 2027 · Independent review requested**

Start with [the five-page paper](paper/SharpLifetimes.pdf). The example from [R561](../Draft-R561/Horizon.md) led to a result about quantum channels that can be checked without accepting the wider programme.

## One machine, three deadlines

The paper concerns primitive unital quantum channels whose Kraus product spaces at every power are algebras. A primitive channel eventually sends every nonzero positive input to a positive definite output. Unitality keeps the maximally mixed state fixed. The algebra condition is an extra constraint. There is no outside memory, assistance or repair during the journey.

| What the machine loses | Latest possible first failure in dimension $d$ | At $d=8$ |
|---|---:|---:|
| The ability to carry even one qubit exactly | $d-1$ | Step 7 |
| The ability to carry all $d$ classical letters without confusion | $d$ | Step 8 |
| The ability to carry even two letters without confusion | $2d-2$ | Step 14 |

**One channel reaches all three deadlines.** For every step it also reaches the largest allowed classical alphabet and largest allowed quantum code dimension, considered separately. This is a theorem about perfect recovery. Ordinary approximate storage can last much longer.

### A check on a published bound

[Singh, Rahaman and Datta, Quantum 9, 1910 (2025), pp. 2 and 27](https://quantum-journal.org/papers/q-2025-11-14-1910/pdf/#page=27) define the first failed power as the scrambling time. The quantum inequality in Proposition C.12 would require loss of a qubit at step one in dimension three. The explicit channel on page 5 of our note still carries the qubit then. Its second step destroys it. We obtain the replacement bound $d-1$ and reproduce the separate classical bound. This is a candidate correction, limited to the indicated inequality. We found no reason here to reject the main results of that paper.

The same family attains the multiplicative index bound of [Jaques and Rahaman, Theorem 3.6](https://arxiv.org/pdf/1710.00427#page=16). A different calculation answers the example proposed on [page 28 of the Quantum paper](https://quantum-journal.org/papers/q-2025-11-14-1910/pdf/#page=28), using the cyclic definition in [Theorem 3.9](https://arxiv.org/pdf/1710.00427#page=19). See the [source check](Sources.md). A literature search does not establish priority. We have no external review, announcement, published correction or physical experiment to report.

### Inspect the proof

- [Detailed upper-bound argument](Extra.md) and [source comparison](Sources.md) give complementary views of the paper. Both embeddings into the previous preserved algebra matter. An arbitrary decreasing chain does not justify the deadline.
- [ThreeLetters.lean](ThreeLetters.lean) checks the exact complex matrices for the rational three-dimensional witness, the two normalization identities, readback on the code plane, and the product-space recursion through every later power. [Axiom report](ThreeLetters-log.txt).
- [BlockLoss.lean](BlockLoss.lean) checks the multiplicity calculation, implications of equality, and the final arithmetic given the stated decay hypotheses. [Axiom report](BlockLoss-log.txt).
- [Exact arithmetic](chain.py) checks both families with balanced and rational mixers for dimensions 2 to 10. All 396 spaces match in rank, inclusion of the prescribed basis, and nesting. [Transcript](chain.txt).
- [Experiment proposal](Bench.md) compares two channels with identical input-side return maps but different two-step forward purities. [Simulation](bench.py) and [results](bench.txt).

The general block representation, physical meaning of the product-space recursion, equivalence with exact correction, strict decrease using primitivity, and all-dimensional construction are written mathematics. Fourteen Lean declarations check selected steps. The complete theorem is not formally verified.

## From one carrier to a shared network

A local alphabet can work on every individual edge yet fail around a circuit. This raises a different question from the lifetime of a repeated channel. The following arguments use reversible unitary links and classical paths. They do not require Euclidean coordinates.

| Question | Finding and evidence |
|---|---|
| Does a traveler need a full clock? | [One parity bit suffices](Route.md) whenever exact duration would preserve the full alphabet on all walks. Includes cases where losing the bit eliminates a binary distinction. [Exact examples](route.txt). |
| Can a single site test the whole network? | [First returns](Home.md) permit a three-system test without a shared spatial basis. Independent paths matter. A shared random path gives a false positive. [Output](excursions.txt). |
| Does a spectrum determine what survives? | [Two networks](Spectral.md) agree on all 450 eigenvalues and the same cubic invariant but retain five versus seven messages. Their fifth moments separate them. [Output](spectral.txt). |
| What can finite data force? | [Bounds from incompatible loops](Bounds.md) give finite error estimates. Rare routes can hide a complete eventual loss despite a mean excursion of two steps. |

## How to reproduce

Python 3.11.9 and NumPy 2.3.3 were used. Work inside Draft-R562 with assertions enabled. The standard-library checks run with the first command. The second includes all five scripts. Differences in floating libraries may require omitting --strict.

~~~text
python -B verify.py --exact
python -B verify.py --strict
~~~

For the two Lean files use Lean 4.37.0-rc2 and Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. Run the following from that Lake project. The script compares all axiom reports with warnings treated as errors.

~~~text
lake env python -B /absolute/path/to/Draft-R562/verify.py --strict --lean
~~~

[Full replay log](../R562-replay.txt) · [File hashes](SHA256SUMS.txt) · [Manuscript source](paper/SharpLifetimes.tex). Rebuild the manuscript from the paper directory using pdflatex twice on SharpLifetimes.tex. The [vector figure](paper/profiles.pdf) is included. [profiles.py](paper/profiles.py) regenerates it with ReportLab 4.4.9. The verification script checks hashes of paper assets, without rebuilding the typeset file.

## Direction

What can be kept depends on the operations available to the observer, which routes remain hidden, whether the clock survives and what resources are shared. The equations above narrow the candidate dynamics but begin with quantum channels and a network. They do not derive those inputs. The next test must charge the clock and the independent preparations to the very network whose ability to preserve records is at issue. A surviving abstract alphabet alone does not supply an internal observer.
