# R594 · What can gravity tell an observer about moving matter?

**Bounded Observer research programme · 2 January 2027 UTC · Local research edition**

[Overview](../Where-we-stand-R594.md) · [Interactive comparisons](../R594-motion.html) · [Replay](../R594-replay.txt) · [Previous edition](../Draft-R593/README.md)

**Start with [the marked light experiment](Signal.md).** Four streams can be reversed without changing the expansion recorded by any of the homogeneous probes in R593. With a twisted preparation and a calibrated difference in expansion, a clock carried by the matter can read which of five gas populations is present. The model includes the gravitational sources of the signal and the clock material. Setting the twist or initial expansion difference to zero removes its ability to distinguish the two extreme signs.

**The broadest result** is the combination of [the inverse](Velocity.md) and [the obstruction](Limits.md). In the specified collisionless problem, the recoverable quantity under ideal calibrated gravitational preparations is the energy distributed over velocities. We give both a construction and a proof of which distinctions no such probe can make. This puts a definite restriction on attempts to recover individual particle species using gravity alone.

## Reading paths

| Physical question | Argument | Check |
|---|---|---|
| Can the result be written at a finite time? | [Light, a clock and a material record](Signal.md) | [Enclosures](helix.txt) · [Different coordinates](rays.txt) |
| Can uniform matter give a signed answer without a chosen origin? | [A twist with two intrinsic landmarks](Cross.md) | [80 checks](wavecheck.txt) |
| How much can a single curvature measurement reveal? | [A scalar inverse with unknown component speed](Evolution.md) | [22 metric evolutions](evolution.txt) |
| Can the whole velocity distribution be recovered? | [Mixed derivatives and an angular inverse](Velocity.md) | [Exact matrices](invert.txt) |
| Can this select particle masses? | [Energy, speed and the missing labels](Limits.md) | [Finite regrouping](Species.lean) |
| Can we change the gas rather than prepare the geometry? | [Balanced collisions and a spatial grating](Grating.md) | [Exact comparison](grating.txt) |
| Can a finite quantum reader see the sign? | [A tag and a detector with recoil](Quantum.md) | [Simulation](quantum.txt) |
| Is the mean occupation enough for a quantum extension? | [A bound for coherent alternatives](Alternatives.md) | [Saturating examples](alternatives.txt) |

## What the comparisons assume

- Einstein gravity, a four-dimensional metric and the collisionless laws are inputs. This edition does not establish the hypotheses of the separate [conditional response theorem](../Draft-R593/Fork.md). The flat initial slice is a prepared geometry. The transverse wave, material grating and helical gas are **different preparations**.
- The exact derivative results require knowledge of a neighborhood and of the model family. The finite clock test uses continuum streams and labels with a prescribed energy-degenerate recording interaction. It has a placement and timing tolerance, without a general error budget for changing the source or the coupling.
- The finite lattice detector has a specified dispersion and a reference. Its energy and recoil are accounted for within its Hamiltonian. Its gravitational feedback is unresolved. The quantum bound concerns a hypothetical common apparatus. No experiment here produces a coherent superposition of gravitating gases.
- The homogeneous R593 negative result survives. The new physical structures supply information that was absent in that experiment. The all-orders inverse is an ideal limit. The six-direction calculation is finite only for a bounded moment order, and the finite-time clock answers a discrete question.

## Verification

Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 were used. Run from the edition directory, or pass the absolute path to the verifier from a working Lean 4.37.0-rc2 Mathlib environment. Keep assertions enabled.

    python -B verify.py
    python -B verify.py --strict --lean

The verifier checks the manifest, compares all six integer arrival intervals to the Lean inputs, runs all eight Python programs and optionally checks the four Lean files. Strict mode requires exact transcript agreement. Different numerical libraries can affect the printed last digits.

| Formal file | Statements | Coverage |
|---|---:|---|
| [Kernel](Kernel.lean) | 10 | Cancellation recurrence, transverse polynomial identities and derivative isolation inequalities |
| [Marks](Marks.lean) | 12 | Arrival interval consequences, registration tolerance, initial calibration, transport and comparison identities |
| [Species](Species.lean) | 7 | Mass scaling, energy regrouping and finite support arguments |
| [Alternatives](Alternatives.lean) | 4 | Quadratic sum bound, saturation identity and endpoints |

These 33 statements support the calculations. The full tensor reconstruction, the continuum reduction, physical preparations, quantum coupling and interval integrator are outside the Lean formalization. The numerical and formal checks are internal. There is no external experimental or peer validation in this edition.

## Next decisive test

Replace the assumed transparent clock latch with a microscopic local interaction that both stores the mark and contributes its stress throughout the readout. Compute how much it shifts the arrival intervals. A viable device must leave them disjoint after that shift, and it must have a consistent response to superposed inputs. The information bound then becomes a check on the joint evolution of the source, geometry and reader.
