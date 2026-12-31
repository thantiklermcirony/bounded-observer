# What changes on the second visit?

**Daniel John Murray · The Bounded Observer · R472 · 31 December 2026 · Local research draft**

[Plain-language guide](../Where-we-stand-R472.md) · [Try the experiment offline](Observe.html) · [Review series](../R452-R472.md)

A reader receives only the pattern of returns. Can the second visit tell the reader something that improves a decision? The answer gives a way to count the active exchanges in one family of finite devices. The same return matrix also offers two ways to study motion. One retains all outputs and the other asks about the imbalance between two orientations.

## Where to start

1. [What can the reader decide?](Order.md) Start with the joint optimum of [R471](../Draft-R471/Choice.md). Hide a fair sign in a correlation and use calibrated quarter turns. Preserve the returned registers. A strict gain in optimal guessing accuracy on the second visit selects four active exchanges in a homogeneous device. Its largest possible value is $24/2401$. With a mixture one can bound the fraction using four. See the assumptions and the two counterexamples before interpreting the number.
2. [How can motion continue without discarding results?](Walk.md) A reversible step retains all twenty components. We give its spectrum, the error bound in the massive Dirac limit and the effect of reading every third tick. Compare the [earlier eight-component construction](../Draft-R470/Cones.md).
3. [What can be learned about a finite internal clock?](Clock.md) Assign the fourth transport to a cyclic register. Its eigenphase supplies a rest parameter. The distinction between two clocks depends on access, elapsed queries and the preparation of the phase.
4. [What if the exchanges change one another?](Loops.md) A return followed by its reverse measures a sum of six costs for changing order. On a lattice those are Wilson plaquette costs. The direct calculation and a sparse return calculation on one public simulation input agree.
5. [Can a passive fourth exchange account for handedness?](Index.md) For the gapped overlap construction a nonzero index forces a positive order cost involving that exchange. The exact integer example reverses the index while preserving every unsigned loop cost.
6. [How strong is the obstruction?](Sharp.md) Two families show that the exponents on the costs cannot be improved uniformly in the register size. The constants and the optimal dependence on the gap are open.

The probe, a passive clock and a field are **different settings** of the device. Neither the hidden sign nor the overlap index is the particle content of the world. The proof does not select the four directions of spacetime. It also leaves open how one autonomous motion could produce the required settings, period, occupation and interactions.

## A test that can fail

Randomize the two preparations equally and keep their labels for later scoring. Retain every first failure, second failure and double return. At saturation the two first-return rates both equal $13/49$. The double-return rates are $217/2401$ and $169/2401$. [The decision rule](Order.md) gives a finite error budget for two specified alternatives under independent sampling. Repeat with two exchanges and a deliberately changed angle to see an instrument that can fool the rule. This is a proposed test, with no laboratory observations here.

## Reproduce the results

Keep the review directories together. Open [Observe.html](Observe.html) locally in a browser. For the checks use Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and the pinned [R452 Lean environment](../Draft-R452/README.md). Run in this directory. The default verifies digests, links and stored Lean reports. The numerical option replays seven local programs, and the Lean option recompiles both files with warnings as errors.

~~~text
python -B verify.py
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
python -B verify.py --fixture PATH_TO_WEAK_FIELD_LIME
~~~

The third command verifies the eighth transcript against a local copy of the [pinned PyQUDA input](https://github.com/CLQCD/PyQUDA/blob/138d8ad6e4d6e0805ecc7ec0a59a45febe0482ce/tests/weak_field.lime). The input is separate from this archive. To download it into memory and print the result, run the optional command below. The reader checks its digest before computing. No other command needs the network in the prepared environment.

~~~text
python -B fixture.py --download
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Build record](../R472-replay.txt)

| Source | Record |
|---|---|
| [Visits.lean](Visits.lean) | [13 selected statements](Visits-log.txt) including the abstract sign selection theorem |
| [Motion.lean](Motion.lean) | [19 selected statements](Motion-log.txt) including the square, the two reflections and the index estimates' algebraic steps |
| [order.py](order.py) | [Guessing probabilities and decision tests](order.txt) |
| [clock.py](clock.py) | [Clock moments and access costs](clock.txt) |
| [walk.py](walk.py) | [Spectra and errors over seven time scales](walk.txt) |
| [loops.py](loops.py) | [Twist averages and loop identities](loops.txt) |
| [full.py](full.py) | [Fourth tick, commuting clock and false positives](full.txt) |
| [index_example.py](index_example.py) | [Exact inertia and numerical orientation checks](index_example.txt) |
| [limit.py](limit.py) | [Exact minors and seven finite clocks](limit.txt) |
| [fixture.py](fixture.py) | [Two calculations and a local basis change](fixture.txt) |

The analytical proofs, their interpretation and the asymptotic constructions need review beyond the selected Lean statements. The PyQUDA check uses simulation data. It provides no experimental or independent validation of the physical proposal.
