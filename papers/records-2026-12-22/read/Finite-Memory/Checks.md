[All studies](../../ORDER.md) · [Original source](../../collection/Finite-Memory/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 15

[Guide](README.md) · [Verifier](../../collection/Finite-Memory/verify.py) · [Manifest](../../collection/Finite-Memory/SHA256SUMS.txt) · [Earlier verification](../Live-Relay/Checks.md)

Extract all fifteen folders together. In Finite-Memory, use Python 3.12 with assertions enabled. The test environment used 3.12.14.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

For a fresh compilation put Lean 4.37.0-rc2 and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path.

    python -B verify.py --lean

To request all earlier replays as well, allow several gigabytes and run

    python -B verify.py --lean --previous

The archive comparison preserves all 529 entries of the preceding edition byte for byte against SHA-256 4404f9afff722283099199f9d89beb0f1632f8d4a1f0b4b8e5ab75455df438fc. The new verifier checks the listed file hashes, local links from this chapter, the new axiom report and eight new runs against their saved text. Floating-point output can vary across platforms. The stored chapter totals are 394 selected Lean statements and 116 calculation replays including previous editions. These counts describe coverage.

## What the checks cover

| Source and saved output | Test |
|---|---|
| [cycle.py](../../collection/Finite-Memory/cycle.py) · [log](../../collection/Finite-Memory/cycle.txt) | Nine choices of timing and radius floor, constant-pulse control, tolerance change and agreement between the bound and the candidate. |
| [meter.py](../../collection/Finite-Memory/meter.py) · [log](../../collection/Finite-Memory/meter.txt) | Independent quadrature of the log energy, elliptic integral limit, optimized lower bound, five constructions and deliberately omitted disturbance. |
| [threshold.py](../../collection/Finite-Memory/threshold.py) · [log](../../collection/Finite-Memory/threshold.txt) | Gaussian tail integration, sign reversal, radiation, two necessary bounds, transition widths and the high-accuracy limit. |
| [pointer.py](../../collection/Finite-Memory/pointer.py) · [log](../../collection/Finite-Memory/pointer.txt) | Two blank widths, sign readout by convolution, optical endpoint and tolerance check. |
| [route.py](../../collection/Finite-Memory/route.py) · [log](../../collection/Finite-Memory/route.txt) | Two-path endpoint integrals for four hold lengths. |
| [local.py](../../collection/Finite-Memory/local.py) · [log](../../collection/Finite-Memory/local.txt) | Rational polynomial forms, finite witness, qubit response and scaling controls. |
| [ceiling.py](../../collection/Finite-Memory/ceiling.py) · [log](../../collection/Finite-Memory/ceiling.txt) | Rational root bracket for the optical example and comparison with the 90% condition. |
| [material.py](../../collection/Finite-Memory/material.py) · [log](../../collection/Finite-Memory/material.txt) | Homogeneous evolution at four loads, sign symmetry, delayed read, refinement and removal of clock recoil. |

For the three meter calculations the same optical integrator is shared. Its argument e sets the squared coefficient of the added mean flux to e²/16. For the nonlinear and continuous readers this is an equivalent stress coefficient only. The sampling variable is the angle in the elliptic substitution. In a search outside the admissible set the integrator guards trial radii below 0.001. Accepted trajectories are concave, terminate at 0.5 to numerical accuracy and do not encounter the guard. Numerical comparisons do not certify interval enclosures unless expressly indicated. The interactive page uses the saved examples. Its four settings were tested against the logs using a simulated document interface. Browser rendering was not inspected.

## Formal scope

[Stored.lean](../../collection/Finite-Memory/Stored.lean) has 16 statements. [Stored-log.txt](../../collection/Finite-Memory/Stored-log.txt) lists the axioms for each. In particular, segment derives the integrated square identity on one smooth interval from the differential equations by the fundamental theorem of calculus. The other statements check positivity, equality, endpoint implications, algebra of the cost inequalities, path timing, the general squeeze step, sign symmetry and a recoil estimate. Compilation treats warnings as errors.

The existence and uniqueness argument for the optimizing pulse, stability, elliptic potential minimization, quantum operator domains, physical dynamics, asymptotic constructions and material evolution have written arguments. Those arguments are outside the Lean certificate. The different optical sections, storage medium and readout operations have yet to be joined in one gravitating apparatus.
