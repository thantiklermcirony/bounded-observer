[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R132/Reach/Pairs.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# The classifier has no room left on the cases it gets

**Daniel John Murray · IDA · R132 · Exploratory replay with existing eye-condition labels**

[Code](../../../../papers/signal-2026-12-25/Inside-R132/Reach/pairs.py) · [Aggregate output](../../../../papers/signal-2026-12-25/Inside-R132/Reach/pairs.txt) · [Calibration study](README.md) · [What to test with people](Centre.md) · [Dataset](https://physionet.org/content/eegmmidb/1.0.0/)

In 109 archived pairs, the simple EEG rule ranked the eyes-closed recording correctly on **all 11 pairs where it was allowed to replace the fallback**. The other 98 pairs never reached it. Improving that classifier alone cannot raise this particular score.

This experiment has real condition labels. It does not measure relief, readiness, intention, attention or healing. It uses the same minute to set the reference and compare features. This is a retrospective test of a signal and a decision rule. It supplies no out-of-sample estimate of a trained predictor. We knew the earlier placement findings when choosing these comparisons. The eyes-open run preceded the eyes-closed run. Order, movement and other differences remain possible explanations.

## Reconstruct the comparison

Use the first 60 seconds of both runs for each person. Divide each lead O1, Oz and O2 into 15 nonoverlapping four-second windows. The rules take two recordings and do not need to know which comes first. Labels are used to count correct rankings. There is one point for a correct answer and half a point for a tie.

| Rule | Correct | Ties | Wrong | Points out of 109 |
|---|---:|---:|---:|---:|
| More windows rejected suggests eyes closed | 40 | 61 | 8 | 70.5 |
| Use alpha on eligible pairs, otherwise the same fallback | 43 | 60 | 6 | 73 |
| Replace eligible rankings with the correct answer, keep fallback | 43 | 60 | 6 | 73 |
| Ignore eligibility and compare unfiltered alpha on every pair | 107 | 0 | 2 | 107 |

1. The fallback sums accepted window counts over the three leads for each recording. It ranks the run with fewer accepted windows as closed. This is an intentionally simple quality comparator. Its direction was already suggested by the earlier analysis.
2. For the second rule a lead has to pass the R127 reference check on **both** runs. Where such leads exist, sum their within-lead medians of log alpha power over accepted windows, and call the higher total closed. Otherwise keep the fallback. This is a new paired stress test built from the IDA calibration function. It differs from the one-reference live session design.
3. The perfect replacement is an upper bound with those exact same eligibility and fallback decisions. Of the 11 eligible pairs the fallback already got eight right, tied one and missed two. The total room for improvement was **2.5 points**. The simple rule used it all. That is a property of this list. Eleven successes on selected pairs cannot establish future accuracy.
4. For the diagnostic comparison use all 15 windows regardless of rejection, summing the three within-lead medians of log alpha power. Its result shows the large gap between a detectable contrast and what reaches the decision. It does not establish that the discarded windows are reliable. Changing the filter, reference requirement or fallback defines a different system. Disabling quality checks on that basis would be unjustified.

The first [audit](README.md) asks about an ideal comparator for hypothetical outcomes on an eyes-open list. This test uses a **fixed** comparator on paired recordings and actual eye labels. The bounds should not be interchanged. The earlier [public analysis](https://github.com/thantiklermcirony/bounded-observer/blob/4cad3da5a9f86e8d3dda772ef48224c64de0f5b1/apps/ida-lab/PLACEMENT.md) used 14 windows and a different summary. The matching count of 107 is incidental.

## Consequence for the next build

Keep the whole path visible. Count attempts, readable inputs, changes in choice beyond a quality-only comparator and outcomes after the decision. Establish reasons for exclusion with a separate calibration set, independent movement or contact checks and known bench inputs. Freeze that rule before checking coverage on the intended device. Report failure rates by condition. Abandon that route for that task if justified quality limits leave too few usable opportunities. Nothing here licenses relaxing a safety limit or increasing stimulation.

With the two local paths described in [reproduction](README.md#reproduction), run the following from this directory.

~~~text
python -B pairs.py /path/to/apps/ida-lab /path/to/verified/cache
~~~

The [transcript](../../../../papers/signal-2026-12-25/Inside-R132/Reach/pairs.txt) uses 1 for correct, 0 for tied and minus one for wrong after its eligibility column. The optional raw-data replay rechecks the lab sources and verified cache. No signal files or identifiers are in this package.
