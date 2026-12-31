# R476 · How a finite system reads its own record

**Daniel John Murray · Bounded Observer · 31 December 2026 · Research draft**

[Plain-language overview](../Where-we-stand-R476.md) · [Interactive comparison](Inside.html) · [All 25 studies](../R452-R476.md) · [Replay report](../R476-replay.txt)

A relation invisible in separate sign readings can be made visible on two ordinary displays. This takes specific paths, timing and prepared probes. The result is a finite model calculation.

## Reading order

| Question | Argument |
|---|---|
| How is the comparison made inside the model? | [The writer, four calls and two ordinary signs](Main.md) |
| Do the displays work when every trial counts? | [Two-sided probability bounds and the timing test](Visible.md) |
| How does one reader work? | [Three bonds and a travelling probe](Loop.md) |
| Can the clock be included? | [A fixed step and a memory lower bound for reproducing every prefix](Clock.md) |
| What prevents a comparison? | [A conserved quantity for a whole class of paths](Sectors.md) |
| What if the question comes after preparation? | [An exact optimum under unrestricted charge-preserving measurements](Resources.md) |
| What can the original ring do quickly? | [The first visible change and two short tests](Small.md) |
| What if the wave meets the detector twice? | [Two encounters on a ring with no source or mirror](Twice.md) |

## Reproduce

Extract the entire bundle before running the checks. Keep Draft-R475 beside Draft-R476. Use Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 for the recorded environment. For compilation use the prepared formal tree detailed in the [first guide](../Draft-R452/README.md), including the specified Lean and Mathlib versions. The checks do not download dependencies.

From this folder run `python -B verify.py` for the [manifest](SHA256SUMS.txt), links and saved Lean reports. Use `python -B verify.py --numeric` to replay all ten calculations, or `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL` to rebuild the three Lean files as well. Both the full calculation and compilation are checked by comparing transcripts. Floating-point diagnostics can be sensitive to library versions.

| Source | Report and scope |
|---|---|
| [Pointer.lean](Pointer.lean) | [13 statements](Pointer-log.txt) on the two displays, the finite amplitudes and selected algebra |
| [Charge.lean](Charge.lean) | [16 statements](Charge-log.txt) on conserved signs, reference weights and the 99% comparison |
| [Schedule.lean](Schedule.lean) | [8 statements](Schedule-log.txt) including lag selection, overlap preservation and clock inequalities |
| [writer.py](writer.py) | [Replay of the earlier two coefficients](writer.txt) |
| [gate.py](gate.py) | [Enclosure of the reader phases and conservative error](gate.txt) |
| [complete.py](complete.py) | [Bounds with the detector, probes, source and mirror restored](complete.txt) |
| [visible.py](visible.py) | [Two-sided integer bounds for the two displays alone](visible.txt) |
| [audit.py](audit.py) | [Direct complex matrix checks](audit.txt) of the answers with and without restoration |
| [loop.py](loop.py) | [Fixed reader, repeated copies and timing](loop.txt) |
| [sectors.py](sectors.py) | [Exhaustive small graphs and controlled comparisons](sectors.txt) |
| [resource.py](resource.py) | [Exact brackets and small dense spectra](resource.txt) |
| [small.py](small.py) | [Short reads with new probe preparations](small.txt) |
| [ring.py](ring.py) | [Independent two-encounter experiment](ring.txt) including the wider guard that missed the intended certificate |

The Lean files cover selected claims. The graph, operator, spectral and propagation arguments connecting them are written proofs. There are no hardware observations in these tests. No conclusion about subjective experience or a unique law of nature follows from this construction.
