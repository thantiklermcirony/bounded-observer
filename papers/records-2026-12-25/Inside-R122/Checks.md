# R122 verification guide

[Overview](README.md) · [Interactive guide](index.html) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Unzip to a clean directory. Run inside **Inside-R122** with assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The first command needs only the standard library and checks file digests, local Markdown links and saved theorem reports. The default adds seven Python transcripts. The third also recompiles every Lean source with warnings as errors. The last adds mobile and desktop tests of the interactive controls and links at widths 320, 390, 768 and 1200. There is no web request in the verifier.

The reference run used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, python-flint 0.9.0 with Arb, Lean 4.37.0-rc2 and precompiled mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e. Include compiled mathlib and its dependency library paths in LEAN_PATH. Browser checks also require Python Playwright and a local Chromium-family browser. Numerical logs are checked as text. Different printing, ball arithmetic versions or floating-point proposals in the box search can change final digits and counts. Investigate any differences. Preserve the exact bytes of the survey files.

## 62 named theorems in four Lean files

| Code and dependency report | Scope |
|---|---|
| [Relay](Relay/Relay.lean) · [16 reports](Relay/Relay-log.txt) | Paths, scheduling, strict monotonicity of the marginal integral, global optimum from derivative and crossing hypotheses, angle tolerance and an integral average. |
| [Shell](Shell/Shell.lean) · [16 reports](Shell/Shell-log.txt) | Junction identities, deposit inversion, hidden-layer degeneracy and selected support bounds. |
| [Quantum](Quantum/Quantum.lean) · [11 reports](Quantum/Quantum-log.txt) | Timing, moment and speed inequalities, kernel terms, energy and probability implications. |
| [Background](Background/Background.lean) · [19 reports](Background/Background-log.txt) | Redshift terms, phase comparison, leading power, light and clock bounds, and scalar trajectory identities. |

Reports require theorem names to agree with the source, reject listed proof placeholders and allow only standard Lean dependencies. The theorem statements include hypotheses. Machine verification here does not extend to the full field models, the survey certificate or empirical identification of a physical apparatus.

## Seven reproducible calculations

| Code | Output | Role |
|---|---|---|
| [Relay dynamics](Relay/check.py) | [Log](Relay/check.txt) | Stress tensors, canonical gate updates, switching failures, echo inversion and withheld points. |
| [Relay enclosures](Relay/bounds.py) | [Log](Relay/bounds.txt) | Integer square-root brackets and monotone sums on 65,536 intervals, optimum and boundaries. |
| [Dimension](Relay/dimension.py) | [Log](Relay/dimension.txt) | Ball estimates for the synthetic measurement margins and four selected returns. |
| [Shells](Shell/check.py) | [Log](Shell/check.txt) | Mass accounting, inverse fits, failure at excessive emission rate, hidden absorbers and finite error certificates. |
| [Quantum](Quantum/check.py) | [Log](Quantum/check.txt) | Bounds, finite registers, support, kernel, translation, determinant and spectral checks. |
| [Clocks and light](Background/check.py) | [Log](Background/check.txt) | Phase enclosures, endpoint test, analytic bounds on example histories and scalar trajectories. |
| [DESI DR2](Sky/check.py) | [Log](Sky/check.txt) | All-parameter ball enclosures conditional on the expansion family, witnesses and alternative future. [Data](Sky/mean.txt) · [Covariance](Sky/cov.txt) · [Derivation](Sky/Proof.md) |

Only the last calculation uses observational data. The data are compressed measurements reported by the survey and distributed by Cobaya, with [provenance and caveats](Sky/README.md). The other tests use specified mathematical examples and simulated inputs. No new laboratory or sky observation is reported.
