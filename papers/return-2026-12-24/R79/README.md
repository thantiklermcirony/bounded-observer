# What must the next observer inherit?

**Bounded Observer · R79 · Daniel John Murray · 24 December 2026 · Ongoing local research**

[Try the two readings](Demo/index.html) · [Main argument](Echo.md) · [Combined Lean proof](Echo.lean) · [Reproduce](Checks.md) · [Previous study](../R78/README.md) · [R78 follow-up](Memory/README.md)

Two meters test fresh signals. A tiny reference travels between them. The first notebook is locked away. Does knowing the first input tell you anything about the second answer?

**At the best balanced performance in the two-level model, it has to.** With equal responses, changing the first input's energy shifts the probability of a positive second sign by **7.65 percentage points**, with the second input held fixed. The same prediction can be tested without reading the reference on its way through.

| How the second reference is supplied | First signal at lower energy | First signal at higher energy | Difference |
|---|---:|---:|---:|
| Pass on the used reference | 53.83% | 46.17% | 7.65 points |
| Independently prepare its average state | 50.00% | 50.00% | 0 points |

These are model probabilities for the [explicit balanced device](bridge.py). The displayed difference uses the unrounded probabilities. Each meter separately passes the same tests in both rows when the first input label is hidden. Sorting the second results by that label reveals the difference. The proof also gives a conservative test away from the optimum.

The [intervention test](Echo.md#6-split-the-two-ways-the-past-can-matter) separates two effects. Erasing the phase leaves the 7.65-point trace intact. Replacing the reference by a fresh copy of its average state erases the trace while keeping the phase response. The two statistics can be controlled independently in this example.

## What connects the calculations

[R78](../R78/README.md) asked what changes when a path is copied before a phase comparison. Its [second reader](Memory/README.md) could recover a precisely bounded amount from the copy. That argument allowed the meter to make the last phase comparison perfectly. R79 accounts for a physical reference that lets it make that comparison. How the signal stores its phase determines what it costs to ask again.

| Question | Result and limit |
|---|---|
| Can two readers with a two-level reference exceed a common response of 0.30? | [The joint test](Echo.md) proves a ceiling of 0.29277 with the phase reader separated. An integrated measurement reaches 0.30619. It returns the required final effects without having to preserve the original routes. |
| Can a second observer infer the direction but miss the path? | [Isolated memory](Witness/README.md) finds distinct optimal errors for two to five reference levels. At six or more they coincide. Small-size direction limits require arbitrarily small nonzero changes. |
| What does spending the reference once leave for tomorrow? | [Two uses](Second/README.md) gives the exact tradeoff as a finite convex problem. For a two-level reference the best common phase visibility is $\sqrt3/4$. This is a different quantity from the common response of three tests. |
| Is matching the energy histogram enough to certify reuse? | [Return](Return/README.md) constructs an unchanged nine-level histogram with a rapidly fading phase response. For one finite simple ladder, no steady positive phase response survives arbitrary repetition under the stated conditions. |
| Can the entire sequence look right? | [Block measurements](Block/README.md) allow redesigned measurements and retained spent wires. At fixed small error the initial coherent width needed grows as the square root of the number of inputs. The [variance study](Block/Variance.md) treats a separate, ideal two-sided ladder. |
| Is an energy reference always spent? | [Equal-energy rails](Relational/README.md) permit a reusable orientation with a fixed real Hamiltonian. The example still needs an initialized clock, ready memory and specific gates. Its stored answer has a finite protection time. |

The central distinction is experimentally accessible. Check what a second apparatus can do with the returned system and what the result depends on. An energy count, a single calibrated measurement and a full sequence of outcomes answer different questions.

## How to challenge the result

1. **Hide the inputs.** Prepare independently randomized pairs. Estimate both meters' three responses using the labels after collection. Keep every launch. Test the isolated-reader limit before conditioning on the first input.
2. **Measure the returned energy on separate batches.** On the batches that continue through both meters, sort the second signs by the first energy. [The noisy implication](Echo.md) specifies the conditions that force a difference of at least 1.152 percentage points.
3. **Supply the same average state independently.** Keep both meters and the second input unchanged. Check for a residual difference in this reset control. A hidden message, a shared clock or an extra energy level would change the inference.
4. **Test an alternative encoding.** In the [equal-energy example](Relational/README.md) internal preparation and readout can share an unobserved orientation. Two independently prepared external probes distinguish a shared orientation from a fresh random one. Neither observation would identify a unique microscopic cause.

## What remains open

These studies take quantum composition, a spectrum, a conservation rule, preparation capabilities and the allowed information paths as inputs. They show the cost of making the observer part of the measured system under those assumptions. The results alone cannot choose which physical encoding nature supplies. In particular, a real static Hamiltonian for an engineered circuit still assumes its couplings and starting condition.

The next physical question is whether the same environment can prepare the inputs, establish a relative phase, allocate the memory cells, time the reading and protect its output, with no undeclared resource shared between the observers. A candidate law should account for those resources and their correlations together. A derivation of universal dynamics, matter content, gravity and the emergence of experience remains open. No laboratory measurements, priority judgment or theory-of-everything certification accompany this edition.

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
