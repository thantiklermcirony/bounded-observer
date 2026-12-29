# A parity check with the phase data of Roy and colleagues

**Daniel John Murray · Bounded Observer R400 · 30 December 2026 · Exploratory figure analysis**

[Programme guide](README.md) · [Physical interpretation](Context.md) · [Data and code](phase.py) · [Replay](phase.txt)

A real six-qubit transfer experiment gives a way to check part of the model. The parity of the four interior qubits predicts which way the measured phase points. A second comparison within the **same** parity asks how much is lost by treating all arrangements as equivalent. This is a retrospective analysis of published estimates. No individual experimental trials were available.

## Source and observable

The source is Federico A. Roy and colleagues, [Parity-dependent state transfer for direct entanglement generation](https://doi.org/10.1038/s41467-025-57818-2), Nature Communications 16, 2660 (2025). The measurements below were digitized from the authors' [arXiv version 2](https://arxiv.org/pdf/2405.19408v2), PDF page 5, Figure 3c. Use that exact revision. Other layouts have different panels and coordinates.

The authors transfer a superposition from qubit 1 to qubit 6 and infer phase from tomography, varying the four internal occupations in the order 2, 3, 4, 5. The plotted values and standard deviations combine four input superpositions. The theory predicts a phase of $+\pi/2$ for even interior parity and $-\pi/2$ for odd, with the convention in this figure. This conditional phase is a different observable from the blind single-trial message score in [Main](Main.md). The distinction precludes estimating entropy efficiency from the plot.

## What the figure resolves

Of 16 labelled positions, 15 yield isolated measurement markers under the extraction below. All 15 central estimates have the predicted sign. The first column, corresponding by elimination to 1000, has no resolved measurement dot under this rule. It is excluded. No dotted simulation value is used as a measurement. The authors already identify the parity trend. The comparison does not assign a significance level to the sign count. The ordering and colours in the source make this a nonblind retrospective check.

For a more restrictive test, restrict to exactly two excited interior qubits. Group each assignment with its bitwise complement. Imagine flipping a fair coin between the two members of each group. Each qubit then has the same marginal occupation, one half, in every group. Every assignment has the same total number of excitations and the same parity. What varies is the joint pattern.

| Pair of settings | Mean marker row in original figure pixels | Mean shift above the even reference, approximately |
|---|---:|---:|
| 1100 and 0011 | 1052.00 | 0.379 rad |
| 1010 and 0101 | 1063.25 | 0.235 rad |
| 1001 and 0110 | 1071.75 | 0.125 rad |

These are equal-weight means of conditional phase estimates on their common branch. They are not phases of a pooled quantum state. Pooling requires the corresponding transverse magnitudes too.

Consider the restricted error description
$$
      \phi(z)=a_{|z|}+\sum_{i=2}^5 b_i z_i
$$
on that branch. It allows any dependence on excitation count, plus independent site shifts. For each complementary pair with $|z|=2$ its mean is $a_2+\tfrac12\sum b_i$. Thus **all three means must agree**, without fitting a single parameter.

The displayed central values have a range of about **0.254 rad, or 14.54 degrees**. The conversion uses the grid separation of about 244.5 pixels per $\pi$ radians. Perturbing each extracted center and each axis reference by up to two pixels gives an interval of approximately 0.199 to 0.310 rad for the contrast between the two extreme groups. That exercise concerns digitization alone.

The group choices were examined after seeing the figure. The error bars of several measurements are appreciable on this scale. Without the original measurements, covariance information and suitable control runs, the contrast cannot establish a statistically significant departure from additivity. Even a replicated effect could be ordinary device physics. Roy and colleagues specifically discuss unwanted $ZZ$ couplings. The ideal exchange model itself would miss the variation.

## A prospective test

Repeat all three pairs in randomized order. Keep the receiver initialization, pulse schedule, calibration and input alphabet fixed. Record both transverse components and their magnitudes separately by input setting. Specify the three pair means and a joint equal-means test in advance, with time blocks for drift, repeat runs and simultaneous intervals. Test whether a simulation calibrated independently on the residual couplings predicts the contrasts. A separate blind decoding arm would randomize the complete background, including the receiver's initial state, withhold the preparation record from the decoder and measure success. That arm is needed for the entropy comparison.

## Reproduction

The default offline replay uses the 15 marker coordinates in [phase.py](phase.py). To independently extract them from the original paper, supply the unmodified v2 PDF to the optional command with pdfplumber, Pillow and NumPy installed.

```text
python -B phase.py --source PATH_TO_2405.19408v2.pdf
```

The checked file has SHA256 abdb8dbcc242d01860ad3fb23b5d4606e1b101c66d3c97efd10582333480381e. The source paper and the figure are not redistributed. The checked raster object Im3 is 1016 by 1559 pixels. With the origin at its top left, columns are centered at $126.5+52.67 i$ for $i=0,\ldots,15$. The axis levels were read at rows 1081.5 and 1326. The detector inspects the same vertical interval for all columns, counting rows with at least six dark pixels in a 13-pixel horizontal strip. A marker requires at least five consecutive such rows. The center is the midpoint of this run. This suppresses thin error bars, sparse dots from the simulation and most lettering. The detector checks uniqueness for the 15 reported positions, occupancy labels and the unresolved column. Five nearby intensity thresholds reproduced positions within two pixels. The original PDF extraction was checked separately from the offline replay.
