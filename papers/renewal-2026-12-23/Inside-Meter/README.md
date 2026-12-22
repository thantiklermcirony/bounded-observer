# Which clock wins when the reader has to come back?

**Daniel John Murray · The Bounded Observer · R36 · 23 December 2026 · Ongoing research**

[11-page paper](Inside-meter.pdf) · [Compare the clocks](index.html) · [Proof and replay guide](Checks.md) · [Exact numbers](allocation.txt)

A clock can perform better in one laboratory and worse in another without either clock changing. Here the difference is the condition of the answer register and what the reader has to return.

## A double reversal

Guess an unknown offset from two independent preparations conditional on the same offset. Each preparation consists of two eight-tick clocks at a common unknown origin. Restore their joint state for each offset after ignoring the answer. Conserve total energy. The eight-position answer register and any extra workspace have degenerate energies.

| Initial answer register and workspace | A · 7, 6, 4 | B · 9, 6, 4 |
|---|---:|---:|
| One known position | 71/128 | **73/128** |
| Two equally likely positions | **93/256** | 92/256 |
| Two positions plus a separate bit at odds 2 to 1 | 54/128 | **55/128** |

The first line reflects the coincidence 7 + 7 = 6 + 4 + 4. The second line uses two groups at total energies 31 and 37 where a reversible rearrangement helps A. The third line lets the borrowed bit come back with its original statistics and independent of the clocks, while remaining correlated with the answer. If the workspace has to be independent of the joint clocks and pointer before readout, the second line applies again for any finite workspace.

## A test with a larger margin

In the exceptional energy group at 31 the success probability rises from 1/2 to 5/7. The returned row type predicts whether the answer is right. Pages 5–6 give explicit weights, a matching upper bound and the correlation left by every optimum. Page 11 describes a test. An observed failure of the return condition invalidates this comparison.

## An unlimited sequence of finite readers

With arbitrarily large workspaces allowed to retain correlations, entropy gives a different ceiling. Page 9 uses [Wilming’s exact catalytic entropy theorem](https://arxiv.org/abs/2205.08915) to show it can be approached. Page 10 gives a size obstruction to attaining it. In a specified fully readable group, increasing target success from 85.5% to 85.57% raises the necessary dimension bound from 120 to 1,036. These are lower bounds, not estimates of a practical device size.

All results depend on the stated finite clock model and control class. The unitary may act arbitrarily within each total energy. There is no measured physical anomaly or heat-cost claim. The existence of those controls in an autonomous observer is a further question.
