# A limit that more data cannot fix

**Daniel John Murray · Bounded Observer R520 · 31 December 2026 · Local research edition**

[Interactive calculator](R520-threshold.html) · [Four-button demonstration](R520-four.md) · [Main paper](Draft-R520/README.md) · [Proof status](Draft-R520/Kernels.md)

Imagine testing a radio with two buttons, A and B. One version always loses a signal from one of the buttons. Which one it loses can change. The other version carries both signals weakly. You want to tell the difference.

Here is the catch. With the right hidden settings, the two radios give exactly the same probabilities for **every sequence of three presses**. You could test three presses a million times and still have no evidence either way if the settings reset between attempts.

Press A twice and B twice before the next reset. In one model, at least one pair always agrees. In the other, both pairs sometimes disagree. That fourth reading tells you something no collection of the shorter records could tell you. [Try the model](R520-four.md) with the [simulator](R520-demo.py). The example is deliberately constructed so that the calculation can be checked.

## What changed

R518 gave a four-level space from particular record comparisons under explicit device laws. R519 found conditions under which two clock operations select a division into an active part and a protected part. But whose protected part, and for how long? R520 puts a cost on identifying what survives a transfer.

Suppose an observer needs to check $k$ independent distinctions. A link has at most $m$ hidden ways of behaving. One setting acts on fresh inputs for a block of uses and can change independently between blocks. How many uses must the observer be able to group together to distinguish a link that always loses a direction from one that always carries all of them?

$$
\text{Worst-case uses in one setting}=\min(2k,2m-1).
$$

| Distinctions to track | One fixed setting | Up to two | Up to three | No setting cap |
|---|---:|---:|---:|---:|
| One | 1 | 2 | 2 | 2 |
| Two | 1 | 3 | 4 | 4 |
| Three, as for a qubit | 1 | 3 | 5 | 6 |
| Fifteen, as for two qubits | 1 | 3 | 5 | 30 |

The access assumptions matter. The observer can make calibrated signed comparisons. A hidden setting supplies the same linear map on each use inside the block. It does not adapt to the chosen inputs. The two promises exclude intermediate mixtures. With a guarantee about orientation, the threshold can drop. [The full result](Draft-R520/Settings.md) explains what happens if the two alternatives have different numbers of settings.

This number tells us when the predictions can first differ. It does not say how many observations are needed to see that difference reliably. In one specially matched [qubit example](Draft-R520/Power.md), even the best allowed test needs 148,904 independent blocks with six slots to reach 5% error. The simpler four-button example needs only 47 four-use blocks for its stated rule. They are different instruments and hypotheses.

## The clock question moved as well

In a finite complex system with the same positive trace-preserving operation repeated three times, a sufficiently good average return forces that operation close to a unitary motion whose third power is identity. The worst error shrinks as the square root of the return deficit. [The general argument](Draft-R520/Return.md) uses positivity and [an orientation test](Draft-R520/Sign.md). [The sharper channel theorem](Draft-R520/Kraus.md) covers an untouched quantum reference in four levels. [The two-clock calculation](Draft-R520/Pair.md) puts a bound on how much the inferred protected part can shift even when none of the measured returns is perfect.

This closes a mathematical gap in R519 under the stated model. It leaves a physical one. If different operations are secretly being performed on the three steps, two reflections and an idle step can mimic a perfect return.

## What I would pursue next

The strongest result here is a precise boundary between two kinds of ignorance. Sometimes an observer lacks enough trials. Sometimes the observer has discarded the very relationship needed to answer the question. In the second case collecting more of the same data can never work.

The next question is whether an observer can establish, **from inside the experiment**, how long the apparatus behaves as one repeatable system. That requires accounting for memory in the instrument, memory in the observer, and a physical means of separating trials. A productive test would hold all short records fixed while allowing two explanations of their origin, a stable hidden setting or a device that remembers previous inputs. Find a bounded intervention that distinguishes them, or prove why no such intervention exists under the specified access.

This is a conditional result about the requirements of reliable observation. The same obstruction already occurs in a classical instrument. It therefore cannot by itself select quantum physics, dimensions of space or the laws operating in our universe. The project still owes an account of why the necessary controls exist, how they persist and what physical dynamics they constrain. No physical observations or independent peer review are claimed.
