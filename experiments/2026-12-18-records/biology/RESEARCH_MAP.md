# Which observation changes the answer?

Biology and measurement · Research map · 18 December 2026

A cell can carry the same marker early and late in an exposure while its chance of recovering changes sharply. A walker can put the same total force on the ground just before that force rises or falls. In a mathematical example, two systems agree on every total indefinitely and respond in opposite directions to the same transfer.

**The useful record depends on the question.** The aim here is to specify a record, find what it fails to distinguish and test whether one more observation would change the answer. A good prediction of the next value, a reliable identification of the mechanism and a sound choice of action are three different achievements.

These eight reports trace the work from a conjecture audit through seven follow-up investigations. The [subsequent tests](../biofinal/README.md) revisit several conclusions with further archives and stronger comparisons. The reports reuse some of the same people, cells, plants and measurements. Counting reports would overstate independent evidence.

| Question | Result worth checking | Where |
|---|---|---|
| Can missing labels overturn a conclusion? | One sample majority survives every allocation. The comparison between samples can reverse. | 1 |
| What constrains a recovery deadline? | Fixed mixtures, a shared law of motion and a shared final path each impose different inequalities. | 2, 3, 8 |
| Does earlier history help? | Yes in some records. The previous event can also identify the person or the point in a cycle. | 3–5 |
| How many decay rates can the instrument resolve? | The answer changes with baseline knowledge, time spacing and error tolerance. | 5–6 |
| Could observing longer settle the effect of an action? | Even infinite exact totals can leave the direction of the effect undecided. | 6–7 |
| Is a new sensor worth its cost? | A later sample from an existing sensor can beat an additional spatial measurement. | 7–8 |
| What should be measured next? | For a bounded loss, a robust decision can need fewer readings than reconstruction of the whole response. | 8 |

## How to read the evidence

**[P]** marks a mathematical consequence under the displayed premises, with an argument here or in the named supplement. **[D]** marks a derivation for further checking. **[H]** marks a proposed test with a stated way to lose. **[F]** preserves the name and scope of a failed candidate in these investigations. These labels are local to the comparisons below. They add no claim to the programme's formal ledger. There is no claim of priority, formal verification or independent peer review for these calculations. Empirical scores and checks of software are identified separately.

**[P] Record sufficiency.** Fix the admissible histories, measurement precision, future conditions and allowed actions. An exact answer $Q$ can be recovered from a record $R$ precisely when

$$
R(u)=R(v)\quad\Longrightarrow\quad Q(u)=Q(v)
$$

for every admissible pair. Necessity follows because the same input gives the same answer. For sufficiency, assign each attainable record the common answer of its histories. For a stochastic forecast of the full outcome, the answer is a distribution conditional on the same future challenge. For a decision, different states can have different outcomes and still admit the same best action. With ties one needs an action common to **all** the possibilities left by the record.

**[P] Prediction under squared error.** For a square-integrable outcome $Y$, discarded reading $H$ and known conditions $U$, the improvement in optimal mean squared error from retaining $H$ is

```math
\mathbb E\!\left[\big(\mathbb E[Y\mid R,H,U]-\mathbb E[Y\mid R,U]\big)^2\right].
```

Expand the squared errors. The cross term vanishes on conditioning on all three inputs. A zero difference establishes agreement of conditional means only. This identity applies to optimal predictions. A particular fitted model can lose accuracy when given more inputs. Many results below instead use mean **absolute** error, where a conditional median minimises loss. See section 4, `MATH.md`.

Each study specifies its own clock, units, weighting and comparison. A drive, response law, error cap or measurement map has to be supplied for its application. These are classical applications of the record question. No quantum premise, universal biological dynamics or clinical effect follows from them.

## 1. Conjectures and uncertain labels

[Claude_Conjectures_Audit.pdf](reports/Claude_Conjectures_Audit.pdf) · [check_conjectures.py](tools/check_conjectures.py)

The audit screened 270 titles from [Claude Conjectures](https://conjectures.claude.com/genome-gazing) and selected 24 entries with identifiable tests or ambiguities. The numbers below refer to the original catalogue. This was a targeted reading of reported evidence. The selection cannot estimate a failure rate across the catalogue.

- **[P] Entry 152.** With the recorded maternal assignments intact, at least 41 of 78 short duplications in the hotspots were maternal, even if every unresolved case was paternal. Two wrong maternal assignments could reduce that lower bound to a tie. Outside the hotspots, 389 unresolved labels leave a maternal range from 107/740 to 496/740. The direction of the full comparison remains open.
- **Published forecast misses.** In entry 273, 14 joint losses out of 78 fell short of the 20 required for the stated 25% threshold. In entry 232, the broader parental-expression comparison yielded below twofold paternal excess against a fivefold prediction. The narrower selections address different questions. Neither miss settles the entire biological explanation.
- **A measurement ambiguity.** Entry 26 counts visible RNA joins. Even if those counts were exact, 10 visible joins out of 100 damaged molecules leave room for the other 90 to be restored seamlessly or lost entirely. Entry 290 illustrates a related problem with labels. Two stocks called MC38 gave different responses in a published comparison. The stock name discarded a distinction needed for that outcome.

**Check.** Run `python tools/check_conjectures.py` from this directory with the Python standard library. It recomputes finite bounds and selected count tests from transcribed aggregates. It performs no sequencing analysis. The PDF links each numbered example to its source.

## 2. Recovery, exposure and commitment

[Recovery_and_Commitment.pdf](reports/Recovery_and_Commitment.pdf) · [Recovery_Research.zip](evidence/Recovery_Research.zip)

Mizrachi and colleagues reported colony formation in separate groups of oxidised diatom cells after exposure ended at 30, 60 and 100 minutes. The means were 92.3%, 45.1% and 12.7%. A marker useful for predicting fate under continued exposure can leave recovery after withdrawal unresolved.

**[P] Fixed mixtures.** Suppose each latent type contributes $a_i e^{-k_i t}$, with $0\le a_i\le1$, $k_i\ge0$ and unchanged type weights. For $r>1$, each contribution at $rt$ is at least the $`r`$th power of its contribution at $t$. Jensen's inequality then gives $S(rt)\ge S(t)^r$. Taking the reported means as exact, the 30-minute reading requires at least 85.19% at 60 minutes. The observed 45.1% is incompatible with that description. Changes in which cells qualify for the marker can break the stable-mixture premise. These means do not trace individual fates.

**[D] A more discriminating timing test.** Assume a shared scalar law $\dot X=\Phi(Q-X^2)/2$, with $\Phi(0)=0$, $\Phi'(0)=1$, a common clock and a strictly monotone readout. For four positive rates $r_i^2=a+id$, $a,d>0$, compare two descents. Under $Q=r_0^2$ time the crossing from $r_2$ to $r_1$. Under $Q=r_1^2$ time $r_3$ to $r_2$. Provided both descents occur with finite positive durations,

$$
\frac{r_3}{r_2}\le\frac{\tau_0}{\tau_1}\le\frac{r_2}{r_1}.
$$

The substitution $b=X^2-Q$ puts both integrals on $[d,2d]$. The ratio becomes a positive weighted average of $\sqrt{(a+b+d)/(a+b)}$. The bound tests the common speed law at finite displacement. Predicting a deadline beyond the observed region additionally requires an assumption about motion there. No biological archive in this stage supplied the full four-level calibration.

**[F] Fluctuation persistence at hour 96.** For 25 eligible populations from the Cerini *Paramecium* archive, adding detrended lag-one correlation increased mean absolute error from 17.44 to 17.97 hours. The planned 10% reduction failed. The within-arm rank test also missed its threshold. The target was a recorded abundance crossing with capped follow-up.

**Replay.** In `Recovery_Research/`, start with `MATHEMATICAL_CHECKS.md`, `return_test.py`, `unequal.py`, `forward.py` and `check_bounds.py`. `score_returns.py example_returns.json` uses a synthetic example. `PLAN.md`, `source/decode_cerini.py`, `populations.py` and `verify.py` describe the population test and checks.

## 3. Matching the present and forecasting recovery

[What_Recovery_Remembers.pdf](reports/What_Recovery_Remembers.pdf) · [Recovery_Evidence.zip](evidence/Recovery_Evidence.zip)

Among 717 first eligible Málaga treadmill visits, 204 people formed 89 groups matching on the two early heart-rate medians. Within those groups the median later range was 9 beats per minute. The largest was 36. That example was selected to illustrate a limit. It is not the typical spread.

In repeated efforts from Putti and colleagues, including a pre-effort reading improved held-out-person error from 5.83 to 3.93 beats per minute in a model also using early recovery, duration and effort number. Nine of eleven people benefited.

**[F] Frozen pre-effort transfer to Málaga.** For a comparison restricted to shared inputs, the model trained on repeated efforts went from 10.24 to 21.96 beats per minute of error when the prior reading was included. A warm-up and a short rest between bouts describe different conditions. Local retraining helped, but it answered a different question.

The hERG current comparison also depended on its rival. A quadratic relaxation fit reduced average error from 19.31 to 10.33 pA relative to a single exponential over the 0.6–1.6 second test window. Against two positive exponential components the gain fell to 3.9%. In a separate matched-window comparison the gain against one exponential was 58.7% in the original nine cells and 3.8% in five Kemp cells. On eleven wheat leaves a simple interpolation beat both proposed return models. The [later channel study](../biofinal/README.md) asks a distinct question about choosing early measurements.

**Replay.** In `Recovery_Evidence/`, see `THEORY.md` and `source/PROVENANCE.md`. The matching checks are `match.py` and `audit_matched.py`. The transfer work uses `history.py`, `control.py` and `malaga.py`. See `rivals.py`, `paired.py` and `rerun.py` for curve comparisons, leaf crossings and the complete order of execution.

## 4. Earlier readings, personal baselines and clocks

[What_the_Past_Predicts.pdf](reports/What_the_Past_Predicts.pdf) · [Across_Fields.zip](evidence/Across_Fields.zip)

Knowing the heart rate 80–100 seconds into a previous recovery reduced forecast error at that same stage by 14.7% in repeated efforts and 10.7% in repeat Málaga visits. Each test person stayed out of training. Within-person comparisons weakened the pre-effort association in Málaga. Stable differences between people can make old observations valuable.

Portugal's electricity data sharpened the timing question. For horizons of 3, 6 and 12 hours, the best of 52 old readings occurred 165, 162 and 156 hours before the forecast. Each points to the **target hour** one week earlier. At six hours the gain was 77.1% in mean squared log error across 348 customers. The weekly rule gave little help in the Beijing air-quality comparison.

**[P] An error bound on matched readings.** Suppose the same true current-to-later map is nonexpansive. Identical reported current values and absolute error at most $\varepsilon$ at each reading put the true current values within $2\varepsilon$. Their true endpoints are no farther apart. Reporting can add another $2\varepsilon$. A 36-beat spread therefore requires at least 9 beats per minute of allowance under this joint model. It does not estimate instrument noise.

**Replay.** In `Across_Fields/`, see `MATH.md`, `PLAN.md`, `source/` and `reproduce.py`. Follow `rich.py` and `channels.py` for recovery, `clock.py` for the time comparisons, and `verify.py` for checks. `next_test.py --self-test` exercises the proposed external scorer on constructed inputs.

## 5. What does a history effect actually identify?

[Whose_Memory_Is_It.pdf](reports/Whose_Memory_Is_It.pdf) · [Observer_Memory_Evidence.zip](evidence/Observer_Memory_Evidence.zip)

**[P] Two generators, one observed law.** Choose a coin with probability of heads $1/4$ or $3/4$ once, with equal prior weights. Toss it independently thereafter. An alternative generator keeps a count $k$ of heads in $t$ tosses and sets the next probability to

$$
g(t,k)=\tfrac14+\frac{1}{2(1+3^{t-2k})}.
$$

Bayes' rule gives exactly this predictive probability for the fixed coin. Multiplication of the conditional probabilities gives identical probabilities for every finite sequence. Even a perfect sequence predictor cannot determine which mechanism was used. A controlled intervention would need to distinguish them.

**[P] A fifth-value test.** For equally spaced, undisturbed readings above a known zero, assume a nonnegative mixture of fixed retention fractions $z\in[0,1]$. Write the first four readings as $p,x,q,r$, let $D=pq-x^2>0$, and assume the interior two-rate fit has distinct admissible roots and positive weights. With $A=(pr-xq)/D$ and $B=(xr-q^2)/D$, the fifth reading must obey

$$
Ar-Bq\ \le t\le\ r-\frac{(q-r)^2}{x-q}.
$$

The lower and upper gaps are integrals of $(z^2-Az+B)^2$ and $z(1-z)(z-(q-r)/(x-q))^2$ against the mixture. The supplement supplies endpoint constructions. For the constructed sequence $10,6,4,2.88$, the interval is $[2.176,2.2528]$. A fifth value of 2.196 allows a positive mixture and excludes the two-rate explanation. At 2.15 the whole stated class fails. With a free constant baseline, work on successive drops and propagate error in every observation.

**[F] Cycling previous-endpoint screen.** In 29 cyclists the average gain was 6.9%, short of the specified 10%. The lower resampling endpoint against a nearby reading was negative. The two protocol versions also disagreed. This archive lacked the channels required for the separate 30-person test in section 4. In the original treadmill condition, the previous recovery window overlapped a window shortly before the next effort by 87.8% on average. A timestamp is part of the measurement.

**Replay.** Start at the archive root with `PROOFS.md`, `reproduce.py --math` and `forecast.py --check`. `DECISIONS.md`, `ORDERED_MEMORY.md`, `ordered_memory.py` and `BATTERY.md` distinguish the physiological evaluations from the constructed examples and the battery-voltage stress test.

## 6. Resolution and the sign of an action

[Which_Reading_Changes_the_Answer.pdf](reports/Which_Reading_Changes_the_Answer.pdf) · [Measurement_Evidence.zip](evidence/Measurement_Evidence.zip) · [One_More_Measurement.html](tools/One_More_Measurement.html)

In 36 held-out brain MRI records, all 216 tested local echo contrasts followed the expected alternation. Including parity reduced forecast error on echoes 7 and 8 by 42.1% against the curved fit. A common template remained competitive.

**[F] Transferring the MRI parity forecast to muscle.** Both separate muscle acquisitions showed the corresponding signs. Both forecasts worsened. The anatomy and echo spacing differed, and participant overlap was unknown. A repeatable pattern can coexist with a failed forecast.

**[D] A limit on resolving rates.** For six equally spaced values from an ideal positive decay mixture with an unrestricted constant offset, take the five successive drops $m_0,\ldots,m_4$. Let $H_{ij}=m_{i+j}$ for indices 0 through 2 and $v=(1,-1,1)^\top$. Under the positive-definite moment condition, the supplement derives the distance in maximum absolute error per raw reading to at most two modes,

$$
d_2=\frac{1}{2v^\top H^{-1}v}\le\frac{m_0}{578}.
$$

The factor 578 comes from $2T_2(3)^2$, where $T_2(x)=2x^2-1$. The distance is an infimum allowing limiting rates and compensating offsets. An admissible singular moment matrix already allows at most two modes. This describes how closely one ideal signal family can mimic another. It supplies no accuracy specification for a real instrument.

**[P] A stronger limit on total-only measurements.** Start at $(2,1)^\top$ and at each step apply one of two fixed matrices,

```math
A=\frac1{40}\begin{pmatrix}31&5\\3&17\end{pmatrix},
\qquad
B=\frac1{40}\begin{pmatrix}21&11\\5&27\end{pmatrix}.
```

Both have trace 1.2, determinant 0.32 and matching first two totals. Their common second-order recurrence forces equal totals at every passive step. Move 0.5 units from the second component to the first at the start. At step two the unchanged total would have been 1.74. The two new answers are 1.92 and 1.56. Even an unlimited passive record of totals cannot tell us which way this action will move the result. A component reading can distinguish the models.

**Replay.** At the archive root, see `action/ACTION.md`, `action/Three_totals.md` and their checkers. `independent/THEORY.md` and `independent/rational.py` give the resolution argument and exact examples. `METHODS.md`, `held.py`, `external_test.py` and `reproduce.py` locate the empirical checks. The viewer demonstrates the constructed transfer.

## 7. Choosing between a new sensor and more history

[What_to_Measure_and_When.pdf](reports/What_to_Measure_and_When.pdf) · [Measurement_Evidence_and_Code.zip](evidence/Measurement_Evidence_and_Code.zip) · [Reading_Explorer.html](tools/Reading_Explorer.html)

To predict total force over the next 100 ms, a nearest-neighbour forecast used three timed totals and forefoot force. Each walk supplied its own earlier examples. On 92 recordings, the four-input rule scored 4.047 against 4.576 for twenty equally weighted totals. Weighting the same twenty totals more carefully lowered their error to 4.015. Adding forefoot to that stronger history lowered it again, to 3.733. Errors are in percentage points of each walk's opening reference. The weighting comparison was exploratory.

**[F] Four-input advantage over the weighted history.** The weighted history beat the short rule under that scoring convention. In a subsequent comparison fixed before scoring a different task, adding forefoot to the weighted history reduced error by 5.49% on 27 paired walks, helping 22. The new task reused participants. Section 8 adds another instrument.

A second analysis asked whether moving the same share of seed from one species to another reverses the harvest effect across two backgrounds. In the Kirwan grassland records, 15 of 31 sites showed a reversal after averaging two planting densities. Only three sites repeated the same reversal at both densities. None retained it under an illustrative ±0.25 t/ha allowance per plot. The two densities represent distinct conditions.

**[P] Four-reading interaction check.** If two changes must agree, the discrepancy is $I=(B-A)-(D-C)$. The smallest unrestricted uniform correction making them equal is $|I|/4$. Four changes of at most $e$ can move the discrepancy by at most $4e$, and the four appropriate signs attain the bound. In a table with shared entries, satisfying each local check need not supply one simultaneous correction.

**Replay.** In `Measurement_Evidence_and_Code/`, begin with `PLAN.md`, `WEIGHTS.md`, `TASK_SHIFT.md` and `rebuild.py`. See `gait/verify_primary.py`, `task/check_matches.py`, `plants/METHODS.md`, `pots/plant_sources.md`, `field/check_field.py` and `signs/SHARE.md`. The viewer exposes the effect of changing history weights and plot tolerances.

## 8. A measurement budget, a change of scale and a shared path

[Which_Measurements_Earn_Their_Place.pdf](reports/Which_Measurements_Earn_Their_Place.pdf) · [Measurement_Research_Package.zip](evidence/Measurement_Research_Package.zip) · [Measurement_Planner.html](tools/Measurement_Planner.html)

**[D] Which missing harvests matter?** In the Xu pot experiment the starting count of grasses ranged from 0 to 12, with only even counts reported. There are six missing odd counts in each of twelve water conditions. A decision chooses one count per condition to minimise the largest possible yield loss relative to the best count in the same feasible response curve. This minimax regret problem can have a robust answer even when the true optimum varies between compatible curves.

Assume errors bounded by ±0.25 g per mean and a cap $K$ on the absolute second difference for a one-plant step. At $K=2.725$ g, the smallest common cap compatible with the digitised values, 15 additional means match the worst-case guarantee of all 72. The design allows different counts in different conditions. The finite constructions also examine deterministic adaptive designs. Above 34.7 g all 72 means are needed under this criterion. The data do not establish the small cap or the error bound. The [later sensitivity analysis](../biofinal/README.md) explains why the 15-mean shortcut cannot be promised in practice.

**A rival on another insole.** Of 17 normal walks, nine permitted the inherited scoring windows. Adding front pressure helped on all nine. Adding only the last total sample beat that spatial addition on eight. Mean errors were 13.195 with history, 12.341 with the spatial addition, 11.493 with the last total instead and 11.168 with both. The source used two-way filtering, which limits claims about live forecasts.

**[P] A change of scale.** Hold two sets of individual predictions fixed. Let $D(m)$ be the expected reduction in squared error of their average predictions for the average outcome on a uniform sample of $m$ of $n>1$ individuals without replacement. The finite-population variance of each mean residual gives

$$
D(m)=D(n)+\frac{n-m}{m(n-1)}[D(1)-D(n)].
$$

A Swedish spring-vetch plot illustrated opposite signs at the two endpoints. The identity specifies all intermediate values once the endpoints are known. It cannot predict their signs in a new cohort.

**[P] What a common path cancels.** Under $\dot X=m(X)[u-r(X)]$, assume positive mobility, $r'>0$ on the branch and a fixed scale for the drive. Write $s=r(X)$ and $\lambda(s)=m(X)r'(X)>0$. By the chain rule $\dot s=\lambda(s)(u-s)$. For a constant drive $`u_*<s_1<s_2`$, the delay between starts at $s_2$ and $s_1$ to any shared downstream mark is

```math
\Delta T=\int_{s_1}^{s_2}\frac{ds}{\lambda(s)(s-u_*)}.
```

This requires the later path and timing convention to coincide. A shared unknown tail cancels. A history-dependent tail need not cancel.

**[P] A global consistency check.** A timing table must then have the form $T_{ij}=b_j-a_i$. Every interval observation is two directed upper bounds on differences. A negative cycle makes simultaneous fitting impossible by telescoping. With no negative cycle, shortest paths from a common source supply feasible values. This verifies additive timing alone. In the constructed three-by-three example every four-entry check permits an error of three time units. A six-entry cycle forces four. An explicit fit reaches four. The [subsequent tests](../biofinal/README.md) applied this distinction to pupil and voltage records and separately tested a rate estimate.

**Replay.** In `Measurement_Research_Package/`, see `decision/continuous/README.md`, `decision/continuous/ADAPTIVE.md` and `panels/README.md` for the harvest calculations, `fscan/README.md` and `timing/README.md` for force, `populations/proof.md` for averaging, `clock/CLOCK.md` for timing and `shared_time/check.py` for joint feasibility. `recheck.py` controls the replay. The viewer includes a synthetic timing example and conditional design explorer.

## 9. An open prediction and instructions for checking the work

**[H] Previous recovery under matched effort.** Section 4's `Across_Fields/NEXT.md` describes a test for one independent archive with 60-second efforts and 120-second recoveries under a consistent protocol. Require at least 30 people and three eligible predictions each. Predict heart rate 80–100 seconds into recovery. The baseline uses the effort number and readings of heart rate, oxygen uptake and carbon dioxide production before and shortly after the effort. Add only the previous recovery's heart-rate endpoint.

Keep each test person out of fitting and give each person equal weight. The extra reading must lower mean absolute error by at least 10%, help a majority and beat all three alternatives of copying the last endpoint, carrying forward the previous change and averaging earlier endpoints. The 2.5th percentile of the gain from 4,000 person-level bootstrap refits must also be positive. A valid comparison failing any of these conditions loses. Insufficient eligible people leave it open. This is a proposal for existing records. Eligibility, protocol and time alignment must be checked upstream of the scorer.

**Sources and replay.** The [reports](reports/) give source credits, identifiers, links and the conditions used in each comparison. The [public archives](evidence/) preserve the directory names used above. Begin with the public-edition section of each `README.md` and run `sha256sum -c SHA256SUMS` alongside it in a fresh extraction. The public instructions supersede earlier references to bundled recordings, offline replay and historical checksums. `WITHHELD.csv` identifies omitted or replaced files and their original digests. Some analyses require separate access to the original sources under the providers' terms. Keep recordings and individual results local.

Run the named Python files from the indicated project root with assertions enabled. Some scripts regenerate tables. A software self-test checks the implementation on the supplied examples. It cannot establish an empirical effect. Dated local plans in these archives do not constitute external preregistration.

**Local viewers.** Download the [HTML files](tools/) and open them in a browser. Their controls work offline. The public `Reading_Explorer.html` uses group means and counts in place of the ordered errors from individual walks. Its symbols show wins together and the remaining walks together. The selected illustration omits the recording name and bin numbers. The displayed comparison values and symbol counts agreed with the original across all group and weight settings in a script-level check. All 76 settings of the grassland error control also agreed.
