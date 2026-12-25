[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R135/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Reproduce R135

[Paper](README.md) · [Interactive page](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R135/index.html) · [Verifier](../../../papers/signal-2026-12-25/Inside-R135/verify.py) · [File manifest](../../../papers/signal-2026-12-25/Inside-R135/SHA256SUMS.txt)

Extract the complete archive to a clean folder and run from Inside-R135 with Python assertions enabled. Choose a level of verification.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

Portable checks the digests, local Markdown links and dependency reports. The default adds eight offline Python replays against saved transcripts. The third also runs Lean with warnings treated as errors. The last adds Playwright checks at four viewport widths. The reference environment uses Python 3.12.14, Lean 4.37.0-rc2 and compiled mathlib at revision 6ab08a033f29692d52a38863426c26b85ddbd89e through LEAN_PATH. Numerical diagnostics can depend on the host math library. The published paper inputs are given with their sources. No third-party dataset or network connection is required for the offline replay.

| Lean source | Reports | Exact formal scope |
|---|---:|---|
| [Frame](../../../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean) | 21 | Energy comparisons, conics, gain calibration, clock pairing, three-body algebra, finite errors, a two-frame exchange and a conditional common-field theorem |
| [Ledger](../../../papers/signal-2026-12-25/Inside-R135/Ledger/Ledger.lean) | 6 | Anchor-coordinate extension, symmetry, a scale witness and uniqueness from a rank loss with the stated conditions |
| [Beams](../../../papers/signal-2026-12-25/Inside-R135/Beams/Beams.lean) | 16 | Directed exchange identities, a connected walk, propagation and a common shell |
| **Total** | **43** | Includes algebraic steps |

Saved reports must match the printed theorem names exactly. The only permitted dependencies in these reports are subsets of propext, Classical.choice and Quot.sound. The energy accounting interpretation, positive Gram factor argument, identification of physical clocks, field coupling, response of a finite packet and interpretation of experiments are written arguments outside Lean. The path from raw data to the proposed hypotheses needs independent validation.

The numerical files cover [motion laws and frequency ratios](../../../papers/signal-2026-12-25/Inside-R135/Frame/check.py), [a full balance example](../../../papers/signal-2026-12-25/Inside-R135/Frame/witness.py), [geometry](../../../papers/signal-2026-12-25/Inside-R135/Ledger/check.py), [beam contrasts](../../../papers/signal-2026-12-25/Inside-R135/Beams/check.py), [clocks](../../../papers/signal-2026-12-25/Inside-R135/Ticks/check.py), [quantum and force comparisons](../../../papers/signal-2026-12-25/Inside-R135/Charge/check.py), [published inputs](../../../papers/signal-2026-12-25/Inside-R135/Evidence/check.py) and [a second calibration](../../../papers/signal-2026-12-25/Inside-R135/Evidence/scale.py). Replaying a transcription does not independently verify the experimental instruments. The synthetic calculations were constructed to check the mathematics.
