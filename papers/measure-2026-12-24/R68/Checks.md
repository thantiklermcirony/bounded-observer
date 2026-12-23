# Checks and limits

[Overview](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Earlier edition](../R67/Inside-Recoil/Checks.md)

From the extracted Inside-Clockwork directory, with the dependencies below available, run

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/Inside-Recoil/verify.py --lean --display
python -B Baseline/Inside-ChargeTransfer/verify.py
```

The first command checks the file list, SHA-256 digests, local links, all 428 pinned files from R67 and ten new Python transcripts. The second adds the offline interface test under Node and ten Lean files. The final commands independently replay R67 and its charge-transfer follow-up. Each package has its own verifier. The code needs no network connection.

The recorded environment uses Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0. The older R62 replay additionally uses SymPy 1.14.0 and mpmath 1.3.0. Use Node 24.22.1 and Lean 4.37.0-rc2 on PATH with compiled Mathlib at commit `6ab08a033f29692d52a38863426c26b85ddbd89e` on LEAN_PATH. Installed runtimes and libraries are separate. Transcript comparison is exact after trimming, so investigate any difference in versions or formatting.

| Chapter | Calculation | Transcript | Lean statements | Dependencies |
|---|---|---|---:|---|
| [Geometry and information loss](Tensor/README.md) | [Python](Tensor/check.py) | [Output](Tensor/results.txt) | [8](Tensor/Tensor.lean) | [Log](Tensor/Lean-log.txt) |
| [Infinite future and cubic wait](Return/README.md) | [Python](Return/check.py) | [Output](Return/results.txt) | [9](Return/Return.lean) | [Log](Return/Lean-log.txt) |
| [Moving clocks and stress](Meeting/README.md) | [Python](Meeting/check.py) | [Output](Meeting/results.txt) | [6](Meeting/Meeting.lean) | [Log](Meeting/Lean-log.txt) |
| [Internal law and mean recoil](Record/README.md) | [Python](Record/check.py) | [Output](Record/results.txt) | [9](Record/Record.lean) | [Log](Record/Lean-log.txt) |
| [Exact energy sectors and timing](Shell/README.md) | [Python](Shell/check.py) | [Output](Shell/results.txt) | [6](Shell/Shell.lean) | [Log](Shell/Lean-log.txt) |
| [Relative elapsed time and overlap](Ages/README.md) | [Python](Ages/check.py) | [Output](Ages/results.txt) | [6](Ages/Ages.lean) | [Log](Ages/Lean-log.txt) |
| [Launch to contact](Flight/README.md) | [Python](Flight/check.py) | [Output](Flight/results.txt) | [6](Flight/Flight.lean) | [Log](Flight/Lean-log.txt) |
| [Causal range and load](Horizon/README.md) | [Python](Horizon/check.py) | [Output](Horizon/results.txt) | [13](Horizon/Horizon.lean) | [Log](Horizon/Lean-log.txt) |
| [Ordered and reordered links](Lapse/README.md) | [Python](Lapse/check.py) | [Output](Lapse/results.txt) | [16](Lapse/Lapse.lean) | [Log](Lapse/Lean-log.txt) |
| [Moving reader and cost](Front/README.md) | [Python](Front/check.py) | [Output](Front/results.txt) | [9](Front/Front.lean) | [Log](Front/Lean-log.txt) |

[Offline display](Demo/index.html) · [Node test](Demo/test.js) · [Output](Demo/results.txt)

There are **88 new Lean statements**. The verifier compares the declared theorem names to the compiler reports, rejects proof placeholders and checks the reported dependencies against the standard set of propositional extensionality, classical choice and quotient soundness. Each chapter states the scope of its formalization. In particular, the differential geometry, interval solver, spectral estimates, collision design and their physical interpretation are not collectively formalized in Lean.

The numerical work uses exact rational or integer checks, interval enclosures for designated constants and separate floating-point diagnostics. The browser uses a floating-point integration for waiting times. It displays the certified cutoff to limited precision and the central value of the six-stream travel integral. No experimental data are included. The digest verifies packaged bytes against the published list, without authenticating authorship.
