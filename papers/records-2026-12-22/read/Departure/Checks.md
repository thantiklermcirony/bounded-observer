[All studies](../../ORDER.md) · [Original source](../../collection/Departure/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 35

[Guide](README.md) · [Verifier](../../collection/Departure/verify.py) · [Manifest](../../collection/Departure/SHA256SUMS.txt) · [Previous checks](../Imprint/Checks.md)

Extract all 35 chapters side by side. Work in Departure with Python assertions enabled. This chapter was tested on Windows with Python 3.12.14. It runs offline using the local data.

    python -m pip install numpy==2.3.5 scipy==1.17.0 numba==0.63.1 llvmlite==0.46.0
    python -B verify.py

The basic check reads the archive hashes, local links and 20 Lean reports, runs the phase and memory calculations, survey fits, projection checks, motion evolution, accuracy and 94 direct sky checks, evaluates the weighted Planck observation as a rational number and compares the 872 numbers in the interactive page.

## The slow comparison

    python -B verify.py --sky
    python -B verify.py --full

The first regenerates the primary sky, separate fits and longer-source check. The second additionally projects every integer in the specified interval and recovers the local maxima for the direct checks. Run just the sky calculation with `python -B replay.py --full`. Allow several minutes. The calculation uses up to five worker processes for the source calculation, then up to five threads for radial projection. Keep multiprocessing under the main guard. The tables use strict text comparisons, so other platforms or library revisions may require inspecting small differences.

## External control and formal work

    python -m pip install camb==1.6.6 sympy==1.14.0 mpmath==1.3.0 packaging==25.0
    python -B verify.py --lean --camb

Use Lean 4.37.0-rc2 and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path. The [proof source](../../collection/Departure/Departure.lean) and [axiom reports](../../collection/Departure/Departure-log.txt) cover the algebra and finite separation theorem. The physical assumptions, integration and data are outside Lean. Add --previous for the earlier verifiers. See their individual dependency instructions. The chapter manifest covers every included file except itself.

## Inputs and outputs

| Question | Source | Output |
|---|---|---|
| How fast does a motionless start approach the growing mode? | [memory](../../collection/Departure/memory.py) | [early-time tests](../../collection/Departure/memory.txt) |
| When is a cold approximation justified? | [phase](../../collection/Departure/phase.py) | [rational checks](../../collection/Departure/phase.txt) |
| What supplies the scattering rates? | [opacity](../../collection/Departure/opacity.py) | [opacity mesh](../../collection/Departure/opacity.txt) |
| How do the matter and radiation evolve? | [equations](../../collection/Departure/evolve.py), [motion](../../collection/Departure/motion.py), [accuracy](../../collection/Departure/accuracy.py) | [powers](../../collection/Departure/motion.txt), [errors](../../collection/Departure/accuracy.txt) |
| What does the BOSS sample allow? | [test](../../collection/Departure/test.py) | [fits and bounds](../../collection/Departure/test.txt) |
| How does the radiation reach us? | [emission](../../collection/Departure/sources.py), [propagation](../../collection/Departure/radial.py), [kernel test](../../collection/Departure/radial_check.py) | [direct comparisons](../../collection/Departure/radial_check.txt) |
| What appears in the sky? | [projection](../../collection/Departure/horizon.py), [external control](../../collection/Departure/standard.py) | [primary bands](../../collection/Departure/horizon.txt), [CAMB bands](../../collection/Departure/standard.txt) |
| What changes if each input power can vary? | [trade](../../collection/Departure/trade.py), [certificate](../../collection/Departure/certificate.py), [weights](../../collection/Departure/weights.txt) | [fits](../../collection/Departure/trade.txt), [degree maxima](../../collection/Departure/certificate.txt) |
| Did interpolation decide the result? | [spot](../../collection/Departure/spot.py), [degrees](../../collection/Departure/peaks.txt) | [94 solves](../../collection/Departure/spot.txt) |
| Where did the weights come from? | [optional search](../../collection/Departure/design.py) | Fixed integer weights are checked independently of the optimizer. |

## Data provenance

The BOSS inputs and reconstruction are documented in [Multipoles](../Selection/Multipoles.md). The microwave band tables come from the [Planck R3 public collection](https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/). Original file names and checksums appear below. The local copies retain original bytes.

* [COM_PowerSpect_CMB-TT-binned_R3.01.txt](https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/COM_PowerSpect_CMB-TT-binned_R3.01.txt) → [TT](../../collection/Departure/sky_TT.txt)  
  `ed2b8b51b033e668e661f6cf4eb7705f15bcaf358189dfc4a4481cc7020130cd`
* [COM_PowerSpect_CMB-TE-binned_R3.02.txt](https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/COM_PowerSpect_CMB-TE-binned_R3.02.txt) → [TE](../../collection/Departure/sky_TE.txt)  
  `191a588f9000885e931739ddb4f88717c29f79a45abd337837dac8032aed0137`
* [COM_PowerSpect_CMB-EE-binned_R3.02.txt](https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/COM_PowerSpect_CMB-EE-binned_R3.02.txt) → [EE](../../collection/Departure/sky_EE.txt)  
  `bd30fc1121c0d1c2e1a6ac997b30ac14ea1fdd42bc91ecc40d594c00463ffdb2`
