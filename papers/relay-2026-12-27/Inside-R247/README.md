# Who paid for the light?

**Daniel John Murray · Bounded Observer · R247 · Research draft for independent review · 27 December 2026 UTC**

[Try the comparison offline](index.html) · [Read the main paper](Recoil.md) · [Reproduce the calculations](Checks.md)

Suppose a moving detector passes a slower wave. It emits one quantum of that wave and charges its battery. Afterwards, even the best measurement on the detector body can find very little difference. Where did the energy come from?

It came from the motion. The surprising part is how little memory can expose the loss.

## Start with a hundred steps

Imagine drawing a number uniformly from 1 to 100. Subtract one every time. Compare the original pile of numbers with the new one. The numbers 1 through 99 are just as frequent as before. Only the two ends have changed. Any yes-or-no question asked of a single number can change its probability by at most one percentage point.

Now remember whether your own starting number was odd or even. Compare it with the parity of the number you get back. The answer flips **every time**. The same motion has now left a perfectly readable record. This example uses a classical mixture, a readable step label and a single possible step down.

## What survives a physical model?

In a second example one site of a moving harmonic solid interacts with a chosen wave mode. A calculation bounding all 999,999 relative vibration modes gives the following results at the chosen duration.

| What can the observer compare? | Maximum change in probability over yes-or-no measurements |
|---|---:|
| Body alone, including vibrations | At most 1.202 percentage points |
| Body with one saved parity bit | At least 99.787 percentage points |

These bounds concern the same preparation and interaction. The measure is trace distance. The bit stores the starting momentum parity. Its use presumes access to that observable. The body spends at least 0.7483 units of kinetic energy on average. On success the wave receives 0.50 and the battery receives 0.25. This is a mathematical model with designed couplings and an externally timed interaction. The bounds use sums and analytical estimates. No million-body simulation or laboratory observation is claimed.

## Read in order

1. [Charge, recoil and restoration](Recoil.md) follows a full cycle. With exact conservation, restoring motion, controls and donors leaves no profit from a ground state. This observation alone permits several propagation speeds. A finite inequality then gives the sharp limit on hiding a payment in a specified class of experiments.
2. [What one bit buys](Tag.md) treats known kicks and unknown losses separately. For an ideal one-qubit phase comparison, two random delay settings suffice to flag any change between one and five times a specified cost with probability at least one half. For the displayed choice, a loss of six times that cost evades detection completely.
3. [The vibrating body](Crystal.md) derives the second example, bounds the discarded vibrations and accounts for the switch. It asks which accessible waves can drain the motion of a nearly unchanged probe.
4. [Physical evidence and open assumptions](Evidence.md) separates a published photon kinematics check from the proposed tests. The measurements needed to establish that stable material probes can approach every signal front remain an independent question.
5. [Verification guide](Checks.md) links the formal statements, numerical tests and their outputs. It distinguishes what Lean checks from what still needs analytical review.

The original [sign argument in R225](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R225) concerns a continuum model. Here we ask whether counting the resources of a finite moving observer could force the missing agreement between different signals. Conservation settles who pays. It leaves that agreement open.