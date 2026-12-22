# Reproduce the local protocol note

[Written argument](README.md) · [Source](protocol.py) · [Transcript](protocol.txt) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. From Inside-Protocol run one of the following.

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean

The portable check verifies the study manifest, local links and the nine printed dependency reports. The second command also runs the model checks and compares the transcript. NumPy 2.3.5 was used. Differences in numerical libraries may affect printed rounding. The last command additionally recompiles the two Lean modules in order into an empty temporary directory. It needs leanprover/lean4:v4.37.0-rc2, built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies and the earlier project modules through [R15](https://github.com/thantiklermcirony/bounded-observer/tree/edeebeec5e6f75697b6bf6f3f7f13ff74cb2db9f/papers/window-2026-12-22) on LEAN_PATH. Use the earlier verifiers to populate a persistent cache if needed. For example, with built Mathlib available and a full checkout, run this from papers/window-2026-12-22, then add the printed directory to LEAN_PATH for this study.

    python -B -c "import verify,tempfile; d=verify.Path(tempfile.mkdtemp()); print(d,flush=True); verify.check_lean(d,True)"

## Statements

| Source | What it establishes |
|---|---|
| [accumulate](Protocol.lean#L11) | Add one-step bounds over any finite schedule |
| [combine](Protocol.lean#L24) | Combine initial and motion errors with one entropy sum |
| [transfer](Protocol.lean#L39) | Apply the earlier phase estimate to a weighted error |
| [budget](Protocol.lean#L48) | Bound a supplied entropy sum using the short-wait test and the supplied slope identity |
| [forecast](Protocol.lean#L61) | Predict the error conditional on the state comparisons, using the original phase estimate |
| [boundedPhase](DurationTest.lean#L6) | Bound a phase chord using a log ratio limit |
| [boundedRisk](DurationTest.lean#L19) | Apply that bound in both eigenbases |
| [linear](DurationTest.lean#L32) | Convert a positive error increment into a bound proportional to the wait |
| [duration](DurationTest.lean#L45) | Use total duration, a uniform preparation factor and the short-wait calibration |

[First report](Protocol-log.txt) · [Second report](DurationTest-log.txt)

The proof takes the slope identity, the eigenvalue range, the estimate for the initial error and the risk inequality for each positive increment as inputs. The manuscript justifies these steps for the physical model. The phrase “Lean checked” applies to the nine statements listed above. It does not extend to the quantum operations or empirical calibration. None of these files is part of the preceding R15 release.

## Numerical design

Each of four coupling strengths has twelve random two-by-two and twelve two-by-three lab and exterior dimension pairs. Each experiment has four waits. A two-outcome measurement and a feedback operation are newly drawn for each history. All branches are retained with their probabilities. The code checks the local correlation against the doubled version, both entropy expressions, generator errors, lab and global trace distances and terminal record probabilities. It tests 96 models, 384 waits and 1,536 final branches. Maxima in separate columns can come from different runs. Entries below one part in a million are grouped.

The counterexample uses a separate two-qubit model at three energy offsets. It independently checks the closed expression for the entropy sum and the asymptotic error lower bound. All values are synthetic.
