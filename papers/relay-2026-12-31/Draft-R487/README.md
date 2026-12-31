# R487 · Three readings and the cost of a clock

**Daniel John Murray · Bounded Observer · 31 December 2026 · Local research draft**

[Plain overview](../Where-we-stand-R487.md) · [Interactive forecast](Delay.html) · [Formal scope](Kernels.md) · [Replay receipt](../R487-replay.txt) · [All 36 studies](../R452-R487.md)

The first result recovers a property of the hidden dynamics under explicit assumptions. The last asks whether a reader that obeys an additional conservation law can supply the proposed experiment. The answer depends on which parts of the apparatus evolve during a delay.

| Question | Proof for review | Check |
|---|---|---|
| Can three delays determine all the others? | [Paired eigenphases](Main.md) | [Weighted equality and matching](Pairs.lean) |
| How many different answers can two pairs give? | [Classification](Doubles.md) | [Circuit](family.py) · [Results](family.txt) |
| What prediction survives imperfect readings? | [A held-out fourth delay](Forecast.md) | [Test](forecast.py) · [Results](forecast.txt) |
| How much of the hidden structure survives? | [Stability and a failed bound](Near.md) | [Search](near.py) · [Results](near.txt) |
| Can the visits conserve the clock's own energy? | [Two schedules and a finite cost](Resource.md) | [Ladders](resource.py) · [Results](resource.txt) |

## Reproduce in a trusted working copy

Keep the extracted study folders together. Two calculations import the [R486 circuit](../Draft-R486/clock.py). In Draft-R487 run `python -B verify.py` with assertions enabled for the [manifest](SHA256SUMS.txt), document links and axiom reports. Use `python -B verify.py --numeric` to replay the four simulations and arithmetic checks. The recorded environment is Python 3.11.9 and NumPy 2.3.3 with one BLAS thread. The interactive page is self-contained.

Add `--lean PATH_TO_PREPARED_FORMAL` to rebuild all four Lean modules in temporary storage. The [project](../Draft-R452/README.md) must have Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e prepared. The verifier checks the inherited source pin as well. These four modules import Mathlib directly.

With leanexport, con-leche and con-ron available in the toolchain, add `--compare` to the compiler command for two additional comparisons and a changed-conclusion control. [See the exact scope](Kernels.md). All devices here are mathematical examples. No measurements from nature are included.
