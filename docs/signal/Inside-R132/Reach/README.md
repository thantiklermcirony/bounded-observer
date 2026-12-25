[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R132/Reach/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# How much can EEG add once we know which leads work?

**Follow-up with an observed label.** [The simple alpha rule matches a perfect replacement on the 11 eligible pairs](Pairs.md). The remaining 98 pairs expose the cost of requiring a shared reference.

**Daniel John Murray · I Develop Awareness · R132 · Exploratory engineering audit**

[IDA overview](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R132/index.html#ida) · [Finding centre](Centre.md) · [Signal audit](../../../../papers/signal-2026-12-25/Inside-R132/Reach/audit.py) · [Counts](../../../../papers/signal-2026-12-25/Inside-R132/Reach/audit.txt) · [Decision checks](../../../../papers/signal-2026-12-25/Inside-R132/Reach/check.py) · [All 31 menus](../../../../papers/signal-2026-12-25/Inside-R132/Reach/check.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R132/Reach/Reach.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R132/Reach/Reach-log.txt)

**Only 23 of 109 archived eyes-open recordings passed the reference check on any of five leads.** Suppose each recording stands for one equally weighted decision between two offers. Give the comparison rule the list of leads that passed on that occasion. Even a perfect reader using additional signals only on passing occasions could improve the mean success rate over the best such comparison rule by at most **10/109, or 9.174 percentage points**, on this exact list.

This is a limit on a hypothetical comparison. The recordings contain no outcome for either offer. The audit measures how often the existing software can set a reference. It cannot tell us whether a person wants a prompt, feels relief or can return to a chosen activity.

## What passed

The source is Gerwin Schalk's *EEG Motor Movement/Imagery Dataset*, version 1.0.0, PhysioNet, 2009, RRID SCR_007345. [Dataset and release notes](https://physionet.org/content/eegmmidb/1.0.0/) · [DOI](https://doi.org/10.13026/C28G6P)

Use the first minute of each of 109 eyes-open R01 recordings at 160 Hz. On each lead separately, test fifteen consecutive four-second windows with the R127 signal filter. Timestamps come from the sample index and the external quality flag is set true. Pass a lead if at least 12 windows yield a finite accepted feature and the lab's calibration succeeds. The latter requires the median absolute deviation multiplied by 1.4826 to exceed $10^{-8}$. Here every lead that passed the count also passed the scale check.

| Lead | Records passing both checks |
|---|---|
| O1 | 17 |
| OZ | 21 |
| O2 | 20 |
| AF7 | 0 |
| AF8 | 1 |
| At least one of the five | 23 |

Passing does not establish valid signal quality, useful information or reliable task-time recording. These are archived channels with reconstructed timing. No headset synchronization, live quality flags, pulse readings or independent artifact labels were tested. A failed reference says something about the reader's requirements on this archive. It says nothing diagnostic about the person.

## Why 23 passes permit at most 10 additional successes

A menu is a fixed subset of the five leads. Group rows by exactly which leads in the menu passed. Give both policies this information before a decision. The comparison policy chooses the better of the two constant actions **separately in each group**, evaluated against the true outcomes or their expected values on this fixed list. This is an ideal benchmark. A fitted rule on limited training data could perform worse.

Assume one decision per row, two permitted actions, equal weights, outcomes in $[0,1]$, and no effect of measurement itself on the outcomes. The additional reader has no extra information on rows where nothing passes. Both policies can use the same fallback there. Take the measurement to be free and exclude effects of one decision on another.

In a passing group with $n$ rows, grant the reader the ideal choice of the better action for each row, even if the recorded signal could never reveal it. Suppose it picks action one on $x$ rows and action two on $y=n-x$ rows. Compared with always choosing action two, it can gain at most $x$ units. Compared with always choosing action one, it can gain at most $y$. Against the better constant decision its gain is at most
$$
 \min(x,y)\le\lfloor n/2\rfloor.
$$
Randomization cannot beat the rowwise best choice. The bound can be attained in an invented table by splitting the preferred actions as evenly as possible and giving only the preferred action a unit reward on each row. This is sharp given counts alone.

| Usable set with all five offered | Rows | Maximum extra units |
|---|---|---|
| None | 86 | 0 |
| O1 | 1 | 0 |
| O1, OZ, O2 | 16 | 8 |
| O2 | 1 | 0 |
| OZ | 2 | 1 |
| OZ, O2 | 2 | 1 |
| OZ, O2, AF8 | 1 | 0 |
| **Total** | **109** | **10** |

The denominator includes every row. On a singleton the ideal comparison already chooses that row's better action. The empirical singleton contributes zero to this bound even though the next person with that same pattern may respond differently.

**Every one of the 31 nonempty menus has a ceiling of 10 units or less** against its own best usable-set comparison. To check a smaller menu, intersect each observed usable set with the menu, merge identical results, discard empty sets from the gain calculation and sum the rounded-down halves. The comparison changes as leads are added. A smaller ceiling with a larger menu need not indicate a worse instrument.

## When the answer changes

* **Only the pass flag is shared.** With all five leads, the 23 passes form a single group. The ceiling is $11/109$, about 10.092 percentage points. If the comparison lacks even the pass flag, the pattern of failures could itself be informative. For instance, eight failures favoring one action and two passes favoring the other allow the flag alone to add two successes over the best fixed action. Half of two passes would understate that gain.
* **Different information or choices.** If the additional rule also gains context on failures, or the comparison cannot use the availability information optimally, its measured advantage might exceed this ceiling. The same counts cannot be used without modification for unequal weights, multiple decisions per person, carry-over, more actions, different outcome ranges or new quality filters. Multiply by the outcome range for a bounded score in other units.
* **A future population.** Let $p$ be the probability of at least one usable lead, under a fixed menu and the same decision assumptions. In a passing group of probability $w$, the two parts assigned to different actions have masses summing to $w$. Their minimum is at most $w/2$. Summing gives a population ceiling of $p/2$, with no integer rounding. Even if $p$ equaled the observed fraction $23/109$, this gives about 10.55 percentage points. The archive does not establish that probability for a new population, hardware or task. A target net gain $t$ with incremental mean cost $h$ in the same units requires $p\ge2(t+h)$, a necessary condition only.

For illustration, asking the **sensor information** to add ten percentage points over the optimal usable-set rule would be impossible on this exact list. The [original centre proposal](https://github.com/thantiklermcirony/bounded-observer/blob/4cad3da5a9f86e8d3dda772ef48224c64de0f5b1/apps/ida-lab/CENTRE.md) instead asks whether offering a voluntary note helps relative to quiet. That comparison could succeed even if the sensor adds nothing. These data test neither human outcome. The useful next engineering question is whether an independently checked recording setup can provide adequate references often enough on the intended task.

## Reproduction

From this directory, run the aggregate check with Python 3.10 or newer. It uses only the standard library and the saved aggregate transcript. It also exhausts 87,381 binary outcome tables for groups of size zero to eight.

~~~sh
python -B check.py
~~~

For an optional signal replay, use the [R127 lab](https://github.com/thantiklermcirony/bounded-observer/tree/4cad3da5a9f86e8d3dda772ef48224c64de0f5b1/apps/ida-lab) with NumPy and follow its [cache instructions](https://github.com/thantiklermcirony/bounded-observer/blob/4cad3da5a9f86e8d3dda772ef48224c64de0f5b1/apps/ida-lab/BASELINE.md). Substitute the actual paths below. The audit checks three source hashes, then verifies the archive manifest and 218 baseline files. Only R01 contributes to these counts. This replay uses all fifteen windows from time zero, unlike the earlier eye-condition comparison.

~~~sh
python -B audit.py /path/to/apps/ida-lab /path/to/physionet-cache
~~~

Run the formal checks in the project's Lean and mathlib environment.

~~~sh
lean -j4 -DwarningAsError=true Reach.lean
~~~

Lean verifies the group inequalities, integer rounding, refinement, roster arithmetic under supplied bounds, cost condition and range scaling. The connection to policies is proved above. The archive counts and all-menu enumeration are computational checks. No sensor policy has been validated against a human outcome.
