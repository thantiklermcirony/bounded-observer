[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/IDA-Next-Step/Study/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can a next-step note make it harder to let go?

**That risk deserves a test.** In a randomized field experiment, employees who already planned a lot reported less evening detachment in the detailed planning condition than in the diary-only condition. In a separate reading experiment people who made plans reported fewer distractions and answered more questions correctly. Neither study established that people could choose where to direct attention at an effort they found acceptable.

**IDA · Nonclinical research · Published group summaries only**

[Offline calculation](../../../../papers/signal-2026-12-25/IDA-Next-Step/Study/check.py) · [Results and sensitivity checks](../../../../papers/signal-2026-12-25/IDA-Next-Step/Study/check.txt)

## 1. The closest field comparison

Van Eerde and colleagues randomly assigned employees to a diary alone, a diary plus listing five important work goals, or the same list plus the first concrete action, time and place for each goal. The two writing conditions were offered after work three times a week for two weeks. At bedtime, participants rated four aspects of mentally distancing themselves from work on a 1–5 scale. Higher scores indicate more detachment. The goal list is an active comparison, although the detailed exercise asks for more work. [Study and publication record](https://doi.org/10.1007/s41542-022-00135-7) · [Methods, pp. 8–10 of the authors’ institutional PDF](https://cris.maastrichtuniversity.nl/ws/portalfiles/portal/122839297/Uitdewilligen_2022_Do_Goal_Setting_and_Implementation.pdf#page=8).

| Estimated difference from diary alone | Detachment points | Approximate 95% interval |
|---|---:|---:|
| Goal list, main model | +0.01 | −0.36 to +0.38 |
| Detailed plans, main model | −0.24 | −0.65 to +0.17 |
| Detailed plans, one SD below average planning habit | +0.29 | −0.14 to +0.72 |
| Detailed plans, one SD above average planning habit | **−0.82** | **−1.33 to −0.31** |

These are model estimates for the analyzed observations. The last two rows evaluate the same interaction model at two values of a baseline questionnaire. The planning-habit interaction with detailed plans was −1.09 (SE 0.30). The intervals above use the published estimates plus or minus 1.96 standard errors. There is no clear positive effect at the low end. The negative result at the high end argues for measuring possible disruption. It does not validate a screening threshold. [Table 2 and simple slopes](https://cris.maastrichtuniversity.nl/ws/portalfiles/portal/122839297/Uitdewilligen_2022_Do_Goal_Setting_and_Implementation.pdf#page=12).

**How much did adding a next step change things?** Subtract the two main-model contrasts. The estimate is −0.25 points for detailed plans versus goals alone. Both estimates use a common comparison group. Without their covariance, their reported standard errors of 0.21 and 0.19 allow a difference standard error between 0.02 and 0.40 by the covariance inequality. A precise active-comparison interval cannot be recovered. Using the rounded interaction coefficients, the corresponding point contrast is $-0.31-1.11h$, where $h$ is deviation from average planning habit in questionnaire units. This is an exploratory comparison.

**Who was retained matters.** Of 169 people who signed up, 114 supplied at least one matching record. The methods report 117 records from 38 planners, 121 from 35 goal listers and 200 from 41 controls. Table 2 reports 107 people and 368 observations. The interventions contributed outcomes on days when the exercise was completed. The summaries cannot recover the outcome of offering the exercise to everyone who was assigned it. Randomization at entry does not eliminate this later selection. Five detailed work plans also differ substantially from one optional private cue. [Inclusion and measures](https://cris.maastrichtuniversity.nl/ws/portalfiles/portal/122839297/Uitdewilligen_2022_Do_Goal_Setting_and_Implementation.pdf#page=10).

## 2. Did the same readers feel focused and understand the text?

The earlier IDA rationale cites Masicampo and Baumeister. Here we ask a different question of their published numbers. Study 1 randomly assigned 73 students to describe two unfinished tasks, do so and add plans, or describe completed tasks. Four were excluded after guessing the hypothesis. Participants read a story, answered four attention probes, rated their focus from 1 to 7 and took an eight-question quiz. For plan versus unfinished-task groups, mean focus was 5.56 versus 4.61 and mean quiz score was 6.94 versus 6.13. [Study 1 methods](https://users.wfu.edu/masicaej/MasicampoBaumeister2011JPSP.pdf#page=4) · [Reported responses](https://users.wfu.edu/masicaej/MasicampoBaumeister2011JPSP.pdf#page=5).

The same marginal averages can conceal different pairings. We asked how many readers could have met **both** a quiz threshold and an attention criterion. These illustrative thresholds were chosen after publication. They were never the study's primary outcomes.

| Joint outcome | Plan minus unfinished tasks, possible difference in the analyzed sample |
|---|---:|
| At least 6/8 correct and no off-task report on four probes | +20.8 to +66.7 percentage points |
| At least 7/8 correct and no off-task report | −7.0 to +66.7 points |
| At least 6/8 correct and self-rated focus at least 5/7 | −15.9 to +100 points |

The first comparison favours planning under the reconstruction below. Tighten the quiz criterion by one answer or change how attention is measured and even the direction becomes uncertain. None of these questions directly asked whether the effort felt acceptable. A quiet probe is a report at a particular moment.

### How the bounds were checked

* Enumerating integer counts consistent with 69 analyzed readers, the three reported percentages and the uncorrected Pearson statistic of 4.11 gives one table. At least one off-task response occurred for 6/18 planners, 15/23 unfinished-task readers and 14/28 completed-task readers. This yields a Pearson two-sided $p=0.043$ and a probability-ordered two-sided Fisher $p=0.062$ for the first two groups. These are alternative analyses of the same binary comparison.
* For each arm we enumerate possible integer score totals $s$ and sums of squares $q$ that round to the printed means and sample standard deviations. The sample variance is $(nq-s^2)/(n(n-1))$. A recursion over score histograms gives the smallest and largest possible number passing a threshold. No individual records are used or recovered.
* If $a$ people satisfy one criterion and $b$ the other in a group of $n$, between $\max(0,a+b-n)$ and $\min(a,b)$ satisfy both. For the six-answer threshold at least 16 planners pass the quiz and 12 report no wandering. At least 10 must meet both. At most eight unfinished-task readers report no wandering. The lower difference is $10/18-8/23$. Even placing the four excluded readers in arbitrary arms with arbitrary outcomes gives a conditional lower difference of 10 points on this particular definition.

**An unresolved reporting problem.** The reconstructed unfinished-task arm of 23 cannot yield the paper's separately reported mean of 1.49 off-task probes if everyone supplied an integer count from zero to four. We do not know whether denominators, scoring or transcription explain the discrepancy. The joint bounds assume common arm sizes for the binary probe, quiz and focus summaries, ordinary rounding and sample standard deviations. They concern the selected summaries alone. They are neither confidence intervals nor an estimate of a population effect.

## 3. Less rehearsal and more ease can come apart

In the same paper's Study 5B, one group made a specific plan and another listed several possible actions. Of 80 participants, three were excluded for how they answered. Following a short reading task the plan group reported fewer thoughts about the unfinished task, 2.14 versus 3.37 on a seven-point scale. The authors found no statistically clear difference between those groups on any of the four emotional ratings. For example, reported anxiety was 3.32 versus 3.63 and nervousness was 2.63 versus 2.43. Uncertain differences do not establish emotional equivalence. The methods here do not explicitly describe random allocation, and both attention and emotion were self-reported. [Study 5B and Table 1](https://users.wfu.edu/masicaej/MasicampoBaumeister2011JPSP.pdf#page=13) · [Results](https://users.wfu.edu/masicaej/MasicampoBaumeister2011JPSP.pdf#page=14).

## What this changes for IDA

Before offering another planning exercise, ask whether a usable next step already exists. In a reviewed nonclinical test, record that answer and the desired activity before randomization. Compare an optional private first-action note, a brief goal label with the same time available, and quiet. Preserve existing reminders and allow refusal. Measure effort acceptable to the person, the chosen action, unwanted interruption and later return separately, linked within each occasion. Count every assignment, including declined offers, and predefine the joint outcome and thresholds. Test whether the extra instruction makes it harder to disengage when a plan already exists. That is a new hypothesis. The published planning-habit measure did not ask this question.

Run `python -B check.py` with Python 3.8 or later. The code checks the score recursion independently on a small exhaustive example. No participant files, hardware or network are required.
