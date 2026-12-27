# Do moving clocks agree?

**Daniel John Murray · The Bounded Observer · R266 · 27 December 2026 UTC**

[Interactive experiment](index.html) · [Three carriers](Three.md) · [Two moving clocks](Contact.md) · [Reproduction guide](Checks.md)

## The shortest way in

An observer compares clocks carried by different kinds of signal. What could make the readings agree? And how could the observer tell whether the detector simply discarded every disagreement?

R263 gave a law for where two freely propagating signals first meet. R265 asked when their quantum contents could be recovered without knowing when they arrived. That shared update could do nothing. Here a clock changes the motion of its carrier, and the motion changes the clock reading.

**First result.** In one specified family of two-state waves, a single transferable analytic perturbation, calibrated at rest, has just two possible absolute rate laws if the readings agree near rest across three different carriers, both directions and both bands. One is constant. The other is $\sqrt{1-v^2}$ with speed measured in links per tick. The common speed scale is present even when the individual group speeds have different ceilings. The clock agreement is an explicit testable premise.

**Second result.** The detector can make the clocks look perfectly correlated. At a selected limiting velocity pair with two fair readings, a detector that also records neighbours returns all four sign combinations equally often. A detector requiring the same site returns only the two equal-sign pairs. It keeps half the events and reports perfect agreement. This selection effect follows from parity. It does not require any communication between the clocks before contact.

## What each part settles

| Question | Answer in this model | Evidence |
|---|---|---|
| Does changing the ordinary scattering angle work? | It gives a different rate for different carrier speed limits. | [Beat](Beat.md) |
| Can a clock read the same scale as encounter counting? | Yes. A local amplitude for remaining at the current site gives the desired linear response. A finite control difference need not. | [Stay](Stay.md) |
| How little agreement is enough? | For range-one steps, rest, reversal and one nontrivial speed comparison between different carriers suffice. Error tolerances and a longer-range counterexample are included. | [Scale](Scale.md) |
| What if the clock mechanism can reach farther? | Transfer the same generator to three carriers. There is a finite test at known range. Two carriers can agree even at every speed and still give a different law. | [Three](Three.md) |
| What reaches an actual record in the model? | A weak two-clock first-contact limit determines all four outcomes. The answer depends on the accepted separations. | [Contact](Contact.md) |
| Does a matched phase response actually reach storage? | Yes in the weak-control limit with the stated regularity. Identical frequencies can still give opposite first-tick readings. | [Implementation](Implementation.md) |
| Where does the baseline come from? | The unperturbed joint velocity kernel and a finite reversible detector for that earlier walk. | [Meet](Meet.md) and [Archive](Archive.md) |

## A comparison a reader can repeat

At speed 0.5 the nonconstant selected clock reads about 86.60 ticks per 100 at rest. The alternative carried unchanged by the two slower species reads 82.27 on both. On the third it reads 83.25. The three-way check exposes a difference that inspecting either of the first two clocks in isolation could miss. [See the values](three.txt).

In a different comparison, launch from sites −96 and +96 with one active clock, coins 0.6 and 0.8, both directions initially right, $h_1=\pi/2,\ h_2=0$ and deadline 288. Counting adjacent meetings too gives 10.03% hits. Requiring the same site gives 1.48%. Both runs retain all survivors and allow later first hits. [See the finite checks](contact.txt).

## Where the argument ends

The waves already occupy a homogeneous line, use discrete ticks, two quantum directions and specified unitary steps. The arguments compare linear responses. They do not make the whole dynamics Lorentz invariant. The support of allowed velocities is still restricted. The detector theorem treats the explicit stay mechanism. The [implementation proof](Implementation.md) extends its limiting readout to matched signed derivatives under stated regularity assumptions. It does not extend the exact finite parity identity.

These results describe a candidate consistency requirement within a model. They provide no observation of new physical effects and do not establish that the observer assumptions force the model. The analytic proofs are on paper. [Lean](Record.lean) checks selected algebraic steps. The [reproduction guide](Checks.md) identifies each scope.
