[All studies](../../ORDER.md) · [Original source](../../collection/Adaptation/Replay.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A direct comparison on two Delft experiments

[Guide](README.md) · [Original test design](Plan.md) · [Second test design](SecondPlan.md) · [What is being tested](Learn.md)

**What this tests.** We apply the two proposed response functions to existing ordered readings. We did not build the gravitating apparatus or use gravitational measurements. Both local settings and one local outcome are supplied to make the other outcome the target. The two sides are brought together offline. No claim is made about predicting a remote outcome from one laboratory alone or explaining quantum entanglement.

## 1. Rule fixed locally before scoring

For the [first Delft dataset by Hensen et al.](https://doi.org/10.4121/uuid:6e19e9b2-4a2d-40b5-8dd3-a660bf3c0a31) keep a separate stream for each pair of settings. For the [second dataset by Hensen et al.](https://doi.org/10.4121/uuid:53644d31-d862-4f9f-9ad2-0b571874b829) additionally separate the two classes of heralded state. A herald is an experimental signal identifying a prepared pair. Use the authors' acceptance windows, original signed readouts and chronology. Never use an outcome to select an accepted trial. The source methods are described in the [first study](https://arxiv.org/abs/1508.05949) and [second study](https://arxiv.org/abs/1603.05705).

For each eligible trial, use the previous four pairs in that stream. Compute $S=\sum xy$, the sum of their sign products. Predict the new $y$ as the supplied new $x$ times a gain. The following gains are compared.

* **Blank** uses zero, the midpoint of the two possible signs.
* **Last pair** uses the latest sign product.
* **Shifted** moves the four previous $y$ labels forward by one position with wraparound, then applies the original sine rule. Both marginal counts are preserved.
* **One channel** uses $\sin(\pi S/8)$.
* **Mean** uses $S/4$. The [revised two-channel design](Merge.md) implements this gain on the ideal grid. The mean and the two-channel ideal are one and the same entry.

The score is mean squared error in signed units. A completely reversed confident sign costs 4. A lower score is better. The first four records in each stream initialize the forecast and are never counted as test predictions. Each subsequent outcome becomes available for later windows. This is a rolling replay with an external four-example buffer and fresh initial states. It does not demonstrate autonomous resets, communication between the original devices or adaptation in a continuous laboratory apparatus.

## 2. Results

| Laboratory sample | Accepted | Predictions | Blank | Last pair | Shifted | One channel | Mean |
|---|---:|---:|---:|---:|---:|---:|---:|
| First experiment | 245 | 229 | 1 | 1.257642 | 1.419214 | 0.785042 | **0.766376** |
| Second experiment alone | 300 | 268 | 1 | 1.268657 | 1.395733 | 0.867711 | **0.834888** |

The first result motivated the two-channel construction. The mean was already a comparator in the first [design](Plan.md). We recorded the [second design](SecondPlan.md) before scoring the later experiment and kept the gains and window size fixed. Neither local file constitutes public preregistration. The study is exploratory. The wider fact that these experiments display correlations was known. No tuning, weighting by sample performance or pooling across the two experiments was used to select the second result.

**The ranking is not uniform.** In the second run the first rule beat the mean in three of the eight streams. For example the positive-herald 10 stream scores 0.3010 against 0.3667 with only 15 predictions. Both rules lose to blank on positive-herald 11 and negative-herald 10. The first rule also loses to blank on negative-herald 11. The shifted control in one small stream even beats both. See [all first-run scores](../../collection/Adaptation/replay.txt) and [all second-run scores](../../collection/Adaptation/second.txt).

**Response tolerance.** If each implemented answer differs by at most 0.01 from its ideal value and remains between $-1$ and $1$, replace the absolute residual $r$ by the interval $[\max(0,r-0.01),\min(2,r+0.01)]$ before squaring and averaging. In the second sample the mean implementation scores between 0.821561 and 0.845392. The sine implementation scores between 0.855204 and 0.877396. Thus the pooled ordering survives that error allowance on these records. These deterministic boxes have no statistical confidence interpretation. They allow implementation errors larger than the classical bounds but do not model an actual receiver's noise. Overlapping windows prevent treating the forecasts as independent trials.

## 3. Provenance and reuse

The [first parser](../../collection/Adaptation/replay.py) reads 4,746 candidate rows. The [second parser](../../collection/Adaptation/second.py) reads 1,047 old-detector and 2,871 new-detector rows in that order. Both check the source ZIP hash and timestamp order, use the authors' timing, channel, invalid-marker and post-excitation criteria, and encode the authors' readout window $(10620,14320]$ ns as $+1$ and all other readings as $-1$. In the second experiment equal detector indices mean positive herald, different indices mean negative herald. No outcome signs are flipped. No code supplied by the archives runs.

The parsers can use the original ZIP files or fetch them directly. This edition ships derived scores and links, without the underlying datasets. The [4TU.ResearchData General Terms of Use](https://doi.org/10.4121/resource:terms_of_use) specify noncommercial use, attribution of the creators, retention of attribution on redistribution and provision of bibliographic details of resulting publications to 4TU.ResearchData. These source terms are separate from any project license. This draft is local.

### Data credits

Bas Hensen, H. Bernien, A.E. Dréau, A.A. Reiserer, N. Kalb, M.S. Blok, J. Ruitenberg, R.F.L. Vermeulen, R.N. Schouten, C. Abellán, W. Amaya, V. Pruneri, M.W. Mitchell, M. Markham, D.J. Twitchen, David Elkouss, S. Wehner, T.H. Taminiau and R. Hanson (2015). [Loophole-free Bell-inequality violation using electron spins separated by 1.3 kilometres](https://doi.org/10.4121/uuid:6e19e9b2-4a2d-40b5-8dd3-a660bf3c0a31). Version 1. 4TU.ResearchData.

Bas Hensen, N. Kalb, M.S. Blok, A.E. Dréau, A.A. Reiserer, R.F.L. Vermeulen, R.N. Schouten, M. Markham, D.J. Twitchen, K. Goodenough, David Elkouss, S. Wehner, T.H. Taminiau and R. Hanson (2016). [Loophole-free Bell test using electron spins in diamond, second experiment and additional analysis](https://doi.org/10.4121/uuid:53644d31-d862-4f9f-9ad2-0b571874b829). Version 1. 4TU.ResearchData.
