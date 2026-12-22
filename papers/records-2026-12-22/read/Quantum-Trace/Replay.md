[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Trace/Replay.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Replay and scope of verification

[Guide](README.md) · [Verifier](../../collection/Quantum-Trace/verify.py) · [Checksums](../../collection/Quantum-Trace/SHA256SUMS.txt) · [Earlier replay instructions](../Autonomous-Reader/Replay.md)

Extract the seven folders together. In Quantum-Trace run the following with assertions enabled. The reference environment for the earlier simulations used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

Add **--previous** to replay the six earlier editions. To recompile the selected formal proofs against the external Lean 4.37.0-rc2 environment with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies on the search path, use

    python -B verify.py --lean --previous

The manifest compares the seven directories against the archived payload. It excludes its own file. The older manifests remain in their respective folders. The verifier compares text outputs exactly after line-ending normalization. A numerical difference on another platform needs investigation.

| Check | Scope |
|---|---|
| [Trace.lean](../../collection/Quantum-Trace/Trace.lean) and [axiom reports](../../collection/Quantum-Trace/Trace-log.txt) | 12 statements on ordered products, one cancellation, the growth inequality, decision margins and error composition, including the perturbed laws |
| [joint.py](../../collection/Quantum-Trace/joint.py) and [results](../../collection/Quantum-Trace/joint.txt) | Rational bounds on constants, field errors, gate strength, state distance and joint probability |
| [cells.py](../../collection/Quantum-Trace/cells.py) and [results](../../collection/Quantum-Trace/cells.txt) | Rational bounds on timing, field motion, memory error and resources |
| [meter.py](../../collection/Quantum-Trace/meter.py) and [results](../../collection/Quantum-Trace/meter.txt) | Independent meter estimates, including a floating point Fourier comparison and quadrature |

The previous six chapters contain 169 selected Lean statements and 51 numerical replays. This edition brings the totals to **181 selected statements and 54 calculation replays**. These counts describe the verification work. They are not counts of independent physical predictions.

The continuum field arguments, convergence estimates, quantum domains, spectral calculus, state norm estimates, physical implementations and interpretations are human-readable arguments for review. Lean checks selected mathematical implications only. None of the scripts evolves the enormous quantum device. The bounds in the two main examples are calculated from inequalities.

An internal audit identified an invalid reordering of the clock and the field comparison in an earlier draft. [Decision, section 4](Decision.md) keeps them in order. The corresponding algebra is checked in the first two Lean statements. The corrected gate factor is 4 in place of the earlier factor of pi. The quoted probabilities use the corrected, larger error allowance. Internal review is not external peer review.
