# R553 · What survives when a label is erased?

**Daniel John Murray · The Bounded Observer · 1 January 2027**

[Main argument](Flags.md) · [Checked theorem](Archive.lean) · [Targets](Questions.in) · [Axiom reports](Archive-log.txt) · [Numerical examples](flags.txt)

A person inside a system may be able to ask two different questions about a signal. Which route did it take? Would the signal survive a test that discards the route label? Under a precise set of rules, a consistent table for those questions is equivalent to one common finite complex matrix description of the journey scores. The rule is a substantive physical assumption. The result is a mathematical characterization.

## Read in this order

1. [Flags](Flags.md) introduces two circles and two diamonds. The full equivalence is checked in Lean as **Inside553.flag_reconstruction**. It includes the construction of disjoint copies, signed positivity and the extension of the short duplicate tests. The physical odds interpretation and the error discussion are written arguments. [Calculation](flags.py) and [output](flags.txt).
2. [Joining lists](Joint.md) gives a second route from a negative packet, an exact duplicate test and an unspecified finite ceiling on amplification. This route is written, with [six algebra lemmas](Mix.lean), [log](Mix-log.txt), [calculation](mix.py) and [output](mix.txt). It does not identify a physical device.
3. [A physical budget](Bench.md) shows why conservation alone cannot supply the ceiling. [A compact interface](Port.md) provides a different sufficient condition using a unique blank and measurable survival. [Calculation](port.py) and [output](port.txt).
4. [The sharp growth exponent](Rate.md) gives a three-label counterexample allowing all permutations. [Calculation](rate.py) and [output](rate.txt). [The negative reference](Obstructions.md) shows why a small nonzero duplicate error cannot simply be dropped. [Calculation](obstructions.py) and [output](obstructions.txt). Both all-order arguments are written mathematics.

No new physical experiment, universal equation of motion, or unique account of matter follows. The 20 principal new Lean declarations include supporting lemmas. The 22 reports in [Base](Base-log.txt) and 71 in [Relative](Relative-log.txt) are earlier results. The six Mix reports are separate from the two-kernel comparison.

## Reproduction

In a trusted copy with Python 3.11 and assertions enabled, run

~~~text
python -B verify.py --numeric
python -B verify.py --lean PATH_TO_FORMAL --compare
~~~

Use the [founding formal project at this revision](https://github.com/thantiklermcirony/bounded-observer/tree/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal), with its pinned Lean 4.37.0-rc2 and Mathlib revision. Build the founding InsideKernel.Law dependency with Lake first. The script checks source hashes, recompiles the earlier dependencies and new sources, and optionally compares the 20 declared primary targets with two kernel tools, including an intentionally changed target. The target placeholders are used only for type comparison. There are no placeholders in the submitted Lean proofs. The comparison tests agreement with the stated target types and says nothing about the physical origin of the premises.
