# From a Switch to a Star
Research draft prepared for Daniel J. Murray on 19 December 2026.

Start with paper.pdf. The first page and sections 5, 7 and 8 are the shortest reading path. Sections 9 and 13–15 contain the most important failures. Results are synthetic. There is no assertion of priority or experimental confirmation.

## What depends on what

The equilibrium model starts with conformal geometry, a scalar vacuum equation, a local source, a specified matter energy and boundary conditions. One does not obtain them by assuming a finite observer. Under these assumptions the spherical equations reproduce a known formulation of relativistic stellar equilibrium. The finite implementation uses radial cells and explicitly assumes the serial and parallel counts per scale. The numerical comparisons check equivalent formulations, the regulator and the loss of agreement in controls. They do not provide independent support for the physical assumptions. The model with coherent branch energies, the moving continuum model and the periodic chain are distinct tests. The last two pages specify a restricted obstruction for the chosen finite shift.

## Repeating the calculations

Recorded with Python 3.12.14, NumPy 2.3.5 and ReportLab 4.4.9 on Windows. Run in a copy of the extracted folder with assertions enabled. The derived CSV and figure files will be regenerated there. No observational dataset or online calls are used by these programs.

    python -m pip install numpy==2.3.5 reportlab==4.4.9
    python elastic_star.py
    python tov.py
    python web_star.py
    python compare.py
    python move_source.py
    python coherence.py
    python phase.py
    python order_test.py
    python figures.py

The first five numerical programs use only the standard library. The four tables are comparison.csv (continuum, 90 rows), finite.csv (integer construction, 30 rows), example-shells.csv (575 shells) and move.csv (27 controlled redistributions). Relative errors are signed fractions. The paper reports the largest absolute values as indicated. Columns with rel_ prefixes compare the named quantity with the continuum reference. Move.csv leaves the relative field blank when the predicted value is zero. The table's signed area change is negative for area loss. Float-level run logs can differ between installations. The bare integer multiplicities are an aggregate encoding, and the spherical packing counts are evaluated using floating point geometry. The programs do not create trillions of independent objects.

The PDF is typeset by running the following twice from this directory with the packages declared in start.tex.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex

## Formal verification

Six standalone Lean files import Mathlib. Lean 4.37.0-rc2 with mathlib4 6ab08a033f29692d52a38863426c26b85ddbd89e checked the files. The logs give the axiom dependencies for the 40 named declarations audited in this release. No extra project imports are needed. After installing elan and entering the unpacked directory, use the supplied toolchain and Lake configuration.

    lake update
    lake exe cache get
    lake env lean Flux.lean
    lake env lean Marginal.lean
    lake env lean Radial.lean
    lake env lean Coherence.lean
    lake env lean Order.lean
    lake env lean TwoApart.lean

The run recorded here used a locally built mathlib checkout at the pinned revision. A fresh online dependency installation was not repeated.

* Flux.lean checks finite graph identities and the nested-ball obstruction, conditional on the stated response definition.
* Marginal.lean checks the rescaling implication, the algebra of the curvature coefficient and a finite derivative in the dust case.
* Radial.lean checks pressure differentiation, hydrostatic balance and the vanishing radial residual given its scalar divergence equation.
* Coherence.lean checks the energy witness in a two-dimensional exchange sector.
* Order.lean checks the first-order endpoint coefficients and their interpolation.
* TwoApart.lean checks coefficient uniqueness, the separated cubic term and consequences of the required quadratic Jacobi polynomial.

The tensor identities, canonical brackets, continuum interpretations, Taylor expansions, numerical algorithms and physical claims are not certified by these files. No general theorem about all finite implementations is claimed.

## Integrity

SHA256SUMS.txt lists every other file in this archive. The archive contains no secrets or external datasets. The bibliography is linked at the relevant points in the paper.
