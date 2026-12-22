# Reproduce chapter 35

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Previous checks](../Imprint/Checks.md)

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

Use Lean 4.37.0-rc2 and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path. The [proof source](Departure.lean) and [axiom reports](Departure-log.txt) cover the algebra and finite separation theorem. The physical assumptions, integration and data are outside Lean. Add --previous for the earlier verifiers. See their individual dependency instructions. The chapter manifest covers every included file except itself.

## Inputs and outputs

| Question | Source | Output |
|---|---|---|
| How fast does a motionless start approach the growing mode? | [memory](memory.py) | [early-time tests](memory.txt) |
| When is a cold approximation justified? | [phase](phase.py) | [rational checks](phase.txt) |
| What supplies the scattering rates? | [opacity](opacity.py) | [opacity mesh](opacity.txt) |
| How do the matter and radiation evolve? | [equations](evolve.py), [motion](motion.py), [accuracy](accuracy.py) | [powers](motion.txt), [errors](accuracy.txt) |
| What does the BOSS sample allow? | [test](test.py) | [fits and bounds](test.txt) |
| How does the radiation reach us? | [emission](sources.py), [propagation](radial.py), [kernel test](radial_check.py) | [direct comparisons](radial_check.txt) |
| What appears in the sky? | [projection](horizon.py), [external control](standard.py) | [primary bands](horizon.txt), [CAMB bands](standard.txt) |
| What changes if each input power can vary? | [trade](trade.py), [certificate](certificate.py), [weights](weights.txt) | [fits](trade.txt), [degree maxima](certificate.txt) |
| Did interpolation decide the result? | [spot](spot.py), [degrees](peaks.txt) | [94 solves](spot.txt) |
| Where did the weights come from? | [optional search](design.py) | Fixed integer weights are checked independently of the optimizer. |

## Data provenance

The BOSS inputs and reconstruction are documented in [Multipoles](../Selection/Multipoles.md). The microwave band tables come from the [Planck R3 public collection](https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/). Original file names and checksums appear below. The local copies retain original bytes.

* [COM_PowerSpect_CMB-TT-binned_R3.01.txt](https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/COM_PowerSpect_CMB-TT-binned_R3.01.txt) → [TT](sky_TT.txt)  
  `ed2b8b51b033e668e661f6cf4eb7705f15bcaf358189dfc4a4481cc7020130cd`
* [COM_PowerSpect_CMB-TE-binned_R3.02.txt](https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/COM_PowerSpect_CMB-TE-binned_R3.02.txt) → [TE](sky_TE.txt)  
  `191a588f9000885e931739ddb4f88717c29f79a45abd337837dac8032aed0137`
* [COM_PowerSpect_CMB-EE-binned_R3.02.txt](https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/COM_PowerSpect_CMB-EE-binned_R3.02.txt) → [EE](sky_EE.txt)  
  `bd30fc1121c0d1c2e1a6ac997b30ac14ea1fdd42bc91ecc40d594c00463ffdb2`
