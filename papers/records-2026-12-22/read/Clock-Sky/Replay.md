[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Sky/Replay.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce this edition

[Guide](README.md) · [Sources and data provenance](Sources.md) · [Initial design](Plan.md) · [Checksums](../../collection/Clock-Sky/SHA256SUMS.txt)

Extract the entire archive. Open Clock-Sky/index.html in a browser. Its plots use the saved outputs and analytic formulas and work without network access. The Markdown sources contain the derivations.

## Numerical replay

Run in the extracted Clock-Sky directory using Python 3.12.14 with assertions enabled. The reference run used NumPy 2.3.5 and SciPy 1.17.0. The two DESI files are included. No external data download is required.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

The checker verifies internal links, the SHA-256 manifest if present, and the recorded axiom reports. It then reruns the seven programs from source and compares their complete printed results. Different libraries, platforms or floating-point rounding can change the last digits. Check any reported differences before accepting them. The manifest covers every other file relative to Clock-Sky.

| Program | What is compared |
|---|---|
| [shell.py](../../collection/Clock-Sky/shell.py) | Lapse brackets evaluated by two routes, two failing alterations, nonlinear electromagnetic screens |
| [material.py](../../collection/Clock-Sky/material.py) | Matrix sectors, signal speeds on sampled backgrounds, competing local profiles and the spectator test |
| [cross.py](../../collection/Clock-Sky/cross.py) | Controlled rotations, four-wire readout, weak sky integral and competing charge |
| [repair.py](../../collection/Clock-Sky/repair.py) | Reversible correction, counterexample, programmed branches and exact binomial decisions |
| [turns.py](../../collection/Clock-Sky/turns.py) | Contact layers, random circuits, independent reference comparison and negative loop |
| [tensor.py](../../collection/Clock-Sky/tensor.py) | Singular values and comparison with the normalized Fourier matrix |
| [sky.py](../../collection/Clock-Sky/sky.py) | Six DESI radial measurements, transverse contrast with covariance and rational feasibility bounds |

The [initial plan](Plan.md) followed inspection of the observational data. The local gravity argument, material construction, repair, tensor ranks, spectator test and joint covariance fit were subsequent exploratory work. All numerical results other than the astronomical inputs are mathematical or simulated. This is not a preregistered independent experiment.

## Formal selections

The five independent Lean files import Mathlib. Use Lean 4.37.0-rc2 with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. With Lean and those built dependencies on the search path, use

    python -B verify.py --lean

Alternatively copy the five files into the working directory of a prepared Lake project and compile each with the applicable command.

    lake env lean -DwarningAsError=true Shell.lean
    lake env lean -DwarningAsError=true Turns.lean
    lake env lean -DwarningAsError=true Joint.lean
    lake env lean -DwarningAsError=true Load.lean
    lake env lean -DwarningAsError=true Background.lean

The reported counts are [8](../../collection/Clock-Sky/Shell-log.txt), [9](../../collection/Clock-Sky/Turns-log.txt), [11](../../collection/Clock-Sky/Joint-log.txt), [7](../../collection/Clock-Sky/Load-log.txt) and [3](../../collection/Clock-Sky/Background-log.txt). Check the exact statements and assumptions. The proofs cover algebra, derivative identities and selected inequalities. The tensor and circuit arguments, matter action, functional derivatives, gravitational classification, statistical interpretation and physical applicability require ordinary review.
