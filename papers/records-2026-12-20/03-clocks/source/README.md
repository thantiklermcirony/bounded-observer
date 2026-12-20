# When the Clocks Move

Research draft prepared for Daniel J. Murray, 19 December 2026. Start with paper.pdf. A short route is the opening page, the measurement on page 2, the diagnostic on page 6 and the test on pages 11–12.

## Main question

How can a finite observer distinguish a change of viewpoint from a change in the motion of gravitating matter? The pressure-work law follows within one specified spherical mass model under a diagonal response of the geometry and stationarity of total mass for arbitrary virtual displacements. Section 4a connects its spatial residual to the mixed Einstein equation. This uses the comoving metric, the particle and radial mass laws, a barotropic medium, the clock rule and regularity. The rival is a constructed counterexample to uniqueness under weaker assumptions. Its coefficient is deliberately chosen for numerical visibility.

The flat chain is an independent test of how a finite record changes when both clocks and cell faces move. Section 13 gives a local-in-state description of changes of readings on an existing history. Its inverse can require nonlocal data. Section 15 tests a separately specified, strictly local update schedule. No microscopic derivation of the spherical model, universal change of slicing, derivation of quantum mechanics or detection of new physics is claimed. No observations or external datasets enter the calculations. No priority claim is made.

## Replay

Verify SHA256SUMS.txt before rerunning. Work in a copy of the extracted directory. Rerunning regenerates CSV tables and figures. The reference environment was Windows, Python 3.12.14, NumPy 2.3.5 and ReportLab 4.4.9. A Python environment with these packages is sufficient for all numerical results. Keep assertions enabled. Run in this order from the directory containing the files.

    python -m pip install numpy==2.3.5 reportlab==4.4.9
    python current_check.py
    python moving_chart.py
    python tilt_check.py
    python circuit.py
    python star_motion.py
    python shell_modes.py
    python pulsation.py
    python crosscheck.py
    python radar.py
    python discriminate.py
    python precision.py
    python plots.py

Compare standard output against the corresponding *-run.txt files. Rounding and platform-dependent text or linear algebra may differ in the last digits. The data columns use dimensionless model units with G, the speed of light, g and K equal to one for the stars. A negative squared frequency means linear instability. CSV errors and residuals are fractions. Many tables in the manuscript express them in per cent.

* shells.csv records 161 samples on each grid. The inner clock uses the first cell density. The surface clock defines t. Star positions increase outwards.
* shell_modes.csv contains the linearized shell solve. paired.csv compares this with pulsation.py, which also independently checks the continuum turning point. The two solvers share the physical target.
* echoes.csv uses simple interpolation and adjacent reflectors only. Its shift comparison is a coordinate diagnostic. The mass estimate uses one observer clock plus area readings.
* probes.csv records the higher-accuracy two-distance experiment. Each record has an epoch, reflector span, observer area, two elapsed times, four remote areas and integrated pressure work. The latter is supplied by pressure and radius readings, independently of the echo estimate. The integrations at the two distances use identical dynamics.
* work_test.csv contains the one-distance residual, two-distance estimate and comparison using the sum of cell masses. The alternate model uses eta=300. Each label is a fraction of the initial surface radius. Both models pass the internal first-integral checks.
* precision.csv propagates synthetic readout errors for the 256-shell three-quarter label. The instrument ranges and work uncertainty are assumptions. The 10-bit and 28-bit examples concern different tasks. Neither is a fundamental lower bound.

Rebuild the manuscript with a LaTeX installation including Latin Modern and the packages named in start.tex.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex

## Machine-checked portions

The nine independent Lean files use leanprover/lean4:v4.37.0-rc2 and mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. The recorded run used the existing matching build of mathlib. For a fresh environment with elan and lake, the supplied lakefile.toml and lean-toolchain pin the versions. Fetching mathlib requires network access. Its cache is optional if building locally.

    lake update
    lake exe cache get
    lake env lean Balance.lean
    lake env lean Gravity.lean
    lake env lean Mixed.lean
    lake env lean Shell.lean
    lake env lean Current.lean
    lake env lean Faces.lean
    lake env lean Lift.lean
    lake env lean Sampling.lean
    lake env lean Diamond.lean

The *-audit.txt files record 55 declarations checked by Lean. Only standard Lean axioms appear. No proof covers an entire physical theory.

* Balance proves the variation algebra, sign of the neighbouring response under the listed derivative hypotheses, and null-rate inversion.
* Gravity proves compatibility implications given the differentiated continuum laws and checks the closure argument for isolated reversals.
* Mixed proves the residual identity assuming the differentiated constraints and the stated expression for the off-diagonal Einstein tensor. The geometric derivation is in the paper.
* Shell proves uniqueness within the matching ansatz and differential cancellation of the two constraints. Finite time-step errors remain.
* Current proves the smeared bracket and local continuity given the gradients.
* Faces checks the spatial normal derivative, derivatives of moving integrals and the canonical pairing with the inferred displacement.
* Lift checks cancellation along paths of invertible maps and the derivative commutator. Invertibility of the specific record map is a local paper argument.
* Sampling checks the two-link coefficient and sign implication given a remainder bound. Rational tail enclosures for the examples are computed separately.
* Diamond checks commutation under explicit update dependencies. It says nothing about arbitrary neighbour reversals.

References are linked where used in paper.pdf. The previous draft, From a Switch to a Star, provides historical context. Its files are unnecessary for replay.
