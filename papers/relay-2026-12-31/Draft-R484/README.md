# R484 · What survives every journey?

**Daniel John Murray · Bounded Observer · Local review copy · 31 December 2026**

[Start in plain language](../Where-we-stand-R484.md) · [Try the two devices](Memory.html) · [Main theorem](Main.md) · [Check record](Kernels.md) · [Full collection](../R452-R484.md)

The motivating question came from [the Langlands comparison](../Draft-R483/Langlands.md). How much of an underlying law does a complete collection of limited observations determine? Nothing here assumes an arithmetic conjecture. The physical setting is the [R481 carrier and storage model](../Draft-R481/Capacity.md).

| Question | Argument | Calculation | Saved output |
|---|---|---|---|
| Can two devices agree on every pair of histories but protect different memories? | [Counterexample](Every-pair.md) | [AllWords](AllWords.py) | [Eight joint images](AllWords.txt) |
| Can two simultaneous carriers diagnose every storage size? | [Paper](Main.md) | [Reader](reader.py) | [Eight devices](reader.txt) |
| Can the observers exploit what they learned? | [Bell criterion](Access.md) | [Preparation](access.py) | [Exact correlations](access.txt) |
| How does finite waiting change the answer? | [Symmetric clock](Clock.md) | [Alternating tensors](clock.py) | [Thresholds](clock.txt) |
| Can the clock work without inverses? | [Forward clock](Forward.md) | [Squared norm](forward.py) | [Finite trajectories](forward.txt) |
| Can irreversible noise preserve the result? | [Unital channels](Noise.md) | [Examples](noise.py) | [Boundary](noise.txt) |
| What if all moves commute up to phases? | [Phase recovery](Scalar.md) | [Tables](scalar.py) | [Finite checks](scalar.txt) |
| Can we recover arbitrary fixed moves? | [Full classification](Orientation.md) | [Contractions](orientation.py) | [Adaptive search](orientation.txt) |

## Formal scope and replay

Keep the extracted directories together. Use a trusted working copy. Run `python -B verify.py` inside Draft-R484 to check [hashes](SHA256SUMS.txt), local links and 24 axiom reports. Add `--numeric` to replay the eight calculation transcripts. This copy uses Python 3.11.9 with NumPy 2.3.3 and single-threaded BLAS.

Run `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL` for the complete ordinary replay. Use the prepared [formal project](../Draft-R452/README.md) with Lean 4.37.0-rc2 and Mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e. The verifier checks these pins and compiles the modules with warnings as errors in a temporary directory, up to three simultaneously. The modules import Mathlib or one another. They require no anonymous project code.

| Formal file | Statements | Axiom reports |
|---|---:|---|
| [Gate](Gate.lean) | 8 | [Log](Gate-log.txt) |
| [Filter](Filter.lean) | 3 | [Log](Filter-log.txt) |
| [Label](Label.lean) | 4 | [Log](Label-log.txt) |
| [Barrier](Barrier.lean) | 5 | [Log](Barrier-log.txt) |
| [Ledger](Ledger.lean) | 4 | [Log](Ledger-log.txt) |

For the additional eight-target check, append `--compare` to the compiler command. This requires leanexport, con-leche and con-ron in the toolchain, and temporary space for the exports. See [exact scopes, initial mismatch and negative control](Kernels.md). The two checks use the same local installation. They do not replace mathematical review of the specifications. The general results are written arguments. The tests use synthetic models.
