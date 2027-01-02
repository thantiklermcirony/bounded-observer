# What R574 adds to the Bounded Observer programme

**Daniel John Murray · 2 January 2027 · Working paper**

[Five ticks](Draft-R574/paper/Five-Ticks.pdf) · [Study guide](Draft-R574/README.md) · [Replay](R574-replay.txt)

## Can the clock itself discriminate between laws?

R573 used comparisons on two networks. In R574 the observer stands at one location and watches a return light. Under detailed balance the probabilities of consecutive misses have a special form. Certain averages of those probabilities must be nonnegative. A two-qubit monitor violates the restriction even when every stationary record is as probable as its reverse.

The strongest distinction is about missing information. With weak retained coherence a reversible three-state walk can reproduce every four-tick record exactly. On the fifth tick the closest walk misses by a calculable amount. A separate measurement of the stationary click rate reduces the worst-case requirement to four ticks. Starting at equilibrium without a trigger also gives a five-tick test. These results concern exact distributions. See [the sharp bound](Draft-R574/Sharp.md) and [the proposed experiment](Draft-R574/Run.md).

## What can still imitate it?

Allow irreversible hidden transitions. At perfect coherence the exact classical state costs for one to five ticks are 1, 2, 3, 3 and 4. Eight ticks cost six states. Every finite horizon admits a classical imitation. At indefinitely many horizons the exact cost is the number of ticks minus two. No fixed finite hidden Markov machine copies the entire ideal law. The [proof and prior work](Draft-R574/Memory.md) distinguish realization theory from the finite measurement test.

## What still has to be supplied?

The detector, channel, time step and comparison class are explicit inputs. The [network experiment](Draft-R574/Mesh.md) also uses an assumed geometry and calibrated gain. It shows how repeated excursions reconstruct a scale response in that model. It cannot select the geometry, derive the instrument from boundedness, or decide which dynamics nature uses.

[22 Lean statements](Draft-R574/Returns.lean) check parts of the algebra. The larger arguments include written mathematics and numerical checks. The circuits have been simulated. Hardware validation and independent scientific review remain open.
