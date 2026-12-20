# The Third Return

Research draft 5.0 · 19 December 2026 · Prepared for Daniel J. Murray

Read **paper.pdf**. The first three pages give the two-world experiment. Sections 7–8 reconstruct the radial ruler, section 9 gives the scale comparison and sections 10a–10e prove a separate result about the minimum cost of a disturbance and use it to estimate the ruler independently. Section 11 spells out exactly which spherical equations then follow. The checks use designed examples, with no observational data or hardware submissions.

## Interpret the result

- The all-traveller inequality alone allows two different answers. The two worlds use finite unnormalized matrix traces and coherent return amplitudes. The bound of d ticks applies to a lossless finite-range translation-invariant walk, with a displacement-resolved port and phase reference.
- The energy argument allows an arbitrary finite room and mixing with other slow modes in the initial response. It needs a physical calibration of the minimum preparation cost, a uniform speed bound in proper units, accessible dilute states and the specified smooth local fluid laws. It cannot establish a closed two-variable history for arbitrary hidden degrees of freedom.
- The geometric inversion needs a comoving spherical chart and independently calibrated material and area readings. The Einstein conclusion adds a spatial mass ledger, comparison balls, scaling, weak-density calibration and ordinary work across the moving region. None of these examples establishes that nature satisfies all the assumptions.

## Numerical replay

Use a fresh copy of this folder, since replay regenerates CSV files. The checked environment used Python 3.12.14, NumPy 2.3.5 and ReportLab 4.4.9. Keep assertions enabled. Run in this order from the kit root.

~~~text
python -m pip install numpy==2.3.5 reportlab==4.4.9
python delay.py
python oneport.py
python certify.py
python geometry.py
python energy.py
python diagrams.py
pdflatex -halt-on-error paper.tex
pdflatex -halt-on-error paper.tex
~~~

The last three commands are only needed to redraw the vector figures and rebuild the paper. They use a LaTeX distribution with the packages in start.tex. The included figures also work directly. The five *-run.txt files give the original console results. Last digits can depend on linear algebra libraries. The proof inequalities in certify.py are checked with rational numbers after the dual weights are chosen.

| File | Contents |
| --- | --- |
| delay.py and third.csv | Exact rational unitary and first-difference tests for 31 pairs. The CSV records the two three-label walks. |
| oneport.py, source.csv and recovered.csv | Synthetic amplitudes at four path positions per control. The reconstruction routine takes only the return layers and range. Ground truth is used for validation. |
| certify.py and bounds.csv | Deterministic work intervals. The reported percentages have outward rounding. The path slope bound is an explicit input. |
| geometry.py, density.csv and geometry.csv | Fractional enclosures of radicals, ideal input validation, and the independent area-gradient comparison. The common density record is shown at 24 bits. Each precision is generated from the original interval calculation. |
| energy.py and energy.csv | A finite-density exception, signs of the exact cutoff polynomial and 392 rotated systems. In 168 systems an extra slow direction is coupled. Floating-point matrix checks are separate from the exact polynomial test. |

The amplitude budget at p bits is an absolute radius of 2^(-p) around each nominal value. It is not a hardware shot count. The tests additionally know the range, three-dimensional local room and double eigenvalue where indicated. Geometry and work use different measured ports. A zero coefficient in a data file is an actual value.

## Formal replay

The included toolchain file selects Lean 4.37.0-rc2. The Lake file pins Mathlib to 6ab08a033f29692d52a38863426c26b85ddbd89e. With Elan, Git and Lake available, run the following in a new copy with network access for the dependencies.

~~~text
lake update
lake exe cache get
lake build InsideKernel.Skeleton
lake env lean Crowd.lean
lake env lean Slopes.lean
lake env lean Reach.lean
lake env lean Select.lean
lake env lean Moments.lean
lake env lean Ruler.lean
lake env lean Energy.lean
lake env lean Static.lean
~~~

The eight *-audit.txt files are the output of the axiom queries. They report 83 checked declarations. The local runs used the matching existing project build and its Mathlib cache. The kit contains the required 20 InsideKernel source modules and their MIT notice, not compiled Lean artifacts or a full Mathlib installation.

**Formal scope.** Crowd uses the project's actual Law. Slopes starts with the compressed derivative matrices. Reach verifies finite-dimensional rank and matching-record arguments. Select verifies a Laurent multiplier lemma that supplies an alternative proof for section 5. In that proof, take the nonzero wedge v ∧ Wv on the reachable plane. Its iterates under the exterior square of W multiply by all integer powers of the plane determinant. W and its circle adjoint are Laurent, so a nonzero coordinate times every such power is Laurent. The checked lemma makes the multiplier monomial.

Moments verifies the finite spectral algebra, independently of the analytic convergence estimate. Ruler checks local elimination and the constant-sequence limit. Energy checks the characteristic estimate given differential and endpoint premises. Static checks the least-cost lift identities and compression in arbitrary finite matrix dimensions. Neither the continuum physics nor the complete paper has been formalized.

## Provenance

The InsideKernel modules are from Daniel John Murray's [Bounded Observer](https://github.com/thantiklermcirony/bounded-observer), local revision f083815bd9408d0729e2266de48a56c03f945c98 under papers/one-law-2026-12-17/formal. The original manuscript is The One Law, especially section 2. The required source modules are supplied with InsideKernel/LICENSE. Other literature is linked where used in the paper. SHA256SUMS.txt covers every other archived file as delivered.
