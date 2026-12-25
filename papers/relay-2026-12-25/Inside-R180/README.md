# How much of a world can one clock reconstruct?

**Daniel John Murray · Bounded Observer · R180 · Ongoing research**

[Interactive comparison](index.html) · [Main result](Layer.md) · [Finite test](Trial.md) · [Proof scope and replay](Checks.md)

Imagine that the only thing you can do is change the momentum of a clock at one point and compare the two paths it could have taken. You have no ruler outside the apparatus. How much of its surroundings can that clock reveal?

In a model made of a point, wire, sheet, volume and possibly more layers, **one calibrated clock can count all the connected directions and recover every periodic length**. This requires ideal data, known rules of construction and a rest vacuum. In a broader class, cutting the ring opposite the clock can leave every reading unchanged. A bounded observer has to establish what its measurements can distinguish before interpreting them as a map of space.

## Three things to try

1. Open [the experiment](index.html) locally. The two examples agree from the constant through the ninth inverse power of a transformed clock reading. Advance one order and a fourth direction becomes visible. Neither the three nor the four here measures the dimension of our universe.
2. Change the length of a direction. **Every ordinary power coefficient stays fixed.** Information about the length survives in an exponentially small part of the full signal. This explains how a successful approximation can erase an entire physical question.
3. Read [the ring and wire construction](Layer.md). There the discrepancy is exactly zero, even with perfect measurements. More precision cannot cure a blind spot that comes from the location of the observer.

## Route through the papers

| Question | Result within the stated assumptions | Paper |
|---|---|---|
| Can a clock still move as arbitrarily fast waves are admitted? | The fixed diagonal coupling has a sharp weighted summability threshold. Escaping couplings may instead leave extra inertia. | [Limit](Limit.md) |
| Can extra energy evade that threshold? | In a particular three-dimensional cavity, preparing a bounded nonzero speed costs order $\Lambda^8$ as the frequency cutoff increases. Allowing arbitrarily high speeds changes the price. | [Cost](Cost.md) |
| Do common spatial waves break the pairing ambiguity in R179? | A nonzero shell separates the original pair. Other assignments still coincide. | [Shells](Shells.md) |
| What survives in the response? | With a family of calibrated loads, the static and weak dynamical curves identify all active diagonal modes and classify the limiting extra inertia. | [Readout](Readout.md) |
| Can two identical static calibrations be separated in finite time? | One illustrative pair admits an explicit register test with error below 0.6% on either side under ideal independent preparations. | [Trial](Trial.md) |
| Can a strictly local coupling survive? | A continuous non-atomic bulk obstructs the specified positive kinetic coupling. A material point joined by successive interfaces provides a local exception. | [Local](Local.md) |
| Can the observer read this contact? | One calibrated load and an ideal weak curve recover the weighted frequency distribution, the coupling and the point resolvent. | [Contact](Contact.md) |
| When do those data determine geometry? | Within the nested periodic family they determine the depth, restoring frequencies, spring strengths, speeds and lengths. | [Layer](Layer.md) |
| How many coefficients are needed? | Order $3D+1$ suffices in the impedance at depth $D$. The preceding order can fail. | [Series](Series.md) |
| How small is the remaining length signal? | A change in the third direction first appears at scale $s^{-8}e^{-Ts}$ for the shorter travel time $T$. | [Length](Length.md) |

## How the pieces fit

The diagonal oscillator model and the single mechanical contact are **different couplings**. The first couples separately to the squared momentum of each active normal mode. The second couples to the square of a linear combination and mixes modes. They share the same bounded quantum response calculation. The one-load result for the second uses the structure of a single contact. It cannot be transferred to an arbitrary diagonal environment.

The strongest geometric result assumes periodic product spaces, a mode gap, inherited wave speeds, positive springs and unit kinetic densities. It gives an inverse theorem inside a proposed dynamics. The next physical question is which parts of a geometry follow from several accessible local records when this architecture is removed. The calculations do not select a universal dynamics, the matter spectrum, a law of gravity or a unique interpretation of subjective experience.

[Lean source](LayerLaw.lean) · [Dependencies](LayerLaw-log.txt) · [Verification instructions](Checks.md) · [File hashes](SHA256SUMS.txt)
