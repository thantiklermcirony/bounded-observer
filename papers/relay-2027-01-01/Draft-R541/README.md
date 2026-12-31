# What kind of motion makes a fair comparison possible?

**Daniel John Murray · Bounded Observer R541 · 1 January 2027 · Local research edition**

A test of thirteen records constrains a physical selector. We ask it to support one audit inequality for any pattern of evidence and any stationary state. A single stationary state passing the test would be too weak. When each link reversibly carries an internal register and the connection count is minimized, the possible inspection lists must form one cycle. The change of the register after a lap determines whether the sampler can omit a list.

The result applies to the architecture below. A cycle of questions is a graph in a finite model. It supplies no geometry of physical space.

## Read in order

| Paper | Question | Calculation |
|---|---|---|
| [1. Which lists?](Lists.md) | Why do these particular score bounds force equal probabilities? What does leaving one list out cost? | [Source](lists.py) · [Exact bounds](lists.txt) |
| [2. Which motions?](Motion.md) | What does the demand imply for stationary states and the minimum number of reversible links? | [Cycles](cycles.py) · [Check](cycles.txt) · [Matrices](transport.py) · [Controls](transport.txt) |
| [3. A working count](Record.md) | Can one system keep a running count and locate a faulty offset? What if its launch is timed? | [Source](record.py) · [Tests](record.txt) |
| [4. Protecting the count](Balance.md) | What change on one link makes correct counts lowest in energy while retaining equal sampling? | [Source](balance.py) · [Triangle and large rings](balance.txt) |
| [5. Reference frames](Frames.md) | What ordering of labels was supplied? Can internal states reduce its cost? | [Source](frames.py) · [Tests](frames.txt) |
| [6. The paired source](Pairs.md) | Can a symmetric selector hide repeated evidence without anyone knowing its next list? | [Source](pairs.py) · [Exact results](pairs.txt) |
| [7. A separate test](Witness.md) | How much can one interference measurement tell us about dependence? | [Source](witness.py) · [Bounds](witness.txt) |

R540 defined the inspection scores. They are reproduced here in the first paper. The apparatus operates on stable binary flags. R539 and R540 in the combined edition give an example of the source and the restricted sign reader. A three-list proposal in the fourth paper tests a smaller part of the mechanism.

## Verification boundary

[Selection.lean](Selection.lean) includes the inverse score inequality from an explicit dual identity and a support bound. The theorem stationary_selection proves the rank-one selection equivalence in energy coordinates. Other statements handle the obstruction to a leaf, odd parity, phase collisions, conservation of the offset, the calibration identity, the algebraic optimum and the two cubic factorizations. See the [22 exact targets](Questions.in) and [axiom report](Selection-log.txt). The two kernel comparison tools check those targets and reject changing positive probability to probability greater than one. The questions were extracted from the solution, so checking them cannot independently validate their physical scope.

The full proof including polarization, the graph reduction, timing estimates, auxiliary representation theory, evidence models and interpretation is on paper. Several checks are numerical, including diagonalizations with tolerances. Integer and rational certificates are identified in the individual papers. No experimental or independent peer validation is claimed. This is AI-assisted mathematical work.

## Reproduce

From a trusted extracted copy use Python 3.11 and NumPy 2.3.3. All eight calculation scripts are offline. The matrix tests can be sensitive to platform rounding.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

For the second command use the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal), Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron. Placeholder proofs are used only for questions and the changed target, never the solution.

[Verifier](verify.py) · [Kernel comparison](compare.py) · [Manifest](SHA256SUMS.txt)
