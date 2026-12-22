# Replaying the physical reader edition

[Start here](README.md) · [Verifier](verify.py) · [Checksums](SHA256SUMS.txt) · [Earlier replay notes](../Quantum-Slice/Replay.md)

Keep all five directories together when extracting the archive. Open [index.html](index.html) locally. Run the following in Physical-Reader with Python assertions enabled. Tested with Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py --previous

Use **python -B verify.py --lean --previous** to compile all formal checks. Omit **--previous** for this chapter only. The recorded environment uses Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e with its compiled dependencies on the search path. These tools are external to the archive. Individual sources can also be checked with **lake env lean -DwarningAsError=true ReadMass.lean** in a configured Mathlib project.

The manifest covers every file in all five folders apart from itself. The replay checks relative links, archived proof logs and exact printed numerical results. The compiler option compares regenerated axiom reports. Different systems or numerical library versions can change the last printed digits. Inspect any differences before treating them as rounding.

## Scope of the formal checks

| Lean source | Statements | What is checked |
|---|---:|---|
| [Pairing](Pairing.lean) · [log](Pairing-log.txt) | 6 | Two-output inversion, stability, joint variance algebra and squeezing |
| [Budget](Budget.lean) · [log](Budget-log.txt) | 7 | Spherical constraints, energy and calibration inequalities, work and turn |
| [Cone](Cone.lean) · [log](Cone-log.txt) | 6 | Optimal representative time for two extrema, prior energy need, redesign and contrast inequalities |
| [ReadMass](ReadMass.lean) · [log](ReadMass-log.txt) | 4 | Mass-family margin, weak inversion, error and separation |
| [LinkTest](LinkTest.lean) · [log](LinkTest-log.txt) | 4 | Optimal sign choice, binary history equality, repeated success and budget cap |

**27 new statements and 118 earlier ones** give 145 reported statements. This is a count of selected checks. The physical assumptions, existence and regularity arguments, operator domains, analytic continuation, semiclassical source, cosmological inference and numerical convergence are not certified by those statements.

## Eleven calculations

| Source | Archived output | Main check |
|---|---|---|
| [joint.py](joint.py) | [joint.txt](joint.txt) | Intrinsic and recorded widths, energy frontier, independent transform and entangled example |
| [receiver.py](receiver.py) | [receiver.txt](receiver.txt) | Causal inverse, forward response, commutators and preparation bracket |
| [massline.py](massline.py) | [massline.txt](massline.txt) | Three calibrated masses, withheld propagation observables and refinement |
| [loadtest.py](loadtest.py) | [loadtest.txt](loadtest.txt) | Initial density, energy transfer and mean label response |
| [switch.py](switch.py) | [switch.txt](switch.txt) | Classical Einstein evolution, functioning pulse and reversal |
| [credit.py](credit.py) | [credit.txt](credit.txt) | Sky allowances, energy cap at the physical endpoint and write cost |
| [redesign.py](redesign.py) | [redesign.txt](redesign.txt) | Smaller free representative, recalculated reader, thresholds and prior wave need |
| [bias.py](bias.py) | [bias.txt](bias.txt) | Coherent oscillator interpolation test |
| [contrast.py](contrast.py) | [contrast.txt](contrast.txt) | Both write durations and direct-write lower and upper estimates |
| [memory.py](memory.py) | [memory.txt](memory.txt) | Direct thresholds, finite-level truncation and fault recovery |
| [survival.py](survival.py) | [survival.txt](survival.txt) | Mechanical margins and trajectories, repeated challenges, independent pairs and energy caps |

There are 42 replayed numerical programs across the archive, many sharing inputs. They are model calculations, algebra checks and reanalyses. No independent count of physical experiments follows from their number. The interactive figure rounds constants for display. The archived calculations take precedence.
