# What changes when the observer keeps one more reading?

18 December 2026 · Eight retrospective biological analyses · [Six-page illustrated digest](Biology_Field_Notes.pdf) · [Data access and reproduction](SOURCES.md)

The clearest result concerns the **timing** of an extra measurement. In nine channel recordings, choosing two early current averages on training data cut mean absolute error by 38.5% against choosing one. The fit on all nine retained 40–45 and 55–60 ms after the voltage change. Applied unchanged to five cells in another study, it cut error by 59.3% on average, with a substantial loss in one cell. Both archives were already known. A new study would be needed to estimate prospective performance.

The bounded observer question here is operational. What can a particular rule predict from the readings available by a deadline, under a specified loss? Two numbers can retain both level and recent change. That does not determine the number of physiological states. An ideal decision maker could ignore a free reading. A fitted predictor can get worse when forced to estimate its weight from limited data.

## Results and evidence

The eight notes contain the protocols, derivations, controls and source citations. Page numbers refer to the digest. The two pupil analyses reuse the same observations. The voltage forecasts and timing test also share files.

| Digest | Test and method | Outcome | Tables |
|---|---|---|---|
| 1–3 | [Channel currents](channels/README.md) · hold out cell and voltage programme together | One, two and ten inputs scored 15.913, 9.784 and 9.831 pA. The pair beat one in 9/9 cells and ten in 5/9. In five other cells the errors were 14.105, 5.746 and 8.862 pA. | [Nested](channels/nested.csv) · [matched samples](channels/matched.csv) · [weights](channels/coefficients.csv) |
| 2–3 | [Neuronal voltage](voltage/README.md) · 273 sweeps in 91 files | Transferred pair beat one in 88 files but beat ten in 14. For the separate missing-time test, adjusting the starting point reduced error from 2.309 to 0.810 ms. Using the middle landmark gave 0.777 ms. | [Transfer](channels/cross_summary.csv) · [timing](voltage/summary.csv) |
| 3 | [Pupil passage times](eye/README.md) · 800 transitions in ten people | Median timing adjustments for shared passage times were 20 ms in constriction and 117.5 ms in dilation. Repeats also varied. Only one of 20 tables needed a stronger joint check than the pair comparisons. | [Summary](eye/results/summary.csv) · [example](eye/results/example.csv) |
| 3 | [Cross-day pupil predictions](pupil/README.md) · fit rates on small steps | Varying versus constant rate errors were 55.27 versus 52.38 ms on brightening in seven people and 451.41 versus 408.28 ms on dimming in nine. | [Errors](pupil/scores.csv) |
| 4 | [Insole readings](walking/README.md) · earlier and later parts of each walk | Latest total beat front pressure in 30/30 simple comparisons. With recent change already included, adding front pressure gave +0.89% at 100 ms and −2.20% at one second. | [Primary](walking/comparisons.csv) · [secondary](walking/extra_comparisons.csv) |
| 5 | [Plant choices](plants/README.md) · bounded error and held-out yields | At the stated curvature cap, nine of twelve pot conditions tolerated at most ±0.25 g error for a half-gram guarantee. Choosing one more lupin rate recovered 52/54 recorded winners but 6/33 winners on a separate replicate. | [Thresholds](plants/thresholds.csv) · [witnesses](plants/pairs.csv) · [policy](plants/policy_summary.csv) |
| 5 | [Field histories](field/README.md) · later years and omitted blocks | Across 140 matched Woburn pairs, rotation history improved absolute yield error by 0.78%. Error on the within-pair difference grew by 4.23%. | [Forecasts](field/scores.csv) · [cancellation](field/cancellation.csv) |
| 6 | [Population forecasts](population/README.md) · whole locations held out | Separate rates helped both targets for tree survival and hurt both for rodent detection. Equal weight per animal reversed both Arizona results. A missed detection can have several causes. | [Errors](population/scores.csv) · [sensitivity](population/sensitivity.csv) |

## What failed

The **[F]** labels below refer to local candidates under the given comparisons. These outcomes do not amend the framework's registered claims.

- **[F] Early and late current pair.** Combining 10–15 and 55–60 ms within a cell across programmes lost to the final bin alone, 16.058 versus 12.143 pA. The subsequent window search asks a different question.
- **[F] Varying pupil rate.** It had to beat the constant rate on next-day mean absolute error. It lost in both directions. Different schedules across days limit interpretation.
- **[F] Woburn block robustness.** Gain had to remain positive after each single block omission. Removing block 5 gave −0.04%.
- **[F] Individual versus group reversal.** The earlier pattern required lower individual and higher group squared error. Neither new archive repeated that pattern at study level under equal location weights.

## What the exact checks establish

**[D] Conditional calculations.** A time shift cannot change a transit interval. If arrival times decompose as a start offset plus a landmark time, every alternating sum around a loop cancels. With error at most 100 ms per entry, a six-entry loop can absorb at most 600 ms. The [selected example](eye/results/example.csv) needs 640 ms despite passing every four-entry check. The rational checker finds the smallest feasible allowance of 320/3 ms. A [separate current test](channels/certificates.json) exhibits incompatible shifts below 104.4775 pA for cell 3. These are constraints on processed readings. The physical error limits remain unknown.

The [plant construction](plants/README.md) instead exhibits two underlying curves that admit identical reports while favouring different choices. Its guarantee depends on a specified absolute error limit and curvature cap. Sampling standard errors cannot establish either premise.

## Reproduce

Run from this directory with Python 3.12, NumPy, pandas and SciPy. Keep assertions enabled.

```sh
python -B replay.py --quick
python -B replay.py
```

The first command checks key saved numbers for all eight studies and the rational timing example. The second also recomputes the channel, plant and population results from the supplied summaries in a temporary copy. [Source options](SOURCES.md) extend this to all eight studies. No human recording is bundled. Original analysis notes describe additional files generated during replay. The digest refers to the full working analysis by filename. Use the table above to find the corresponding public evidence.

The numerical checks concern implementation. The scores describe these particular archives. The plans are local design records without independent preregistration. The next discriminating test would freeze the [trained coefficients](channels/coefficients.csv), both rival models, timing and exclusions before opening an untouched current archive, then report average error by cell alongside the largest misses.
