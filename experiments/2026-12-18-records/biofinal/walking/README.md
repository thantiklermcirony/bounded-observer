# What does a second sensor region buy on a new insole?

[Eight follow-ups](../README.md) · [Reproduction and data access](../SOURCES.md)

18 December 2026 • CAPPIMU • all 30 walking streams

**If you can keep one extra number, keep the latest total first.** In all 30 walks, it beat the average front reading when forecasting the next 100 ms with the same nearest-neighbour rule. Adding front information helped that simple rule further. The advantage depended on the model and the forecast horizon.

## New hardware, same question

Bin Luo, Qi Qiu, Tao Zhu and Zhenyu Liu, [CAPPIMU, IIP 2024](https://doi.org/10.1007/978-3-031-57919-6_7). The [authors' documentation](https://github.com/quiqi/CAPPIMU), [sensor drawing](https://github.com/quiqi/CAPPIMU/blob/main/materials/FSR.png) and [source archive](https://drive.google.com/file/d/1bt76udVakuRReMspNOyaZbHljo78ania/view) describe a separate ZNX-01 insole study, nominally 50 Hz. Only the original insole.csv walking rows were used. The repository describes these readings as raw, with activity transitions removed. Firmware filtering, timestamp provenance and annotation choices cannot be independently certified. The analysis uses only previously timestamped readings for its primary forecasts. That establishes the direction of information use within the exported stream. It does not establish biological causation or real-time availability at the device.

The source has eight sensors per foot. The predicted variable is the sum of all 16 channel readings averaged over 100 ms. The front feature uses P1–P4 on both feet. The side feature averages the absolute difference between foot sums. The instrument units cannot be converted reliably to newtons here. The sensor weights and timing thus differ from the other studies. This is a transfer test, and its absolute errors should only be compared within this dataset.

## Frozen comparison

Mean absolute errors below are percentages of each person's first 10 s mean. Each person has equal weight. A positive gain means lower error relative to the first option. Both targets span 100 ms. They cover the next 0–100 ms and the period 900–1,000 ms after the boundary. Each model is trained on the earlier part of that person's walk. The exercise does not test prediction for a stranger without calibration.

| Inputs compared | Horizon | Before | After | Gain | Wins |
|---|---:|---:|---:|---:|---:|
| History → add front average, neighbours | 100 ms | 22.329 | 21.074 | 5.62% | 29/30 |
| History → add latest total, neighbours | 100 ms | 22.329 | 18.641 | 16.52% | 30/30 |
| History and latest total → add front, neighbours | 100 ms | 18.641 | 18.011 | 3.38% | 30/30 |
| History, latest total and change → add front, Gaussian | 100 ms | 16.839 | 16.688 | 0.89% | 22/30 |
| Same Gaussian comparison | 1 s | 35.286 | 36.064 | −2.20% | 6/30 |
| Last 100 native totals → add front, Gaussian | 100 ms | 17.476 | 16.943 | 3.05% | 26/30 |

The two primary Gaussian gains have paired 97.5% bootstrap intervals of **−1.21 to 2.63%** and **−3.37 to −1.01%**. The short-horizon evidence is inconclusive for that fixed model. Its longer-horizon performance worsened. Side imbalance changed performance by −1.13% and −2.76%. The cheaper aggregate model also beat the full 100-sample model with front information at 100 ms. The nearest-neighbour rule showed a small gain from adding front after latest at 1 s, 0.58% in 24/30. Results for all comparisons, including these exceptions, are in comparisons.csv.

## Clock and hidden future information

The first 180 s per walk contain 270,903 frames, 1,232 tied consecutive timestamps and 154 empty bins out of 54,000. The longest gap was 447 ms. There were 22,990 fit and 25,937 test origins across the walks. The independent resampling units are the 30 people. Equal timestamps stay together. Missing history bins hold the last sample and neither target may be empty. Dropping origins with any empty history bin left the fixed short-horizon gain at 0.85%.

Five frames need not correspond to 100 ms. At 16,744 of 54,000 nominal boundaries the fifth timestamp was on or past its intended clock boundary. In 3,451 instances it reached or passed the next boundary. Counting frames instead gave +1.73% at the shorter horizon. That changes the target as well as the inputs, so this is not an estimate of leakage alone.

We deliberately filtered the inputs, keeping the clock-based targets unchanged. The next-block total-only error changed from 16.839 as released to 17.513 with forward-only filtering and **13.250 with a two-way filter**. This artificial lookahead cut error 21.31% across all 30 people. The spatial gains were 0.89%, 1.07% and 0.20%, respectively. The two-way minus unfiltered difference in spatial gain was −0.70 percentage points, with a descriptive 95% interval of −1.74 to 0.50. This experiment shows a large distortion in absolute accuracy without clear evidence of a manufactured spatial advantage.

For the deliberate first-order low-pass experiment, the infinite interior two-way impulse response assigns 30.59% of endpoint weight to future samples. Holding future values at the endpoint changes the two-way endpoint by 3.65% of calibration on average in absolute value. With a 100 ms input buffer, average future coefficient mass beyond forecast time drops to 0.137%, but 55 origins have no frame inside the buffer. The buffered, as-released short-horizon gain is 0.85%. These are controlled digital-filter tests. They do not establish which preprocessing a manufacturer used.

## Separate exploratory follow-up

After seeing the fixed scores, we allowed two earlier validation periods within the training half to select regularisation and whether to use spatial readings. The candidate menu includes the same total-only options in both policies. At 100 ms, tuning the aggregate-only policy reduced error by **7.31%** over the transferred Gaussian settings. Making the front signal available reduced 15.608 to 15.159, an additional **2.87%** (26 wins, one tie, descriptive 95% interval 1.92 to 3.89%). Side imbalance offered 1.58%. At 1 s, front availability reduced 31.797 to 31.741, **0.18%** (−0.56 to 0.81%), and side availability gained 0.11%. These are comparisons of selection policies on the same records. An independent, locked repetition is needed for this revised policy.
