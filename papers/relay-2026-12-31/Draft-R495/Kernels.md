# What is formal here?

[Guide](README.md) · [Names](comparator.json) · [Question types](Questions.in) · [Export checks](compare.py) · [Replay](verify.py)

Both con-leche and con-ron accepted all ten exported answers. A control changed the lower accuracy threshold from 6888208 to 6888209 in ten-millionths and con-leche detected the mismatch. All ten Lean reports list propext, Classical.choice and Quot.sound.

| Module | Formal coverage |
|---|---|
| [Bellman](Bellman.lean) · [4 reports](Bellman-log.txt) | Induction propagating a residual bound for an arbitrary order-preserving, translation-equivariant operator with bounded potential, a scalar span inequality and both contrast-to-accuracy implications |
| [Sample](Sample.lean) · [6 reports](Sample-log.txt) | Normalization, affine support identity, chord lower bound, contrast feasibility, scaling identity and reflection |

The physical reduction, maximizing isometry, concavity, existence of the long-run limit and stationary control are written arguments. [Exact rational replay](certify.py) checks the numerical premises in Python. Lean does not establish the correctness of that implementation or the underlying model.
