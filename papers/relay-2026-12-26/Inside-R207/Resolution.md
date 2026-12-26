# What an existing detector plot can tell us

**Daniel John Murray · The Bounded Observer · R207 · 26 December 2026**

[Guide](README.md) · [The proposed experiment](Reconstruction.md) · [Exact arithmetic](resolution.py) · [Results](resolution.txt)

## 1 · The same measured coordinate

For three identical particles of mass $m$ and total mass $W$, the quantity $H_3$ in [the comparison lemma](Reference.md) has a familiar expression. With rest-frame energies $`E_i^*`$,

```math
 z=\frac23\sum_i\left(\frac{3E_i^*-W}{W-3m}\right)^2
   =\frac{6m^2 H_3-2W^2}{(W-3m)^2}.
```

The equality uses $`\sum E_i^*=W`$. This is the neutral three-pion Dalitz variable used in [KLOE, Eq. 3](https://arxiv.org/pdf/1004.1319#page=3). The same coordinate enters [the A2 Collaboration's measurement](https://arxiv.org/abs/1803.02502). It is a radial statistic of a three-body plot, not a full description of its shape. At fixed $W>3m$ this is a positive affine change of $H_3$. For varying $W$ the coefficients depend only on total momentum. Variations that keep total momentum fixed in Reference §3 still give the same transverse test. Thus the comparison lemma also works with $z$ on compact windows above threshold.

**Scope of this check.** KLOE studied a decay and reconstructed photons. Its paper reports a distribution of reconstructed minus true $z$ for a medium-purity selection in [Figure 5, left panel](https://arxiv.org/pdf/1004.1319#page=8). This resolution diagnostic requires truth information from simulation. We use the published scale and shape of that diagnostic. The pions in that experiment decay and the initial state was not our coherent scattering probe. There is no direct test of the new amplitude theorem in these data.

## 2 · How errors affect a binary pattern

As a calibration exercise use $`B_\theta(z)=\mathrm{sgn}\,\cos(2\pi n z+\theta)`$ with $\theta$ drawn uniformly over a turn, and compare the assignment on true and reconstructed $z$. For a residual $e=z_{\rm rec}-z_{\rm true}$, the phase-averaged product is exactly

$$
 R_n(e)=1-4\mathrm{dist}(ne,\mathbb Z).
$$

The two signs differ on a fraction $2\mathrm{dist}(ne,\mathbb Z)$ of a cycle. A positive average means better agreement than guessing. Zero means no net sign agreement, and a negative value means the reconstructed assignment is more often reversed. This diagnostic needs no assumption of Gaussian noise. It uses a random shift independent of the events, without wrapping the measured energy.

When applying the same shift to a **physical source**, the interference weight can depend on the true configuration. To use an aggregate residual distribution to correct a full scattering amplitude would require a matching response independent of the relevant configuration, or conditional response data and appropriate weighting. The diagnostic alone cannot justify that correction.

## 3 · Numerical result from the published figure

The offline [script](resolution.py) stores the relative plotted heights recovered from the vector step path. It uses 51 bins of width 0.05 with leftmost edge $-1$. These are graphics units, **not raw event counts**. The PDF step coordinates are quantized at about 0.085625 point vertically. The horizontal scale of one bin is about 2.6645 points, checked against the labeled ticks. Equal consecutive heights share a horizontal segment. We split it by its width. We normalize the displayed heights and ignore anything outside the displayed range. The figure prints mean 0.005618 and RMS 0.1111. Treat the latter as a standard deviation in the witness construction.

Conditioning on the digitized normalized bin weights, we allow every possible location within each bin. The extrema are sums of the per-bin extrema of a piecewise linear function. The middle column integrates that function assuming uniform density within each bin. No moments are imposed in this table.

| Cycles per unit of z | Lowest possible | Uniform within bins | Highest possible |
|---:|---:|---:|---:|
| 1 | 0.61555 | 0.71555 | 0.81555 |
| 2 | 0.28150 | 0.48150 | 0.68150 |
| 3 | 0.01437 | 0.30723 | 0.60290 |
| 4 | −0.18386 | 0.19331 | 0.57047 |
| 5 | −0.38017 | 0.11983 | 0.61983 |
| 10 | −1.00000 | 0.00000 | 1.00000 |

The first three positive minima remain positive if each plotted height independently moves up or down by one graphics unit, truncated at zero. This is a digitization sensitivity test. No statistical confidence interval or full detector systematic budget is implied.

## 4 · Even the two printed moments do not determine the answer

For a direct counterexample place a bin's mass at 1% or 99% of its width, or split it between those two points. Choose the split in two bins to solve the two linear equations for the mean and the second moment. A numerical search located two support patterns. The replay reconstructs their weights by exact rational arithmetic and checks positivity, every bin, normalization and the two moment identities exactly. It does not require a numerical solver.

At ten cycles, these two constructed distributions give

$$
 \mathbb E R_{10}=-0.705793587\ldots\quad\text{and}\quad
 \mathbb E R_{10}=+0.726834455\ldots .
$$

Even the **sign** of the response is undetermined at that frequency. These are mathematical witnesses consistent with the digitized summaries. Neither is claimed to describe the actual detector. A spread quoted to four decimal places does not supply a response function on finer scales.

## 5 · Why this matters to the ideal result

For the comparison protocol with fixed $F,G$ and fixed spectator delay, the reference $J_LG$ tends weakly to zero. Consequently for **any fixed bounded output effect** $D$,

$$
 \langle BF,D C J_LG\rangle\longrightarrow0 .
$$

The limit is uniform over any norm-precompact set of effects, by finite nets and contractivity. In particular it holds for arbitrary reweightings of a fixed finite partition into momentum bins with all weights in $[-1,1]$. For a fixed displaced test input, such a readout loses the polarized contrast as the reference becomes increasingly free. The ideal experiment avoids this by changing the output pattern with the preparation. This statement concerns the specified high-frequency strategy. It does not exclude a different strategy with a fixed detector and changing test inputs.

The comparison creates a real design tension. The wave must be separated enough to miss the interaction, yet the interference must be wide enough to resolve. An experimental check needs the full conditional response at candidate settings and an independent bound on the reference's departure from free propagation. The KLOE figure cannot establish an overlapping range of frequencies. A proposed test fails at an operating point if the calibrated response or coherent visibility vanishes there.

## 6 · Repeating the transcription

The software replay runs offline from the numeric transcription. To check the geometry too, use the [original KLOE arXiv PDF](https://arxiv.org/pdf/1004.1319) and Python with pdfplumber installed.

~~~console
python -B resolution.py --pdf /absolute/path/to/1004.1319.pdf
~~~

The script checks the source hash, identifies the vector path on page 8, verifies the rendering grid and recovers the integer heights before repeating the same calculation. A differently generated PDF may have different vector coordinates. The paper is not redistributed.
