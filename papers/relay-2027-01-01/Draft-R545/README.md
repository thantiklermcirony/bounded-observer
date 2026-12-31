# What can an observer know about the next trial?

**Daniel John Murray · Bounded Observer · R545 · 1 January 2027**

Two devices can pass the same tests for as long as you like and give opposite answers tomorrow. There is a way to tell when this freedom has gone. Keep comparisons between **different lengths of history** as well as the outcomes at each length. In a specified finite reversible model one can then give all admissible answers to the next question and decide when every later answer is fixed.

Start with [Which futures have the records already decided?](Paths.md). Look at the example where count three is fixed and count four is free. Then try [a prospective test](Validation.md) using only earlier counts.

## Read by question

| Question | Argument | Computation |
|---|---|---|
| What is fixed by an exact record? | [Possible histories and closure](Paths.md) | [Code](paths.py) · [Results](paths.txt) |
| What if earlier tests already disagree? | [Sharp endpoints for the next count](Interval.md) | [Code](interval.py) · [Results](interval.txt) |
| How would we challenge the forecast using samples? | [Three comparisons and a reserved count](Validation.md) | [Code](validate.py) · [Results](validate.txt) |
| What if the starting ensemble is stationary? | [Sharp counting law](Forecast.md) | [Code](forecast.py) · [Results](forecast.txt) |
| How much memory can conceal a change? | [Sharp threshold and noisy bound](Timer.md) | [Code](timer.py) · [Results](timer.txt) |
| How much does a longer record buy? | [Extended bounds and open cases](Window.md) | [Code](window.py) · [Results](window.txt) |
| Can the reader check the starting ensemble? | [Full copies and a sharp penalty](Coherence.md) | [Code](coherence.py) · [Results](coherence.txt) |
| Can we find a hidden record when all visible outputs agree? | [Interrupting two circuits](Test.md) | [Code](test.py) · [Results](test.txt) |

## What the observer has to supply

The test asks whether applying a probe before or after a given number of steps makes a difference. It assumes a fixed preparation and repeatable unitary operations on the same finite system, including its memory. Comparing unequal histories adds coherent control, calibrated relative phase and consistent timing. Swapping whole sources or intervening on a residual register requires different access. A reader who lacks those controls cannot infer those comparisons from a list of ordinary failure rates.

The common thread with R544 is the cost of identifying what a device can hide. R544 asked whether apparent physical parts act independently. R545 asks how far a test of that kind can travel in time. A complete answer for a specified observation can coexist with many possible underlying devices. The project has yet to derive these physical operations from boundedness or establish that nature satisfies the model. The experiments here are proposals. All data are calculations.

## What has been checked

[Lean source](Archive.lean) · [Axiom reports](Archive-log.txt) · [22 target statements](Questions.in)

Lean proves the propagation of a closed linear relation, agreement at all counts after a shared exact recurrence, preservation of relations under equal comparison tables, the paired orbit identities, the coefficient bound and its quiet specialization. It also checks geometric and scalar steps including a weaker linear three-comparison bound, monotonicity of the sharper polynomial on the relevant interval, and inequalities used in the source and interruption tests.

The extension and uniqueness arguments, sharp endpoint duality, sharp counting constants, constructions, trigonometric and statistical arguments and physical interpretation remain written work. Two kernel tools compare against statements extracted from the implementation and reject a strengthened bit bound. These checks do not independently select the right statements. The numerical solver uses floating point. Its example gaps and constructed devices are diagnostics. This is AI-assisted research.

Use Python 3.11 with NumPy 2.3.3, SciPy 1.16.2 and assertions enabled in a trusted extracted copy.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The second command also requires the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal), Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron. Placeholder proofs occur in isolated target export only.

[Verifier](verify.py) · [Comparison](compare.py) · [Manifest](SHA256SUMS.txt)
