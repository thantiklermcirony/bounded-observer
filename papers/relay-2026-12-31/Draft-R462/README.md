# R462 · What if the clock only rings?

**Daniel John Murray · The Bounded Observer · 30 December 2026 · Local draft for review**

[In plain language](../Where-we-stand-R462.md) · [Eleven studies](../R452-R462.md) · [Proof status](Formal.md) · [Prior results](Context.md)

![Tick refinement and a signed interaction test](Bell.svg)

The observer can exchange labelled carriers and compare what happens before and after a signal. It has no recorded duration. Can it test a law of motion? For a particular stationary quantum setting the answer is yes. The most economical clock theorem is conditional on what the observer requires its comparison to compute.

## Three results to read first

1. [Start with counts](Ticks.md). If a single interval must give an exact first-harmonic comparison for every phase, its positive tick count must be geometric. Consistently grouping and refining those counts gives exponential waiting. [Start with durations](Rule.md) instead. One interval and a quadratic comparison force the same continuous law. Change the comparison and other clocks work.
2. [Test an entire exchange law](Bell.md). A single correlation per sample gives a quadratic fit over all candidate pair strengths. A zero identifies the proposed evolution on the observable algebra, even against stationary open dynamics under the stated semigroup assumptions. A finite residual bounds errors over a specified horizon. [What remains invisible](First.md) depends on which permutation sectors the preparation occupies.
3. [Try the four-mode design](Trial.md). For the sign of one specified coupling, 256 fresh trials suffice for less than one percent directional error given the calibration limits. Full-interval certification is far more expensive.

## With other resources

[Wait](Wait.md) uses either a controlled candidate operation or a conjugate reference. [Sharp](Sharp.md) halves the conservative comparison constant and proves the best universal ratio. [Reuse](Reuse.md) gives an example in which billions of repetitions on one system would still give the wrong impression. It also describes sectors permitting reuse, and how much reversible memory a clean decision requires.

The inputs include access to permutations, phase-sensitive interference, a stationary preparation, a repeatable channel or closed dynamics, and an independent clock. No spatial ruler or choice of adjacency enters the inverse problem. The test assumes an operational quantum description and a specified family to compare. Neither an interaction graph in nature nor a microscopic origin for the clock is established here.

## Reproduce the checks

| Program | Transcript | Check |
|---|---|---|
| [clock.py](clock.py) | [clock.txt](clock.txt) | Phase scores, grouping, truncation and aliases |
| [bell.py](bell.py) | [bell.txt](bell.txt) | Five observable edge directions in a four-mode model, dissipation, fit and binary tests |
| [direction.py](direction.py) | [direction.txt](direction.txt) | Phase signs, random waits and 256-trial risks |
| [graph.py](graph.py) | [graph.txt](graph.txt) | Gram modes, hidden motion and a rectangular representation |
| [wait.py](wait.py) | [wait.txt](wait.txt) | Uniform grid checks and a missed oscillation |
| [sharp.py](sharp.py) | [sharp.txt](sharp.txt) | Frequency weights and limiting constants |
| [twin.py](twin.py) | [twin.txt](twin.txt) | Purification protocol and a wrong sign |
| [reuse.py](reuse.py) | [reuse.txt](reuse.txt) | Survival, alternate trials and mixing |

From this directory, keep the other studies and adjacent guides in place. Use Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 for matching numerical output. The prepared formal project is described in [R452](../Draft-R452/README.md).

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Lean source](Motion.lean) · [Axiom reports](Motion-log.txt)

All eight calculations are synthetic. No experimental data, external review or complete formalization is claimed.
