# Reproduce R69

[Research guide](README.md) · [Manifest](SHA256SUMS.txt) · [Runner](verify.py) · [Earlier edition](../R68/Checks.md)

From the extracted Inside-Encounter directory, with these dependencies available, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks the file list, SHA-256 digests, local links, all 485 pinned R68 files, and eight current Python calculations against their transcripts. The second adds the offline display logic under Node and the six Lean files. The final command replays R68. [R68's verification guide](../R68/Checks.md) continues the chain. No network service is required.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0. The older R62 replay additionally uses SymPy 1.14.0 and mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit `6ab08a033f29692d52a38863426c26b85ddbd89e` on LEAN_PATH. Installed runtimes and libraries are separate. Transcript comparison is exact after trimming, so investigate any difference in versions or formatting.

| Topic | Program | Results | Lean statements | Compiler |
|---|---|---|---:|---|
| [One enduring bit](Keep/README.md) | [Python](Keep/check.py) | [Transcript](Keep/results.txt) | [10](Keep/Keep.lean) | [Dependencies](Keep/Lean-log.txt) |
| [Counting and reversal](Counter/README.md) | [Python](Counter/check.py) | [Transcript](Counter/results.txt) | [12](Counter/Counter.lean) | [Dependencies](Counter/Lean-log.txt) |
| [Finite interaction](Contact/README.md) | [Python](Contact/check.py) | [Transcript](Contact/results.txt) | [7](Contact/Contact.lean) | [Dependencies](Contact/Lean-log.txt) |
| [Gravitational feedback](Stress/README.md) | [Python](Stress/check.py) | [Transcript](Stress/results.txt) | [10](Stress/Stress.lean) | [Dependencies](Stress/Lean-log.txt) |
| [Direct propagation](Replay/README.md) | [Python](Replay/check.py) | [Transcript](Replay/results.txt) | — | — |
| [Energy selection](Spectrum/README.md) | [Python](Spectrum/check.py) | [Transcript](Spectrum/results.txt) | [15](Spectrum/Spectrum.lean) | [Dependencies](Spectrum/Lean-log.txt) |
| [Periodic snapshots](Lattice/README.md) | [Python](Lattice/check.py) | [Transcript](Lattice/results.txt) | [12](Lattice/Lattice.lean) | [Dependencies](Lattice/Lean-log.txt) |
| [Observer test](Challenge/README.md) | [Python](Challenge/check.py) | [Transcript](Challenge/results.txt) | — | — |

[Interactive display](Demo/index.html) · [Node tests](Demo/test.js) · [Output](Demo/results.txt) · [Counter family](Counter/Family.md)

Each new theorem name has a compiler report. The verifier checks the 66 statements with warnings treated as errors, compares the logs with the source theorem lists, rejects proof placeholders and checks the reported dependencies against propositional extensionality, classical choice and quotient soundness.

The Lean files formalize parts of the mathematics. In particular, **ClockCounter.finiteCounter** combines the exact ideal orbit with a conditional resource and error bound. **StoredBit.persistentBit** combines hypotheses on travel and amplitude error. The physical choices, generator estimates, differential equations and enclosures are justified separately by written arguments and computations. A clean build does not turn them into one fully formalized physical theory.

The interval code uses outward enclosures for the stated estimates. The direct propagation, extrapolations and comparisons at selected settings are floating-point diagnostics. The small signed effect in Replay is below the resolution of the rigorous single-run bound. The Challenge probabilities are exact arithmetic on a proposed test. There are no physical observations in this archive. Packaging checks authenticate consistency with the recorded file list, without attesting to authorship or scientific validity.
