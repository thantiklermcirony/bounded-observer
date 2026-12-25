[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R137/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Reproduce R137

[Paper](README.md) · [Interactive results](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R137/index.html) · [Verifier](../../../papers/signal-2026-12-25/Inside-R137/verify.py) · [File manifest](../../../papers/signal-2026-12-25/Inside-R137/SHA256SUMS.txt)

Extract to a clean folder. Run from Inside-R137 with Python assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The portable command checks file hashes, local Markdown destinations, math delimiters and saved axiom reports. Default mode adds the eight Python replays listed below. Lean mode recompiles with warnings treated as errors and checks all dependency reports. Browser mode requires Playwright and a Chromium browser. The reference environment uses Python 3.12.14, Lean 4.37.0-rc2 and mathlib at revision 6ab08a033f29692d52a38863426c26b85ddbd89e, compiled and on LEAN_PATH. Install those tools separately. No network is needed to replay once set up. Differences in numerical libraries can affect floating point transcripts.

| Lean file | Statements | Formal scope |
|---|---:|---|
| [Law](../../../papers/signal-2026-12-25/Inside-R137/Law/Law.lean) | 18 | Two reaction patterns, some exclusions, errors, overlaps, reader ratios, recurrence, finite energy relation and cost comparison |
| [Flight](../../../papers/signal-2026-12-25/Inside-R137/Flight/Flight.lean) | 4 | Current identity and implication from mean agreement, local velocity and conditional clock algebra |
| [Grid](../../../papers/signal-2026-12-25/Inside-R137/Extension/Grid.lean) | 7 | Repeated binary sums and exact divisibility and cost on an integer grid |

The 29 statements include supporting steps. Printed dependencies are restricted to subsets of propext, Classical.choice and Quot.sound. The complete combinatorial classification, interpretation of reaction labels, probability model, multi-direction proof, unitary construction and empirical conclusions are outside Lean.

**Eight script runs**

1. [Top-parent pairings](../../../papers/signal-2026-12-25/Inside-R137/Rank/check.py) with an exact incidence solver and strict feasibility test.
2. [Full classification](../../../papers/signal-2026-12-25/Inside-R137/Rank/all_shapes.py), importing that solver. Counts include labelled variants.
3. [Joined reactions](../../../papers/signal-2026-12-25/Inside-R137/Law/check.py), with 126 patterns, readers, support and missing-row checks.
4. [Flight](../../../papers/signal-2026-12-25/Inside-R137/Flight/check.py), with the collision blocks, exact charge recovery, numerical unitarity and current comparisons.
5. [Finite resolution](../../../papers/signal-2026-12-25/Inside-R137/Extension/check.py), with integer checks and log diagnostics.
6. [Directions](../../../papers/signal-2026-12-25/Inside-R137/Directions/check.py), with order tests, finite expansions and a coarse counterexample.
7. [Interacting walk](../../../papers/signal-2026-12-25/Inside-R137/Local/check.py), including numerical wave and amplitude checks.
8. [Calcium comparison](../../../papers/signal-2026-12-25/Inside-R137/Evidence/check.py), with transcribed inputs. Check the linked primary paper for source data and experimental caveats.

All matching transcripts are beside their scripts. The browser tests both rosters, every reader pair, two propagation comparisons and five near returns at four viewport widths. The archive digest is stored alongside the zip.
