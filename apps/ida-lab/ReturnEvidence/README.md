# How much could a sensor improve a simple cue?

**I Develop Awareness · Daniel John Murray · 25 December 2026 · Exploratory reanalysis**

[Paired results](paired.txt) · [Calculation](paired.py) · [What could be improved?](ceiling.txt) · [Code](ceiling.py) · [Related workplace study](Field.md) · [Lean](ReturnChoice.lean) · [Dependency report](ReturnChoice-log.txt)

**The immediate design choice is what to tell someone when they come back.** In one multitasking study the strongest lead is a brief, useful pointer to the next action. A different and still open question is whether knowing the pointer will be there makes the pause itself easier. These need separate tests.

### What happened to the same people?

In [Chen et al. (2025), Experiment 2](https://doi.org/10.1038/s41598-025-09358-4), 25 people did interrupted computer tasks with and without induced fatigue. After an interruption they could see no cue, an arrow indicating the previous action, or cues indicating what needed attention next. The cues came from the state of the task. Participants rated overall workload (NASA-TLX) and situation awareness (SART) **after each condition**. Neither scale measures the experience of taking a break.

Our calculations use the [authors’ public workbook](https://osf.io/vfwcq/files/osfstorage/68025c308914a055db763981), sheets NASA and SART, cells D3 through I27, aligned by participant. Each row below compares the next-action condition with a different condition in the same 25 people. Negative workload differences favour the next action.

| Session | Comparison | Mean workload change | Lower workload | Also higher awareness | Also tied | Also lower |
|---|---|---:|---:|---:|---:|---:|
| Fatigue | Next vs none | −11.88 | 22 | 15 | 1 | 6 |
| Fatigue | Next vs last | −8.04 | 19 | 12 | 4 | 3 |
| No induced fatigue | Next vs none | −2.00 | 14 | 9 | 0 | 5 |
| No induced fatigue | Next vs last | −1.88 | 9 | 9 | 0 | 0 |

The final three columns split the lower-workload group. **Six of 22** is the reason to ask a second question even when the average looks good. Lower awareness here means a lower self-rating. This alone cannot establish that the cue caused an error. Among 11 people with higher workload from the next cue versus none without induced fatigue, nine showed the opposite ordering in the fatigue session. A single visit is a poor basis for labelling a person.

### A limit a better sensor still has to face

Take the two recorded workload scores $N_i$ without a cue and $A_i$ with next-action cues. Freeze these scores. A rule that selectively suppresses the cue instead of always giving it can save at most

$$
\frac1{25}\sum_i \max(A_i-N_i,0).
$$

For each paired row the extra saving is zero or $A_i-N_i$. Choosing the lower workload in hindsight attains the bound. This argument includes randomized choices by averaging. With three options, replace the row saving by $A_i-\min(A_i,N_i,L_i)$ where $L_i$ is workload with the last-action arrow.

| Extra saving over always showing the next action | Fatigue | No induced fatigue |
|---|---:|---:|
| Withhold selectively, best possible replay | 0.28 | 2.96 |
| Choose any of the three, best possible replay | 1.08 | 4.52 |

This is a bound on replaying these scores. It is **not** a ceiling on future people, different cues, different timing, an EEG system that changes the experience, or the value of avoiding an unwelcome prompt. With unmeasured fluctuations even this hindsight saving may be impossible to achieve prospectively. It is expressed in workload points. A device burden would have to be measured in comparable units to subtract it.

A second replay permits the next cue only on rows where awareness is at least as high as with no cue. In the fatigue session the best binary saving over no cue falls from 12.16 to 9.80. This uses future outcomes. It is a diagnostic for choosing study goals, never a deployable decision rule. The published EEG sheet includes condition-specific averages. Only 22 of 23 alpha labels match the ratings exactly. We did not infer missing identities, use post-choice information to make predictions, or test an EEG policy.

### A discrepancy in the reported interaction

The published workload paragraph near [Fig. 13](https://www.nature.com/articles/s41598-025-09358-4#Fig13) reports an interaction of 20.97 and a fatigue-only comparison of 22.47. We obtain **6.38044** for the interaction, **20.97223** in fatigue alone and **0.46505** without induced fatigue. The interaction uses an uncorrected repeated-measures F test with 2 and 48 degrees of freedom and nominal p about 0.00349 under the usual model including sphericity. Applying a one-factor test to within-person session differences and directly removing both main effects from each two-by-three table agree. The SART interaction is 1.93142, consistent with 1.93 in the article. The workload mismatch remains unexplained. We cannot tell whether data version, transformation, model or reporting is responsible. The descriptive counts use the workbook directly.

The separate 15-person [Experiment 1, Table 2](https://www.nature.com/articles/s41598-025-09358-4.pdf#page=7) reports lower mean workload with next than last, but the printed awareness means run the other way. The text and table warrant checking. We found no matching individual Experiment 1 ratings in this workbook. No experiments were pooled. The original study concerned multitasking, with cues whose content and number could differ. A speaker, a handwritten bookmark and IDA have not been shown equivalent to this display.

### What IDA should test next

1. **Check what the person wants.** Staying with an activity, switching and pausing are all legitimate. Use an ordinary, unimportant task. Keep usual reminders. Record an existing plan before assigning anything. Respect opt-out throughout.
2. **Separate two questions.** With the actual return cue held fixed, randomize when the participant learns that it will be available. Ask about ease of attending to their chosen activity before the later confirmation. In a separate comparison, randomize no cue, last action and next action on return. Match salience, time and number of prompts. Measure willingness, workload, awareness, errors, later unaided return and worsening separately.
3. **Require added value.** Start with the person's choice, a timestamp and an accessible static display. Optional audio would be a separate delivery comparison. Only test a sensor if a prespecified decision remains open. Compare a frozen rule using information available before the offer against asking the person, task state and the best simple cue. Include failed readings, refusals and equipment burden. A held-out test should include new people. If the rule cannot improve the agreed outcome while protecting the other outcomes, drop that use of the sensor.
4. **Preserve the stopping rule.** If assurance changes return performance alone, do not claim relief. If neither ease nor return improves enough to matter in an adequately powered test, retire that version. Set meaningful thresholds with participants before collecting data. Require independent ethics review and consent before human testing. The [equipment review](https://github.com/thantiklermcirony/bounded-observer/blob/main/apps/ida-lab/Return/Equipment.md) gives no basis to escalate stimulation from these results.

### Replay

Use Python 3.12 with openpyxl 3.1.5. Obtain the [authors’ workbook](https://osf.io/download/xb2qn/) separately. The scripts check SHA-256 bf568d758faf47ecdde4fde3b9c609fb0c86d3b76997ff4703355140b178100e before reading. No workbook or individual results are distributed here.

```text
python -B paired.py "experimental data.xlsx"
python -B ceiling.py "experimental data.xlsx"
python -B field.py
lean -DwarningAsError=true ReturnChoice.lean
```

The [workplace calculation](Field.md) uses only published correlations and the Python standard library. Lean checks six scalar statements in the project’s Mathlib environment. The statistical interpretations and the effects on people are outside that proof.