# What did the photon pairs retain?

[Explore the measured pairs](index.html) · [R94 overview](../README.md) · [Offline calculation](check.py) · [Output](results.txt) · [Archived matrix](JSI_Sagnac_80psBin_4bin2Modes_Symmetric.txt.gz)

**86.06% of the counted coincidences fell in opposite halves of the two delay windows.** Combining the two measured histograms independently gives 50.27%. Even keeping the exact covariance of the two numerical delays alongside both full histograms would leave the answer ambiguous. The covariance of the two *early or late decisions* recovers it exactly.

## A real two-photon measurement

Tommaso Faleo, Fabian Steinhauser, Gregor Weihs, Stefan Frick and Robert Keil shaped pairs of photons from spontaneous parametric down-conversion and measured the joint spectrum using time-of-flight spectrometry. See the [experiment](https://arxiv.org/abs/2603.03428) and the authors' [data archive and measurement notes](https://doi.org/10.5281/zenodo.18833943).

We use their symmetric pump-shaping configuration. The matrix counts three-way coincidences of a pump trigger and the two photon detections. The axes give delays relative to the trigger. Both have 800 bins starting at zero with 80 ps steps. We split both axes at the midpoint, 32,000 ps, with equality counted as late. No bins were removed, fitted or subtracted. Each marginal is a projection of the selected **coincidences**, distinct from a detector's singles rate.

| Raw counts | Column early | Column late |
|---|---:|---:|
| Row early | 1,113,820 | 6,429,067 |
| Row late | 7,632,265 | 1,164,210 |

This is a descriptive reanalysis of 16,339,362 counts. The two binary labels share 0.4140 bits of empirical mutual information, calculated as $\sum p_{ij}\log_2[p_{ij}/(p_i p_j)]$. The midpoint is an analysis choice. There is no assumption of independent trials or subtraction of accidental coincidences. The apparatus, pump timing and event selection can all affect these delays. The calculation by itself establishes neither entanglement nor a source mechanism. The bins describe detection delays. They are unrelated to spatial camera pixels or observations of the hypothetical R93 decay.

## What survives compression?

Let $x,y$ be the measured fractions in the early half of each arm. For a fixed list of rows and a fixed list of columns, sorting both lists and matching equal ranks minimizes the fraction of opposite halves. Reversing one list maximizes it. The early subsets then overlap as much or as little as their sizes allow. Both pairings preserve **every one** of the 1,600 marginal counts. The possible opposite fraction spans

$$
|x-y|=0.073638\quad\text{to}\quad 1-|x+y-1|=0.996916 .
$$

These artificial pairings show what the summaries fail to fix. They make no claim that the same apparatus can produce every coupling.

Now let $C$ be the covariance of the two early indicators. The early-early fraction is $xy+C$. Subtraction from the marginals gives both off-diagonal fractions, then normalization gives the last cell. Here $C=-0.178936857$ and

$$
\Pr(\text{opposite})=x(1-y)+(1-x)y-2C .
$$

This single number restores the complete **binary** joint table. Its sign is robust to reassignment of partners. To reach nonnegative covariance with fixed marginal counts, at least $\lceil -NC\rceil=2{,}923{,}715$ counts must move into early-early and as many into late-late, where $N$ is the total count. Swapping partners between one early-late and one late-early entry each time achieves this exactly. Thus **5,847,430 entries would need new partners**. This is a combinatorial sensitivity test, independent of any proposed detector error rate.

## Why ordinary delay covariance is insufficient

Keep the same two full histograms and the scalar covariance of the unthresholded delays. This fixes the sum of products of bin indices because both means and both bin scales are known. Those sums are 3,242,211,393,740 for equal ranks, 1,955,505,092,899 for opposite ranks, and 2,062,149,555,691 for the data. Mixing the two constructed distributions with weight $106644462792/1286706300841$ on equal ranks matches the observed product moment exactly. It predicts **92.04%** opposite halves instead of **86.06%**. This alternative is a probability distribution, with no requirement of integer counts at the original sample size.

So the choice of covariance matters. A covariance for one pair of indicator variables answers their particular joint question. A full covariance matrix of bin indicators would answer every bin-pair question. A single scalar covariance of the numerical delays cannot do that.

## Provenance and replay

The authors named above published *Supporting Data for the manuscript “Photonic hyperentanglement in polarisation and frequency via joint spectrum shaping”*, Zenodo version 1, 2 March 2026, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), as recorded in the [deposit metadata](https://zenodo.org/api/records/18833943). The license covers the bundled data. No upstream software is bundled.

* [Original ZIP download](https://zenodo.org/api/records/18833943/files/dataset.zip/content), 7,819,697 bytes. Its recorded MD5 was verified as 65c4046f9f891c44532aa429353341a4.
* Exact member <code>dataset/TOFS/JSI_Sagnac_80psBin_4bin2Modes_Symmetric.txt</code>. Only the container changed, from ZIP to gzip. The uncompressed bytes are unchanged. The script verifies their SHA-256, both axes and integral counts.
* Run **python -B check.py** with NumPy. The replay needs no network. The midpoint analysis, synthetic alternative pairings and interpretation are ours.
* Open [index.html](index.html) offline. Each map square sums 10 × 10 recorded bins or their constructed counterparts. The slider moves in steps of 800 ps so no event is split across a boundary. Use **Match covariance** to compare the measured map with the distribution matching the original delay product moment. The switch below the slider separately restores the binary indicator covariance.
* Run **python -B view.py** to check the embedded counts. With Python Playwright installed, add **--browser PATH** pointing to a Chromium executable to reproduce the [layout and numerical checks](layout.txt). The [verification](view.py) tests all 79 thresholds, both reconstruction choices and four artificial pairings against the full-resolution data.
