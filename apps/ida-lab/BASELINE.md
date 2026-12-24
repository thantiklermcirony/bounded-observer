# A reference check on recorded EEG

**107 of 109 participants had higher posterior alpha power in the eyes-closed recording.** The median within-person ratio for the defined power summary was **3.7755**. The analysis uses the same `alpha_uv2` function as the offline IDA signal code. [Analysis](baseline.py) · [Aggregate transcript](baseline.txt) · [Signal calculations](signals.py)

This is a positive control for reading files, converting sensor units and estimating band power. The contrast was already known. Barry, Clarke, Johnstone, Magee and Rushby compared resting EEG under both eye conditions in an earlier study. [Clinical Neurophysiology, 2007](https://doi.org/10.1016/j.clinph.2007.07.028)

A [follow-up calibration audit](PLACEMENT.md) applied the reader’s separate quality screen. At AF7 no eyes-open run met the reference count. That screen was deliberately absent from this power calculation.

## What we tested

The [local analysis plan](baseline_plan.txt) was recorded before calculating outcomes. It specified all 109 pairs, R01 eyes open and R02 eyes closed, the O1, Oz and O2 channels, nonoverlapping four-second epochs after skipping four seconds, up to 14 full epochs per run, and the median over epochs of mean channel log alpha power. It called for a positive paired median and a two-sided sign test with no selection after seeing outcomes. This was a local specification without independent registration. Its file SHA-256 is `5b9c3840ffd5c06a6b8918e495aec88f45eb62637eb29db2b546967088a56ca1`.

We used Gerwin Schalk's *EEG Motor Movement/Imagery Dataset*, version 1.0.0, PhysioNet, 2009, RRID SCR_007345. The release identifies the two baseline runs and supplies 64 EEG signals sampled at 160 Hz. [Dataset and DOI 10.13026/C28G6P](https://doi.org/10.13026/C28G6P) · [Release description](https://physionet.org/content/eegmmidb/1.0.0/)

Each run uses the interval from 4 s up to 60 s, yielding 14 epochs of 640 samples each. For each selected channel the reader converts the digital samples to microvolts using that channel's EDF header. After subtracting the epoch mean, apply the symmetric Hann window $w$. Let $X$ denote the unnormalized discrete Fourier transform of this windowed series. Absolute band power in square microvolts is

$$
P = \frac{2\sum_{k=32}^{48}|X_k|^2}{640\sum_n w_n^2}.
$$

The 17 bins include both 8 and 12 Hz at 0.25 Hz spacing. The script checks every FFT estimate against a separate direct sine and cosine calculation. For each epoch average the natural logarithms of the three channel powers measured in square microvolts. Take the median of those 14 means for each run, then subtract the open summary from the closed summary for each person. Each person contributes one difference.

## Results and coverage

| Quantity | Result |
|---|---:|
| Verified files and complete pairs | 218 and 109 |
| Recordings lasting 60 s and 61 s | 5 and 213 |
| Scored epochs and missing planned epochs | 3,052 and 0 |
| Channel-epochs checked | 9,156 |
| Flat channel-epochs | 0 |
| Channel-epochs at or beyond declared digital limits | 0 |
| Greater, smaller, tied closed-minus-open results | 107, 2, 0 |
| Median paired log difference | 1.328521414 |
| Exponential of that median | 3.775456919 |
| Exact two-sided sign-test probability | $1.84766\times10^{-29}$ |

The sign test assumes independent people and equally probable positive and negative signs among non-ties under the null. Here its probability is $2\sum_{j=0}^2 {109\choose j}/2^{109}$. Repeated epochs do not count as additional people. The ratio concerns the specified participant-level summary. It is not a classification accuracy.

We retained every pair and applied no artifact-based exclusions. The simple digital range and flatness checks cannot rule out movement, eye or muscle effects. Eye condition and recording order are confounded. No IDA device was worn in this analysis. These recordings do not test IDA feedback, anticipation of later performance, recovery dynamics, subjective experience or clinical benefit. A new device or electrode montage needs its own check.

## Reproduction

From the application directory, use Python 3.10 or later with NumPy. Choose a cache directory outside the source tree. The first command downloads public recordings. The second runs offline and prints only aggregates.

~~~sh
python -B fetch_baselines.py /path/to/physionet-cache
python -B baseline.py /path/to/physionet-cache
~~~

The analysis checks the release manifest against the pinned SHA-256, then verifies all 218 files before parsing any EEG. Missing files, checksum failures, unexpected file layouts and nonpositive log-power inputs stop the analysis. The reader supports this release's continuous EDF+ layout with a separate annotation signal. [EDF specification](https://www.edfplus.info/specs/edf.html) · [Release checksum manifest](https://physionet.org/files/eegmmidb/1.0.0/SHA256SUMS.txt)

The recorded run used Python 3.12.14 and NumPy 2.3.5. The cache and participant-level results stay outside this report.

## Acquisition and archive credits

Gerwin Schalk, Dennis J. McFarland, Thilo Hinterberger, Niels Birbaumer and Jonathan R. Wolpaw describe the BCI2000 acquisition system. [IEEE Transactions on Biomedical Engineering, 2004](https://pubmed.ncbi.nlm.nih.gov/15188875/)

Tom Pollard, Benjamin E. Moody, Li-wei H. Lehman, Brian J. Gow, Chrystinne Fernandes, Chen Xie, Alistair Johnson, Roger G. Mark and Thomas Heldt describe the PhysioNet archive. [Nature Health, 2026](https://doi.org/10.1038/s44360-026-00096-z)
