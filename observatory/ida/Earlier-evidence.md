# IDA evidence review

[Virtual study](README.md) · [Recalculation script](summary_sensitivity.py) · [Instrument audit](Instrument-audit.md) · [IDA branch](../../branches/ida/README.md)

These earlier analyses ask whether extra measurements predict later outcomes. Neither compared a reminder policy to someone's own timing. The virtual study uses no observations from these analyses.

**The experiment asks whether a measurement changes a decision in time to improve a later outcome.** The [September design](https://github.com/thantiklermcirony/ida-stateatlas/blob/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/research/IDA_Project_Position.md#L3-L17) distinguishes temporary relief, subsequent capacity and sustained change. The [prediction register](https://github.com/thantiklermcirony/ida-stateatlas/blob/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/data/tests.json) separates IDA-1, extra predictive value, from IDA-2, extra value of acting on it. The [branch contract](https://github.com/thantiklermcirony/bounded-observer/blob/1c350795c422bc8b0420c412655bf721eb0c04a5/branches/ida/README.md#L3-L30) requires an independent endpoint and a strong comparator. The [engineering record](https://github.com/thantiklermcirony/ida-stateatlas/blob/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/DEVELOPMENT_NOTES.md#L49-L58) covers synthetic packets and an unfabricated prototype.

## What follows from the model

The [StateAtlas decision code](https://github.com/thantiklermcirony/ida-stateatlas/blob/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/lib/discovery.mjs#L1-L33) minimises expected later loss plus action cost. With fixed states, losses and observation laws, information has nonnegative gross value because the current action can always be retained. Perfect state information bounds that value above. In the four-state fixture the best fixed risk is 0.405 and the statewise optimum averages 0.2525, so even a perfect measurement can save at most 0.1525 before measurement cost. This is a synthetic calculation. A probe that changes the state needs its own transition model. The [assumptions](https://github.com/thantiklermcirony/ida-stateatlas/blob/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/DEVELOPMENT_NOTES.md#L35-L41) include known response matrices, Gaussian noise and independent observations.

## Recovery before renewed demand

The [locally dated specification](https://github.com/thantiklermcirony/ida-stateatlas/blob/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/research/IDA_Discovery_Protocol.md#L3-L27) asks whether heart rate and skin conductance add information beyond task history and the latest physiological snapshot. The [Roy–Nuamah dataset](https://physionet.org/content/neuro-stress-resilience-hci/1.0.0/) has 35 people. [StateAtlas retained 34](https://github.com/thantiklermcirony/ida-stateatlas/blob/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/research/IDA_Project_Position.md#L23-L38) after excluding an ambiguous time alignment. The outcome was subsequent task deviation during the second stress period. The [analysis](https://github.com/thantiklermcirony/ida-stateatlas/blob/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/research/analyze.py#L52-L109) uses nested leave-one-person-out ridge regression with training-fold scaling and penalty selection. Error and gain are in tank units. Positive gain means lower candidate mean absolute error (MAE).

| Reference → candidate | MAE | Gain | People with lower error | Published descriptive 95% range |
| --- | ---: | ---: | ---: | ---: |
| Task history and latest physiology → add residue | 185.75 → 188.16 | −2.42 | 13/34 | −12.86 to 8.27 |
| Basic performance → add behavioral history | 191.15 → 178.07 | +13.08 | 20/34 | −14.33 to 38.70 |
| Snapshot → add residue | 199.79 → 246.08 | −46.29 | 9/34 | −76.75 to −19.74 |
| Snapshot and recovery means → snapshot and residue | 219.19 → 246.08 | −26.88 | 11/34 | −57.83 to −0.35 |

[Published results](https://github.com/thantiklermcirony/ida-stateatlas/blob/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/data/results.json) use 10,000 paired resamples of fixed out-of-fold errors. Overlapping training sets and omitted refitting limit interpretation. The primary gain stayed negative with physiological alignment shifted by either ten seconds. The best recorded MAE came from behavior alone. One cohort cannot establish repeatability within a person.

**New sensitivity check.** Holding each prediction fixed, omit every possible pair of scored cases and average the remaining 32 paired error differences. The primary gain ranges from −7.32 to +2.24 and turns positive in 32 of 561 subsets. Behavioral history beats basic performance in all 561 subsets by 3.06 to 24.94 and beats the full model including residue by 2.77 to 14.05. These overlapping subsets measure sensitivity to individual cases. They supply neither independent replications nor a confidence interval.

**What remains testable.** The tested residue averages absolute deviations outside a one-standard-deviation band. Reordering the early recovery observations within each physiological channel while keeping the last minute fixed leaves the residue, mean and snapshot unchanged. A prospective reanalysis plan could compare order-sensitive return features with equal-size generic histories, the same features after shuffling early recovery, and behavior alone on identical held-out people. This would test time order. A fresh cohort would still be needed for confirmation.

## Pupil measurements and assignment

The [ANTIDOTE paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12855936/) reports 100 healthy volunteers in an experimental setting. The randomized packages yielded mean seven-day intrusion counts of 11.62 (95% interval 8.42–15.56) and 21.00 (15.04–28.02), 50 per arm. Both arms used AI guidance. The [StateAtlas reanalysis](https://github.com/thantiklermcirony/ida-stateatlas/blob/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/data/antidote.json) gives a permutation p-value of 0.0149 for this group contrast. The published intervention-arm exploratory regression had 45 complete cases. The reminder coefficient was +33.21 (2.14–64.28) and the task coefficient was −28.41 (−52.33 to −4.49). These associations do not establish a benefit from pupil-guided action.

The [secondary protocol](https://github.com/thantiklermcirony/ida-stateatlas/blob/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/research/ANTIDOTE_Secondary_Protocol.md#L3-L12) followed publication. The [held-out screen](https://github.com/thantiklermcirony/ida-stateatlas/blob/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/research/analyze_antidote.py#L11-L45) uses training-fold median imputation and missingness indicators. Pre-task pupils improve MAE against the specified assignment-plus-mood comparator from 12.4414 to 12.2986. Assignment alone scores 12.2926. Adding during-task pupils worsens MAE to 12.3625 while slightly improving root mean square error against assignment alone, 19.206 versus 19.286. That signal comes too late for the earlier choice. The public summary gives no paired uncertainty for the prediction contrasts. The published coefficient intervals address a different question.

## Separate evidence

- The [IDA Live calibration gate](https://github.com/thantiklermcirony/bounded-observer/blob/1c350795c422bc8b0420c412655bf721eb0c04a5/apps/ida-live/docs/GATE.md#L6-L36) predicts attention self-reports. It does not require superiority to the flat map. The [implementation](https://github.com/thantiklermcirony/bounded-observer/blob/1c350795c422bc8b0420c412655bf721eb0c04a5/apps/ida-live/ida_live/analysis/gate.py#L58-L101) averages map distances but computes flat distance after coordinate averaging. Different model masks can also leave different scored samples. Compare identical transformations and shared scored rows before interpreting any curvature advantage.
- The [Observatory mouse study](https://github.com/thantiklermcirony/empirical-observatory/blob/d38022d6fd36ecda008b5e091e892cb8aa660ee6/public/research/Recovery_Lab_Report.md#L3-L40) separately missed its coverage and added-history thresholds. Its 214 animals are independent of both human screens. The [geometry lab](https://github.com/thantiklermcirony/empirical-observatory/blob/d38022d6fd36ecda008b5e091e892cb8aa660ee6/research/geometry-discovery-v0.2.1/README.md#L3-L9) supplies synthetic ambiguity examples only.

## Reproduce the sensitivity check

The [script](summary_sensitivity.py) uses Python 3.11 or later and the standard library. It verifies both pinned files in memory and prints aggregates and metadata. No raw recordings are needed. For offline use, keep the two original files unmodified in one directory. Run from the Bounded Observer repository root.

~~~sh
python -B observatory/ida/summary_sensitivity.py --directory FOLDER
~~~

Alternatively, `python -B observatory/ida/summary_sensitivity.py --public` fetches the two files over HTTPS.

| Public StateAtlas summary | SHA-256 |
| --- | --- |
| [results.json](https://raw.githubusercontent.com/thantiklermcirony/ida-stateatlas/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/data/results.json) | `a7690b4312b3076dc934e2894f3092afa53b330015eefd7e78b16622cdef675c` |
| [antidote.json](https://raw.githubusercontent.com/thantiklermcirony/ida-stateatlas/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/data/antidote.json) | `512499ef4b7e3f97bc6f5cfdce02320493feef6e4d6117f84e1ce94cabef7ac5` |

After normalising CRLF to LF, the two analysis scripts match the hashes in the public summaries, and the first protocol matches the [local freeze record](https://github.com/thantiklermcirony/ida-stateatlas/blob/841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e/research/protocol_freeze.json). Neither analysis was publicly preregistered by StateAtlas. The source study's preregistration covers its own question.
