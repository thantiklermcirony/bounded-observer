[All studies](../../ORDER.md) · [Original source](../../collection/Adaptation/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Verify the association experiment

[Guide](README.md) · [Interactive comparison](../../collection/Adaptation/index.html) · [Verifier](../../collection/Adaptation/verify.py) · [Manifest](../../collection/Adaptation/SHA256SUMS.txt)

Extract the folders together and enter the Adaptation folder. The comparison works offline. The tested environment used Python 3.12.14 with assertions enabled. The standard checks need only python-flint.

    python -m pip install python-flint==0.9.0
    python -B verify.py

For the full check install NumPy and have Lean 4.37.0-rc2 with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies on the Lean search path. The data option retrieves both original files from 4TU.ResearchData or accepts local originals. See the [data sources and noncommercial reuse terms](Replay.md).

    python -m pip install numpy==2.3.5
    python -B verify.py --lean --waves --previous --data

To supply local copies instead of downloading, add the inputs option after the other flags with the two paths in experiment order.

    python -B verify.py --data --inputs path/to/first/data.zip path/to/second/data.zip

The default run checks hashes when the manifest is present, local links in this folder, the Lean dependency logs, scalar bounds, archived numerical outputs, replay design hashes and displayed scores. The manifest covers every archived file except itself. The previous option checks [the preceding edition](../../collection/Correction/verify.py) using its defaults. Preserving the older files does not rerun every historical calculation.

| Source | Scope |
|---|---|
| [Learn.lean](../../collection/Adaptation/Learn.lean) and [12 reports](../../collection/Adaptation/Learn-log.txt) | The rotations, angle addition for lists, cue response, predictive loss, controls and a sign failure. |
| [Merge.lean](../../collection/Adaptation/Merge.lean) and [10 reports](../../collection/Adaptation/Merge-log.txt) | Convex weights, an exact four-example readout, single-frequency impossibility even with a phase and offset, and the squared-error optimum. |
| [bounds.py](../../collection/Adaptation/bounds.py) and [output](../../collection/Adaptation/bounds.txt) | The inequalities in [Transfer](Transfer.md), the size of clock changes and a numerical grid check of the general counting construction. Uses 128-bit real ball arithmetic. |
| [strip.py](../../collection/Adaptation/strip.py) and [output](../../collection/Adaptation/strip.txt) | Independent numerical propagation on the characteristic strip for representative four-example sequences at all five sums with a positive query. Uses a radial trapezoid integral with four fixed-point iterations per stage and fourth-order Runge–Kutta in log area. Grids have 16 and 32 radial intervals, with 24 and 48 time steps per full pulse. The final response is compared to the formula and the two resolutions to each other. Numerical refinement alone supplies no proof. |
| [First design](Plan.md), [parser](../../collection/Adaptation/replay.py), [scores](../../collection/Adaptation/replay.txt) | Original 2015 Delft experiment with 245 accepted trials. |
| [Second design](SecondPlan.md), [parser](../../collection/Adaptation/second.py), [scores](../../collection/Adaptation/second.txt) | Only the later experiment with 300 accepted trials. |

The Lean option recompiles the two files with warnings as errors. The waves option reruns the strip solver and compares all ten final scores with the saved results within 0.0000001. The data option verifies each original source hash before reading its tables. The local design files were recorded before scoring the corresponding data. Their hashes identify the designs but cannot prove chronology.

The spacetime reduction, propagation estimates, data preparation, number of frequencies for general history lengths and physical interpretation are written arguments or numerical checks. The full physical model is not formalized in Lean. No new Bell experiment was performed. The original laboratory data remain at their sources.
