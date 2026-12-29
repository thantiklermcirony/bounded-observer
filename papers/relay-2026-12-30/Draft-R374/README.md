# R374 · What can separate observers miss?

**Daniel John Murray · Bounded Observer programme · 29 December 2026 · Local research draft**

[Illustrated paper](Rates.pdf) · [One spare site](Port.md) · [Previous result](../Draft-R373/README.md) · [Previous overview](../Where-we-stand-R373.md)

One device has two independent influences on its particles. Another has four. With a fresh hidden apparatus, **every experiment confined to one particle count can agree** between the devices. A single extra link lets an observer compare across counts. For the two specified devices the predicted chance of transfer is **95.32% versus 2.02%** at a chosen time. Both predictions are computed. No experimental results are claimed.

## Where to start

| Question | Answer in the stated model | Evidence |
|---|---|---|
| Can missing interactions help? | The graph of known missing density interactions gives a sharp classification. One count can suffice, any two fixed counts can fail, or even all separate counts can fail. | Pages 4–7, [enumeration](graphs.py) and [results](graphs.txt) |
| How much can the ambiguity change? | The extrema of compatible ranks and the dimension of the family of coefficient Grams can be read from an exact polynomial matrix. The intervening ranks can have gaps. | Page 8, [full argument](Ranks.md), [exact arithmetic](exact.py) and [checks](exact.txt) |
| Does this extend beyond pairs? | At order p the same-count polynomial needs 2p−1 counts in the worst case for n ≥ 3p−1. Mixed comparisons need p counts for n ≥ 2p. The ratio of ranks for the same polynomial can reach p. | Pages 9–11, [interpolation proof](Slice.md) |
| Can a shared memory recover the missing products? | Two signed measurements on one apparatus recover a real inner product in a short-time limit. An uncontrolled change can imitate it. | Pages 12–13, [affine proof](Pencil.md), [simulation](compare.py) and [results](compare.txt) |
| What does a fixed clock cost? | A 16-position clock with register exchanges can distinguish two specified devices over a timing window. Failures count. | Page 14, [proof](Relay.md), [integer check](relay.py), [report](relay.txt) |
| Is there a simpler comparison? | A single ordinary hopping link to a spare site works. One occupation measurement separates the example models probabilistically. A fourth-order identity recovers the missing comparisons more generally. | Page 15, [proof](Port.md), [certificate](port.py), [bounds](port.txt), [full matrix check](recover.py), [results](recover.txt) |
| Does ordinary randomness have the same issue? | Commuting controllers also give exact ambiguities. Small supports impose a limit. | Page 16, [proof](Classical.md), [integer checks](classical.py) and [results](classical.txt) |

## What has been verified

[15 Lean statements](Pencil.lean) on affine measurements and [11 Lean statements](Slice.lean) on polynomial interpolation have [separate](Pencil-log.txt) [axiom reports](Slice-log.txt). The physical model, rank extrema, graph classification, constructions and finite error arguments are written proofs for independent review. Seven reproducible computational reports check specific conclusions. Five use standard-library Python. Two require the numerical libraries below. The graph script checks the incidence ranks, alternating modes and lower-bound ingredients on all labelled absence graphs with five or six vertices. It does not simulate all possible experiments.

Keep the archive hierarchy intact. Run with assertions enabled from this directory. The reference environment uses Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean /path/to/formal
```

The [verifier](verify.py) checks the file manifest, links and saved proof reports. The last option recompiles both modules with warnings as errors against Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e from the [pinned project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal). These two modules import Mathlib only. Their inputs are explicit mathematical assumptions. They do not give a derivation from the founding law. Numerical reports are compared as text.

[Editable manuscript](Rates.tex) · [Cover graphic source](draw.py). Copy both files into a clean build folder. Run `python draw.py` with ReportLab, then `pdflatex -no-shell-escape Rates.tex` twice. PDF metadata can differ on rebuild.

AI-assisted research. This is a calculation about physically specified classes of hypothetical devices. The problem of selecting the actual laws of nature remains open.
