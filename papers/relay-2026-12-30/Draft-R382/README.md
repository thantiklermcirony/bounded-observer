# What a clock can miss

**Daniel John Murray · Bounded Observer · R382 · 29 December 2026 · Local research draft**

[Read the illustrated paper](Time.pdf) · [Time bound](Onset.md) · [Spin experiment](Twins.md) · [Check files](SHA256SUMS.txt)

The question is whether a large static response tells an observer which dynamics produced it. We give two ways to narrow the answer. Time the response and measure work in a separate uniform pulse. Or keep the clock, change how the system is perturbed and read a different part of its response.

## Evidence by question

| Question | Written argument | Reproducible check |
|---|---|---|
| Can one global clock rescaling produce a fast, strong direct response to a long spatial pattern? | [Onset](Onset.md) derives a lower bound on absorption and gives a three-setting test. | [Nine Lean results](Onset.lean) · [Axioms](Onset-log.txt) · [Finite examples](heat.py) · [Output](heat.txt) |
| Does the delay survive a strong field? | [Budget](Budget.md) gives a separate finite-drive bound and shows where controller resources enter. | [Four Lean results](Budget.lean) · [Axioms](Budget-log.txt) · Same finite examples |
| What can actually give the slower response? | [Spin](Spin.md) treats a closed, compensated quantum exchange model, including a size-independent local drive on a cubic graph. | [Calculation](spin.py) · [Output](spin.txt). Peak in a log means the reference time at phase pi. |
| Can a clock make a difference unobservable? | [Clock](Clock.md) constructs two chains that become identical as free channels on a coarse time grid. | [Calculation](clock.py) · [Output](clock.txt) |
| Can a different experiment with that same sampling interval identify a hidden mechanism? | [Twins](Twins.md) combines exchange and rate selection on a general finite graph. The agreement here is for a specified sampled response. | [Five Lean results](Layers.lean) · [Axioms](Layers-log.txt) · [Exact moments and small systems](twins.py) · [Output](twins.txt) |
| Can the same static field arise without a responding density? | [Constraint](Constraint.md) separates reconstruction, mean field and an energy cost using finite link records. | [Calculation](constraint.py) · [Output](constraint.txt) |

In the chain example the coarse channel itself is identical. In the layered example only the chosen step readings are identical. The difference determines when changing the experiment can help. Lean checks the declared mathematical components, including the sharp support inequality through half pi, the paired profile estimate and scalar energy and moment bounds. The remaining derivations are written arguments. A matching output is a check on a construction. There are no experimental data here and no derivation of universal physical dynamics.

## Reproduction

Extract the folder before running. Use Python with assertions enabled. From this folder run

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

The first command verifies hashes, links and declaration reports. The second reruns all five calculations. The third also recompiles the three Lean files, with warnings as errors. The compiler check expects the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) with its dependencies already built and Lean and Lake on the path. The new files import Mathlib directly. The verifier also checks the companion project's kernel source digest for provenance. It expects Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The reference runs use Python 3.11.9 and NumPy 2.3.3, with a single BLAS thread. Exact printed logs can vary across platforms, so inspect any discrepancy. Checksums detect changes relative to a trusted copy.

The [paper source](Time.tex) and [ReportLab figures](draw.py) build separately. Copy both to a scratch directory, run `python -B draw.py`, then run `pdflatex -no-shell-escape Time.tex` twice there. This leaves the verified folder unchanged. The paper uses Latin Modern, AMS, microtype, TikZ, geometry, xcolor, fancyhdr, booktabs and hyperref. Figure data are analytic.

The next physical question is how the same system could supply the clock, calibrated controls and durable record used in a test. A correlated ground state and a timing reference are substantial inputs. The study accounts for where they enter and leaves their origin open.
