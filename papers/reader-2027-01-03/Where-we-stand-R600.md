# Can a quantum record survive the act of writing it?

**Bounded Observer programme · R600 · Local research edition · 2 January 2027 UTC**

[Five-page paper](R600-paper/A-Room-for-a-Record.pdf) · [Interactive comparison](R600-room.html) · [Proofs in reading order](Draft-R600/README.md) · [Strict replay](R600-replay.txt) · [R599](Where-we-stand-R599.md)

Imagine recording a number by distributing weights around a floor. There are many ways to arrange the same total. The floor bends under each arrangement. How much could someone below learn about the total from the bending alone?

Replace the weights with a quantum register, and the floor with the material and gravitational fields around it. If the fields carry away information about which total was written, the register can lose the ability to interfere with a reference. The observer can still read a number while losing part of the quantum record.

## One question, two answers

We let the number of cells grow at fixed local resolution. We used the same 31 levels, the same positive averaging rule and the same test against an inaccessible reference. A single recovery must work across six possible gas histories without being told which one occurred.

| How we enlarge the room | What follows in the specified model |
|---|---|
| Keep the cross section fixed and increase the length | The longest waves eventually expose the total to the environment. The best possible loss tends to **95.14%** for the chosen reference weights. The scale in the bound is astronomical and the linear approximation itself deteriorates. |
| Grow all three dimensions together | Many arrangements can hide the same total. The best possible loss falls as **one over the number of cells**, up to constant factors. The useful starting size is unknown. |
| Grow two dimensions | The averaged field variance grows logarithmically. The best recovery rate remains open. |

The [main proof](Draft-R600/Room.md) keeps the long waves. The [decoder](Draft-R600/Coherent.md) combines two ways of changing the recorded total by one. The unwanted cubic responses have different sizes, so a weighted combination cancels their leading contribution. This still works when changing the order of two field displacements changes the phase.

**A failed assumption changed the calculation.** Cutting off high frequencies abruptly drove a material coefficient below zero between perfectly admissible cells. We kept the counterexample, switched to positive averaging, recalculated 250 harmonics for each history and recovered the narrow-room argument by pairing adjacent readings. The positive filter still acts across the room. A physical implementation would have to explain how.

## A test with three readings

In the [interactive comparison](R600-room.html), choose **Find the null**. At about 54.74° one leading signal disappears while two shifted waves survive. Now choose **Across** and change the gas. The shifted-to-original magnitude ratio takes six distinct limiting values, even if an unknown common gain multiplies every reading.

The [error calculation](Draft-R600/Ratio.md) gives a demanding target. At exact alignment, 0.1215% independent error per magnitude still separates the closest pair. At 0.1216% they can overlap. This is a prediction about the linear response at very long wavelengths. A single total cannot provide those three measurements.

The [sampling supplement](R600-reader/README.md) finds a specific false identification. If the reader ignores its own averaging, noiseless data from the gas labelled −⅓ pass the tolerance check for gas 0. Correcting the known transfer restores the label. Recovering all three coefficients in the presence of arbitrary in-band signals takes 498 of 500 row values in the best arrangement. The missing two must be opposite each other.

## Where this fits

- [Through R589](Where-we-stand-R589.md) we asked which journeys allow an instrument to discover the rule moving it. [R590](Where-we-stand-R590.md) showed how an extra free-fall crossing can expose what clock drift hides.
- [R591–R595](Where-we-stand-R595.md) put the clock inside a gravitating material. Writing the record contributes to the history it records.
- [R596–R599](Where-we-stand-R599.md) asked how much information the resulting fields carry away. R600 shows how the shape of the growing room can change the answer.

The paper assumes Einstein dynamics, the gas, the material law, a choice of fluctuations and a quadratic model for spatial effects. It also allows collective quantum control. In the expanding model, bringing enough of this particular record to one place takes at least a time proportional to volume. No physical decoder has been demonstrated.

**Next decisive calculation.** Propagate a tilted wave independently at finite wavelength. Bound the error in all three readings, including the first nonlinear terms. Separately determine whether those terms reveal the register total faster than the inverse-volume error can fall. That is where the present approximation could change the conclusion.

The main folder has six numerical transcripts and 43 supporting Lean declarations. The sampling supplement adds one transcript and three declarations. The programme still has to derive or justify its physical inputs and face independent experiment. This is a conditional result about a possible observer in a specified universe.
