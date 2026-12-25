[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R136/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Reproduce R136

[Overview](README.md) · [Verifier](../../../papers/signal-2026-12-25/Inside-R136/verify.py) · [Manifest](../../../papers/signal-2026-12-25/Inside-R136/SHA256SUMS.txt) · [Physics page](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R136/index.html) · [IDA page](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R136/Timing/index.html)

Extract the full archive into a clean folder. From Inside-R136 run one of these commands with Python assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

Portable mode verifies the internal manifest, local Markdown destinations and dependency reports. The default adds eight offline Python replays. Lean mode compiles each file and compares the dependency reports with warnings treated as errors. Browser checks use Python Playwright and a Chromium browser. The reference environment is Python 3.12.14, Lean 4.37.0-rc2, compiled mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH, and Microsoft Edge. The archive contains the project sources. Install the stated toolchain and libraries separately. Small differences in numerical libraries can affect printed floating point results.

| Formal statements, including intermediate steps | Number | Scope |
|---|---:|---|
| [Shared](../../../papers/signal-2026-12-25/Inside-R136/Shared/Shared.lean) | 9 | Energy response, conic, repeated launch and one signal |
| [Rest](../../../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean) | 15 | Two lengths, two settings, equal scales, reciprocity and tolerances |
| [Packets](../../../papers/signal-2026-12-25/Inside-R136/Packets/Packets.lean) | 6 | Finite addition, graph, leakage and error propagation |
| [Timing](../../../papers/signal-2026-12-25/Inside-R136/Timing/Timing.lean) | 7 | Score, ceiling, balance, missing responses |
| **Total** | **37** | Four independent Lean files |

The permitted dependencies in printed reports are subsets of propext, Classical.choice and Quot.sound. No claim is made that all physical assumptions, changes of coordinates, coding choices, statistical arguments or empirical transcriptions are formally proved. The transition from sensors to subjective experience is unverified.

Scripts cover [conics](../../../papers/signal-2026-12-25/Inside-R136/Shared/check.py), [four moves](../../../papers/signal-2026-12-25/Inside-R136/Rest/check.py), [finite sectors](../../../papers/signal-2026-12-25/Inside-R136/Packets/check.py), [quantum apparatus](../../../papers/signal-2026-12-25/Inside-R136/Apparatus/check.py), [calibration](../../../papers/signal-2026-12-25/Inside-R136/Data/check.py), [geometry](../../../papers/signal-2026-12-25/Inside-R136/Transport/check.py), [timing scores](../../../papers/signal-2026-12-25/Inside-R136/Timing/check.py) and [exact intervals](../../../papers/signal-2026-12-25/Inside-R136/Timing/exact.py). The verifier runs the last two on invented data. The signal archive contributes group sizes only. The public [timing update](https://github.com/thantiklermcirony/bounded-observer/commit/a095aaf5279432bc957a51bd3882e44cef775787) includes the seven Timing statements. It does not include this physics draft.
