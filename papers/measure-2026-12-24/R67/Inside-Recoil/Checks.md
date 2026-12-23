# Checks and scope

[Overview](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Earlier edition](../../R66/Checks.md)

From the extracted Inside-Recoil directory, with the dependencies available, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks the SHA-256 manifest, local links, the R66 pin and seven new Python suites and the earlier Exposure calculation against the transcripts below. The second adds the browser logic test under Node and six new Lean files and the earlier Exposure proof with warnings treated as errors. The third repeats R66. Each earlier package checks its own immediate predecessor's files. These checks use no network service.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0. The older R62 replay additionally uses SymPy 1.14.0 and mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit `6ab08a033f29692d52a38863426c26b85ddbd89e` on LEAN_PATH. Installed runtimes and libraries are separate. Transcript comparison is exact after trimming, so investigate any difference in versions or formatting.

| Note | Calculations | Lean statements |
|---|---|---|
| [Kinetic mixing](Mix/README.md) and [price](Mix/Price.md) | [Root, pulse, packet and moment tests](Mix/results.txt) | [13](Mix/Mix.lean) |
| [Finite preparation and crossing](Volume/README.md) | [Norm and energy bounds](Volume/results.txt) | [6](Volume/Volume.lean) |
| [Phase ratios](Ratio/README.md) and [two spacings](Ratio/Interval.md) | [Exact rational chains and perturbed comparisons](Ratio/results.txt) | [9](Ratio/Ratio.lean) |
| [One receiver](Network/README.md) and [aperture test](Mix/Local.md) | [Causal schedule, graph bound and ring dynamics](Network/results.txt) | Written |
| [Linear angular contacts](Angles/README.md) | [Pointer estimates](Angles/results.txt) | [9](Angles/Angles.lean) |
| [Gravity and recoil](Gravity/README.md) | [Reacting Einstein cores and equivalent sources](Gravity/results.txt) | [13](Gravity/Gravity.lean) |
| [Waves and control](Radiation/README.md) and [cutoffs](Radiation/Bounds.md) | [Interpolation, emission and cost](Radiation/results.txt) | [10](Radiation/Radiation.lean) |
| [Earlier Exposure note](Exposure/README.md) | [Window tests](Exposure/exposure_results.txt) | [3 earlier](Exposure/Exposure.lean) |
| [Offline illustration](Demo/index.html) | [6,741 combinations](Demo/results.txt) | [Node test](Demo/test.js) |

**Counting.** The 60 new declarations are in six Lean files, each accompanied by Lean-log.txt. The verifier checks theorem names, counts, axioms, absence of explicit proof placeholders and exact compiler transcripts. Only propext, Classical.choice and Quot.sound are reported. The earlier Exposure note has its own verifier. Its relative links point into Baseline. The preserved R66 archive contents under Baseline are pinned to the SHA-256 of their original manifest. R66's own tests are repeated separately with the third command.

**What has been verified.** The formal statements include the stress and charge algebra, a finite spectral inequality, the projected error estimate given norm assumptions, the phase recurrence and the degree-four interpolation step. The full projective argument, the reduction of the constrained dynamics, functional analysis, locality estimates and continuum field results include written proofs. Several do not have end-to-end formalizations.

**Numerics.** Mix, Volume and Network use Arb for selected outward-rounded bounds. Ratio includes exact rational tests. Other tests include floating point, quadrature, ODE solutions and sample checks. The display uses ordinary JavaScript arithmetic. Its test executes the embedded logic with a simulated document. The numerical output is generated from mathematical models. No physical measurements or independent laboratory replications were supplied.
