# Where does one observer end and another begin?

**Daniel John Murray · The Bounded Observer · R363 · Local working draft · 29 December 2026**

[Full programme through R362](https://github.com/thantiklermcirony/bounded-observer/blob/8c3dd31a7cb39c9b97933a6bb804a907f257c34f/docs/programme-overview.md) · [Integer proof](Split.lean) · [Checks](verify.py) · [Manifest](SHA256SUMS.txt)

Imagine an eight-dimensional apparatus. Each of two people can divide its possibilities into two equal groups of four. They can check their own groups as often as they like. Can the whole apparatus be described as a pair of separate systems, one for each person?

| What the two people see together | First right group | Second right group |
|---|---:|---:|
| First left group in model A | 2 | 2 |
| Second left group in model A | 2 | 2 |
| First left group in model B | 1 | 3 |
| Second left group in model B | 3 | 1 |

Both models give each person exactly the same private counts. **Model A can be divided into a left system and a right system under the specified labels. Model B cannot.** In a product of separate systems, half the directions on one side and half on the other must overlap in a quarter of the total. One joint count can settle this example. These counts are dimensions of subspaces. They are not experimental frequencies from an arbitrary state.

## What this changes

1. **[Test whether a division exists](Boundaries.md).** Start from two named commuting families of operations. A table of joint dimensions tests whether the whole finite space can split into two factors carrying those operations. The proof counts the possible dimension assignments and the continuous freedom left at each assignment. The table can also tell us which operations every such division recognizes as local. Calling two controls left and right is already an input.
2. **[Ask what the ambiguity costs](Seal.md).** In the two-level example the same generator and the same accessible records permit every interaction price from zero to two in the chosen units. A calibrated extra operation constrains this interval exactly. This is the same mathematical freedom that arose from comparing two waits in [R362](https://github.com/thantiklermcirony/bounded-observer/blob/8c3dd31a7cb39c9b97933a6bb804a907f257c34f/papers/relay-2026-12-29/Draft-R362/Access.md).
3. **[Test a separate route to gravity](Light.md).** Under a specified count response, a volume budget and measured wavelength scaling, a bounded local response cannot sustain the proposed distant mass signal. This conditional calculation leaves the source dynamics and the scaling to be established. It uses no unpublished measurements.

The aim is one physical account that can contain both the observer and the experiment. The boundary test takes a step toward that aim. It distinguishes what the operators themselves settle from what a theory has to supply about the instruments, their uses and their history. If a physical theory assigns a definite price to sharing a record, it must justify a boundary or predict a quantity that stays fixed under every surviving assignment.

## What was verified

| Subject | Level of support |
|---|---|
| Integer factorization | [10 Lean statements](Split.lean) with [compiler output](Split-log.txt). The matrix is input. The count by divisors and the operator classification are written arguments. |
| Finite tables | [Independent enumeration](enumerate363.py) agrees on [530,446 tables](enumerate363.txt). The 4,623 compatible cases and 816 with multiple dimension assignments reflect only the chosen enumeration. |
| Interaction cost | [513 angles and 2,052 local subtractions](price.txt) in a [numerical check](price.py) of the written proof. |
| Long waves | [Two Lean inequalities](LightBound.lean) with [compiler output](LightBound-log.txt), plus [1,225 synthetic checks](signals.txt) from [exact arithmetic](signals.py). |

From this folder, run **python -B verify.py** for integrity and both standard-library checks. Add **--numeric** with NumPy installed for the two-level experiment. Add **--lean PATH** with PATH the project root of a pinned, built Mathlib installation to compile both Lean files. The original build used Lean v4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The replay receipt R363-replay.txt next to the draft records the local checks. The code does not infer a physical partition from noisy observations. No new experiment, independent review or proof of a complete theory of nature is claimed.
