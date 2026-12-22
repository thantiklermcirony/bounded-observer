[All studies](../../ORDER.md) · [Original source](../../collection/Record-Law/Replay.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the record and clock calculations

[Guide](README.md) · [Checksums](../../collection/Record-Law/SHA256SUMS.txt) · [Verifier](../../collection/Record-Law/verify.py) · [Prior chapters](../Joint-Geometry/Replay.md)

Extract the archive with the three folders alongside one another. Open [index.html](../../collection/Record-Law/index.html) in a browser. It uses analytic formulas and no network access. The equations are in the Markdown papers. Run the following commands in Record-Law using Python 3.12.14 with assertions enabled.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py --previous

The checker verifies every entry in the manifest, local link targets, printed axiom logs and exact replay of the numerical outputs. Paths in the manifest are relative to the parent of Record-Law. It omits the manifest itself. Different versions of numerical libraries may affect the last digits. Review differences before drawing conclusions.

## Formal checking

Use Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e in a prepared environment. Each file imports Mathlib. The compiler and dependencies are separate from this archive. With Lean and those built dependencies on the search path run

    python -B verify.py --lean --previous

Omit the previous option for the new calculations alone. The alternative for one file copied into a configured Lake project is, for example,

    lake env lean -DwarningAsError=true Band.lean

| Source | Reported statements | Scope |
|---|---:|---|
| [Charge](../../collection/Record-Law/Charge.lean) · [report](../../collection/Record-Law/Charge-log.txt) | 6 | Compensation, rate conversion, derivative at a zero tilt, ramp subtraction, cancellation and error |
| [Pair](../../collection/Record-Law/Pair.lean) · [report](../../collection/Record-Law/Pair-log.txt) | 5 | Missing tensor block, two forbidden outcomes, calibrated rates and spectator conditions |
| [Modes](../../collection/Record-Law/Modes.lean) · [report](../../collection/Record-Law/Modes-log.txt) | 7 | Three critical values, differential identities, fifth-order example, mode and one-wave algebra |
| [Band](../../collection/Record-Law/Band.lean) · [report](../../collection/Record-Law/Band-log.txt) | 2 | Strictly positive spectral weight and recovery by induction on every nonnegative Fourier index below twice the cutoff, given the reduced equations |

This adds 20 reported statements to [30 in Joint-Geometry](../Joint-Geometry/Replay.md) and [38 in Clock-Sky](../Clock-Sky/Replay.md). Inspect the actual hypotheses and conclusions. The functional variations, assumptions about available physical controls, quantum group classification, spatial operator classification and continuum applicability require independent review. Compiling these lemmas does not verify the papers end to end.

## Calculations

| Source | Output | Main test |
|---|---|---|
| [counterworld.py](../../collection/Record-Law/counterworld.py) | [log](../../collection/Record-Law/counterworld.txt) | Finite permutation, timing offsets and 4,096 two-way preparations |
| [echo.py](../../collection/Record-Law/echo.py) | [log](../../collection/Record-Law/echo.txt) | Echo response, isolated Jacobi failures, compact ball and finite probability examples |
| [pair.py](../../collection/Record-Law/pair.py) | [log](../../collection/Record-Law/pair.txt) | Tensor blocks, calibration, 64 unitary comparisons and connected registers through four sites |
| [charge.py](../../collection/Record-Law/charge.py) | [log](../../collection/Record-Law/charge.txt) | Rational gravitational comparison and finite-tilt quadrature |
| [tolerance.py](../../collection/Record-Law/tolerance.py) | [log](../../collection/Record-Law/tolerance.txt) | Reconstruction, fixed-width tests and counterexamples |
| [clock.py](../../collection/Record-Law/clock.py) | [log](../../collection/Record-Law/clock.txt) | Matrix derivatives, charge tests and numerical state evolution on two paths |
| [modes.py](../../collection/Record-Law/modes.py) | [log](../../collection/Record-Law/modes.txt) | Frequency recovery, instability and periodic checks of the failed and successful local examples |
| [detector.py](../../collection/Record-Law/detector.py) | [log](../../collection/Record-Law/detector.txt) | Independent ramp quadrature, all columns of seven-bit gates, charge conservation and readout after faults |

The 22 numerical programs across the three directories reuse some of the same arguments and data. They are not independent experimental replications. The previous [public distance summaries](../Clock-Sky/Sources.md) remain unchanged. No new experiment is claimed.
