# The reading the observer was missing

**Daniel John Murray · Bounded Observer R518 · 31 December 2026 · Local research edition**

[Interactive example](R518-reference.html) · [Main paper](Draft-R518/README.md) · [Proof ledger](Draft-R518/Kernels.md) · [Verification log](R518-replay.txt)

A clock has three marks. It visits them in order and returns to its starting mark every third step. Two laboratories agree on every reading they have taken in that plane. One laboratory's operation also flips a direction outside the plane. Give each laboratory a record pointing that way. Three steps later one has brought it home and the other has sent it to the opposite extreme.

**What changed in this study is that we can say how much the second laboratory must disturb something else to get away with this.** In the calibrated model a reference tested in three directions detects the difference. If it survives perfectly, every state of this qubit must return after three steps. Even a state the investigators never used to set their clock.

## A measurable price for the hidden error

Let $p$ be the average chance of spoiling the reference sign when testing its three directions equally. In the exact clock model the largest possible third-step error, measured as the greatest change in probability of a binary test, is
$$
\frac{1-(1-6p)^3}{2}\qquad(0\le p\le1/3).
$$
The extremal family flips both partners together with probability $3p$ and applies the intended turn. These are examples in the larger class of positive maps on the pair. A simultaneous transpose need not remain positive if a still larger system is attached. The numbers are calculated bounds, with no hardware data.

| Mean reference error | Maximum return error | Return of the three original marks |
|---:|---:|---:|
| 0% | 0% | Exact |
| 1% | 8.4708% | Exact |
| 5% | 32.85% | Exact |
| 10% | 46.8% | Exact |
| One third | 100% | Exact |

[The proof](Draft-R518/Clock.md) gives a bound also when the three original marks are imperfect. The error constants there are conservative. The interactive example displays the chance of joint transposition on its slider. Divide by three to get the first column of this table.

## What has been derived, and at what cost?

| Starting point | Consequence | Where it can fail |
|---|---|---|
| Four stable preparations, finite comparison laws and eleven exact means | [A complex four-level algebra](Draft-R518/Four.md). A real rival agrees on the pairs and fails the three-input test. | Changing classical labels can reproduce all eleven averages. A repeated comparison can expose that rival. |
| A choice of how to split that system into a reference and a partner | [A sharp reference inequality](Draft-R518/Protect.md). Zero loss forces any positive joint step in this model to be the identity on the reference times an ordinary quantum channel on the partner. | Preserving just two reference axes permits a mirror. The four preparations do not choose the split. |
| The R517 period in one plane and a preserved reference | [The period covers the whole qubit](Draft-R518/Clock.md). | Fresh independent copies, an unchanging step and control of unobserved memory are physical assumptions. |
| A separate comparison argument using calibrated records | [The mirror score](Draft-R518/Mirror.md) is at least 13/24 in plus probability. [The direct Lean statement](Draft-R518/Bridge.lean) has no matrix assumption. | Changing a setting through a side channel, using different operations or losing joint records breaks the inference. |

These are conditional mathematical results. The state-space reconstruction and the general reference and clock theorems are written proofs with formal support. The entire chain has yet to be checked in Lean. The [proposed trials](Draft-R518/Trial.md) and numerical replays are distinct from experimental confirmation. Ordinary quantum mechanics obeys these bounds too.

## What matters for the wider programme

A common reading can support a prediction about something the investigator never directly measured. That is progress on the question of how partial records become a shared science. The observer has to discover which relationships persist under intervention. Agreement before the intervention can conceal disagreement afterwards.

The next physical question is why a particular pair of systems keeps functioning as separate partners across many operations. A four-level space admits many decompositions. If the programme silently chooses one, it has supplied some of the structure it set out to explain. The next test should search for compatible choices across operations and ask whether the full set of undisturbed observables selects a unique split, up to independent changes of labels. A degenerate family of actions is an immediate rival.

There is still no derivation of a unique physical step, the matter content and scales of our universe, spacetime and gravitational dynamics from these records alone, the emergence of living observers or subjective experience. The model proves no physical need for an observer to be conscious. This is a narrower but checkable statement about which physical actions could preserve a common account of what happened.
