# R376 · What can a clock tell us about itself?

**Daniel John Murray · Bounded Observer · Local research edition · 29 December 2026**

[Illustrated paper](Third.pdf) · [One sign](Sharing.md) · [Two devices](Order.md) · [The intervention](Read.md) · [Empirical limits](Exposure.md)

An observer records two colours and the order of bells. The bell and the colour can affect one another. In the finite stationary quantum model described in the paper, the probability of matching after three rings has a lower bound of 37.5%. Exact equality forces a measured two-level rotation tied to the rate of events. A second test using only the order of events from independent devices can determine whether their rates are constant and equal. No external time unit is recovered.

These results require specific instruments and dynamics. A four-state classical pointer can imitate every sign comparison if readings can change its hidden position. A clock with a directed sequence of internal stages can fall below the bound when its recorded transitions do not separately preserve the stationary state. The project keeps both failures.

## Main arguments and checks

| Question | Read | Calculation and report |
|---|---|---|
| What does a single equality force? | [Core proof](Force.md) and [event model](Sharing.md) | [Lean](Force.lean) and [21 axiom reports](Force-log.txt) |
| Can an observed qubit influence the clock? | [Two quantum devices](Order.md) | [Directly solve both copies](inside.py) and [results](inside.txt) |
| What if the starting state is nonuniform? | [Stationary inner product](Stationary.md) | [120 systems](weighted.py) and [results](weighted.txt) |
| How precisely can later readings be forecast? | [Uniform pair bound](Forecast.md) and [several labels](Sharing.md) | [Approximate rotations and rivals](near.py) and [results](near.txt) |
| What would a finite observer actually record? | [701 source labels](Pulse.md) | [Rational error certificate](pulse.py) and [results](pulse.txt) |
| Does reading change the result? | [Intervention and classical imitation](Read.md) | [Exact tails and four-state pointer](read.py) and [results](read.txt) |
| Where do the assumptions fail? | [Published negative control and general imbalance bound](Exposure.md) | [200 stationary sources](offbalance.py) and [results](offbalance.txt) |

## Earlier steps preserved with their assumptions

The following arguments were developed on the way to the main result. The stronger third-event criterion applies within its own physical assumptions. The directional clock limits and the unrestricted inverse problem ask different questions.

| Question | Read | Calculation and report |
|---|---|---|
| Can an independent clock keep memory? | [Continuous running clock](Running.md) | [800 finite examples](running.py) and [results](running.txt) |
| How much variation in waiting rate can hide? | [Two sign correlations](Same.md) and [finite inequalities in Lean](Squares.lean) | [Nine reports](Squares-log.txt), [exact examples](clocks.py) and [results](clocks.txt) |
| What can racing two clocks reveal? | [Alternative with 9, 10 or 50 stages](Same.md) | [Two exact calculations](race.py) and [results](race.txt) |
| How many copies are needed near a reference clock? | [Local threshold and global limits](Limits.md) | [Ranks](threshold.py), [report](threshold.txt), [second construction](stages.py) and [report](stages.txt) |
| Can missed ticks reveal their own error rate? | [Discrete controllers and correlated misses](Ticks.md) | [Channel tests](channels.py) and [results](channels.txt) |

## Replay

Use a clean copy. The [manifest](SHA256SUMS.txt) covers the package except itself. The [verifier](verify.py) checks the listed files, local Markdown links, declarations, axiom reports and regenerated outputs.

- Run `python -B verify.py` for the standard-library checks.
- Run `python -B verify.py --numeric` for all twelve computational reports. Tested in Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2, one BLAS thread.
- Add `--lean PATH` for fresh Lean elaboration in the project's prepared Lake environment. The verifier checks the kernel source digest and pinned dependencies. This edition uses Lean 4.37.0-rc2 and Mathlib `6ab08a033f29692d52a38863426c26b85ddbd89e`. The two Lean modules import only Mathlib and can also be run individually with `lake env lean -j3 -DwarningAsError=true` followed by the absolute source path. Thirty statements are covered. The physical reduction and main experimental arguments are written proofs.
- To typeset the paper, copy [Third.tex](Third.tex) and [draw.py](draw.py) into a separate build directory, run `python draw.py` with ReportLab, then run `pdflatex Third.tex` twice. Typesetting is separate from numerical verification.

This is AI-assisted mathematical research awaiting review. The experimental comparison uses a published fitted value and no raw data. All other calculations are synthetic. Neither the hardware protocols nor the complete physical programme have been validated.
