# R485 · Does the box keep a record?

**Daniel John Murray · Bounded Observer · 31 December 2026 · Local draft for review**

[Start here](../Where-we-stand-R485.md) · [Interactive comparison](Return.html) · [Full guide](../R452-R485.md) · [Verification ledger](Kernels.md) · [Replay log](../R485-replay.txt)

The first experiment uses two readings of one pair. The second compares whole experiments on independently prepared devices. The final group studies what observers can do with a separate class of devices that discard their environment on every call. The assumptions differ across groups.

| Question | Written argument | Reproduction |
|---|---|---|
| Can a fixed table of reversible motions explain every history? | [Three calls](Main.md), [weaker equilibrium](Balance.md), [error bound](Stability.md) | [Matrices and counterexample](signs.py) · [Results](signs.txt) |
| Could we implement the small example? | [Five-qubit design](Bench.md) | [Circuit generator](bench.py) · [Predictions](bench.txt) |
| How long can the register look like fresh noise? | [Sharp horizon](Horizon.md) | [Late examples](delay.py) · [Tests](delay.txt) |
| Can every individual journey lose the signal while many carriers keep it? | [Stationary devices](Stationary.md) | [Construction](stationary.py) · [Code checks](stationary.txt) |
| How can we measure storage after a level empties? | [Recurrent part](Recurrent.md) | [Examples](recurrent.py) · [Results](recurrent.txt) |
| Is a Bell violation protected across arbitrary histories? | [Uniform versus pointwise](Correlations.md) | [Tests](correlations.py) · [Results](correlations.txt) |
| Can a draining level save a journey? | [Three-level classification](Transient.md) | [Tests](transient.py) · [Results](transient.txt) |

## Replay

Keep the extracted directories together. Open Return.html locally or run `python -B verify.py` in Draft-R485 from a trusted working copy to check [file digests](SHA256SUMS.txt), links and axiom reports. Add `--numeric` to reproduce the seven calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 with one BLAS thread. The circuit script itself needs only Python's standard library.

Run `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL` for a compiler replay. Use the prepared [formal project](../Draft-R452/README.md) with InsideKernel.Law built, Lean 4.37.0-rc2 and Mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e. The verifier checks a combined digest of 28 kernel source files, the toolchain and Mathlib pin. It recompiles the six new modules with warnings as errors in a temporary directory, up to three simultaneously. No source or theorem from the anonymous repository is required.

| Formal file | Theorems | Axiom reports |
|---|---:|---|
| [LawSign](LawSign.lean) | 3 | [Log](LawSign-log.txt) |
| [Alarm](Alarm.lean) | 3 | [Log](Alarm-log.txt) |
| [Defect](Defect.lean) | 7 | [Log](Defect-log.txt) |
| [Span](Span.lean) | 8 | [Log](Span-log.txt) |
| [Mirror](Mirror.lean) | 4 | [Log](Mirror-log.txt) |
| [Pairing](Pairing.lean) | 3 | [Log](Pairing-log.txt) |

For the [extra comparison](Kernels.md), append `--compare` to the compiler command. This requires leanexport, con-leche and con-ron in the toolchain and temporary space for three exports. Run Python without optimization so all assertions are checked. The calculations concern mathematical models. No lab data are included.
