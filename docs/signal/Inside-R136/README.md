[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R136/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Four moves from rest

**Daniel John Murray · Bounded Observer R136 · 25 December 2026 · Ongoing research**

[Interactive physics examples](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R136/index.html) · [Verification guide](Checks.md) · [Independent IDA timing test](Timing/README.md) · [Offline timing demonstration](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R136/Timing/index.html)

## Question

Can a laboratory inside the world infer the relation between energy and motion from a few reversible comparisons, without assigning a distance to velocities in advance?

The earlier R135 calculation took reciprocity of kinetic costs and one unit product of directional gains as inputs. Here we replace those inputs with tests on a body and on exchanged packets. There is a price. Each launch must impose the same affine change on a connected set of measured transfers. A calibrated frame label alone cannot do that physical work.

## Main result

A freely moving body has a stable internal branch and a minimum energy at rest. Take energy and signed momentum relative to this reference. Assume repeatable affine changes of the pair, with physical reflection and accessible inverse preparations on the tested states. Require a nonzero momentum launch at positive cost, a positive direct energy coefficient and the following measurements.

1. Start from rest. Make a reflected change then the original change. Repeat the test with two reflected changes followed by two original changes. Each sequence and its actual inverse launched from rest respect the same energy minimum.
2. Apply the first sequence to the two opposite launch states. The two endpoint energies agree and are above the endpoint obtained by applying it to rest.
3. Check a separate transfer carrying both energy and signed momentum. Its momentum per energy is unchanged by the independently calibrated **linear part** of the same change.

**Then**, in units set by that signal, the two directional gains multiply to one. For the original launch the kinetic cost $K$ and scaled momentum $P$ satisfy

$$
(M+K)^2-P^2=M^2,\qquad M>0 .
$$

Repeating the original change gives a final cost **greater than four times** the first. Without step 3 all three signs of the departure from four are possible. With multiple settings, each tested with the same signal, two more four-step comparisons per connection on a spanning tree suffice to give one $M$ for that body. Using inverse gains to read transfer differences then gives reciprocal relative costs. No limit over arbitrarily many repetitions is used.

Read [Shared.oneSignal](Shared/README.md) for the first implication. To connect to [Rest.twoSettings](Rest/README.md), change coordinates by $(E,p)\mapsto((E+p)/2,(E-p)/2)$. After step 3, $F$ has diagonal entries $T$ and off-diagonal entries $X$. In these coordinates the map has gains $T+X,T-X$ and shifts $(K+P)/2,(K-P)/2$. Both gains are positive since $T>0$ and $T^2-X^2=1$. Reflection exchanges the two coordinates. Energy is their sum, so the same endpoint inequalities and preimages transfer directly. The two Lean results use separate coordinates. This paragraph gives the change of variables in writing.

## What would invalidate the model?

| Test | What can go wrong | Where to check |
|---|---|---|
| Repeat the launch | An unmeasured internal state changes the next response. A fifth launch can differ despite perfect trials through four. | [Three laws and counterexamples](Shared/README.md) |
| Run the true inverse from rest | Nonnegative costs through three moves can hide a negative fourth unless zero energy identifies a unique label. | [Four costs and tolerances](Rest/README.md) |
| Close the apparatus | The controls can pay energy while silently altering the response. Even a charge-conserving finite unitary can run out of accessible states. | [Packet graph and finite machine](Packets/README.md) |
| Distinguish recoil | Two resonances reach the same internal level and give products 1 and 2 in the constructed model. An auxiliary line separates the endpoints. | [Finite quantum apparatus](Apparatus/README.md) |
| Calibrate the ray | Force and heat can agree even when energy per count changes. Published comparisons constrain pieces of the problem in different apparatus. | [Experiments and transcriptions](Data/README.md) |
| Combine local charts | Nine crossings jointly exclude a specified flat model in an exact example, while every four-corner comparison can fit on its own. | [Transport and curvature](Transport/README.md) |

These are tests of specified assumptions. A failure of calibration does not reveal a new law of nature. Passing the tests gives a familiar relativistic relation in one direction under identified conditions. It does not explain why the same operations are physically available everywhere, why a frequency tracks a transferred energy, which particles exist or what fixes gravitational dynamics. The absolute energy zero remains separate.

## Next decisive measurement

Determine one launch law on independently calibrated exchanges around a single body, accounting for the full apparatus. Withhold a second launch, the comparison on opposite inputs and the longer inverse sequence. Measure the final energy directly, with an independent recoil measurement and separate packet counts. A result obtained by converting speed to energy with the proposed law is circular. The published calibrations here do not perform this experiment.

Mathematically, the next gap is to derive the shared change of complete reactions from an interaction that a finite lab can actually perform, or find a competing dynamics that passes the full calibration yet fails the held-out measurement. In geometry, a flatness test cannot supply a gravitational source equation.

## A separate question about people

Could the time of a confirmation make it easier to leave an unfinished task? The [IDA proposal](Timing/README.md) compares a fixed rule with a shuffle of the same timing choices in similar visits. [Five primary sources](Timing/Evidence.md) motivate measuring subjective effort **before** the actual reminder, separately from checking behavior and later success. No human IDA timing outcomes are in this archive. No mental health intervention follows from the mechanics proof.
