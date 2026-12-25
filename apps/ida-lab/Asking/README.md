# Could asking change who returns?

**I Develop Awareness · Daniel John Murray · Research note, 25 December 2026**

[Calculator](index.html) · [Lean](Asking.lean) · [Check](Checks.md) · [Python](check.py) · [Transcript](check.txt)

Imagine you put a puzzle down to read a story. Someone asks if you can give the story your attention without too much effort. That question might remind you of the puzzle. It might also break your concentration. If you come back to the puzzle later, did the question help you remember?

**The return rate can stay exactly the same while the people who return change.** That matters when the goal is to let someone give attention to what they choose, at a cost they find acceptable, and still pick up a task they want to finish.

## A warning from a real experiment

[Safati and Smilek (2026), Experiment 2](https://link.springer.com/article/10.3758/s13414-026-03228-5) asked people to press a key in time with a metronome. Each of 121 participants in the analysis tried two blocks in randomized order. Both had a progress bar and nine questions about their thoughts. Only one displayed markers showing exactly when the questions would appear.

With the markers, people reported less mind-wandering on average. Just before a question, their key presses were **less** consistent. The published mixed models give the following comparisons.

| Visible markers compared with no markers | Reported standardized difference, magnitude $d$ | Reported $p$ |
|---|---:|---:|
| Less reported mind-wandering, averaging the two types | 0.20 | <0.001 |
| More variable timing, last five responses before the question | 0.13 | 0.001 |
| Timing variability farther from the question | 0.01 | 0.333 |

These are the authors' model comparisons in the Experiment 2 results and figure 4. The first compares conditions overall. The other two compare conditions within each time window. The condition-by-window interaction also had $p=0.001$. The $d$ values are standardized contrasts, with direction described in words. They are not percentages of people or percentage-point changes. The last row does not establish equality. The authors discuss alternative explanations, including a shift towards consciously controlling a rhythmic movement. The experiments were not preregistered.

### Did the two changes occur together?

[Our aggregate replay](study.txt) uses the [authors' deidentified data and analysis script, linked under Data availability](https://link.springer.com/article/10.3758/s13414-026-03228-5). This is an exploratory paired comparison of the two blocks. **74 of 121** reported less mind-wandering with the markers. Of those 74, **40** had more variable timing just before the questions and **34** had less variable timing. Counting fewer wandering thoughts alone would miss that split.

| Block order in the shared file | People | Lower report with markers | Of those, more variable timing | Of those, less variable timing |
|---|---:|---:|---:|---:|
| Markers first | 62 | 43 | 17 | 26 |
| Markers second | 59 | 31 | 23 | 8 |
| Both orders | 121 | 74 | 40 | 34 |

Order deserves attention. The article's Experiment 2 participant paragraph lists **59** with markers first and **62** without markers first. The file gives the reverse counts by block, condition and order label. We use the file's grouping and flag the discrepancy. The pooled counts do not need an order label. A person's two blocks are at different times. Practice, fatigue and chance can contribute to the differences. These counts do not identify who was helped or harmed.

For each block we averaged the nine pairs of deliberate and spontaneous mind-wandering ratings, weighting both types equally. For each question we took the last five valid positive response times since the previous question or block start and computed the natural log of their sample variance in milliseconds squared. We averaged the nine log variances. This keeps the paper's focus on timing consistency. We compared participant averages directly, without refitting its models. Requiring all five immediately preceding trials to have valid responses and averaging only those complete windows gives **39** instead of 40. Every block retains at least four windows. Smaller and larger here mean any strict change, with no threshold for practical importance.

Both conditions involved questions. This study tests **advance notice of questioning**. It leaves open whether asking at all changes return, whether the person wanted to think about something else, and how much effort the break cost. No participant in this study tested IDA.

## One way to test the question itself

Start with one voluntary visit per person, a made-up puzzle, a break activity they choose and an agreed opportunity to return. Preserve existing supports and allow stopping or changing plans. Get participant input, informed consent, independent review and a data plan before any human study. The calculator uses invented percentages and takes no personal reports.

1. If studying advance assurance, use an honest draw for whether a reminder appears at the return opportunity or just afterwards. Independently assign early disclosure of that draw or disclosure after the break. Compare the messages **within the same delivery assignment**. The worked example below uses reminders available at return.
2. Separately randomize a brief question during the break or no question during the break. Explain both possibilities beforehand. Draw a time from the same prespecified eligible moments for everyone, including a silent time for the quiet group. Keep the assignment and time undisclosed until that moment, without a countdown. Both groups can still anticipate a possible question.
3. If asked, let the person report whether just before the question they could give attention to what they chose and whether the effort was acceptable. Keep both answers. Count a yes to both as $Y=1$. Complete this before any late disclosure or performance feedback. Avoid asking for thought content.
4. Record the same prespecified return outcome in both groups, for instance completing the agreed next step in a fixed opportunity. Keep delivery failures, changed intentions, unwanted interruption and worsening visible separately. Someone who chooses to finish for the day may have made the right decision for them.

The experiment directly compares return rates with and without the question. It can also compare the early and late messages on reports among those assigned a question, and on returns among those assigned quiet. Those comparisons are useful even if the following joint question stays unresolved.

## How many would say yes and also return in quiet?

Fix one message and delivery assignment. Imagine the same visit with and without the question at the selected moment. Let $R_1$ and $R_0$ be the two binary return outcomes. Quiet means no question during this break. Everyone still knew a question was possible. Let $Y$ be the answer **if asked**. There is no observed answer in quiet.

| Quantity | Meaning |
|---|---|
| $y$ | Probability of yes if asked |
| $s$ | Probability of return if asked |
| $a$ | Probability of both yes and return if asked |
| $r$ | Probability of return in quiet |
| $x$ | Probability of saying yes if asked **and** returning if left in quiet |

Random assignment can identify the first four probabilities with complete observations, well-defined assignments, no interference and outcomes consistent with assignment. The last combines two alternatives for a single visit. Even perfect population rates can leave it uncertain. It concerns a possible answer under this question. It makes no claim to read someone's unreported experience.

Suppose at most a fraction $k$ would change their return outcome in either direction because of asking. This is a **sensitivity assumption**. Equal return rates alone do not justify setting $k=0$. Use $k=1$ to impose no extra restriction. Write $h=r-s$. If $|h|>k$, the population rates contradict the assumed cap. Otherwise, for valid probabilities, the exact range is

$$
\boxed{\max\left(0,y+r-1,a+\frac{h-k}{2}\right)
\ \le x\le\
\min\left(y,r,a+\frac{h+k}{2}\right).}
$$

**Proof.** To fit the quiet returns into the yes and no groups we need $0\le x\le y$ and $0\le r-x\le1-y$. Within the yes group the mass returning changes from $a$ to $x$. At least $|x-a|$ must change. In the other group the mass changes from $s-a$ to $r-x$, costing at least $|h-(x-a)|$. Each minimum is attainable by keeping the smaller set of returners inside the larger one within that group. Thus the least total change is

```math
|x-a|+|h-(x-a)|=\max\{|h|,|2(x-a)-h|\}.
```

Requiring this to be at most $k$ gives the displayed bounds and constructs a joint distribution for **every** value between them. [Lean checks the one-group result](Asking.lean). With no extra restriction the interval reduces to the usual bounds on an intersection of two events.

For the early and late messages let the two ranges be $[L_E,U_E]$ and $[L_L,U_L]$. The difference in joint success probabilities, early minus late, has sharp range

$$
[L_E-U_L,\ U_E-L_L] .
$$

Subtracting opposite endpoints proves the bounds. In the absence of additional restrictions linking the two message assignments, take the product of any two compatible joint distributions to attain their respective values simultaneously. Mixing the endpoint constructions fills the range. This is a difference in group probabilities. It leaves individual responses to switching messages unknown.

## An apparent advantage that can reverse

These **invented** probabilities are shown per 100. Both messages produce 60 yes answers when asked, 60 returns when asked and 60 returns in quiet. Cap all changes in return at 20 per 100 within each message. The calculator opens on the early row.

| Message | Yes and return when asked | Would say yes and return in quiet |
|---|---:|---:|
| Early | 50 | 40 to 60 |
| Late | 40 | 30 to 50 |

The observed joint advantage when asked is 10 percentage points. The joint advantage involving quiet could run from **−10 to +30 points**. To construct the low end, in the early group move 10 returns from yes to no when switching to quiet. In the late group move 10 from no to yes. Each move replaces 10 returners with 10 others. Reverse the moves for the high end. All observed rates are unchanged.

## Where the calculation stops

The bounds treat input probabilities as known. Small samples can produce an apparent contradiction by chance. Choose the question, timing distribution, primary comparison, meaningful gain and acceptable burden before looking at results. For inference use a simultaneous uncertainty region for the input probabilities, then take the union of compatible ranges. Keep everyone assigned in the denominators. Missing reports, withdrawal or failed delivery need explicit handling. Where a binary outcome remains defined but unknown, allow all compatible completions before drawing a conclusion. If the outcome itself was undefined, revisit the question. Silence is never evidence of relief.

**Replay.** Run **python -B check.py** for the exact synthetic checks in [check.txt](check.txt). These enumerate every nonempty eight-cell integer table of size at most 12, check the possible integer totals and construct the fractional endpoints on doubled tables. The proof covers arbitrary probabilities.

For the separate descriptive replay, follow the authors' Open Science Framework link in the article. In *R Data File + Analysis Script* the files are **osf_data.RData** and **OSF.Rmd**. Run **python -B check.py --study path/to/osf_data.RData**. The optional reader checks the decompressed file digest, reads only the required vectors for Experiment 2 and prints aggregate counts. It runs no R code, writes no files and makes no network requests. No participant records are included here.
