# R486 · Reading an unseen clock

**Daniel John Murray · Bounded Observer · 31 December 2026 · Local draft**

[Plain overview](../Where-we-stand-R486.md) · [Interactive experiment](Clock.html) · [Proof ledger](Kernels.md) · [All 35 studies](../R452-R486.md) · [Verification receipt](../R486-replay.txt)

What part of a machine could an observer reconstruct without ever looking inside? Start with [the four observations](Main.md). Then see what becomes visible through [an extra discarded visit](Echo.md). The papers below use different controls, starting conditions and memory assumptions.

| Question | Argument | Reproduction |
|---|---|---|
| Which motion is forced by saturating the comparison? | [Clock theorem](Main.md), [midpoint test](Echo.md) | [Direct quantum simulation](clock.py) · [Results](clock.txt) |
| Can a passive classical counter explain the readings? | [Inequality and proposed experiment](Test.md) | [Checks](witness.py) · [Results](witness.txt) |
| Can one observer measure a clock without resetting it? | [Count challenge](Single.md) | [Synthetic trial](single.py) · [Results](single.txt) |
| When does an ignored call change nothing, for all histories? | [R485 supplement](Silent.md) | [Sharp examples](silent.py) · [Results](silent.txt) |
| Can the range of energies replace a memory cap? | [Resonant ladders](Energy.md) | [Small devices](energy.py) · [Results](energy.txt) |
| What do short calibration records tell us about future errors? | [Predictive rank](Rank.md) | [Interval checks](rank.py) · [Results](rank.txt) |
| Why can an exchange test use a mixture of original paths? | [R411 verification](Paths.md) | [Exact regression](paths.py) · [Results](paths.txt) |

## Replay in a trusted copy

Keep the extracted folders together. In Draft-R486 run `python -B verify.py` to verify the [manifest](SHA256SUMS.txt), links and axiom reports. Add `--numeric` for the seven calculation transcripts. Use Python with assertions enabled. The recording environment used Python 3.11.9 with NumPy 2.3.3, SciPy 1.16.2 and a single BLAS thread. The silent test reuses a basis generator from Draft-R485. The interactive experiment uses no network resources.

Run `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL` to include the compiler. The [formal project](../Draft-R452/README.md) needs InsideKernel.Law built and the pinned dependency tree. The verifier checks the combined digest of 28 source modules, Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. In a temporary directory it rebuilds the earlier Span module and the four study modules, up to three at a time.

Append `--compare` to the compiler command to repeat the two verified comparisons and the negative control. This needs leanexport, con-leche and con-ron and temporary space for three exports. The [ledger](Kernels.md) distinguishes each formal result from its mathematical and physical interpretation. The complete proof of the physical clock theorem is presented for review on paper.
