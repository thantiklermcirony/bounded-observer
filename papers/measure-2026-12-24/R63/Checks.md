# Checks and scope

[Overview](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Earlier edition](../R62/Checks.md)

From the extracted Inside-Weight directory, with the dependencies available, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks the SHA-256 manifest, local links, the R62 pin and six Python calculations against the transcripts below. The second adds the browser logic test under Node and six Lean files with warnings treated as errors. The third repeats R62. Each earlier package checks its own immediate predecessor's files. These checks use no network service.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5 and python-flint 0.9.0. The R62 replay additionally uses SymPy 1.14.0 and mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit `6ab08a033f29692d52a38863426c26b85ddbd89e` on LEAN_PATH. Installed runtimes and libraries are separate. Transcript comparison is exact after trimming, so investigate any difference in versions or formatting.

| Note | Calculations | Lean statements |
|---|---|---|
| [Memory](Memory/README.md) | [Nonlinear evolution and error bounds](Memory/results.txt) | [11](Memory/Memory.lean) |
| [Echo](Echo/README.md) | [Linear response and cancellation](Echo/results.txt) | [7](Echo/Echo.lean) |
| [Subtract](Subtract/README.md) | [Perturbed sources and velocity errors](Subtract/results.txt) | [5](Subtract/Subtract.lean) |
| [Sampling](Sampling/README.md) | [Timing and curvature enclosures](Sampling/results.txt) | [8](Sampling/Sampling.lean) |
| [Velocity](Velocity/README.md) | [Dynamical counterexamples](Velocity/results.txt) | [10](Velocity/Velocity.lean) |
| [Cost](Cost/README.md) | [Phase clocks and corrected lapse](Cost/results.txt) | [6](Cost/Cost.lean) |
| [Exhibit](Demo/index.html) | [18,009 settings and controls](Demo/results.txt) | [Node tests](Demo/test.js) |

The 47 Lean statements check selected deductions under their stated hypotheses. The verifier matches each theorem name to its printed dependencies and compares the logs. Only propext, Classical.choice and Quot.sound occur. The field and operator derivations remain written mathematics. Interval programs use ordinary executable arithmetic with exact fractions or outward enclosures. They have not been translated to Lean. Floating-point examples in Cost and Subtract test the analytic work without certifying the general theorems. The exhibit uses rounded outputs and does not integrate the field equations.

No measurement of nature, journal acceptance, priority assertion or completed unified theory is implied. The hypotheses differ between notes. Only the first study evolves a three-level memory with the nonlinear mean Einstein geometry from the common preparation. The second changes the interaction and quantizes one mode on a prescribed background.
