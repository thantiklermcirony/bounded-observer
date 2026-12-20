# The 1909 Test

Research draft 6.0 · 19 December 2026 · Prepared for Daniel J. Murray

Start with **paper.pdf**. The study uses old astronomical inputs with modern mathematical hypotheses. The historical comparison is retrospective. The eclipse and radio measurements were already known. No physical experiment, observation or public release was performed.

## What each part tests

* Sections 2–5a derive the relative preparation cost from a norm on accessible amplitudes, joint charge labels, a Gibbs tangent, fixed entropy per particle and a local boost susceptibility. The fixed-room obstruction concerns an open temperature interval for a fixed spectrum and the ordinary trace. The gas calculation uses growing rooms in a static statistical model.
* Sections 6–9 give a small-ball comparison at fixed volume. The independent edge calibration through order four, the assignment of marginal controls and the rate of the mixed information difference are physical premises. The correlated-bit example shows why an unspecified small correlation is insufficient.
* Sections 10–11 apply the comparison separately to radial and angular observer motion in an empty static exterior. The temporal coefficient comes from weak orbits. No density experiment or material parameter from the first calculation is used for the exterior.
* Sections 12–13 compare light bending, clock shift and travel time. The clocks use a nominal circular year of 365.25 days. The final diagnostic requires separately calibrated microscopic edge records. It is not a report of having measured them.

## Inputs versus later checks

[Hill, Collected Mathematical Works, volume I, printed page 114](https://upload.wikimedia.org/wikipedia/commons/1/1f/The_collected_mathematical_works_of_George_William_Hill_%28IA_cu31924064186772%29.pdf#page=146) supplies the mean solar angular semidiameter 959.788 arcseconds and the aberration value 20.445 arcseconds in the accompanying text. The alternate 20.255 arcseconds is a sensitivity calculation. Both are in the same 1905 volume. See the [second scan](https://upload.wikimedia.org/wikipedia/commons/a/ac/The_collected_mathematical_works_of_George_William_Hill_%28IA_collectedmathema01hillrich%29.pdf#page=142).

The eclipse estimates and Cassini comparison are in the paper. Only the front-page plotter draws the eclipse comparison. Neither data set is an input to sky.py. Sources are linked near the claims. The originating project is [The Bounded Observer](https://github.com/thantiklermcirony/bounded-observer). The earlier paper The Third Return gives the complete fluid assumptions used in section 4. The new checks do not depend on files in its kit.

## Numerical replay

Use a copy of the folder, since the programs regenerate CSVs. The checked environment used Python 3.12.14, NumPy 2.3.5 and ReportLab 4.4.9. Keep assertions enabled.

~~~text
python -m pip install numpy==2.3.5 reportlab==4.4.9
python gas.py
python edge.py
python sky.py
python diagrams.py
pdflatex -halt-on-error paper.tex
pdflatex -halt-on-error paper.tex
~~~

The last three commands are optional. The vector figures and the complete PDF are already included. Rebuilding the paper requires the LaTeX packages in start.tex. Console records are saved as *-run.txt. Last digits of numerical integrations can vary with numerical libraries.

| Records | Meaning |
| --- | --- |
| gas.csv | First 21 rows are seven expanding caps at three inverse temperatures. Last 10 are one fixed room. A mode is one binary occupation. The product state is evaluated by sums, without materializing a vector of exponential dimension. |
| edge.csv | Eight ball radii. The critical bias and the cubic bias are evaluated by exact probability formulas in floating point. |
| tilts.csv | Three ideal metrics, five radial settings, three observer choices. The auxiliary bit explicitly encodes the curvature. It illustrates non-uniqueness of a scalar readout. |
| sky.csv | Two period aberration choices, three metrics and five compactness factors. Only the first factor in each set has the nominal solar value. |
| clocks.csv | The surface-to-infinity shift, the gravitational time unit, the idealized round-trip logarithm at two equal orbital radii and the difference for two impact distances. |

## Formal replay

The four Lean files import Mathlib. The supplied toolchain selects Lean 4.37.0-rc2, with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. To retrieve dependencies on a system with Git, Elan and Lake, then check the declarations, run

~~~text
lake update
lake exe cache get
lake env lean Lift.lean
lake env lean Cost.lean
lake env lean Contrast.lean
lake env lean Exterior.lean
~~~

The local audits used the existing matching project build and Mathlib cache. The four *-audit.txt files list the axiom dependencies of 43 declarations.

| File | Count | Coverage |
| --- | ---: | --- |
| Lift | 6 | Attainability, tangent square, gas ratio and finite-range bound algebra |
| Cost | 13 | Boost potential derivatives, finite Fisher projection, constrained minimum and heat gap |
| Contrast | 14 | Mixed entropy relation, error bounds, mass selection and rival coefficients |
| Exterior | 10 | Observer tilt, ratio and radial first integrals, rival and rational historical estimates |

The checker verifies implications under their written assumptions. The area expansion, full spacetime curvature calculation, matter dynamics, limits of the finite gas, analytic continuation, optical calculation and physical identifications have not been fully formalized. The archive manifest SHA256SUMS.txt covers every other file as distributed.
