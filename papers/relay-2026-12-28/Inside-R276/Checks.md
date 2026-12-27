# Reproduce R276

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R276. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R276/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs five calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Source | What was checked |
|---|---|
| [Record.lean](Record.lean) | [14 dependency reports](Record-log.txt) for local isometry cancellation, scalar steps of the swap and stability arguments, and a necessary gate count |
| [chain.py](chain.py) | [108 comparisons](chain.txt) of the compressed update against explicit support masks |
| [row.py](row.py) | [The deterministic row](row.txt), with two independent global mixing recursions |
| [direct.py](direct.py) | [1,280 directly sampled circuits](direct.txt), paired reversals and the shares of individual terms |
| [floor.py](floor.py) | [Finite-size calculations](floor.txt) through 128 sites and a numerical check of the limiting equations |
| [alignment.py](alignment.py) | [334 numerical tests](alignment.txt) plus examples attaining the bounds |
| [chart.py](chart.py) | Prepares the data in [the interactive experiment](index.html) and re-evaluates them in browser verification mode |

The exact mean refers to analytically integrating the specified gate ensemble. Table entries are numerical evaluations. Monte Carlo differences depend on the random stream and numerical environment. The script uses fixed seeds. The archive does not include the collaborator's original files. The independent implementation uses the schedule described in [the paper](Emission.md).

Lean checks the cancellation after writing spectator evolution as an isometry, the scalar solution for the two swap coefficients, the scalar inequalities after the singular-vector expansion and the logarithmic gate-count implication. These checks do not formalize the entire random-circuit argument, quantum interpretation, polar decomposition proof or branching limit. The formal code imports Mathlib only. Neither astronomical observations nor human subjects were used.
