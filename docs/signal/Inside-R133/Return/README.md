[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Return/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can you put a task down and still come back?

**I Develop Awareness · Bounded Observer · 25 December 2026 · Exploratory reanalysis**

[Original study](https://doi.org/10.3758/s13423-026-02985-6) · [Public data](https://osf.io/xj5mk/) · [Independent calculation](../../../../papers/signal-2026-12-25/Inside-R133/Return/check.py) · [Aggregate counts](../../../../papers/signal-2026-12-25/Inside-R133/Return/aggregate.json) · [Results](../../../../papers/signal-2026-12-25/Inside-R133/Return/check.txt) · [Test of felt ease](First.md) · [Repeated use](../Timing/README.md)

Suppose you are trying to read, but a part of you keeps rehearsing what you need to do afterwards. A reminder can help twice. It might let you stop rehearsing now. It might also give you the right thing back later. These are different jobs. Forgetting everything could look excellent on the first measure alone.

## A comparison someone else has already run

Connor Dupre and B. Hunter Ball studied 320 students after exclusions. The students made word decisions, reported what they were thinking about at four points, then had four opportunities to notice a target and type its associated word. Those instructed to expect reminders received them in the first session. In session two, different groups heard that reminders were 50% or 100% likely before studying their words. In one sample the reminders appeared and in a separate sample they did not. The no-reminder groups received no such instruction or aid. The sample labels and the manipulation are described in [the paper, especially Figure 1 and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13486017/).

**The revealing comparison holds the delivered reminder fixed.** In the second session with reminders present, the two groups had almost identical observed later accuracy. Meanwhile the group told 100% mentioned the future task on roughly half as many probes. Their observed accuracy on the ongoing word task was slightly lower. No test of equivalence is implied.

| Told before study | Reminder later | People | Future task mentioned on probes | Correct later targets | Ongoing word accuracy |
|---|---|---:|---:|---:|---:|
| 50% | Present | 56 | 29.91% | 75.45% | 88.31% |
| 100% | Present | 52 | 15.87% | 75.48% | 87.68% |
| 50% | Absent | 53 | 32.08% | 20.75% | 88.44% |
| 100% | Absent | 51 | 13.24% | 15.20% | 89.05% |

The paper reports less future-task thinking in the 100% group than the 50% group across availability conditions in session two. Its first session did not show the same reliable shift. The authors describe evidence for a cost of unexpected loss compared with **no reminder instructions** as equivocal. The two availability samples, different expectation groups and the two successive sessions are different comparisons. Order, practice, expectations and what people chose to encode could matter. An [earlier three-experiment study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11246708/) found better later performance without clear evidence of less earlier thinking. A reliable cue by itself need not free attention.

## Count both outcomes in each person

We asked a further question of those data after reading the findings. How many students **both** omitted the future task on all four thought probes **and** returned successfully? Use everyone in the corresponding group as denominator. Never mentioning the task at four instants leaves what happened in between unknown.

| Told 100% | No mention at any probe | No mention and 3–4 correct | No mention and 0 correct |
|---|---:|---:|---:|
| Cue shown | 35/52 | 26/52 (50.0%) | 3/52 (5.8%) |
| Cue absent | 37/51 | 4/51 (7.8%) | 29/51 (56.9%) |

For the middle outcome the separate descriptive 95% Wilson intervals are 36.9–63.1% and 3.1–18.5%, under independent sampling within each group. These are pointwise intervals, with no adjustment for exploratory selection. Across all five possible ceilings on mentions and all four positive minimum counts of correct responses, the joint fraction is higher in the group with the promised aid. These are **20 related ways to score one sample**. They include the case where mentions are unrestricted. The observed separation could arise through direct aid at retrieval. It cannot show that fewer thoughts caused better or worse performance. No one in this study used IDA.

The reported proportions come directly from the archived CSVs. Some values in Table 1 differ slightly at the last printed digit. For instance 157 correct responses in 208 opportunities is 75.48%, displayed there as 0.76. We retain the file values. No subjective relief, harm, anxiety treatment or neural mechanism follows from the counts.

## The engineering consequence

An IDA engine should keep two records separate. The person says whether they could turn to their chosen activity with acceptable effort. The system checks whether the promised next step was available and successfully used. A broken return path counts as a failure even when the interval looked peaceful. Checking an aid should be easy, private and voluntary. The contents can stay on a paper card. Make it possible to mark a task complete and stop reminders. Never remove someone's real support to run a test.

The [first study design](First.md) tests ease directly. The [longer design](../Timing/README.md) also separates good news from bad news and checks whether later information leaked into the break. The [equipment decision](Equipment.md) separates sensors from interventions.

## Replay

Run **python -B check.py** for a completely offline report. The six aggregate matrices store reported future-task counts by row and successful retrieval counts by column, starting at zero. Each matrix entry counts people. A joint event sums rows through the allowed maximum and columns from the required minimum. Lexical accuracy is the mean of participants' block-one accuracies. All data are from session two.

**python -B check.py --fetch** additionally reads the [study summary file](https://osf.io/download/yb2t4/) and [ongoing-task file](https://osf.io/download/dnt6e/) from the authors' *Collapsed Availability* folder in memory, verifies pinned SHA-256 digests and reproduces every aggregate. **--local path/to/folder** accepts the exact original CSV bytes instead. E3 is the reminder-present sample, E4 the absent sample. Code 1 means no instruction, 2 means 50%, 3 means 100%. The authors' [analysis file](https://osf.io/download/uk5v2/) and published cell counts identify these mappings. Correct retrieval requires both noticing and the right typed response. The script checks all 320 pairs of sessions. It does not refit the authors' statistical models. No participant-level files are distributed here.
