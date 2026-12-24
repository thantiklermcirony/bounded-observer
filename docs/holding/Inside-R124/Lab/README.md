[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Lab/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A clock that actually lost and regained interference

[Overview](../README.md) · [Digitized values](../../../../papers/records-2026-12-25/Inside-R124/Lab/figure3.csv) · [Extraction](../../../../papers/records-2026-12-25/Inside-R124/Lab/extract.py) · [Fit](../../../../papers/records-2026-12-25/Inside-R124/Lab/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R124/Lab/check.txt)

**This is a retrospective check of a two-level limit using published experimental measurements.** The authors used magnetic gradients to simulate different clock readings along two atomic paths. This experiment probes the role of spin distinguishability in interference. It does not measure the gravitational root, the many-level thresholds or the cost of a new reader proposed elsewhere in R124.

## Which data?

The source is [Margalit et al., A self-interfering clock as a “which path” witness, Figure 3, PDF page 7](https://arxiv.org/pdf/1505.05765#page=7), also published in [Science](https://doi.org/10.1126/science.aac6498). The 36 blue and 36 red symbols give reported mean visibility with a clock and with one internal state, respectively. Each point combines several cycles according to the caption. The authors already report a return of the interference. We saw the complete figure and the published fit before doing this split. This is neither a blind prediction nor an independent replication.

The optional script takes the [source PDF](https://arxiv.org/pdf/1505.05765) as argument and prints the CSV. It checks SHA-256 against the inspected version. With pdfplumber 0.11.9 it reads vector marker centers, excluding the two legend markers, using the original axis coordinates. It pairs the two colors at each known even duration from 0 to 70 microseconds and ignores the fitted curves. The grid and colors were also checked visually. The five decimals preserve extraction precision. Marker coordinates, printing and experimental uncertainties limit actual accuracy. The PDF and the authors' artwork are excluded from this package. The plotted error bars are not raw samples or a supplied covariance matrix. We make no confidence or significance calculation from them.

## What is being tested?

For a two-level clock in a balanced superposition, the overlap of two readings separated by relative angle $\theta$ is $(1+e^{i\theta})/2$ up to a common phase. Its modulus is $|\cos(\theta/2)|$. Orthogonal clock readings suppress path interference and a full turn restores it. This mechanism was analyzed before the experiment, including by [Zych et al.](https://arxiv.org/abs/1105.4531).

Use $\theta=\omega t+\phi$ and denote the single-state visibility by $B(t)$. Test both the ideal contrast $B(t)|\cos(\theta/2)|$ and a descriptive extension

```math
 B(t)\sqrt{\{1+e^{-g(t/40)^2}\cos(\omega t+\phi)\}/2}.
```

The latter is the root mean square of the two-state overlap under a Gaussian angular spread with variance $2g(t/40)^2$. The measured statistic is a mean visibility. The root mean square is only a phenomenological curve here. The spreading mechanism and statistic should be independently measured before interpreting $g$.

The first 19 **pairs** through 36 microseconds fit the parameters by unweighted least squares on the clock visibility using the observed controls. The code searches multiple initial angles and frequencies over stated finite bounds. No global uniqueness of the fit is required. The remaining 17 pairs assess the continuation in two ways.

* **With later controls available**, use the actual later red values. Root mean square errors on the later blue points are 0.13690 for a constant fitted ratio, 0.08793 for the ideal two-level curve and 0.09040 for the spread curve. The extra spread parameter loses this comparison.
* **With no later inputs**, extrapolate the red values by a line fitted on the same first 19 controls. The ideal and spread errors become 0.08533 and 0.06607. A linear extrapolation of the blue points alone has error 0.33485. The extrapolated baseline decays less than the measured one. That happens to reduce the late miss of the spread curve.

The early spread fit gives $\omega=0.16480$ radians per microsecond. The authors give $0.166\pm0.003$ on the full figure. Our extrapolated spread curve has its second low near 47.36 microseconds, compared with 48 on the measured grid. It gives 0.3246 at 48, where the plotted value is 0.1977. It also undershoots the later high. The last four blue centers **exceed** their corresponding red controls, impossible in either simple factorized model if those controls were exact upper envelopes. The authors discuss spatial separation within the clock and imperfect overlap. Sampling variability and mismatch between the controls and the two-state evolution are further possibilities. These data do not distinguish them.

The [replay](../../../../papers/records-2026-12-25/Inside-R124/Lab/check.txt) includes six alternative split points. Timing is much better captured than the depth of the return. The next experiment should record complex path amplitudes, both internal populations, separate path overlap and the clock disturbance of any recovery operation. A visibility curve alone leaves these explanations confounded.
