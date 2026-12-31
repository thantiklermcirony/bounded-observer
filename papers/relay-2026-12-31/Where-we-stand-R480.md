# What can a record tell you when the clock is gone?

**Daniel John Murray · Bounded Observer · R480 · Local research draft · 31 December 2026**

[Try the two experiments](Draft-R480/Threshold.html) · [Read the paper](Draft-R480/Main.md) · [Check the proofs](Draft-R480/README.md) · [Whole review set](R452-R480.md)

Imagine two arrows, one on a measuring instrument and one on the object. Both are hidden. You can tell whether they agree. Flip both together and the reading stays the same. Give the instrument a known direction and you can read the direction of the object.

That is the simplest version of [an exact result](Draft-R480/Invariant.md) in our quantum model. A probe and a source interact while a carrier moves between two places. Nobody tells you how long they have been moving or even how the reading time was picked. A measurement of the whole device keeps two coordinates of each preparation and the product of the two missing coordinates, when the preparations are independent. The hidden arrows represent those last two coordinates.

We can also exhibit a finite distribution of reading times that erases everything else. Under that distribution, a reader who keeps the whole device cannot recover either missing sign from the pair of unknown preparations, however many identical trials are available. A calibrated instrument changes the answer. A known nonzero value on its missing axis gives the reader the missing coordinate of the source by division. A nearly zero value makes the estimate sensitive to small errors.

## A second surprise

Imagine a machine that makes the same unknown quantum state again and again. We now know the rule used to pick the reading time. The machine has two displays. We read only whether they agree, changing the probe preparation between batches. Each fresh trial has an independently chosen age, equally likely from tick zero up to a known limit.

* With **five** possible ages, three such averages already contain enough information to identify the entire source preparation. Estimating them accurately may require many trials.
* With **thirteen** possible ages and a known pure probe spin, a different reader holding one copy and every output can still sometimes return the original state exactly and know it succeeded. For one specified launch the best chance is about **9.94%**.
* At **fourteen**, that chance falls to zero for every known pure spin in this sector. The three averages still identify the preparation. With a full-rank mixed spin and no access to its preparation record, the corresponding recovery limit was already **six**.

[The dimension argument](Draft-R480/Dimension.md) explains where the recovery limit comes from. Each additional possible history gives the decoder another condition to meet. At fourteen in this device, every solution that would keep an arbitrary unknown qubit intact has vanished. A little allowed error or a clock record could change the answer.

Why care? We can know how to make another copy of a preparation and still be unable to give an outside partner back the original correlations. The difference matters when we ask what an observer has actually preserved.

## What is established

The numbers apply to one finite quantum model. We specified its motion and used the rules of quantum mechanics. [The record](R480-replay.txt) separates calculations and Lean checks from the written arguments. Nothing here establishes the dynamics of our universe or the nature of subjective experience.

The next test puts a small clock inside the apparatus. Can it help more if it stays quantum until the final operation than if someone reads it first?
