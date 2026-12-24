# How much of a collision law can one bit reveal?

**Daniel John Murray · Bounded Observer programme · R82 · 24 December 2026 · Working research**

[Try the experiment](Demo/index.html) · [Combined theorem](Synthesis/README.md) · [Lean](Synthesis/Synthesis.lean) · [Two physical readouts](Meter/README.md) · [Verification](Checks.md) · [R81](../R81/README.md)

Imagine two machines that agree every time you send them a pair of opposite labels and ask whether they exchanged. One machine exchanges quantum amplitudes. The other randomly swaps the labels. Give each machine **three** particles. Vary which pair starts together and which collision comes first. Keep just one bit from each run, whether the outer two leave in the antisymmetric state called a singlet.

At the worked setting the coherent rule predicts **25.00%**. Independent random swaps predict **44.17%**. The isolated exchange rates are identical. Two further pairs of particles can each pick up part of the difference using the same collision rule.

| Expected frequency of a yes | Coherent exchange | Independent random swaps |
|---|---:|---:|
| Adjacent exchange in pair tests | 30.77% | 30.77% |
| Outer exchange in pair tests | 10.00% | 10.00% |
| Outer singlet after three collisions | 25.00% | 44.17% |
| Each passive detector pair in place of direct measurement | 25.00% | 28.79% |
| Both detector pairs together | 6.25% | 8.14% |

These are predictions from explicit mathematical models. No particle data were collected. The statistic requires repeated launches. The one bit is the output alphabet per launch.

## The reverse question

Could the records tell an observer which dynamics produced them? In one specified class the answer is exact. Start with a sector-preserving two-state quantum channel at each encounter. Allow decoherence and an unknown continuous exchange curve. Assume independent collisions, a positive calibrated detector gain and the preparation and sampling rules in [the theorem](Synthesis/README.md). At unequal speeds correct the one-quarter target with an independently calibrated term.

**The expected record reaches that baseline at every pair of rapidity gaps if and only if the channel is a coherent partial swap whose signed argument is proportional to the rapidity gap.** Its common sign and scale remain free. The reason is a sum of nonnegative errors. Loss of coherence cannot be hidden by retuning the exchange probabilities within this class.

For relative speed $r$, let $`u=\mathrm{artanh}\,r`$ in light-speed units. Then the selected exchange probability is

$$
p(r)=\frac{1}{1+c^2\mathrm{artanh}^2 r},\qquad c>0.
$$

Thus the square root of the odds against exchange adds for successive, same-direction rapidity gaps. The familiar bounded composition $(r+s)/(1+rs)$ enters through the assumed collinear relativity of the incoming modes. Directly adding speeds would give the wrong gaps. Euclidean geometry as a whole is not on trial.

A specified particle–antiparticle crossing law further yields $c=1/\pi$ and fixes the sign in its rapidity convention. The resulting matrix is known in integrable physics, for example [Nakayashiki and Takeyama §2.1](https://arxiv.org/pdf/math-ph/0105040#page=2) and [Bombardelli Eq. 8.66](https://arxiv.org/pdf/1606.02949#page=41). Repeated partial swaps with a reservoir also have a [published precedent](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.65.042105). The question pursued here is which small set of internal records characterizes this structure, and where the inference fails. No claim of research priority is made.

## Reading order

1. [The quarter test](Null/README.md) explains equal gaps, the incoherent alternative and a shared-coin counterexample.
2. [The full matrix](Bridge/README.md) shows why one pair comparison can bound errors on all eight internal amplitudes. A false root can fool one setting.
3. [Unequal gaps and finite beams](Mirror/README.md) gives the calibrated correction. The average excess controls the squared operator error. A particular log-periodic law passes every doubling test.
4. [The combined inference](Synthesis/README.md) states the assumptions and proves the equivalence. It includes a trial design and its limitations.
5. [Seven crossing lines](Meter/README.md) uses one rule at every encounter, with two disjoint records. There is a second readout using two local laboratories.
6. [The symmetry challenge](Rival/README.md) gives four rules passing the equal-gap test. On fresh runs a different pair comparison gives 85%, 65% or 45% and separates the target from those rivals.
7. [The packet challenge](Packet/README.md) shows which spin signal survives unknown three-particle correlations and how a three-body modification can be detected.
8. [The timing challenge](Cross/README.md) fixes a scale conditionally, then constructs different common delays that agree on the full complex matrices at any finite list of energies.

## What changed since R77

The [public R77 review](https://github.com/thantiklermcirony/bounded-observer/tree/1a65fbeeaf63a7fe9b24a539c30ec841cf6381fd/papers/measure-2026-12-24) leads into local [R78](../R78/README.md), [R79](../R79/README.md), [R80](../R80/README.md) and [R81](../R81/README.md). R81 priced the memory, reset and timing of a supplied measurement process. R82 asks how much of an interaction is recoverable from the records and makes that same interaction transfer the signal to its probes.

The two constructions still have different physical starting points. A complete apparatus would need a source, a clock, storage, local readout and repeated reset realized within the same dynamics. Sharp trajectory scheduling and the finite packet bounds address separate parts of that problem. No deduction here forces the universe to have two-state carriers, one spatial dimension, independent collisions, a given mass spectrum or the saturation property. These limits matter to any proposed unification.

**The most informative next test** is to recover the singlet calibration and a persistent writable record with a supplied energy budget using only the proposed interactions. Require one model to predict the pair curve, the unequal-gap reading, the return control and the time-resolved signal on held-out settings. A simulation programmed with the desired matrix is useful for checking the protocol. Independent physical data would test the model.

[Reproduce all eight new studies](Checks.md). The machine-checked theorem begins at the scalar probability formula. Matrix calculations, finite schedules and analytic arguments have their own evidence trails.

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
