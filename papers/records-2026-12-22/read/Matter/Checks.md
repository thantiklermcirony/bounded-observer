[All studies](../../ORDER.md) · [Original source](../../collection/Matter/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproducing the selection argument

[Overview](README.md) · [Mathematical proof](Selection.md) · [Source data](Evidence.md) · [Verification script](../../collection/Matter/verify.py) · [Manifest](../../collection/Matter/SHA256SUMS.txt)

## Run

Extract the complete archive, enter Matter and use a standard Python 3.12 interpreter. The new numerical checks require only the standard library. For Lean use version 4.37.0-rc2 and Mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e with compiled dependencies on LEAN_PATH. The previous chapter adds its [own dependencies](../Learning/Checks.md).

    python -B verify.py
    python -B verify.py --lean
    python -B verify.py --lean --previous

Each command checks the available manifest, local paper links, original file digests, saved formal logs, six numerical outputs and the chart's boundary and mass inputs. It also runs the earlier matter calculation. The second adds Lean recompilation with warnings as errors. The third repeats the previous chapter's default tests. Individual earlier chapters retain their own verifiers. Output comparisons use the tested formatting and can vary in the last printed digit on other platforms.

## Audit in order

| Check | What it establishes |
|---|---|
| [orbit.py](../../collection/Matter/orbit.py) · [output](../../collection/Matter/orbit.txt) | Generate all sorted signed orbit rows below the small-size ceilings. Solve the integer restriction equations under the cost bound. Finite samples at larger sizes support the independent all-size proof. |
| [audit.py](../../collection/Matter/audit.py) · [output](../../collection/Matter/audit.txt) | Cross-check every small row by generating ordered tuples and directly counting restricted characters. The range 0 through 4 is sufficient since the cost is at least the square of the width. |
| [Cut.lean](../../collection/Matter/Cut.lean) · [log](../../collection/Matter/Cut-log.txt) | Seven results including the integer reductions at four and five axes and the large-size exponential bound. The enumerated rows, costs and restrictions enter as hypotheses. |
| [Pairing.lean](../../collection/Matter/Pairing.lean) · [log](../../collection/Matter/Pairing-log.txt) | Nine results on the alternating recurrence, odd size, counts and minimum. The supplied recurrence comes from charge restriction in the paper. |
| [spectrum.py](../../collection/Matter/spectrum.py) · [output](../../collection/Matter/spectrum.txt) | Explicit charges, conjugate pairings, anomaly diagnostics, allowed extra complete pairs and the two-direction counterexample. |
| [counter.py](../../collection/Matter/counter.py) · [output](../../collection/Matter/counter.txt) | Alternative charge assignments with Yukawa couplings and anomaly cancellation that violate full permutation symmetry. |
| [tests.py](../../collection/Matter/tests.py) · [output](../../collection/Matter/tests.txt) | Calculations on the published W-decay, OPAL and Higgs summaries. These use experimental inputs as stated in the paper. |
| [running.py](../../collection/Matter/running.py) · [output](../../collection/Matter/running.txt) | One-loop mismatch, exact charge coefficients, finite pair budget, mass spread, a constructed repair and input sensitivity. |

The earlier [paper](Matter.md), [code](../../collection/Matter/matter.py) and [formal source](../../collection/Matter/Matter.lean) are preserved with the exact hashes in the 20 December collection *The Measure From Inside*. The new argument does not depend on the rejected identification of the optimal mixing score with measured quark mixing.

The [interactive page](../../collection/Matter/index.html) runs offline. In the tested browser all 15 components, 24 choices of size and repetition, and 101 slider settings were exercised. The two new Lean files contain 16 statements, with only standard axioms in the logs. No part of the verification turns the symmetry premise, ultraviolet behavior, experimental interpretation or numerical coupling hypothesis into a theorem of nature.
