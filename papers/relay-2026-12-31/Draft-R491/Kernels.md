# What has been verified

**R491 · [Guide](README.md) · [Questions](Questions.in) · [Theorem names](comparator.json) · [Comparison](compare.py) · [Replay](verify.py)**

Ten named statements compiled with Lean warnings treated as errors. Their axiom reports use subsets of propext, Classical.choice and Quot.sound.

| Module | Count | Scope |
|---|---:|---|
| [Cancel](Cancel.lean) · [Log](Cancel-log.txt) | 2 | Least possible contribution to a finite convolution and cancellation of a nonzero finite kernel for finite differences of functions on real energies with values in a field. |
| [Lock](Lock.lean) · [Log](Lock-log.txt) | 3 | A fixed off-diagonal corner must vanish, strong induction on a coefficient recurrence with a central projection, and commutation from two zero corners. |
| [Station](Station.lean) · [Log](Station-log.txt) | 5 | An additive map permuting stage states preserves their sum. Scalar training loss, a per-cell inequality and its sum given the trace bounds, and equal conditional probabilities giving one-half success under equal priors. |

Both con-leche and con-ron accepted the ten exported targets. con-leche rejected the changed target replacing one half with one third in the last statement. The question file only supplies isolated temporary comparison targets.

The spectral and fixed algebra reductions, analyticity, purification, statistical guarantees, isometry implementations and classification are written proofs. The computational checks cover finite examples. The phase preparation check builds actual small Choi matrices. It does not construct the very large reference in the resource example. The interactive calculation was checked across 500 priors with nine budget combinations at each of four display widths. AI reviews are not independent scientific confirmation.
