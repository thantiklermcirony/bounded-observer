[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/IDA-Next-Step/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A way back without adding another task

**I Develop Awareness · Daniel John Murray · Research prototype 02 · 25 December 2026**

[Open the offline card](../../../papers/signal-2026-12-25/IDA-Next-Step/index.html) · [What happened in two human studies?](Study/README.md) · [The prediction](Mechanism/README.md) · [Audit a table](../../../papers/signal-2026-12-25/IDA-Next-Step/Mechanism/audit.py) · [Original IDA corrections](https://github.com/thantiklermcirony/bounded-observer/blob/main/apps/ida-lab/ORIGINAL.md)

**What if the work of remembering to return is taking up some of the attention you want to free?** Then a useful tool should make it easy to set a small task down without making you organize it all over again. A person who wants to stay with it should be able to do that too. This is one testable idea about ordinary tasks. It does not cover every reason a mind feels busy.

### Try the card

1. Start with a made-up puzzle. Keep going, pause quietly or check your way back. If you already know where to resume you can leave it there. The page asks you to write nothing.
2. If you want a bookmark, use paper or try a few unimportant words in the temporary card. Check that you could tell what to do next. Leave it while you turn to the activity you choose.
3. Before looking back, you can ask whether you could give your attention to what you chose at an effort you found acceptable. Did this make anything harder? The page collects no answers. When you choose, check the bookmark, continue, or finish.

No account, timer, flashing stimulus, network request, saved history or medical score. The page holds a typed note in temporary memory while open. Closing, refreshing or leaving can lose it. Anyone who can see the device may see it. Clearing the page is no guarantee of secure deletion or browser privacy. Leave out sensitive content. Keep real obligations on your usual reliable systems. The local [browser tests](../../../papers/signal-2026-12-25/IDA-Next-Step/check.py) cover paper, existing plans, empty and literal entries, editing, opting out, clearing and reloading. [Tested screen widths](../../../papers/signal-2026-12-25/IDA-Next-Step/check.txt)

### Why the design changed

The [planning studies](Study/README.md) give a reason to test for disruption in people who already plan a lot. Neither tested this card. A good return score and a feeling of relief can come apart. Test an optional private bookmark against quiet and a brief goal label with matched time, stratifying on an **existing usable plan** recorded before assignment. Preserve all usual reminders. Track willingness, the intended direction of attention, manageable effort, changed mind, interruption, worsening, later return and later unaided choice separately. Count everyone assigned, including people who decline. Get independent review, participant input and consent before any study. Stop for safety concerns.

### A separate test that can rule out the proposed explanation

In a low-stakes puzzle, tell people the true probability of a cue arriving just too late, then draw its timing only **after** the break and the effort question. Let the penalty be the difference between late and on-time error rates at a fixed announced probability. With the same preparation options and costs, someone minimizing effort cost plus expected error has a penalty that can only shrink or stay the same as delays become more likely. The [proof and counterexamples](Mechanism/README.md) state the assumptions. An increasing penalty would challenge that account, even if people like the card. A decreasing penalty cannot establish how a person felt.

**An existing comparison is suggestive but inconclusive.** [Dupre and Ball](https://doi.org/10.3758/s13423-026-02985-6) compared reminders present and absent in separate samples. In session two the difference in average target accuracy between those samples was 60.28 percentage points for participants told reminders were certain and 54.69 points for those told 50%. The estimated reduction is 5.59 points. An approximate 95% interval spans **−10.39 to +21.58 points**, allowing either direction. We summed the [archived counts](https://github.com/thantiklermcirony/bounded-observer/blob/main/apps/ida-lab/Return/aggregate.json) over thought reports, used each person's fraction correct on four targets, and combined four independent group mean variances with a normal approximation. The 212 people in these four cells exclude the two no-instruction groups. This is exploratory. Unexpected absence after a promise differs from a truthful delayed-cue draw, and the groups can differ for other reasons. The study cannot test the three probabilities as proposed or establish relief. [Calculation](../../../papers/signal-2026-12-25/IDA-Next-Step/Study/prior.py) · [Results](../../../papers/signal-2026-12-25/IDA-Next-Step/Study/prior.txt)

[Lean algebra](../../../papers/signal-2026-12-25/IDA-Next-Step.zip) · [Five dependency reports](../../../papers/signal-2026-12-25/IDA-Next-Step/Mechanism/ReturnCue-log.txt) · [Exact checks](../../../papers/signal-2026-12-25/IDA-Next-Step/Mechanism/check.txt) · [Sample audit](../../../papers/signal-2026-12-25/IDA-Next-Step/Mechanism/audit.txt)

With Python 3 run **python -B Mechanism/audit.py** or supply a CSV file after the command. Three **invented** files illustrate [a decreasing gap](../../../papers/signal-2026-12-25/IDA-Next-Step/Mechanism/backup.csv), [a reversal](../../../papers/signal-2026-12-25/IDA-Next-Step/Mechanism/reversal.csv) and [insufficient information](../../../papers/signal-2026-12-25/IDA-Next-Step/Mechanism/missing.csv). Use the exact header, assigned probabilities in percent and times on or late. Supply the number assigned, known errors and unknown outcomes, including every scheduled slot. Use assigned timing even if a cue failed. An empty cell makes that gap unknown. No personal data belongs in this table.

Each interval is a conservative simultaneous 95% bound for late minus on-time error probability. For the three assigned chances, subtract opposite endpoints of the two error fractions with unknowns assigned either way. For cell totals $n_L,n_O>0$ expand each gap interval at both ends by

$$
\sqrt{\tfrac12(1/n_L+1/n_O)\log(6/0.05)} .
$$

Clip to $[-1,1]$. Conditional on cell sizes, Hoeffding's inequality for the difference of two independent means and a union bound cover all three true gaps at once. This assumes independent people from the same population, one trial each, both assignments independently randomized as specified, a fixed sample size, one binary endpoint defined for everyone and a single prespecified analysis. Randomize timing even for missed reports when consent allows, with no contact required. If withdrawal prevents a complete permitted roster, do not use this audit. If a binary outcome is undefined the assignments of unknowns are sensitivity analyses. Overlapping intervals can leave ordering unresolved. Do not reuse these bounds for repeated visits, adaptive sampling or subgroup searches.

### Where hardware enters

For this comparison a clock, a static display or paper and a person's own report are sufficient. Someone might prefer an accessible audio cue. Test the same content and timing before changing the channel. A sensor needs to improve an actual decision beyond asking, including missed readings and device burden. A person can want quiet whether or not their pulse changes. [Device evidence and limits](https://github.com/thantiklermcirony/bounded-observer/blob/main/apps/ida-lab/Return/Equipment.md) · [Existing EEG and cardiac lab](https://github.com/thantiklermcirony/bounded-observer/tree/main/apps/ida-lab). This demonstration does not deliver treatment or establish that any device heals, rewrites memories or measures an inner centre.

**Reproduce.** Run **python -B Study/check.py**, **python -B Mechanism/check.py** and **python -B Mechanism/audit.py** with assertions enabled. Run **python -B check.py "path to Chromium executable"** with Playwright installed. To replay the algebra use **lean -DwarningAsError=true Mechanism/ReturnCue.lean** in the project's mathlib environment. The analytic inverse, confidence calculation and empirical interpretation are written arguments.


In this reading copy, the Lean links open [the separate archive](../../../papers/signal-2026-12-25/IDA-Next-Step.zip) containing the original proof and study instructions.
