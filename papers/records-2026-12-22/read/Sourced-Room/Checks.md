[All studies](../../ORDER.md) · [Original source](../../collection/Sourced-Room/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the sourced-room calculation

[Guide](README.md) · [Verifier](../../collection/Sourced-Room/verify.py) · [File hashes](../../collection/Sourced-Room/SHA256SUMS.txt) · [Scientific context](Context.md) · [Prior archive checks](../Common-Cone/Checks.md)

Extract all twelve folders together. Begin in Sourced-Room. The original environment used Python 3.12.14. For the calculations use

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

For a fresh proof compilation use Lean 4.37.0-rc2 with compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path.

    python -B verify.py --lean

The verifier reads the hashes of every listed file across this edition, checks local document targets in the new chapter, checks the Lean report and compares printed outputs of its seven calculations. The outer manifest excludes itself. Some printed floating-point residuals can differ across platforms. Inspect numerical differences in that case.

| Source and saved output | Evidence and limits |
|---|---|
| [Minimum](../../collection/Sourced-Room/minimum.py) · [log](../../collection/Sourced-Room/minimum.txt) | 48 rational weighted comparisons including shear and flux redistribution, numerical density integrals and expansion ceilings. The samples test the inequality without constructing all the corresponding global fields. |
| [Initial rest data](../../collection/Sourced-Room/uniform.py) · [log](../../collection/Sourced-Room/uniform.txt) | Constraint integration and refinement at four loads, mass and volume cross-checks, an exact pure-clock control and a crossing of the equal-distance estimate. |
| [Dynamical identities](../../collection/Sourced-Room/dynamics.py) · [log](../../collection/Sourced-Room/dynamics.txt) | Rational examples of the Legendre map, force, null constraint transport, mass derivatives and initial acceleration. |
| [Target geometry](../../collection/Sourced-Room/target.py) · [log](../../collection/Sourced-Room/target.txt) | Solutions of the energy root, independently differenced gravitational and flux residuals, marginal sphere locations and asymptotic comparisons. Uses unit ruler and clock calibrations. |
| [Exterior](../../collection/Sourced-Room/exterior.py) · [log](../../collection/Sourced-Room/exterior.txt) | Smooth taper of the unit-source minimum and continuation through a vacuum collar to a Schwarzschild end. Numerical refinement of two joins. |
| [Evolution](../../collection/Sourced-Room/evolve.py) · [log](../../collection/Sourced-Room/evolve.txt) | Coupled short-time runs and launch measurements on three grids. The [evolution note](EvolutionTest.md) gives the discretization and the earlier failed check. |
| [Coefficient recovery](../../collection/Sourced-Room/inverse.py) · [log](../../collection/Sourced-Room/inverse.txt) | Four synthetic inputs, two deliberately matched in the clock observable. Initial geometric measurement and time series use separate calculations. |

[The interactive figure](../../collection/Sourced-Room/index.html) works offline and plots the minimum shell mean. It compares the chosen target with flat labels and gives the limiting distance under a local density budget. Its script was exercised at 84 settings with a simulated document interface and preset controls. Browser rendering was not visually inspected.

## Formal coverage

[Room.lean](../../collection/Sourced-Room/Room.lean) and [its axiom report](../../collection/Sourced-Room/Room-log.txt) cover 25 statements. They include existence and uniqueness of the regular positive root, exact completion into squares, the sharp local equality conditions, the inequality for arbitrary finite weighted layers with the flux constraint, monotonicity, budget algebra, mass and constraint identities, cancellation of the extrinsic curvature terms and the two-parameter inversion.

The geometric coarea argument, the continuous gravitational construction, the global reach proof, the local field evolution and the link to an actual clock have **not** been completely formalized. The finite weighted inequality uses supplied weights and a flux equation. The evolution checks verify short trajectories and selected identities. None verifies the full theory of nature.

## What was carried forward

The prior eleven chapters contribute 292 selected Lean statements and 83 calculation replays. The twelve-chapter archive contains **317 selected statements and 90 replays**. These counts describe files and verification tasks. The new edition preserves the older files byte for byte, including their original status and local notes. To replay the earlier chapters too, allow several gigabytes for the largest calculations and run

    python -B verify.py --lean --previous

The release check for this chapter compares all earlier files against the previous archive and freshly runs the seven new checks and 25 Lean statements after extraction.
