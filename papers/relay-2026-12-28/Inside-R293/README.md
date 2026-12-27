# R293 · Can an observer undo a measurement and keep a copy?

Daniel John Murray · Bounded Observer · 27 December 2026 UTC · Local research edition

[Open the interactive experiments](index.html) · [Reproduce the checks](Checks.md) · [Selected Lean proofs](Record.lean)

A clock takes two signals through two readings, tests them and reverses the operation. Its hands always return to the start. Without a copy, every register returns. With a perfect copy of the final lamp result, the probability of restoring everything else falls to **41/81**. A phase change can give exactly the same statistic and leave **no readable copy**. A separate memory test is essential.

## Start with the two results that connect the papers

1. [A clock that keeps a copy](Clock.md) gives the exact energy range for a class of finite cyclic clocks. In the four-position example, keeping a perfect copy raises the least range by **1/24** at fixed tick time. It gives a 200-trial test under exact calibration.
2. [How much can two lamps disagree?](Echo.md) connects the clock to the question of what would have happened without the observer. With a fixed process, one distance measures the greatest disagreement that can survive every available branch. In a coherent comparison it also sets the minimum clock range for a chosen disagreement. The paper includes a formula for imperfect agreement.

## Where the numbers come from

| Question | What the model establishes |
|---|---|
| [Does it matter who keeps the random choices?](Rank.md) | Two balanced qubit readings can hide opposite certain answers with a private classical mixture of product preparations. |
| [What changes if we count every purifier?](Pure.md) | One empty direction at every untouched contact gives exact recovery from population probabilities. One full-rank contact has an exact angular limit on the two concealed probabilities. |
| [Does choosing the next question help?](Rate.md) | In six levels at rank cap four, feedback improves the worst-case error exponent from one quarter to one half. The boundary depends on rank. |
| [How much memory must survive?](Tape.md) | Two optimal readings need 28 private states for a complete adaptive history and 36 for preselected settings. With only the latest record accessible the minimum is 24. |

The experiment is defined inside finite quantum theory. The precise reading rule, private records, source model and clock restrictions do work in these proofs. An exact four-position clock with no direct opposite coupling is an engineered condition. The spectral range is neither energy lost nor a universal constant. The different procedures need different access to the signals.

The papers include analytical proofs and reproducible calculations. [The evidence map](Checks.md) identifies the 47 selected Lean statements and the arguments still on paper. No physical experiment or outside human review is claimed.

## What is still missing

The sharp general adaptive history cost beyond two contacts, some repeated unequal spectra, and stability of the static clock law under imperfect ticks remain open here. To connect this result to spacetime, we would have to justify an interaction restriction from accessible physical records. Cyclic order alone does not supply it.
