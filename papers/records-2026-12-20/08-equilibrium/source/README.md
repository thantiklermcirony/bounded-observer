# Can Equilibrium Build a Ruler?

Working draft 8.0 prepared for Daniel J. Murray's Bounded Observer project, 19 December 2026. Read paper.pdf first. Section 3 is the proposed conditional theorem, Section 7 the finite binary measurement, Sections 9–11 the position experiment, and Section 12 the independent comparison to the previous synthetic clocks.

## What this kit tests

Static detailed balance admits different energy laws. The extra hypothesis is a zero quadratic collision entropy term for the change produced by short free streaming in an inverse-temperature gradient at fixed fugacities. Three independent gradient directions, local Hamiltonian velocities, strict convexity and sufficient elastic scattering access to a common species are essential to the paper's argument. The energy carried at rest can be varied as a control or checked separately. This local model presupposes smooth labels, time and momenta.

The numerical tests use constructed examples. The four collision cases use a separate matrix from the two-location detector and clock cases. Results illustrate the different steps of a mathematical implication. They do not constitute an end-to-end physical measurement. The massless directional and endpoint tests require access to the limiting carrier or an independent reason to expect the same rule in that sector. Equilibrium alone never ensures this. In a medium both record protocols can agree and fail to reproduce the material-clock geometry.

## Independent replay

Unzip into a fresh directory. Keep the supplied clock-data.csv unchanged. It is an exact copy of reunion.csv from the earlier Record Distance kit, containing 160 synthetic trip pairs. The comparison reads the raw durations, directions and steps from the finest 20 pairs. It does not read previously estimated metrics as inputs. The scripts run locally with Python and NumPy. ReportLab is only needed to regenerate vector figures. The tested versions were Python 3.12.14, NumPy 2.3.5 and ReportLab 4.4.9. Leave assertions enabled.

    python -m pip install numpy==2.3.5 reportlab==4.4.9
    python collisions.py
    python beats.py
    python endpoints.py
    python lapse.py
    python hemisphere.py
    python match.py
    python six.py
    python diagrams.py

Each of the seven experiments ends with PASS. The diagrams script reads the regenerated files. Run the commands in the order shown to use the new tables. To rebuild the paper, run pdflatex -interaction=nonstopmode -halt-on-error paper.tex twice with Latin Modern and the standard LaTeX packages in start.tex.

| Program | Output and scope |
|---|---|
| collisions.py | 2,048 simulated elastic events. Nonzero root of the energy equation, no current constraint supplied. Rest-offset fit uses the first 256 events per model, followed by 256 tests. The finite weights are diagnostics, not a scattering kernel. |
| beats.py | 48 combinations of energy law, temperature and speed. Inverts group velocity numerically. Independent integration orders check the thermal moments, subject to the common radial cutoff. |
| endpoints.py | 66 space-form checks with 3,960 fixed-endpoint numerical derivatives. The two durations must stay within the regular geodesic region. |
| lapse.py | 12 synthetic source and duration tests with an unknown clock gradient in the inverse. Imports the radial quadrature from endpoints.py. |
| hemisphere.py | 40 plane rows with probabilities and summary statistics. Independent sphere quadrature, fixed-plane finite drifts, a third-radius check and a separate multiple-plane slope method. Repetition summaries repeat within a site and world. |
| match.py | 12 summaries. Reads the fixed-plane probabilities, the endpoint result and the prior moving-clock table. Includes finite counting tests for the fixed detector. |
| six.py | 12 summaries for one fixed drift and six orientations plus four checks. Simulates 1,000 fits per row. The six-plane trials use four times as many samples per orientation as one sign and magnitude setting in the other methods. The compared fit budgets match. |

The two magnitude protocols use independent counts for the two opposite signs. The single-drift protocol fits from the positive setting alone. The comparison is between these specific implementations, without a claim of globally optimal detector placement. The trials omit drift error, correlated counts, readout bias and hardware effects. Identifying the direction of a particle in an equal-time sample differs from measuring a flux across a surface.

## Selected proof checks

With Lean and Lake installed, use the pinned lean-toolchain and Mathlib revision in lakefile.toml. Dependency setup may require a network connection. The preparation checks used the corresponding installed Mathlib build.

    lake update
    lake exe cache get
    lake env lean Collisions.lean
    lake env lean Scale.lean
    lake env lean Clocks.lean
    lake env lean Records.lean

Compare the four *-audit.txt reports. Collisions checks 9 steps including positivity, detailed balance and one-dimensional derivative arguments. Scale checks 5 results on rest-offset uniqueness, the weak deformation and inversion. Clocks checks 6 steps relating phase, beats and thermal response. Records checks 9 identities about the bit, the radial integration and two durations. The 29 declarations use only the usual logical axioms reported in the audit. These are partial formalizations. The physical interpretation, geometric inputs and the full continuous theorem are not certified by the proof assistant.

## Files and checksums

The archive includes all sources, figure PDFs and seven *-run.txt captures. Two runs agreed byte for byte on numerical tables and logs on the same machine. Different numerical libraries may produce small changes. Verify the unpacked files before regenerating any of them, for example using sha256sum -c SHA256SUMS.txt on systems with GNU coreutils. The checksum file covers the other files in this archive.
