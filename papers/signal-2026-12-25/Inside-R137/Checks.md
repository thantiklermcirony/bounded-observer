# Reproduce R137

[Paper](README.md) · [Interactive results](index.html) · [Verifier](verify.py) · [File manifest](SHA256SUMS.txt)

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
| [Law](Law/Law.lean) | 18 | Two reaction patterns, some exclusions, errors, overlaps, reader ratios, recurrence, finite energy relation and cost comparison |
| [Flight](Flight/Flight.lean) | 4 | Current identity and implication from mean agreement, local velocity and conditional clock algebra |
| [Grid](Extension/Grid.lean) | 7 | Repeated binary sums and exact divisibility and cost on an integer grid |

The 29 statements include supporting steps. Printed dependencies are restricted to subsets of propext, Classical.choice and Quot.sound. The complete combinatorial classification, interpretation of reaction labels, probability model, multi-direction proof, unitary construction and empirical conclusions are outside Lean.

**Eight script runs**

1. [Top-parent pairings](Rank/check.py) with an exact incidence solver and strict feasibility test.
2. [Full classification](Rank/all_shapes.py), importing that solver. Counts include labelled variants.
3. [Joined reactions](Law/check.py), with 126 patterns, readers, support and missing-row checks.
4. [Flight](Flight/check.py), with the collision blocks, exact charge recovery, numerical unitarity and current comparisons.
5. [Finite resolution](Extension/check.py), with integer checks and log diagnostics.
6. [Directions](Directions/check.py), with order tests, finite expansions and a coarse counterexample.
7. [Interacting walk](Local/check.py), including numerical wave and amplitude checks.
8. [Calcium comparison](Evidence/check.py), with transcribed inputs. Check the linked primary paper for source data and experimental caveats.

All matching transcripts are beside their scripts. The browser tests both rosters, every reader pair, two propagation comparisons and five near returns at four viewport widths. The archive digest is stored alongside the zip.
