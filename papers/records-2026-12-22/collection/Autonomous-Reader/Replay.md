# Reproduce the autonomous reader calculations

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Previous replay](../Physical-Reader/Replay.md)

Extract all six folders together. The interactive [figure](index.html) runs locally without network access. To reproduce this edition run the commands below in Autonomous-Reader with Python assertions enabled. The reference environment used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

Add **--previous** to replay the five older chapters. For a fresh compilation with comparison to archived axiom reports use

    python -B verify.py --lean --previous

The external proof environment is Lean 4.37.0-rc2 with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies on the Lean search path. Individual source files can also be compiled in a configured project using **lake env lean -DwarningAsError=true Price.lean** and similarly for the others. Minor platform or library differences can affect the final printed digits of simulations. Treat differences as requiring inspection.

## What the checks cover

| Source | Statements | Selected steps |
|---|---:|---|
| [Price](Price.lean) · [log](Price-log.txt) | 8 | Square completion, energy conversion, projected lower bound and threshold margins |
| [Capacity](Capacity.lean) · [log](Capacity-log.txt) | 9 | Uncertainty algebra, squeezed energy, pulse price, symmetric displacements, tensor coefficients and conformal ambiguity |
| [Response](Response.lean) · [log](Response-log.txt) | 7 | Nonlinear response, timelike separation, relative error, quantum recoil and clock inequalities |

These 24 statements add to 145 from the previous edition. The 169 checks are selected formal statements. In particular the PDE existence arguments, change of charts, functional analysis, operator domains, convergence in the continuum, experimental assumptions and physical interpretation still need mathematical and experimental review.

| Calculation | Log | What is compared |
|---|---|---|
| [bound.py](bound.py) | [bound.txt](bound.txt) | Rational derivative, stability and operating-range inequalities |
| [expansion.py](expansion.py) | [expansion.txt](expansion.txt) | Expanding linear inverse and classical initial constraints |
| [prices.py](prices.py) | [prices.txt](prices.txt) | Rational time-cell and energy bounds for two masses |
| [nonlinear.py](nonlinear.py) | [nonlinear.txt](nonlinear.txt) | Coupled radial responses, refinement, conservation residual and retained failures |
| [retune.py](retune.py) | [retune.txt](retune.txt) | Two slopes adjusted for equal readings on one plateau |
| [autonomous.py](autonomous.py) | [autonomous.txt](autonomous.txt) | Kinetic quantum clock, two interactions, recoil and comparison with prescribed jitter |
| [capacity.py](capacity.py) | [capacity.txt](capacity.txt) | Curvature, chain spectrum, squeeze, gradient cost and charge precision |
| [chart.py](chart.py) | [chart.txt](chart.txt) | Non-diagonal spatial form, kinetic term and shrinking tests |
| [echo.py](echo.py) | [echo.txt](echo.txt) | Free driven chain and the energy between two opposite pulses |

The two radial runs import the shared [solver](waves.py). The nine replay entries bring the archive total to 51. They reuse assumptions and numerical inputs. The totals measure the scope of the checks. Many refer to the same model. The manifest covers all six folders except the newest manifest itself. It is relative to their parent. The verifier tests those checksums, local links, formal logs and printed results. The example values in the papers are rounded.
