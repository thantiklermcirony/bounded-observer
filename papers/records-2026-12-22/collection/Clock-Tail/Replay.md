# Reproduce the clock comparison

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Previous chapter](../Quantum-Trace/Replay.md)

Extract all eight folders together. The [interactive figure](index.html) is an offline file. In Clock-Tail with Python assertions enabled run

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

The numerical reference uses Python 3.12.14. For fresh compilation of the Lean algebra add **--lean** with the Lean 4.37.0-rc2 environment and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e compiled on the Lean search path. To include all older chapters run

    python -B verify.py --lean --previous

The verifier checks archived payload hashes, local links, statement counts, documented axiom reports and exact calculation outputs. The manifest excludes itself. The new scripts rely on the local helpers [fixed](fixed.py), [envelope](envelope.py) and the earlier [radial solver](../Autonomous-Reader/waves.py). Different numerical libraries may change floating point printouts. Inspect any differences before accepting them.

| Check | What it covers |
|---|---|
| [Tail.lean](Tail.lean) · [axiom log](Tail-log.txt) | 18 statements on energy algebra, the cancellation setting, slopes, sign margins, time bounds, rod strain and curvature factors |
| [finite](finite.py) · [log](finite.txt) | Equal-rate leading response bounds on a nonzero expansion interval |
| [cubic](cubic.py) · [log](cubic.txt) | Positive time-three cubic coefficients from rational projections and energy bounds |
| [light_e](light_e.py) · [log](light_e.txt) | Floating point interval enclosures of both energies and time integrals |
| [exact](exact.py) · [log](exact.txt) | Independent integer arithmetic implementation of the same analytical enclosures on a finer grid |
| [light_i](light_i.py) · [log](light_i.txt) | [Separate lower estimate](LightI.md) on the lighter time integral |
| [heavy_i](heavy_i.py) · [log](heavy_i.txt) | [Separate upper estimate](HeavyI.md) on the heavier time integral |
| [heavy_e](heavy_e.py) · [log](heavy_e.txt) | [Separate lower estimate](HeavyE.md) on the heavier final energy |
| [drift](drift.py) · [log](drift.txt) | Numerical refinement and independent source versus energy evaluation of the limiting moment |
| [mass](mass.py) · [log](mass.txt) | Massive-field alternative and its frequency weights |

This chapter adds 18 selected formal statements and nine calculation replays to the previous 181 and 54. The totals are **199 selected statements and 63 calculation replays**. These counts are not counts of discoveries. The analytic arguments about classical and quantum evolution, asymptotic errors, convergence, calibration and physical realizability require review. The scripts do not solve the full nonlinear Einstein system or simulate the proposed quantum apparatus. No experimental measurements are included.
