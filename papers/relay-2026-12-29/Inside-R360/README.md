# When the question arrives

**Daniel John Murray · Bounded Observer · R360 · Research in progress · 29 December 2026**

[Illustrated study](Timing.pdf) · [Text](Paper.md) · [Interactive tables](index.html) · [Programme overview](Overview.md) · [Reproduce](Checks.md) · [Previous experiment](../Inside-R359/Contact.md) · [Verification manifest](SHA256SUMS.txt)

Two observers can bring home exactly the same answer sheets from two experiments. In one, they knew which questions to answer when they last met. In the other, neither learned the questions until afterwards. How much more must they have prepared together in the second case?

For a specified family the minimum cost **doubles**. The cost is measured in radians of integrated interaction strength across a split of the apparatus. If a shared past is provided free of charge the conclusion can fail. This is why an account of observations needs to say when the questions arose and how any shared memory was prepared.

**Update on shared memory.** [What if the observers already share a past?](Seed.md) solves the same two-question example with unlimited common classical information independent of the settings. At the endpoint the ratio rises to about 3.705. The extra information saves interaction in the early protocol. Free prior entanglement would remove the late bound too. [Exact certificate](seed.py) · [Results](seed.txt)

## Read the results in order

| Step | What the argument establishes | Boundary |
|---|---|---|
| [Questions known](Early.md) | The exact cost of a finite record table follows from the largest singular value of the square roots of its probabilities. There is also an exact formula for settings known during interaction. | The interactions can use both settings. Independent starting resources. |
| [Questions chosen later](Late.md) | An arbitrary finite apparatus obeys a bound on the entire covariance matrix. For unbiased answers and two possible questions on one side, the least interaction is determined exactly. | Settings come after all contact. Ordinary finite quantum mechanics is an input. |
| [A third question](Three.md) | Every pair can fit while the whole table fails at that price. | A preliminary bound, with an explicit four-level device. |
| [Stronger exclusion](Plane.md) and [three-level device](Qutrit.md) | At matching correlation 0.7 and zero cross correlations, every allowed device costs more than 0.44999256 radians. One costs 0.47694831 or less. Any two rows cost 0.38769875 to rounding. | The exclusion tolerates small errors. The exact infimum for all three is open. |
| [Internal clocks](Clock.md) | Two local energy assignments that look identical in a prescribed clock history can be distinguished by a calibrated intervention in a model of fluctuating clocks. A separate coherent comparison prices the interaction between two controls. | Neither the coupling rule nor the ability to implement the reference load is derived. |
| [Matter and geometry](Matter.md) | For two specified families, energy decreases with neighbour count pointwise or on average. | The result precedes the background subtraction. It cannot fix the gravitational sign. |

The experiments pose one question for a prospective theory of everything. Can the same physical process supply the interaction, the independent choices, the clocks and the energy needed to perform the test? This draft constrains the answer. It takes the split, quantum dynamics and controls as inputs. It supplies no measurement of the universe, determination of the particle spectrum or account of subjective experience.

## Calculations and formal scope

Use Python 3.11 with NumPy. In this folder run the following commands with assertions enabled. The reports next to the sources give the expected output.

| Command | What it checks | Report |
|---|---|---|
| `python -B late.py` | Matrix examples, two-row constructions, biased bounds, exact elementary gap and three-level probabilities | [late.txt](late.txt) |
| `python -B seed.py` | Exact shared-classical early interval and setting relabelling | [seed.txt](seed.txt) |
| `python -B plane.py` | Exact rational polynomial and noise certificate | [plane.txt](plane.txt) |
| `python -B qutrit.py` | Three-level existence by enclosing the endpoints | [qutrit.txt](qutrit.txt) |
| `python -B clock.py` | Synthetic calibrations and failure controls, coherent phase gate | [clock.txt](clock.txt) |
| `python -B matter.py` | Rational bounds on the low-degree cases and neighbour correction | [matter.txt](matter.txt) |

Use the Mathlib environment described in [the checks](Checks.md). Run `lake env lean -DwarningAsError=true <source>` from that environment with the absolute path of each source. [Late.lean](Late.lean) and [Clock.lean](Clock.lean) contain 22 supporting scalar statements. [Late log](Late-log.txt) and [clock log](Clock-log.txt) show their dependencies. Operator inequalities, assumptions about physical access and the graph proofs are written arguments. The machine checks cover selected steps only.

The [R359 paper](../Inside-R359/Contact.pdf) and its [interactive illustration](../Inside-R359/index.html) concern a more restrictive delivery experiment with a different resource boundary. The new price of a single isolated table cannot replace that result.
