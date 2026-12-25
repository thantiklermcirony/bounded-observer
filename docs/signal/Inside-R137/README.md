[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R137/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Seven states, five reactions and a law of motion

**Daniel John Murray · Bounded Observer R137 · 25 December 2026 · Research draft**

[Interactive results](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R137/index.html) · [Reproduce the work](Checks.md) · [Classification](Rank/README.md) · [Mechanics](Law/README.md) · [Transport](Flight/README.md) · [Evidence](Evidence/README.md)

## Abstract

Which features of motion can be inferred without assigning speeds or masses to states? We classify a finite set of reversible binary reactions. With positive energy, distinguishable additive profiles, a specified reflection symmetry and enough allowed reactions, two local patterns survive. Both have exactly two independent additive readings. Connecting these patterns forces a reciprocal change of scale, the same normalized cost for two readers exchanging roles and a hyperbolic energy law on the sampled states. The assumptions concern the reaction list and which records can be compared. No physical realization of that whole list is known here.

Two finite unitary machines then show what the list leaves open. They give identical reactions, conserved charges and outcome probabilities, yet the energy travels at different speeds. An additional comparison of average energy transport is equivalent to conservation of its current on every allowed microscopic transition under a complete unitary description. The physical connection to clocks and spatial motion still needs independent evidence.

## 1. Replace an assumption by a small experiment

R136 required the same affine transformation on a collection of independently measured energy and momentum differences. Here we ask what would force that transformation. Start by recording only which labels can split into which pairs and recombine without further participants. A conserved scalar must assign a parent the sum of its daughter values.

Take a roster with four labels that only appear as daughters and three that can split. All seven occur. Require distinct daughters in every row, at least five distinct rows, a positive additive reading and the ability to distinguish every pair of states by some additive reading. Reflection swaps the four daughter-only states in pairs and exchanges two of the parents. These are substantive assumptions. They do not follow from an observer having finite memory.

One possibility looks like this.

~~~text
A ↔ x + y         C ↔ z + w

           ↗ A + x
      B    ↔ z + y
           ↘ C + w
~~~

Equating the three readings of $B$ gives $z=2x$ and $y=2w$. This works for every conserved scalar. The other possible roster gives the same changes between $A$ and $C$, with the central reading halved. See the [full argument and exhaustive search](Rank/README.md). Hidden participants or labels distinguishable only through something other than additive records can evade the result.

## 2. What a reader inside the network can infer

A reader at station zero assigns equal positive energy to its two daughter labels. Put one station after another by matching both daughter identities and the outer parent on each overlap. Continue in the same orientation. The two energy portions at station $n$ are multiplied by $2^n$ and $2^{-n}$. A second signed comparison is normalized to agree with the first portion and reverse the sign of the other at the initial station. Write $M$ for the total initial energy. Then

$$
E_n=\frac M2(2^n+2^{-n}),\qquad P_n=\frac M2(2^n-2^{-n}),\qquad E_n^2-P_n^2=M^2.
$$

The minimum of the energy, the linear response on the pair, and the relative energy ratios now come from the reactions. If another observer balances a different station, the two observers obtain equal relative energies on exchanging roles, even if their units differ. Two steps cost $9/2$ times one step above rest. This exceeds the squared-distance triangle ceiling of 4. The [proof and interpretation](Law/README.md) state exactly what is ruled out.

The ordinary relativistic law gives the same ratios at this boost spacing. Establishing a new physical law would require additional evidence. The experimental challenge is to infer these numbers from the reaction topology and verify them with **separately measured transfers**, including the sources, reference, recoil and controls. No fit to a velocity curve is needed for the arithmetic. Which physical system could support these rows without an unrecorded exchange is still an open question.

## 3. A way to tell agreement on paper from motion in space

Assign the two basic signals opposite measured velocities. Observe a collision at one location. For each possible input, compare the subsequent mean position weighted by energy with the position the input would have reached if allowed to stream freely. Under a complete finite unitary block, agreement of these means for **each input** makes energy current another conserved additive reading. The same reaction equations then force $v=cP/E$. This is an extra physical requirement with an explicit failure case, given in [The same reactions can move at different speeds](Flight/README.md).

Identifying these labels with the generators of quantum phase is yet another condition. Only with that condition does a coherent pair of centre levels give the relativistic clock factor along its shared motion. An actual measurement must retain a usable reference through the comparison.

## 4. Four independent stress tests

| Question | Finding | Study |
|---|---|---|
| Can a bounded apparatus approach very small changes? | A second pattern gives steps arbitrarily close to rest with bounded intermediate energy, assuming unlimited repeats. Exact integer resolution can become very costly. | [Energy and precision](Extension/README.md) |
| Do several directions necessarily share a geometry? | With a specified off-axis response and arbitrarily fine control a common quadratic law follows. A coarse menu can hide an inconsistent geometry at every sequence length. | [Several directions](Directions/README.md) |
| Can a different local quantum mechanism realize the same law? | In a 24-site example two exchanges select the hyperbola. Two further conversions obstruct that interpretation of the currents. | [Failed model](Local/README.md) |
| What does an actual beam establish? | A calcium-ion comparison challenges one classical combination under stated assumptions. The mechanical correction alone is smaller than the divider uncertainty. The experiment does not realize this roster. | [Published data](Evidence/README.md) |

## 5. The remaining inference

A shared set of reactions can force a shared calculation. The next question is whether one microscopic dynamics makes those reactions, the measured currents and the phase clocks compatible in the same finite apparatus. Test the generators of physical time and displacement against the additive records, including the device implementing the transformation. A rule that conserves a quantity labelled energy while an external clock chooses its updates has not answered that question. Particle selection, gravity and the wider observer programme remain open.
