# Correct band power can coexist with an unusable reference

[Follow-up with the full calibration and all 31 lead combinations](coverage/README.md) · [What happens if a perfect classifier replaces the reader?](coverage/Pairs.md)

**Exploratory follow-up · 25 December 2026**

[Reader](README.md) · [Original analysis](BASELINE.md) · [Code](placement.py) · [Output](placement.txt) · [Quality rules](SIGNALS.md)

The first calculation used every available epoch at three posterior electrodes. Its result survives. We then asked a different question. If the lab applied its generic quality rules to these data, would it even get enough windows to begin?

**At frontal AF7 the answer was no for every eyes-open run.** The lab needs at least twelve usable four-second windows out of the first fifteen, before checking whether there is measurable spread. For the other frontal position, AF8, only one eyes-open run reached that count. This rules out transferring this unmodified screen across these recordings and locations as a generally usable reference. Whether it works on a particular headband is an open hardware question.

## Same people, different windows

We reused the 109 paired [PhysioNet recordings](https://doi.org/10.13026/C28G6P) and FFT with direct Fourier checks. We added frontal AF7 and AF8 after seeing the original analysis. No headset recordings or TP9 and TP10 data enter this check. Each waveform uses its own EDF calibration. For a bench test of amplitude, plateau and line-noise checks we supplied an ideal 160 Hz time grid and no external contact flags. Real clock jitter and missing contact could cost additional coverage.

The first two numerical columns use all 14 epochs after skipping four seconds. They ignore the quality rule. The next column applies that rule to the same eyes-open epochs. The final column tests the actual 15-window count over the first 60 seconds, now including the first four seconds. It is an upper bound on successful baseline calibration.

| Lead | Closed higher, of 109 | Median power ratio | Open windows accepted, of 1,526 | Open runs meeting count, of 109 |
|---|---:|---:|---:|---:|
| O1 | 106 | 3.422 | 349 | 17 |
| Oz | 105 | 3.709 | 390 | 21 |
| O2 | 108 | 3.743 | 404 | 20 |
| AF7 | 83 | 1.585 | 54 | 0 |
| AF8 | 79 | 1.769 | 85 | 1 |

Combining channels by mean log power within epoch, then median over epochs, the closed/open ratio was larger for the three posterior leads than for the frontal pair in 102 of 109 cases. These groupings differ in channel count, location, signal mixtures and potential artifacts. This does not establish an optimal placement for recovery. Eye condition is not readiness.

## What went wrong

The default peak-to-peak limit of 150 microvolts alone excluded 1,461 of the 1,526 open AF7 windows. Real recordings can mix neural activity, eye and muscle signals, reference changes and slow drift. The available labels cannot identify the cause of each exclusion. An excluded window is not a diagnosis of an artifact.

There is also an exact trap. A pure synthetic 10 Hz sine with amplitude 80 microvolts sampled at 160 Hz for four seconds hits both extrema. Its 160 microvolt range triggers rejection, although its known band power is about 3,200 square microvolts and it contains no simulated artifact. See [the regression test](test_engine.py). A rule applied before power estimation can censor the signal of interest. Quality flags themselves can then predict the experimental condition.

## Decision for development

Keep the failed default visible. Do not tune it against the desired eye contrast or the held-out responses. Before an efficacy study, use a separate calibration set with the intended hardware, location, reference and filters. Compare contact and movement measurements, eye recordings where available, known injected bench signals and independent artifact labels. Freeze limits, then report sensitivity to genuine contamination and wrongful rejection of known clean signals on new sessions. Reject the sensor workflow if coverage cannot be achieved at a justified error rate. Continue the voluntary, sensor-free comparison separately.

After downloading the verified cache as in [the first study](BASELINE.md), run **python -B placement.py /path/to/physionet-cache**. The transcript contains only aggregate counts. These are additional exploratory checks, with no clinical endpoint and no retuning of the filter.
