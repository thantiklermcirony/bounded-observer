# Reproduce R287

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R287. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R287/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs nine calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.



## Evidence map

| Source | Saved result | What it checks |
|---|---|---|
| [breaks.py](breaks.py) | [Supports](breaks.txt) | Shortest intersection lengths, rival constructions and a phase on the up step |
| [robust.py](robust.py) | [Distances](robust.txt) | Literal versus compressed trace norms, phase on one hold orientation, gap and error bounds |
| [records.py](records.py) | [Classes](records.txt) | 348,416 word checks across small lengths, graph components and saturation |
| [gap.py](gap.py) | [Parameters](gap.txt) | 35,301 selector placements, exact integer tests for sufficient block lengths |
| [weighted.py](weighted.py) | [Overlaps](weighted.txt) | Comparison of compressed word counts with direct enumeration and angle bounds |
| [peel.py](peel.py) | [Hidden models](peel.txt) | 144 scrambled finite sources, plus a missing-test rival |
| [ports.py](ports.py) | [Routing](ports.txt) | Passive pair comparisons and sample costs for the original comparisons |
| [bridge.py](bridge.py) | [Trial costs](bridge.txt) | Exact walk counts, guard lengths, rational decision thresholds |
| [stream.py](stream.py) | [Reader](stream.txt) | 152,880 input columns and three coherent two-fringe tests |
| [chart.py](chart.py) | [Offline figure](index.html) | Interactive data from the same calculations, checked at four display widths |
| [Record.lean](Record.lean) | [Dependencies](Record-log.txt) | 37 selected statements, compiled with warnings fatal |

The Lean checks include the climb identities and sine recurrence uniqueness, selector arithmetic, the record count, ordered minor convolution, two-outcome distortion, trial thresholds, scalar gap inequalities, geometric summation and the finite compression budget. No added axioms or proof placeholders. The margins and identities rely on hypotheses in each statement. The noncommutative support intersection, physical realization, record decomposition, overlapping projections, trace-distance theorem and sample model have paper arguments. Neither a compiler run nor the numerical checks validate those arguments in their entirety.

The source and reader examples use exact idealized measurement models. Simulations and experimental designs here are not human or laboratory data. No external peer review is implied.
