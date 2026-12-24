# R91 · What can a clock learn about its own limits?

Daniel John Murray · Bounded Observer programme · 24 December 2026 · Working research

**[Try the experiment](Demo/index.html)** · [Four-setting theorem](Delays/README.md) · [A frame from probabilities](Frame/README.md) · [Reproduce](Checks.md) · [R90](../R90/README.md)

A clock can arrive at exactly the right place and still leave the wrong record. How could an observer inside the apparatus find out? We use the clock in two ways. We test a memory by changing when we send the clock through it. Then we ask which changes of the observer's calibration would give the same answer before and after a complete trip.

## Four settings, however many positions

Suppose the clock is the fastest perfect path clock of [R89](../R89/Clock/README.md). It takes time $T$ to go from one end to the other. Choose a starting position at random and wait for **0%, 20%, 50% or 70%** of $T$, equally often in probability. Hand the resulting state to the memory. Once the output is secure, reveal the chosen delay and ask which starting position was supplied.

These four delays together give the best possible sensitivity to a hidden quantum fault for this family of tests, measured by the spectral gap in [the paper](Delays/README.md). Three can never attain it for a clock with four or more positions, even with unequal probabilities. A single trial uses just one setting. Each position needs to be accessible. One cannot obtain the result by repeatedly watching a single launch.

For a specific failure of the 17-position clock, opposite phase states become indistinguishable. The earlier return probability changes by at most **0.931 parts per billion**. A matched readout of the new four-delay test gives **6.609% wrong answers**. The [interactive example](Demo/index.html) lets you move the failure across the spectrum. These statistics are calculated for different observables. No experiment has yet established them in a device.

| Question | Result within the model | What it costs |
|---|---|---|
| Can we drop the old assumption of perfect energy labels? | [Yes. Average guessing errors bound worst-case recovery even for entangled inputs.](Certificate/README.md) | Known input space, one fixed channel, isolated challenges. |
| How many independent uses at 17 positions? | [At least 4,038 for any tester with certain ideal pass. 10,183 suffice with zero errors.](Certificate/results.txt) | 1% recovery target and 5% false acceptance, calibrated preparations. |
| Can we relax trust in the inputs? | [With a dimension cap, crossed readings constrain the actual preparations. A 33-dimensional source can fake the ideal 17-label tables with classical storage.](Calibration/README.md) | Independent controls over which preparation and readout are requested. |
| Where is the phase reference? | [Seventeen independent reference levels leave at least 16.17% average error on energy and phase labels. Seventeen correlated levels can achieve zero.](Reference/README.md) | Two different preparation models, each with control inside a fixed total-energy sector. |
| What if storage is perfect and the reference is finite? | [The least total fresh level count in one threshold design uses 16,125 trials, 2,311 levels each and allows one error.](Design/README.md) | Uniform energy and Fourier challenges, 95% ideal acceptance as well as the above error targets. |
| What if trials influence each other? | [A hidden retained pair gives a different guarantee against joint attacks.](Inside/README.md) | Secure handoff and a trusted joint apparatus. The result is about a pair in hand. |

## The same arrival gives a second result

A choice of ordinary coordinates can be useful long after one learns its limits. In this model the distinction is particularly concrete. **How much did a change cost?** and **Did every probe respond with the same sign relative to a tick?** are different questions put to the same apparatus.

1. [Control](Control/README.md) shows how free delays and one reversible sign generate real rotations. If one further reversible operation lets opposite relative energies be distinguished, every projective unitary becomes reachable. The experiment can verify storage without establishing that stronger control.
2. [Frame](Frame/README.md) keeps the changes that commute with the completed trip. Ask for a single common tick, interchangeable remaining directions and a joint effect on a return probability. Two implementations survive out of all finite sizes considered. Both give **one reference and three independent directions**. A five-mode alternative has the right count but fails the joint test.
3. The same measurements define an order through $t\ge|\mathbf x|$. Its normalized positive sheet is hyperbolic. The corresponding positive cost is proportional to $a t^2+b|\mathbf x|^2$. In the specified rate units $a/b=1$ for four real modes and $1/3$ for three projective complex modes. [Composition](Composition/README.md) and [Frame §4](Frame/README.md) explain exactly which extra assumptions fix that cost.
4. [Gravity](Gravity/README.md) tests a separate premise. Two kinds of matter can carry perfect clocks individually and lose a phase when they exchange a tick. Perfect recovery on ten matched stresses plus conservation on eleven profiles restricts an assumed local linear source to a common multiple of total stress. The multiplier, even whether it is nonzero, is left open.

### A failed shortcut that matters

The order cone here belongs to a probability comparison. If an expanding universe were directly identified with the cone of **one full-rank free material frame** obeying the specified field equations, its own equation forces a locally static geometry. Both surviving price ratios fail this shortcut. A field supplying a physical clock would need a derived relation between its response and the trajectories of signals in that field. [The failure is calculated explicitly.](Frame/README.md)

The [older clock result](../R90/README.md) and these calculations start inside finite-dimensional quantum dynamics. The common tick, isotropy, the composition rules and the gravitational hypotheses are visible inputs. The results give no selection of the actual particles, forces, cosmological evolution, life or subjective experience. Lean covers selected steps. [See the proof boundary and verification guide.](Checks.md)

## A decisive next question

Can a material observer measure the cone of **propagating disturbances** using exchanged records, without identifying that cone with the internal order of its own controls? Derive both from one energy law and compare them in an expanding solution. A direct equality that freezes the expansion must remain a failed test. A new physical coupling or a second free clock introduced just to make the rates agree would have to be independently justified.

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
