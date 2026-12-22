[All studies](../../ORDER.md) · [Original source](../../collection/Return-Field/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 28

[Chapter guide](README.md) · [Verifier](../../collection/Return-Field/verify.py) · [Manifest](../../collection/Return-Field/SHA256SUMS.txt) · [Earlier instructions](../Quantum-Write/Checks.md)

Extract all 28 folders together. Start in Return-Field with Python assertions enabled. The tested environment is Python 3.12.14 with NumPy and SciPy.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

To recompile the [formal statements](../../collection/Return-Field/ReturnField.lean), supply Lean 4.37.0-rc2 with compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the Lean search path.

    python -B verify.py --lean

Optional recursive replay needs several gigabytes for the preceding chapters.

    python -B verify.py --lean --previous

The default verifier checks the manifest, local links, dependency log, eight calculation outputs and all 3,237 numbers embedded in the [interactive page](../../collection/Return-Field/index.html). Outputs are compared as text. Different platforms may require inspecting last-digit differences. The page controls were separately exercised over 426 box sizes, 1,191 endpoints, 501 clock times and seven buttons. Packaging checks the 897 files of the previous edition byte for byte against Bounded-Observer-Quantum-Write.zip, SHA-256 57712698dda3905e5377e37269716782afe1c7054275371a0530a1857e3273fc. Earlier calculations are verified by content unless the recursive replay option is used.

| Program and saved output | What it checks |
|---|---|
| [compose.py](../../collection/Return-Field/compose.py) · [results](../../collection/Return-Field/compose.txt) | Noncommuting costs and a failed erasure rule. Tensor moments, matter jets, constraint data, canonical coefficients and determinant cones. |
| [metric.py](../../collection/Return-Field/metric.py) · [results](../../collection/Return-Field/metric.txt) | Phase reference, spectral approximation, routing and aliasing. |
| [rotor.py](../../collection/Return-Field/rotor.py) · [results](../../collection/Return-Field/rotor.txt) | Resonant components in a finite box, finite inspection times, relative and unrestricted controls, flat phase and revival comparisons. |
| [sky.py](../../collection/Return-Field/sky.py) · [results](../../collection/Return-Field/sky.txt) | Rational distance boxes and early causal bounds. Two numerical trial geometries with the full published covariance. |
| [repair.py](../../collection/Return-Field/repair.py) · [results](../../collection/Return-Field/repair.txt) | Error estimates on the oscillating phase, causal integral, numerical distance envelopes and resolved checks at lower frequencies. |
| [clock.py](../../collection/Return-Field/clock.py) · [results](../../collection/Return-Field/clock.txt) | Clock rate, turn count, precision bounds and numerical evaluation of duration. |
| [matter.py](../../collection/Return-Field/matter.py) · [results](../../collection/Return-Field/matter.txt) | Charge identities, published two-flavour lattice rows, pion and collision bounds, sensitivity and degeneracy. |
| [weak.py](../../collection/Return-Field/weak.py) · [results](../../collection/Return-Field/weak.txt) | Published W branching-fraction box, allowed multiplicities, mixed and cubic anomalies given the stated channel content. |

## Input data and scope

The archived [mean vector](../../collection/Return-Field/desi_gaussian_bao_ALL_GCcomb_mean.txt) and [covariance](../../collection/Return-Field/desi_gaussian_bao_ALL_GCcomb_cov.txt) are from [CobayaSampler's DESI DR2 data](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2). Their SHA-256 checks are in sky.py. The [sky paper](Sky.md) links the survey and provides definitions. Trial parameters are fixed for replay. No optimized likelihood or survey pipeline is needed. [Matter](Matter.md) and [Weak](Weak.md) cite the primary measurements transcribed into their scripts. The source files for those publications are not redistributed. The sensitivity intervals do not certify coverage probabilities or model uncertainties.

The [formal dependency log](../../collection/Return-Field/ReturnField-log.txt) has 51 entries in addition to 763 prior entries. The new Lean file covers scalar algebra and inequalities, the implication from copy bounds and a vanishing approximation to energy equality, parts of the local jet and constraint identities, two distance chords, the early bound and contradiction, oscillator energy identities, and the conditional charge and copy count. The verifier checks the dependency reports and rejects placeholders.

The matrix approximation, differential geometry, propagation, functional analysis, topology, interpretation of measurements and full physical conclusions are written arguments. A count of Lean entries measures neither their importance nor the fraction of a theory proved. The formal and numerical checks are not independent scientific review.
