[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Timing/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can knowing the way back change the break?

**Daniel John Murray · I Develop Awareness · R133 · Proposed nonclinical test**

[Offline calculator](../../../../papers/signal-2026-12-25/Inside-R133/Timing/check.py) · [Synthetic replay](../../../../papers/signal-2026-12-25/Inside-R133/Timing/check.txt) · [Prior design](https://github.com/thantiklermcirony/bounded-observer/blob/fdbecdccfb5ade42b9b8d14a695d1d00c2c4fcd5/apps/ida-lab/coverage/Centre.md)

Someone pauses a puzzle to read. A reminder will help them pick up the puzzle again. **Does knowing before the break when that reminder will be available change how easily they can read?** The distinguishing measurement comes *before* the reminder appears.

A static screen, a clock and the person's answers suffice to test this proposal. It isolates when information arrives. No extra backup decision, sensor, brain stimulation or thought content enters the calculation. The replay uses invented examples. No one has received this intervention.

## A comparison that can separate three explanations

Imagine one person on successive voluntary occasions. Use only invented, low-stakes items. Preserve all ordinary reminders and supports. The person chooses an acceptable break activity, including rest. Either timing and either return condition must be acceptable beforehand. Keep the option to decline, change plans or stop. Research would need independent review, consent, a data plan and a practical burden limit.

1. Set the same neutral puzzle and preparation time. Agree the break duration and return opportunity. Record how easy it feels to turn attention to the chosen activity on a scale from 0 to 10, higher easier.
2. Draw two independent fair coins after eligibility on every occasion. H means the invented label appears **at** the scored return opportunity. L means the label appears **just after** it. In either case it is eventually shown. Early discloses which before the break. Late gives matched neutral text and reveals which only after the break ratings. Explain the fair chances honestly. No hidden changes to the person's real tasks.
3. Before the break, ask the expected chance of seeing the label *at* return, in tenths. Asking itself could change attention. Keep the question and contact identical. Before any late reveal, repeat the ease rating and record the chosen activity, any change of goal, intrusiveness and worsening separately.
4. At the agreed return point record whether the person completed the correct next step in the fixed window. H supplies the label during that opportunity, L afterwards. Compare early with late **inside** H and L. A later difference between H and L could simply reflect this aid. Record no puzzle contents. End the visit before any new assignment.

If every repetition always guaranteed the label at the same point, a person could learn that fact and an early message could convey little. Here the two return times keep the question real. The same number of messages and the same opportunity within each condition help separate knowledge from the act of receiving help. The display's emotional meaning and expectations are still possible explanations.

| Pattern in ease, invented points | Early minus late in H | In L | Average | H minus L timing effect |
|---|---:|---:|---:|---:|
| Availability matters in opposite directions | +3 | −3 | 0 | +6 |
| General effect of receiving an early answer | +3 | +3 | +3 | 0 |
| Only later retrieval improves | 0 | 0 | 0 | 0 |

The first pattern could identify a cost of unwelcome news even when the average looks harmless. The second could indicate a useful common effect without any special role for the return time. The third would leave the relief hypothesis unsupported. These patterns do not uniquely identify a psychological process. Check whether reported expectations actually separate. Under effective concealment, H and L should agree in the late arm on **every pre-reveal outcome**. A clear difference calls for checking timing, leakage and implementation. An interval containing zero cannot establish concealment.

## Stop and interpretation rules

The calculator examines a particular proposal. An early H answer should give at least one extra ease point and ten percentage points more sustained activity. Its ease benefit should exceed the early L effect by at least one point. These are illustrative research margins. They have no established clinical meaning. The comparison concerns timing of an answer, with no comparison against ordinary quiet or an unsolicited interruption.

* Declines and stops take priority. End the activity whenever requested. Any safety concern, adverse report or unknown safety status requires review. Do not continue to fill a table. Keep earlier assignments in the accounting to the extent permitted. No output authorizes use.
* Before any study, fix the design, outcomes, margins and maximum acceptable burden. Review at complete chronological prefixes. The first upper bound below any proposed minimum excludes that joint target for the histories visited so far. Three lower bounds reaching their minima support only those three contrasts. Stop on either result, any safety or concealment concern, or the burden limit. Otherwise report uncertainty at the limit.
* Inspect adverse directions in **both** H and L even if all three thresholds are reached. The first synthetic example clears them while ease **falls** in L. Lower effort in H cannot compensate for deterioration elsewhere. Interpret the original activity alongside changes of mind, which can be appropriate. The mathematical target concerns the original choice. There is no inference about hidden preferences, sustained benefit or safety.

**Feasibility warning.** With complete reports, at 100 visits the conservative H ease half-width is 9.73 points before clipping. It first falls to one point, with the H activity half-width at ten percentage points, at **7,362 visits**. This is a property of this simultaneous procedure. It is neither a required sample size nor a reason to ask anyone to do this. Even that precision does not reliably detect gains exactly at the proposed margins. For instance, on the coverage event, with complete reports and true visited-history contrasts of at least +3, +0.30 and +3 respectively, subtracting two half-widths still leaves the three lower bounds at their targets by that point. Smaller effects can remain unresolved. A modest individual pilot could test acceptability, message comprehension and recording. To test small effects, design a less burdensome comparison with fewer primary contrasts, appropriate precision planning and independently reviewed recruitment.

## What the calculation estimates

Consider only visits actually reached. At each, allow all four potential responses to depend arbitrarily on the previous history. Require the current pair of coins to be fair independently of these responses and the past. A response is the outcome under **assignment**, including refusal. Assume well-defined potential scores, the observed score equals the assigned one when known, and no future assignment can affect it. The statistic targets the average of the immediate contrasts at these histories. A different past schedule could change which visits happen and what they are like.

Let $A=+1$ for early and $-1$ for late. Let $G=+1$ for H and $-1$ for L. For a reading $Y$ in $[0,B]$ put $Z=2Y-B$. For intrusion and worsening replace $Y$ by $1-Y$ so positive effects mean fewer such reports. For changed plans and expectations the raw direction has no preferred sign. The before rating is fixed before the coins. Contrasting ease after assignment therefore also contrasts the changes from before for the same visit.

| Column | Score | Maximum absolute score | Conditional expectation |
|---|---|---:|---|
| mean | $AZ$ | $B$ | Average of the two early advantages |
| H | $`2A\,1_{G=+1}Z`$ | $2B$ | Early minus late in H |
| L | $`2A\,1_{G=-1}Z`$ | $2B$ | Early minus late in L |
| difference | $2AGZ$ | $2B$ | H timing advantage minus L timing advantage |
| late | $`2G\,1_{A=-1}Z`$ | $2B$ | H minus L under late disclosure |

Average over the four equiprobable assignments to verify each identity. For example, the difference column gives $Y_{EH}-Y_{LH}-Y_{EL}+Y_{LL}$. Divide every sum by **all** assignments, including those with zero weight. The late column is omitted for retrieval because access is then visible. Six readings with five contrasts plus retrieval with four give 34 simultaneous comparisons.

### Why repeated looks are covered

Divide each complete score by its maximum absolute value. Subtract its conditional mean and sum to $S_n$. Before subtracting the mean the normalized score lies in $[-1,1]$. The conditional log moment generating function of its centered value has value and slope zero at zero. Its second derivative is a variance under exponential reweighting, at most one since the original range is two. Thus for every real $t$, $\exp(tS_n-nt^2/2)$ is a nonnegative supermartingale starting at one.

Average over centered normal $t$ with variance $1/64$. Completing the square gives $\sqrt{64/(n+64)}\exp(S_n^2/(2(n+64)))$. The probability it ever reaches $34/0.04$ is at most $0.04/34$, by stopping at the first crossing up to a finite horizon, then increasing that horizon. Taking a union over the 34 contrasts gives a simultaneous radius in normalized units

```math
r(n)=\sqrt{(n+64)\{2\log(34/0.04)+\log(1+n/64)\}}/n.
```

Multiply by the score limit in the table. For each missing reading add its entire possible signed score range to the sum before widening. Use zero if its weight vanishes. Intersect with the feasible effect range, twice the ordinary range for the interaction. This covers arbitrary missing patterns if the complete outcomes exist. If a score is undefined the interval only describes possible bounded completions. The argument is an application of [time-uniform confidence sequences](https://arxiv.org/abs/1810.08240).

### Why zero worsening reports still leave uncertainty

Fix the potential binary worsening report under early H before each coin pair. Let $K_n$ count the positives across all visited histories, including unseen ones. While no assigned early H visit has revealed a positive, multiply $(4/3)^{K_n}$ by one. After any such positive set it to zero forever. This is a nonnegative martingale. For each potential positive, the next multiplier is zero with probability one quarter and $4/3$ otherwise. Hence the chance of ever reaching 17 hidden positives with zero detections is at most $(3/4)^{17}<0.01$.

With complete adverse reports and no concerns, the script gives the smaller of 16 and the number of visits outside early H as an upper count. This separate error allowance and 0.04 for the intervals give joint coverage at least 95%. It concerns potential reports on visited histories only. It cannot rule out even a single adverse response in the future.

## Reproduction

Run **python -B check.py** for [the synthetic transcript](../../../../papers/signal-2026-12-25/Inside-R133/Timing/check.txt). For an appropriately obtained private sequence use **python -B check.py path/to/sequence.csv --n 20**, replacing 20 with the assignment count so far. Use one file per person outside the repository. The UTF-8 CSV header must be

~~~text
visit,timing,access,before,declined,expect,ease,activity,changed,intrusive,worse,retrieved,status
~~~

Use ordered visits 1 through n, early or late, H or L. Enter before, expect and ease as integers 0 to 10. Use 1 for yes and 0 for no for the other reports. Activity means the originally selected break activity was sustained as agreed. Changed means the goal changed. Retrieved means the correct step was completed within the scored opportunity. Declined means the person declined after assignment. Leave any unknown reports blank. Status is clear, stop, concern or unknown. The program prints descriptive means and observed counts by cell alongside the intervals. It checks the table structure and does not verify consent, randomization or completeness against an external assignment log. The derivation is written mathematics with software checks. No Lean verification is claimed.
