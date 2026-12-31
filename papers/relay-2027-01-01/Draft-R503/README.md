# When do local records settle a joint question?

**Daniel John Murray · Bounded Observer · R503 · 31 December 2026 · Local research draft**

[Start in plain language](../Where-we-stand-R503.md) · [Proof map](Kernels.md) · [Checks](../R503-replay.txt)

The project asks which features of a world can be recovered by observers inside it. This study starts at a point where that question can go either way. Two laboratories have enough data to agree on every local comparison. Can they still be wrong about the whole?

## Read these first

1. [One joint question](Shared.md) gives a four-dimensional example, two formal equivalences, a filter experiment and its finite-sampling limit. [Lean source](One.lean) · [Local tables](hidden.txt) · [Filter trials](filters.txt).
2. [What unlimited copies can settle](Copies.md) shows exactly when a simultaneous sign change survives all local real operations and messages. An independent calibrated reference fixes it. [Calculations](copies.txt).
3. [How much to spend on the reference](Reference.md) solves the fixed allocation problem. At equal strengths in the example, splitting ten pairs five and five beats spending nine on targets and one on calibration. [Calculations](reference.txt).
4. [When the next measurement is a choice](Adaptive.md) gives the exact adaptive optimum with the same resources. [Calculations](adaptive.txt).
5. [Can the observers calibrate their own reference?](Record.md) connects the decision task to the physical cost of a record held elsewhere. [Calculations](record.txt).
6. [A second proof and a route to One Law](Products.md) covers arbitrary operator-norm-one skews in matrices and explains the missing normalization of a loop. [Calculations](products.txt).

The principal theorem starts from finite real algebras with a given split and operations. It locates a condition equivalent to reconstructing all symmetric readings in the generated algebra. It leaves the physical origin of that condition open. The two-copy note assumes the full real matrix model and a fixed separation of the laboratories. It explores how changing access changes the answer.

## Companion study on clocks

R502 asked whether timing information could be checked using only the order in which marks arrive. These notes test that argument when the arrival law has finite support or a timer must be realized inside a device. Their hypotheses are separate from the two-laboratory result.

| Question | Finding within the specified model | Calculation |
|---|---|---|
| [How close can a finite clock get?](Shape.md) | For a rotating sign the best squared residual has a leading term proportional to the inverse square of the number of possible times. The proof gives the next term too. | [Shape](shape.txt) |
| [What if the clock cannot reuse a mark?](Draw.md) | A naive score can give a negative squared error. The corrected calculation handles finite sampling. A second, trapezoidal rule can be exact for a spin yet have an unavoidable error of order $N^{-4}$ for a full set of signs with three or more distinct energies. | [Draw](draw.txt) |
| [Can each pair of energies agree while the whole rule fails?](Cayley-check.md) | In a separate weighted score each pair can reach one individually. For equally weighted levels 0, 1 and 2 the joint maximum is about 0.968405481215. A unique channel attains it. | [Channel](cayley.txt) |
| [How much clock does an observer need?](Cursor.md) | At 32 slots and a single finish tick, devices using 1,087 and 6,512 clock dimensions respectively give the same ordinary averages. A coherent comparison of schedules separates them. The minima refer to specified repeated-tick models. | [Clock](cursor.txt) |

These are model calculations. All examples are synthetic. The work was prepared and checked with AI assistance. External mathematical review and physical tests are still needed. The prior public programme is [here](https://github.com/thantiklermcirony/bounded-observer/blob/main/README.md).

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R503 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all eleven calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and one BLAS thread. The scripts use only synthetic data.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The prepared project must include the built InsideKernel.Tensor module. The verifier checks the original kernel source digest. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
