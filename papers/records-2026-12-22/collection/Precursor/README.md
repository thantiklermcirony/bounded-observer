# How far must a source reach?

**Daniel John Murray · Working supplement · 22 December 2026**

[Collection](../../README.md) · [Model and its parameters](../Forest/Domain.md) · [Earlier test](../Forest/Preparation.md)

Two laws can agree on every separation available to a reader and still require different preparations outside the sampled region. Fix the correlation on the observed interval and the missing low modes in the specified three-sphere model. How compact can the source be?

| Read in order | What is being tested | Supporting files |
|---|---|---|
| [General range bound](Moments.md) | Positive variances impose a minimum reach beyond the measured interval. | [Exact calculation](moments.py) · [Results](moments.txt) |
| [Possible scalar filters](Roots.md) | When a compact covariance can be made from local radial filters | [Support](Support.lean) · [Filter](Filter.lean) |
| [The stronger scalar requirement](Scalar.md) | Extra constraints for independent radial scalar sources | [Arithmetic](scalar.py) · [Results](scalar.txt) |
| [Tensor preparation](Rotation.md) | Sufficient conditions for the proposed local tensor construction | [Comparison](pair.py) · [Results](pair.txt) · [Interval calculation](proof.py) · [Input](pulses.txt) · [Output](proof.txt) |

Read [the local equivalence lemma](Inside.lean) with the [source](Inside-log.txt), [support](Support-log.txt) and [filter](Filter-log.txt) dependency reports. These are partial checks of the argument. The physical preparation of the actual sky remains open.

Run each Python file above from this directory with assertions enabled. The comparison uses NumPy, SciPy and the adjacent Forest source. The interval calculation uses python-flint. The archived outputs were reproduced in the release workspace. The three Lean sources use the [pinned project toolchain](../One-Proof/Checks.md) and Mathlib.
