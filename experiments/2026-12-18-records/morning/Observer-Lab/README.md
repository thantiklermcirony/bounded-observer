# The Bounded Observer · lab notebook 01

**18 December 2026** · Daniel John Murray’s [project snapshot](https://github.com/thantiklermcirony/bounded-observer/tree/e88b4347f8107620b2e68c9223461f5ca2646c16) · independent exploratory work

**The strongest lead is that an observer can sometimes count alternatives by comparing the order of returns.** The strongest warning comes from a different branch of the same project. An observer who forgets one reading can find exactly the same apparent arrow of time in two worlds, one reversible and one irreversible. Both results depend on precisely which comparisons the observer can make.

This notebook uses the [project’s own distinction between a theorem and a bet about nature](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/from-inside-2026-12-17/THE_FOREST.md). I used only locally accessible questions for the proposed observations. Matrices, probability distributions and alternative models are analytical tools for deciding what those answers can mean. The hypotheses required to move from a reading to a conclusion appear with each argument.

## Findings at a glance

| Question | Result | Strength and limit |
|---|---|---|
| [Can return order count alternatives?](loops.md) | If one direction completes two laps before the other completes one, a model with three or fewer independent alternatives fails. The general bound is sharp. | Paper proof under the stated positive-record comparison rule. Requires repeatable transfers for a physical reading. |
| [Can reciprocal clocks pick a light cone?](clocks.md) | Reciprocal triangles throughout an open patch of steady directions force a Lorentz cone for a fixed convex order. | Dimension is free. With the two-copy algebra, access to a full neighbourhood and a visible order effect, the record cone is 3+1. |
| [Can a fourth reading change a conclusion about time?](arrow.md) | After a repeated middle pair, outer matches occur with probabilities 17% and 41.5% in the two constructed processes. More generally, memory at most $m$ gives a sharp $m+2$ window test against a positive irreversible first-order chain. | Exact distributional separation. A five-sigma decision rule is specified for new independent trials. No empirical sigma has been earned. |
| [How many copies need checking?](cutoff.md) | With positive integer $W(1)=n$, the sharp uniform cutoff proposed here is $\lceil n/2\rceil+1$. For 8 the answer is 5. | Single involutive monoid, exact law, arbitrary mixtures. [Classification at fixed order](classification.md) and [bounds on the size of a failing example](finite.md) give stronger versions. |
| [Can one person reuse a colour match?](colour.md) | Three of Maxwell’s printed matches imply a surplus of both blue and yellow on one side. A separate transfer across observers gives 1.07 points median absolute error. | Historical observations. Rounding alone cannot close the first discrepancy under the specified conditions. Trial variation could. |

## What connects the branches

The same step matters in each test. Replace one route, state description or colour mixture by another that gave the same answer. Then **use both inside a longer experiment**. An equality that survives replacement is stronger than a one-off match.

* In the copy rule, a zero-weight difference must remain invisible when embedded in other journeys. The two-copy argument makes that algebraically precise.
* In the clock model, an intermediate clock can change units without changing the return comparison. Adding more directions can expose extra alternatives.
* In the arrow example, a three-reading match survives every unoriented question on those three readings. It fails when a fourth reading is retained. This exposes the cost of treating the present symbol as the entire state.
* In colour perception, using a reported match inside another mixture yields a concrete new pair of discs to compare. This is a way to investigate whether recent experience is part of the observer’s state.

These are different mathematical conditions. Their shared experimental strategy is useful. Counting them as independent discoveries for a combined significance score would double-count ideas and, in some cases, the same data.

## The experiment I would prioritize

Test whether the project’s record comparison and **independently observed** signal arrival are the same relation. That is the step where the structural result could acquire physical content.

1. Specify physical preparations and the allowed probes before timing any signal. Define how to infer each record and its uncertainty using those probes alone. If there is no independent preparation and readout, this remains a mathematical test.
2. Use the inferred records to predict both routes, including which signal returns first and how many circuits the other can finish. Lock in the predictions and uncertainty intervals. Independently measure single-leg timing at several send times to check the proposed steady relay regime. Do not infer the records from these timings.
3. Hold out whole routes and shortcut comparisons. Record just the return order on a single starting clock, repeat with device roles exchanged and measure relay delays separately. An additive delay or a change in propagation conditions could mimic a violation.
4. Compare with an independently specified conventional propagation model for the apparatus. When the two accounts give identical predictions, agreement tests their shared consequences. For a genuinely discriminating test, specify a case where predicted intervals separate before the held-out routes are measured.

The four-record construction in [the loop note](loops.md) supplies a target table for a feasibility study. No physical realization of the record-to-arrival identification has been established here. Programming a simulator to relay signals according to that table would check implementation only.

## Reproduce the calculations

The seven check scripts are local and require no network access. Run them from this folder with assertions enabled.

```text
python run_checks.py --basic
python run_checks.py
```

The basic run needs Python 3.9 or later and uses the standard library. The full run also needs NumPy. The saved [full transcript](checks.txt) records the tested versions and output. Floating point eigenvalues around zero can vary slightly. The exact parts use rational arithmetic. The run includes synthetic examples, exhaustive small tables and a reanalysis of published measurements. No newly collected observations are included.

| File | What to inspect |
|---|---|
| [loops.py](loops.py) | Exact rank bounds, hidden coordinates, optional complex matrix tests and reconstruction from weights |
| [clocks.py](clocks.py) | Synthetic cones, unit changes, finite-dimensional obstructions and diagonal countermodels |
| [arrow.py](arrow.py) | Memory rivals, exact palindrome tests, entropy recovery, ambiguous time order and binomial design |
| [questions.py](questions.py) | Deterministic construction of questions from symmetrized pairs |
| [check_cutoff.py](check_cutoff.py) | Direct Gram matrices and negative signed vectors for sharpness |
| [check_classification.py](check_classification.py) | Weighted permutation identity and direct comparisons on matrix units |
| [maxwell_transfer.py](maxwell_transfer.py) | Transcribed observations, held-out settings, label tests and rounding bounds |

**Review status.** These extensions are working proofs and numerical checks. They have not been verified in Lean, peer reviewed or established as new in the literature. This notebook does not alter the project or its published claims. The mathematical results, historical comparison and proposed tests should be judged separately.
