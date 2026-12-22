[All studies](../../ORDER.md) · [Original source](../../collection/Population/Survey.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does the galaxy pair count actually rise and fall?

[Chapter guide](README.md) · [Measurements and covariance](../../collection/Population/survey_sdss.txt) · [Calculation](../../collection/Population/survey.py) · [Complete output](../../collection/Population/survey.txt)

**Yes, in the reconstructed galaxy data.** Take the BOSS survey's estimate of how much more often galaxy pairs occur than in a random catalogue. Near the familiar acoustic scale the excess rises above its neighbours on both sides. In the highest redshift sample, the middle band has an excess of about **4.61 pairs per thousand random pairs**, compared with 2.63 to its left and 2.36 to its right. These are weighted correlation estimates.

That is the shape a proposed explanation of this feature needs to reproduce after translating its prediction into survey measurements. The pair calculation in this chapter describes a field. Predicting the positions and redshifts of galaxies in that field requires more physics.

## 1. A local check without fitting a sound horizon

Use the unshifted, post-reconstruction **monopole** of the redshift-space galaxy correlation function $\xi_0(s)$ from [Ross et al., BOSS DR12](https://arxiv.org/abs/1607.03145). This is the average over pair orientations. Reconstruction estimates large-scale displacements and moves objects to sharpen the feature. The estimates already depend on that procedure, the galaxy weights and the survey's conversion of redshifts and angles into fiducial comoving separations. They come from the public correlation tables, before fitting an acoustic template to those tables.

In units of $h_{\rm fid}^{-1}$ Mpc, average three neighbouring bins of width 5 in each of the bands $[80,95)$, $[95,110)$ and $[110,125)$. Call these equal-bin means $l,m,r$. The central excess above linear interpolation is

$$
B=m-\tfrac12(l+r),\qquad L=m-l,\qquad R=m-r.
$$

A straight baseline of any slope has $B=0$. Any convex baseline sampled at the same separations has $B\le0$. A positive $B$ alone can come from a concave curve that is still decreasing. Positive $L$ and $R$ together require a rise and a fall in the band means. If $v$ contains the linear weights of any contrast, its standard error is $\sqrt{v^T C v}$ using the published covariance $C$, including off-diagonal terms.

| Effective redshift | $1000l$ | $1000m$ | $1000r$ | $1000B$ ± one error | $L$ / error | $R$ / error |
|---:|---:|---:|---:|---:|---:|---:|
| 0.38 | 3.749 | 5.167 | 1.842 | 2.372 ± 0.363 | 2.39 | 6.62 |
| 0.51 | 2.172 | 4.284 | 1.784 | 2.306 ± 0.324 | 4.03 | 5.56 |
| 0.61 | 2.628 | 4.607 | 2.365 | 2.111 ± 0.335 | 3.88 | 5.10 |

The redshift ranges are 0.2–0.5, 0.4–0.6 and 0.5–0.75. They overlap. No significances are added. These samples also overlap [Chapter 29's growth check](../Structure/Growth.md).

## 2. How much depends on the choice of window?

We examined these data retrospectively, knowing approximately where the feature lies. [The output](../../collection/Population/survey.txt) shows all six windows tested, with widths 10, 15 and 20 per band and two centre choices for each width. The $B$ values are positive throughout. In the last sample the ratio of $B$ to its error ranges from 2.68 to 6.29. Moving the bands changes how well they isolate the rise and fall.

A fourth contrast $Q$ uses five successive equal bands centred on the same location. Its weights are $(1,-4,6,-4,1)/6$. This cancels every cubic or lower polynomial in the sampled separation. A physical correlation curve can have appreciable higher derivatives, especially over the wider intervals. Neither smooth control represents the full class of models without baryon oscillations.

For a conservative check **within the displayed family**, assume Gaussian errors with the released covariance. In each sample include both tails of four contrasts in six windows and all ordered differences among the nine bins from 80 to 125. A union bound over $3(2\cdot4\cdot6+9\cdot8)=360$ tails gives a simultaneous 95% multiplier of 3.6352 without assuming independence. In the primary window both $L$ and $R$ remain above zero for the 0.51 and 0.61 samples. At 0.38 the left comparison is inconclusive.

This is a conditional diagnostic. It treats the mock-based covariance as known, omits additional systematic uncertainty and covers only the stated family of statistics. It supplies no global discovery probability for an acoustic origin. Other mechanisms can create a local maximum.

## 3. Length and precision

The highest central value among the nine bins is at $`102.5\,h_{\rm fid}^{-1}`$ Mpc in each sample. With the [survey convention](https://arxiv.org/pdf/1607.03145#page=2) $h_{\rm fid}=0.676$ this labels **151.63 fiducial comoving Mpc**. The bin width is 7.40 fiducial Mpc. These digits describe the grid.

To assess localization, keep bin $j$ unless some bin $i$ has a strictly positive simultaneous lower bound for $\xi_i-\xi_j$, using variance $C_{ii}+C_{jj}-2C_{ij}$. In the 0.61 sample **97.5, 102.5, 107.5 and 112.5** remain possible centres for the largest expected bin. The lower redshift sets are broader or disconnected. This procedure estimates a maximum on a finite grid. It gives no continuous peak location and no independent calibration of the drag horizon $r_d$.

### A separate check using the survey template

Take [Chapter 28's chosen background](../Return-Field/Repair.md) in its pressureless approximation. **Assume a ruler of length $r_d$ exists** and ask where the survey's fiducial coordinates would place it. Use the distance formulas of [Chapter 29](../Structure/Growth.md), retaining the closed transverse distance. With $F(z)=[0.69+0.31(1+z)^3]^{-1/2}$ for an approximate late-time survey conversion, the transverse, radial and volume-equivalent lengths in $h_{\rm fid}^{-1}$ Mpc are

```math
s_\perp=\frac{2997.92458\int_0^z F(t)\,dt}{D_M/r_d},\qquad
s_\parallel=\frac{2997.92458 F(z)}{D_H/r_d},\qquad
s_V=(s_\perp^2s_\parallel)^{1/3}.
```

The constant is $c/100$ for $c$ in km/s. Use the [BOSS fiducial sound horizon](https://arxiv.org/pdf/1607.03155#page=5) of 147.78 Mpc to form the isotropic dilation $\alpha=h_{\rm fid}r_{d,\rm fid}/s_V$. For comparison take the template-based, zero bin-shift, post-reconstruction isotropic $\alpha$ column of [Ross et al., Table 6](https://arxiv.org/pdf/1607.03145#page=18).

| Effective redshift | $s_V$ | Approximate $\alpha$ | Published $\alpha$ |
|---:|---:|---:|---:|
| 0.38 | 101.080 | 0.9883 | 0.998 ± 0.010 |
| 0.51 | 100.946 | 0.9896 | 0.991 ± 0.009 |
| 0.61 | 100.853 | 0.9905 | 0.981 ± 0.010 |

The roughly one per cent precision comes from fitting a physical template. The apparent maximum of the galaxy correlation function can move relative to the sound horizon. These published fits use the same survey as the preceding contrast and cannot be counted again. The background parameters were selected with other acoustic-distance data. The projected scale checks the consistency of an assigned ruler. It does not explain how the ruler formed or predict the amplitude of the observed excess.

A direct model test would propagate a matter correlation through galaxy bias, peculiar velocities, geometry, survey selection, reconstruction and binning. Apply the same $B,L,R$ weights to those predictions. In particular, any model that still predicts monotone band means after those operations faces the two-sided rise and fall measured here.

## Reproduction

The [SDSS public archive](https://data.sdss.org/sas/dr12/boss/papers/clustering/Ross_etal_2016_COMBINEDDR12_corrfunc.zip) is also [listed in the survey mirror](https://dev-mirror.sdss.org/sas/dr12/boss/papers/clustering/). Its SHA-1 agrees with the [survey checksum](https://dev-mirror.sdss.org/sas/dr12/boss/papers/clustering/boss_papers_clustering.sha1sum). The [local extract](../../collection/Population/survey_sdss.txt) gives the source filenames, copies the numerical tokens for $50\le s<155$ from each monopole and takes matching rows and columns of the leading monopole block of each covariance. Its last three rows transcribe the isotropic fits above. No quadrupole is used in the local contrasts.

Run `python survey.py` here with NumPy and SciPy. It verifies the bin centres, covariance symmetry, positive definiteness and agreement of the diagonal with the released errors, then prints [survey.txt](../../collection/Population/survey.txt). The calculation works offline.
