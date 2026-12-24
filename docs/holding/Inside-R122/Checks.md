[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R122/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# R122 verification guide

[Overview](README.md) · [Interactive guide](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R122/index.html) · [Verifier](../../../papers/records-2026-12-25/Inside-R122/verify.py) · [Manifest](../../../papers/records-2026-12-25/Inside-R122/SHA256SUMS.txt)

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
| [Relay](../../../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean) · [16 reports](../../../papers/records-2026-12-25/Inside-R122/Relay/Relay-log.txt) | Paths, scheduling, strict monotonicity of the marginal integral, global optimum from derivative and crossing hypotheses, angle tolerance and an integral average. |
| [Shell](../../../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean) · [16 reports](../../../papers/records-2026-12-25/Inside-R122/Shell/Shell-log.txt) | Junction identities, deposit inversion, hidden-layer degeneracy and selected support bounds. |
| [Quantum](../../../papers/records-2026-12-25/Inside-R122/Quantum/Quantum.lean) · [11 reports](../../../papers/records-2026-12-25/Inside-R122/Quantum/Quantum-log.txt) | Timing, moment and speed inequalities, kernel terms, energy and probability implications. |
| [Background](../../../papers/records-2026-12-25/Inside-R122/Background/Background.lean) · [19 reports](../../../papers/records-2026-12-25/Inside-R122/Background/Background-log.txt) | Redshift terms, phase comparison, leading power, light and clock bounds, and scalar trajectory identities. |

Reports require theorem names to agree with the source, reject listed proof placeholders and allow only standard Lean dependencies. The theorem statements include hypotheses. Machine verification here does not extend to the full field models, the survey certificate or empirical identification of a physical apparatus.

## Seven reproducible calculations

| Code | Output | Role |
|---|---|---|
| [Relay dynamics](../../../papers/records-2026-12-25/Inside-R122/Relay/check.py) | [Log](../../../papers/records-2026-12-25/Inside-R122/Relay/check.txt) | Stress tensors, canonical gate updates, switching failures, echo inversion and withheld points. |
| [Relay enclosures](../../../papers/records-2026-12-25/Inside-R122/Relay/bounds.py) | [Log](../../../papers/records-2026-12-25/Inside-R122/Relay/bounds.txt) | Integer square-root brackets and monotone sums on 65,536 intervals, optimum and boundaries. |
| [Dimension](../../../papers/records-2026-12-25/Inside-R122/Relay/dimension.py) | [Log](../../../papers/records-2026-12-25/Inside-R122/Relay/dimension.txt) | Ball estimates for the synthetic measurement margins and four selected returns. |
| [Shells](../../../papers/records-2026-12-25/Inside-R122/Shell/check.py) | [Log](../../../papers/records-2026-12-25/Inside-R122/Shell/check.txt) | Mass accounting, inverse fits, failure at excessive emission rate, hidden absorbers and finite error certificates. |
| [Quantum](../../../papers/records-2026-12-25/Inside-R122/Quantum/check.py) | [Log](../../../papers/records-2026-12-25/Inside-R122/Quantum/check.txt) | Bounds, finite registers, support, kernel, translation, determinant and spectral checks. |
| [Clocks and light](../../../papers/records-2026-12-25/Inside-R122/Background/check.py) | [Log](../../../papers/records-2026-12-25/Inside-R122/Background/check.txt) | Phase enclosures, endpoint test, analytic bounds on example histories and scalar trajectories. |
| [DESI DR2](../../../papers/records-2026-12-25/Inside-R122/Sky/check.py) | [Log](../../../papers/records-2026-12-25/Inside-R122/Sky/check.txt) | All-parameter ball enclosures conditional on the expansion family, witnesses and alternative future. [Data](../../../papers/records-2026-12-25/Inside-R122/Sky/mean.txt) · [Covariance](../../../papers/records-2026-12-25/Inside-R122/Sky/cov.txt) · [Derivation](Sky/Proof.md) |

Only the last calculation uses observational data. The data are compressed measurements reported by the survey and distributed by Cobaya, with [provenance and caveats](Sky/README.md). The other tests use specified mathematical examples and simulated inputs. No new laboratory or sky observation is reported.
