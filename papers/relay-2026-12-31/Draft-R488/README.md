# R488 · A finite clock shared between signals

**Daniel John Murray · Bounded Observer · 31 December 2026 · Research draft**

[Start here](../Where-we-stand-R488.md) · [Interactive ladder](Ladder.html) · [Formal coverage](Kernels.md) · [Replay receipt](../R488-replay.txt) · [All 37 studies](../R452-R488.md)

The [short-delay theorem](Main.md) gives a lower bound on the clock behind several comparisons under an energy conservation rule and a specified visit order. The ideal experiment holds the carriers fixed while the register advances. The [internal machine](Inside.md) encodes a relative phase in an offset under one static generator. It does not use common free evolution as the timing signal.

| Question | Written argument | Reproduction |
|---|---|---|
| Which responses are forced by the short tests? | [Single and multiple pairs](Main.md) | [Exact algebra](Speed.lean) |
| How large must the device be? | [Energy and rank](Capacity.md) | [Counting](Line.lean) · [Circuits](ladder.py) · [Output](ladder.txt) |
| Which other devices could fool the experiment? | [Two counterexamples](Rivals.md) | [Circuits](rivals.py) · [Output](rivals.txt) |
| What survives imperfect readings? | [Proposed tests](Errors.md) | [Finite cases](depth.py) · [Output](depth.txt) |
| Can the observer carry out the comparison inside a device? | [Fixed generator](Inside.md) | [Simulation](autonomous.py) · [Output](autonomous.txt) |

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R488 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all four calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and one BLAS thread. The scripts use only synthetic data. The HTML page needs no network access.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](../Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
