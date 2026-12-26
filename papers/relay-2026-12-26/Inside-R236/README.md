# A detector inside its universe

**Daniel John Murray · The Bounded Observer · R236 · 26 December 2026 UTC · Ongoing research**

[Interactive experiment](index.html) · [Main theorem](Record.md) · [Necessary cost](Cost.md) · [Checks and limitations](Checks.md)

Imagine a wave of gravitational distortion and a wave made of matter. They carry the same initial excitation energy in a simplified universe. The initial rates of expansion along the long direction agree. A detector can tell them apart by responding directly to the material wave. Its own energy and the force it exerts also change the world it observes.

**Can it remember which wave it saw while leaving the remaining system almost as it would have been without that sensitive coupling?**

Yes, in the reduced quantum model constructed here. The result depends on how the observer is made and how accurately its internal state can be controlled.

## The main result in three steps

1. Put the matter, geometry and detector into the same equations. Quantize a symmetric sector that retains a shape wave, the material wave, the expansion of space and the detector. Give the two detector alternatives the same baseline energy. Only one reacts to the material wave.
2. The interaction leaves a relative phase. In the limit it is zero for the gravitational input and half a turn for the material input. A measurement of that phase reads one bit. For either known input the rest of the system approaches its own evolution with sensitivity switched off. This comparison counts the detector's baseline gravity in both histories.
3. At fixed coupling strength and bounded mean energy per reference volume, doubling the wave number requires at least four times the reference action on the lower-bound curve. The detector here realizes the same quadratic scaling. It also needs a collective phase prepared to rapidly increasing precision.

The [upper estimate](Record.md) and [lower estimate](Cost.md) match in their power of the wave number for this access model. It matters that the only new channel is a bounded coupling to the squared material amplitude. A velocity sensor, direct geometric measurement or different field coupling changes the question. The common motion of the two waves was engineered by matching two hyperbolic spaces of field values.

## What was calculated

[Direct numerical propagation](propagate.txt) of the nonlinear material mode gives the following errors with the final area clock set to 2. The larger error is the worse of the two pure inputs. These are simulations.

| Wave number | Reference action in units of $\hbar$ | Larger error |
|---:|---:|---:|
| 16 | 256 | 31.77% |
| 32 | 1,024 | 22.02% |
| 64 | 4,096 | 13.16% |
| 128 | 16,384 | 7.19% |

A separate large-scale proof bounds the wrong-bit probability by $2809/(4N)$ for full visibility. At $N=2^{20}$ it is below **0.067%**, for a system using $2^{40}$ action units. Ignoring the detector result, the change in any one remaining-system outcome probability is below **2.6 percentage points** relative to the same input with sensitivity off. Both guarantees improve with more resources. This is an analytical example, outside the numerical grid above. No apparatus realizing it has been built.

## Reading order

| Read | What it contributes |
|---|---|
| [1 · The exact classical solution](Exchange.md) | The detector changes the matter equation and the volume. Robust classical detection at fixed preparation width forces a residual effect for the specified designs. |
| [2 · The remaining geometric degree of freedom](Reduction.md) | An exactly fixed area momentum gives no absolute size measurement. A packet gives usable concentration bounds. One choice of volume readout has a divergent mean even for concentrated logarithmic size. |
| [3 · The phase record](Record.md) | Full nonlinear comparison in the reduced quantum theory with a gravitational momentum packet. Proof of accuracy, small disturbance and geometric concentration. |
| [4 · The cost](Cost.md) | A lower bound valid beyond the example, including common controls respecting the access assumptions. |
| [5 · Reading the time internally](Latch.md) | A third rotor marks whether a single sample is late enough. Some runs must be discarded. The timing hand does not provide the finer angular reference used to read the detector. |
| [6 · A separate exact return mechanism](Return.md) | Controlled oscillators can leave a parity record and return a common terminal geometric response. Intermediate histories can differ. The wave number is fixed and the control assumptions are different. |
| [7 · Verification](Checks.md) | Reproduce the five calculation transcripts and 20 supporting Lean declarations. Earlier failed numerical resolutions are documented. |

## What this leaves open

The written proofs are conditional and require review. We took Einstein's equations, a compact symmetric universe, a chosen material field and quantum mechanics as inputs. This chapter tests whether they can support the observer's record together. It does not derive them from boundedness. The analytical quantum results apply after reducing the symmetry. They leave out general spatial disturbances and an actual network able to prepare, synchronize and read the collective rotor.

The next decisive test is whether the reference can be supplied **by the same finite, local apparatus** while preserving the gain in record quality. If the larger reference cannot be used coherently inside the available causal interval, the present construction overestimates what a local observer can do. That is a physical question the current scaling leaves exposed.
