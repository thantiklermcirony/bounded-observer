[All studies](../../ORDER.md) · [Original source](../../collection/Scattering/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the comparisons

[Guide](README.md) · [Verifier](../../collection/Scattering/verify.py) · [Manifest](../../collection/Scattering/SHA256SUMS.txt) · [Previous checks](../Adaptation/Checks.md)

Extract the folders together. Enter Scattering. The [interactive guide](../../collection/Scattering/index.html) works offline. The numerical checks used Python 3.12.14 with assertions enabled.

    python -m pip install numpy==2.3.5 scipy==1.17.0 mpmath==1.3.0
    python -B verify.py

Add python-flint 0.9.0 for the preceding edition. For Lean use 4.37.0-rc2 with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and its built dependencies on the Lean search path. To replay the archived data, supply the two original ZIPs in chronological order, as described in [the data credits and terms](../Adaptation/Replay.md).

    python -B verify.py --lean --previous --data --inputs path/to/first/data.zip path/to/second/data.zip

| Check | Coverage |
|---|---|
| [Forget.lean](../../collection/Scattering/Forget.lean) · [log](../../collection/Scattering/Forget-log.txt) | Eleven results about the masked update, calibration, contraction and reversal. The four branch weights are inputs. |
| [Link.lean](../../collection/Scattering/Link.lean) · [log](../../collection/Scattering/Link-log.txt) | Four results on the algebra of the phase contrast, memory, Bell score and pressure derivative given their equations. |
| [collision.py](../../collection/Scattering/collision.py) · [output](../../collection/Scattering/collision.txt) | Complex matrix calculations, classical sampler for each basis input, random coherent retained states, the two source schedules, dephasing and momentum spread. |
| [sumrule.py](../../collection/Scattering/sumrule.py) · [output](../../collection/Scattering/sumrule.txt) | Direct numerical integration for analytic examples and an excluded pole. A narrow feature tests the pointwise limitation. |
| [clock.py](../../collection/Scattering/clock.py) · [output](../../collection/Scattering/clock.txt) | Level roots, numerical pressure derivatives, two phase conventions and initial clock accelerations. A separate integration of the effective Einstein equations checks the constraint, clock momentum and integrated longitudinal trace. |
| [count.py](../../collection/Scattering/count.py) · [output](../../collection/Scattering/count.txt) | Finite examples of the two families of quantization equations. These spot checks do not substitute for the proof. |
| [replay_scatter.py](../../collection/Scattering/replay_scatter.py) · [output](../../collection/Scattering/replay_scatter.txt) | Offline readout-cost comparison on previously studied data. The ZIPs are not redistributed. |

The default verification checks the archive manifest if supplied, local link destinations in this folder, formal proof logs, four numerical scripts and displayed values. Printed numerical fields are compared to absolute tolerance 1.1e-7, with additional checks in the scripts. The data option requires both ZIPs and exact output agreement. The Lean option recompiles with warnings as errors. The previous option runs the preceding verifier with its default checks. Older chapters are preserved byte for byte, without claiming to repeat every earlier experiment.

**Formal coverage.** The [state-counting theorem](Equilibrium.md) and [integral identity](Inverse.md) have written mathematical proofs. Neither has been formalized in Lean. The formal files here do not construct a quantum field theory, verify a curved-space approximation or establish physical truth.
