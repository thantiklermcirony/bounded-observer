# Reproduce R101

[Study](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [R100](../R100/Checks.md)

Extract to a short path and run inside Inside-R101, with assertions enabled. The edition on GitHub provides a separate reading copy. Use the ZIP for the relative paths below.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --display --browser /path/to/chromium
python -B verify.py --source --joined
python -B verify.py --source --lean
~~~

Portable mode uses the standard library. It checks hashes including 337 inherited files, relative links and saved Lean reports. The default runs seven calculations and compares complete transcripts. The numerical reference uses Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. Differences in printed final digits can require inspection on another platform. The display check regenerates all 13 maps from the shipped statistics. The browser step needs Playwright with a local Chromium-family executable. It checks controls and layout at five widths. See the [browser log](Explore/layout.txt).

For the separate measurement replay, [Map](Map/README.md) explains how to use the original archive with the source argument of [its own checker](Map/check.py). We matched the selected original members to the compressed moments and recorded hashes. The archive itself is external.

## Lean scope

Use Lean 4.37.0-rc2 and mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e with its dependencies on LEAN_PATH. The source option rebuilds 17 earlier [library sources](../R96/Origin/modules.txt) plus Twist, Roads and Skeleton from R100 in a temporary directory. Otherwise supply the built InsideKernel modules on LEAN_PATH. Some earlier sources emit linter messages.

| Source | Statements | Scope |
|---|---:|---|
| [R100 Delay](../R100/Delay/Delay.lean) | 7 inherited | Bound for measuring before the clue |
| [Port](Port/Port.lean) | 7 | Geometric tail and algebra of the one-channel family |
| [Choice](Choice/Choice.lean) | 5 | Two minors of the specified form force zero tail |
| [Engine](Engine/Engine.lean) | 6 | Spectral inequalities, scores and timing margin |
| [Link](Link/Link.lean) | 2 | Variance identity and conditional comparison with the early reader |

Joined mode compiles the five bodies together. Lean mode compiles them separately. Both compare all 27 printed dependencies with the archived reports. These five files use warnings as errors and allow only the standard axioms of propositional extensionality, classical choice and quotient soundness. Joining checks compatibility. The conversion to the specific minor form, clock construction, timing estimate, propagation argument and reference bounds have written proofs. The circuit results are observations about a dataset. Neither those observations nor the physical premises are certified by Lean.
