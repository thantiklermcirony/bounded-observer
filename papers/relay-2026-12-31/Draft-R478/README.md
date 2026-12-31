# R478 · What the clocks leave behind

**Daniel John Murray · Bounded Observer · 31 December 2026 · Local research draft**

[Plain-language overview](../Where-we-stand-R478.md) · [Try the clock test](Together.html) · [Main paper](Main.md) · [All 27 studies](../R452-R478.md) · [Replay receipt](../R478-replay.txt)

What can several readers tell one another when no one knows what time it is? In one fixed quantum model there is an exact condition on the hidden times. The answer for a single reader in [R477](../Draft-R477/Main.md) can change when a second reader is present. The assumptions on their times matter.

## Follow the evidence

| Question | Argument | Calculation and transcript |
|---|---|---|
| Why does a reading depend on its launch? | [Two ordinary signs](Direct.md) | [Full display calculation](direct.py) · [Log](direct.txt) |
| How good can two readers be? | [Optimization at a shared tick](Choice.md) | [Intervals and comparison](choice.py) · [Log](choice.txt) |
| Which combinations survive averaging? | [Clock theorem and timing slips](Clock.md) | [Phase and propagation tests](clock.py) · [Log](clock.txt) |
| What if one device runs longer? | [Exact moments and launch conventions](Moments.md) | [Agreement and delays](moments.py) · [Log](moments.txt) |
| Can simultaneous readers become reliable? | [Long-window population limit](Population.md) | [Signal bounds](band.py) · [Log](band.txt) |
| What works at every starting tick? | [Reader with a finite budget](Read.md) | [Exact decision](reader.py) · [Log](reader.txt) · [Full motion check](physical.py) · [Log](physical.txt) |
| Can we infer which clocks were shared? | [Reconstruction and finite example](Inverse.md) | [Filter and synthetic trial](inverse.py) · [Log](inverse.txt) |

The two spin–display preparations exchange the two spin eigenstates. Use the convention in [Moments](Moments.md) for the finite reader and [Clock](Clock.md) for the reconstruction. The browser page computes subset sums directly and displays the checked device counts and recorded synthetic votes.

## Machine checks

* [Rates](Rates.lean) and [10 reports](Rates-log.txt) cover subsets, signed projections and selected converse steps.
* [Shared](Shared.lean) and [11 reports](Shared-log.txt) cover score identities and arithmetic.
* [Window](Window.lean) and [9 reports](Window-log.txt) cover finite margins and device counts.
* [Recovery](Recovery.lean) and [8 reports](Recovery-log.txt) cover filter identities and decision bounds.

These 38 statements check parts of the derivations. The physical reduction, spectral arguments and probability estimates include written proofs. The calculations use integer intervals or rational arithmetic where specified. Dense propagation, weight proposals and synthetic draws also use floating point. There are no observations of a physical apparatus.

## Reproduce

Extract the entire archive. In this folder run `python -B verify.py` for the [manifest](SHA256SUMS.txt), local links and saved reports. Add `--numeric` to replay eight calculation transcripts. For the full check run `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL` with the [prepared tree](../Draft-R452/README.md). The [verifier](verify.py) uses an existing installation. The reference environment uses Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, one BLAS thread and Lean 4.37.0-rc2 with pinned Mathlib. Numerical transcripts may depend on library versions.
