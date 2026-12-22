[All studies](../../ORDER.md) · [Original source](../../collection/Autonomous-Reader/Replay.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the autonomous reader calculations

[Guide](README.md) · [Verifier](../../collection/Autonomous-Reader/verify.py) · [Manifest](../../collection/Autonomous-Reader/SHA256SUMS.txt) · [Previous replay](../Physical-Reader/Replay.md)

Extract all six folders together. The interactive [figure](../../collection/Autonomous-Reader/index.html) runs locally without network access. To reproduce this edition run the commands below in Autonomous-Reader with Python assertions enabled. The reference environment used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

Add **--previous** to replay the five older chapters. For a fresh compilation with comparison to archived axiom reports use

    python -B verify.py --lean --previous

The external proof environment is Lean 4.37.0-rc2 with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies on the Lean search path. Individual source files can also be compiled in a configured project using **lake env lean -DwarningAsError=true Price.lean** and similarly for the others. Minor platform or library differences can affect the final printed digits of simulations. Treat differences as requiring inspection.

## What the checks cover

| Source | Statements | Selected steps |
|---|---:|---|
| [Price](../../collection/Autonomous-Reader/Price.lean) · [log](../../collection/Autonomous-Reader/Price-log.txt) | 8 | Square completion, energy conversion, projected lower bound and threshold margins |
| [Capacity](../../collection/Autonomous-Reader/Capacity.lean) · [log](../../collection/Autonomous-Reader/Capacity-log.txt) | 9 | Uncertainty algebra, squeezed energy, pulse price, symmetric displacements, tensor coefficients and conformal ambiguity |
| [Response](../../collection/Autonomous-Reader/Response.lean) · [log](../../collection/Autonomous-Reader/Response-log.txt) | 7 | Nonlinear response, timelike separation, relative error, quantum recoil and clock inequalities |

These 24 statements add to 145 from the previous edition. The 169 checks are selected formal statements. In particular the PDE existence arguments, change of charts, functional analysis, operator domains, convergence in the continuum, experimental assumptions and physical interpretation still need mathematical and experimental review.

| Calculation | Log | What is compared |
|---|---|---|
| [bound.py](../../collection/Autonomous-Reader/bound.py) | [bound.txt](../../collection/Autonomous-Reader/bound.txt) | Rational derivative, stability and operating-range inequalities |
| [expansion.py](../../collection/Autonomous-Reader/expansion.py) | [expansion.txt](../../collection/Autonomous-Reader/expansion.txt) | Expanding linear inverse and classical initial constraints |
| [prices.py](../../collection/Autonomous-Reader/prices.py) | [prices.txt](../../collection/Autonomous-Reader/prices.txt) | Rational time-cell and energy bounds for two masses |
| [nonlinear.py](../../collection/Autonomous-Reader/nonlinear.py) | [nonlinear.txt](../../collection/Autonomous-Reader/nonlinear.txt) | Coupled radial responses, refinement, conservation residual and retained failures |
| [retune.py](../../collection/Autonomous-Reader/retune.py) | [retune.txt](../../collection/Autonomous-Reader/retune.txt) | Two slopes adjusted for equal readings on one plateau |
| [autonomous.py](../../collection/Autonomous-Reader/autonomous.py) | [autonomous.txt](../../collection/Autonomous-Reader/autonomous.txt) | Kinetic quantum clock, two interactions, recoil and comparison with prescribed jitter |
| [capacity.py](../../collection/Autonomous-Reader/capacity.py) | [capacity.txt](../../collection/Autonomous-Reader/capacity.txt) | Curvature, chain spectrum, squeeze, gradient cost and charge precision |
| [chart.py](../../collection/Autonomous-Reader/chart.py) | [chart.txt](../../collection/Autonomous-Reader/chart.txt) | Non-diagonal spatial form, kinetic term and shrinking tests |
| [echo.py](../../collection/Autonomous-Reader/echo.py) | [echo.txt](../../collection/Autonomous-Reader/echo.txt) | Free driven chain and the energy between two opposite pulses |

The two radial runs import the shared [solver](../../collection/Autonomous-Reader/waves.py). The nine replay entries bring the archive total to 51. They reuse assumptions and numerical inputs. The totals measure the scope of the checks. Many refer to the same model. The manifest covers all six folders except the newest manifest itself. It is relative to their parent. The verifier tests those checksums, local links, formal logs and printed results. The example values in the papers are rounded.
