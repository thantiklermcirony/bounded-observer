# What has been checked

**R526 · 33 formal statements, six Lean modules, eight computational studies**  
[Overview](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

The general chained Bell result, the trace-norm identification, the characterization of finite equality and the experimental designs are **paper arguments**. The following components have narrower formal statements.

| Lean module | Count | Scope |
|---|---:|---|
| [Link](Link.lean) | 5 | One-edge expectation bound, telescoping, centred observables, the 17/20 diagnostic and sign exchange. |
| [Tag](Tag.lean) | 10 | Marginal and chain inequalities in any normed additive group, pair and ladder identities, the error estimate, zero slack and propagation. Instantiation with trace class operators and the quantitative finite lower bound are on paper. |
| [Finite](Finite.lean) | 5 | The angular conservation argument, diagonal comparison and derivative magnitude squared, expressed as polynomial identities. The integral and optimization arguments are on paper. |
| [Plane](Plane.lean) | 3 | Weighted difference identity for a symmetric matrix, linear dependence from a single linear restriction, and interpolation between opposite parameter values. Sign optimization, stationarity, reduction to a plane and change of starting angle are on paper. |
| [Support](Support.lean) | 4 | A positive perturbation radius, preservation of support and affine equations, and movement of an interior probability. The choice of projection witness is on paper. |
| [Menu](Menu.lean) | 6 | Coefficient identity, cancellation, minimal integer replication within the recipe, baseline, error propagation and threshold. Physical realizability and the relation to actual devices remain separate. |

## Replay

Use a trusted extract with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 for the recorded run. Floating transcripts can be platform sensitive. From this directory run

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

For the second command use a built copy of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/formal) with Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and the comparison executables available. The six modules use Mathlib alone. No assumption of the founding kernel is imported in this run. This tests a proposed application of the R525 instruments.

The verifier checks digests and proof reports, recompiles the six modules with warnings as errors and compares the exported proofs to [the question template](Questions.in) with two kernel checkers. The question export alone fills empty proof positions with placeholders. The solution modules contain proofs. The deliberate control changes the coefficient 19 to 18 in Link.diagnostic. Rejection checks that a different statement is detected. It does not test the physical interpretation.

## Calculations

| Program and transcript | Task |
|---|---|
| [finite](finite.py) · [output](finite.txt) | Integral spacing, 54 comparisons against numerical minimization and binomial design |
| [free](free.py) · [output](free.txt) | Separate recurrence and unrestricted spin and binary effect searches for 30 states and five lengths |
| [tag](tag.py) · [output](tag.txt) | Complex conditional states, general measurements and explicit near-optimal paths |
| [support](support.py) · [output](support.txt) | Rational probability perturbation and optimal arrangements |
| [menu](menu.py) · [output](menu.txt) | 445-label construction and controls |
| [order](order.py) · [output](order.txt) | Earlier event trees and label assignment limits |
| [dilation](dilation.py) · [output](dilation.txt) | Shared ports, stability, preparation flag and order |
| [trial](trial.py) · [output](trial.txt) | Exact test sizes, power and controls for separated devices |

All numerical examples are synthetic. AI-assisted cross-checks are internal reviews. No external refereeing or laboratory data are represented here.
