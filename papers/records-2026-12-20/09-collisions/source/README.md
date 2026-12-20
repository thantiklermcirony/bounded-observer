# What Survives a Collision?

Research draft 9.0 for Daniel John Murray's Bounded Observer project, 19 December 2026.

Read paper.pdf first. Page 2 gives an exact counterexample. Pages 5–9 investigate the gas. Pages 10–17 ask what a strict signal boundary adds. Pages 18–20 give the recoil argument and the numerical onset. Page 21 relates the results to the previous working paper, Can Equilibrium Build a Ruler? Page 22 gives references and the scope of formal verification.

## What the tests mean

A reversible gate can preserve momentum, energy and the equilibrium state while changing the sum of energy times velocity. The two-qubit circuits distinguish the two properties for a programmed gate. They give no evidence about natural collision selection.

The gas theorem uses Hamiltonian velocities, smooth strictly convex energies, free streaming at fixed fugacity and access to swaps. Passivity of the gas after a deliberate disturbance is an added premise. The source of work in a failed test is the prepared state. Never interpret a positive result as extraction from equilibrium or the vacuum.

The wave theorem assumes continuous positions, unitary evolution with finite internal dimension, well-defined momentum and strict support propagation. Group speed bounds alone do not replace the support condition. Section 9 requires access to moving energies for all signed modes. Section 17 offers a separate route. It requires two-way propagation in every direction and absence of a positive energy surplus at arbitrarily high source momenta for each emitted excitation, including any zero-energy modes at nonzero momentum. A drift is allowed and must be removed for the stated current identity. These propositions have different hypotheses.

An emission energy surplus is a kinematic budget. A real emission also needs an allowed final state and a coupling. Conserved charges and selection rules can invalidate the control assumptions. No physical data, hardware runs, causal claims or estimate for a real particle threshold are included.

## Repeat the studies

Unpack in a new directory and run there. The tested environment used Python 3.12.14, NumPy 2.3.5 and ReportLab 4.4.9. Leave assertions enabled. ReportLab is needed only for the vector figures. The experiments use no external data.

    python -m pip install numpy==2.3.5 reportlab==4.4.9
    python shell.py
    python meter.py
    python stream.py
    python grazing.py
    python waves.py
    python components.py
    python tick.py
    python recoil.py
    python diagrams.py

The first eight commands after installation each print PASS and regenerate a CSV. Compare output to the corresponding *-run.txt. The last command reads the tables and builds parcel.pdf, echo.pdf, four.pdf and onset.pdf. To rebuild the paper use a TeX installation with the packages in start.tex and run the following twice.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex

| Program | Table rows | Scope |
|---|---:|---|
| shell.py | 36 | 27 angle and bias settings, 5 Fourier scattering meshes, 4 samples with copies. The proof for arbitrary copy counts is analytic. |
| meter.py | 14 | Generates and simulates 14 OpenQASM 2 circuits for three channel inputs each. Qubit 0 is the meter. Qubit 1 encodes the incoming alternative. The files start in zero. The ideal simulator also supplies the other two test states. |
| stream.py | 8 | Two energy laws, single and pair swaps, two quadrature orders. Conditional work is normalized to the union of the selected cells. |
| grazing.py | 84 | Two deflection signs per row, four energy laws, three radii and seven step sizes. The scattering solve uses energy and momentum alone. |
| waves.py | 90 | Each row summarizes 15 directions. The current errors use both an independent reference form and the tested sector's trace form. Radii and errors are expressed in coordinates where the reference form is the identity. |
| components.py | 385 | Choose directions in the rest basis before computing endpoint energies. Index zero gives the example on page 13. Four-component controls use the same radii, directions and rest norms. |
| tick.py | 15 | One-step square, four directions and both momentum signs. The phase test assumes the specified low-frequency representatives. |
| recoil.py | 450 | Direct sums of two four-component sectors. Compare the top source energies with the cheapest daughter at fixed transfer. Each row includes the same comparison in a drifting chart. The threshold calculation is independently checked by bisection. |

The last three experiments import matrices from waves.py. Keep the files together. Several numerical results summarize many underlying states rather than representing independent observations. Two runs agreed byte for byte on the numerical tables, circuit files and logs on the same machine. Small differences can result from numerical libraries, basis choices in degenerate eigenspaces or platform conventions.

## Proof checking

The four Lean files report 32 declarations. The toolchain and Mathlib revision are pinned. With Lean and Lake installed and network access for dependency setup, use the following commands from the unpacked directory. Preparation used the corresponding installed Mathlib build.

    lake update
    lake exe cache get
    lake env lean Work.lean
    lake env lean Longitudinal.lean
    lake env lean Boundary.lean
    lake env lean Recoil.lean

Compare with the four *-audit.txt reports. Work checks 11 algebraic identities and inequalities for prices, swaps, occupations and the meter. Longitudinal checks 7 steps including the radial differential equation and its integration. Boundary checks 8 claims including endpoint inequalities, the directional shape constraint and the two-component shortfall. Recoil checks 6 steps for drift, convexity consequences, the high-momentum implication, finite gain, centering and the converse. These files use the usual logical axioms identified in the reports. They do not formalize every step. Matrix and support arguments, experimental premises, geometric reductions and the identification of the physical currents need separate review.

## Integrity

SHA256SUMS.txt covers all other files in this archive. Check the original unpacked contents before regenerating outputs. Systems with GNU coreutils can use the following command.

    sha256sum -c SHA256SUMS.txt
