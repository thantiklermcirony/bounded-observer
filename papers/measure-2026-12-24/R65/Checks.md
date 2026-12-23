# Checks and scope

[Overview](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Earlier edition](../R64/Checks.md)

From the extracted Inside-Waves directory, with the dependencies available, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks the SHA-256 manifest, local links, the R64 pin and five Python calculations against the transcripts below. The second adds the browser logic test under Node and four Lean files with warnings treated as errors. The third repeats R64. Each earlier package checks its own immediate predecessor's files. These checks use no network service.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0. The older R62 replay additionally uses SymPy 1.14.0 and mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit `6ab08a033f29692d52a38863426c26b85ddbd89e` on LEAN_PATH. Installed runtimes and libraries are separate. Transcript comparison is exact after trimming, so investigate any difference in versions or formatting.

| Note | Calculations | Lean statements |
|---|---|---|
| [Axis](Axis/README.md) | [Wave-number and amplitude enclosures](Axis/results.txt) | Interval and written |
| [History](History/README.md) and [threshold](Coupled/Threshold.md) | [Spectral tests and overlap density](History/results.txt) | [10](History/History.lean) |
| [Weak drive](Weak/README.md) | [Small amplitude coefficients and orbit](Weak/results.txt) | [8](Weak/Weak.lean) |
| [Coupled](Coupled/README.md) | [Response, shell counts and nonlinear trials](Coupled/results.txt) | [8](Coupled/Coupled.lean) |
| [Permutation charge](Charge/README.md) | [Symmetry, failure and routing](Charge/results.txt) | [7](Charge/Charge.lean) |
| [Exhibit](Demo/index.html) | [68 size and 112 wave settings](Demo/results.txt) | [Node logic checks](Demo/test.js) |

**What Lean establishes.** The 33 statements include the scalar equivalence of limits in [Threshold §5](Coupled/Threshold.md), conditional on the displayed inequalities. The verifier compares every theorem name and dependency list. Only propext, Classical.choice and Quot.sound occur. The operator and spectrum arguments supplying the hypotheses are written proofs. No single Lean theorem yet derives the physical model.

**What the calculations establish.** The Axis enclosure and part of Weak use outward intervals. History and Coupled give numerical cross-checks with floating point. Coupled includes the scalar band numerically. Its extension to sufficiently low elastic bands is an analytical existence proof without a numerical frequency cutoff. The memory-plus-charge examples include separate illustrative registers. The exhibit uses an independent RK4 integration for the second panel. Its threshold curves are growth envelopes, without imposing the discrete winding at each displayed point. No run establishes laboratory accuracy, physical uniqueness of a law or external review.
