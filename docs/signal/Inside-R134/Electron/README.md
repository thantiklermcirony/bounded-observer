[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R134/Electron/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Which parabola fails the electron plot?

**R134 · Exploratory secondary check · Figure data only**

[Digitized centres](../../../../papers/signal-2026-12-25/Inside-R134/Electron/points.json) · [Offline calculation](../../../../papers/signal-2026-12-25/Inside-R134/Electron/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R134/Electron/check.txt) · [Clock distinction](../Mirror/README.md)

[Marvel and Vineyard, *Relativistic Electron Experiment for the Undergraduate Laboratory*, Figure 6](https://arxiv.org/pdf/1108.5977#page=8) gives 13 points from a magnetic spectrometer and electron energy detector. We check one implication of a proposed observer axiom against that published graph. This is a reanalysis of a familiar kinematic distinction. It offers no evidence of priority or independent physical validation of the framework.

If the exact mirror comparison applied to ordinary kinetic energy throughout a momentum interval reaching rest, it would force a quadratic. $K(0)=0$ fixes the intercept. A smooth rest minimum on a signed interval fixes the slope. Then $p^2/(2K)$ would be one constant. The graph samples only positive momenta well away from zero.

## Method

* The file we used has SHA-256 7c92149e97f09375f4ab5e2d4a3347f5b1e329a1257080900e2d9bdefb4cca09. The optional command below extracts the 13 small square vector markers on PDF page 8. Six vertical and nine horizontal grid lines set the axes from 0 to 1000 keV/c and 0 to 800 keV. Coordinates rounded to two decimals preserve the calculation. The instrument precision is much coarser. One recovered point is 801.09 and 455.02, close to the authors' numerical example.
* Use the authors' stated 3.2% momentum and up to 0.5% energy uncertainties as exploratory rectangular ranges. Add one plotting unit on each side of both coordinates as a sensitivity allowance of our choosing. It is not a calibrated digitization error. Use $c=1$ numerically for conventional units.
* For positive endpoints $p_-,p_+,K_-,K_+$ the allowed constant runs from $p_-^2/(2K_+)$ to $p_+^2/(2K_-)$. Intersect the 13 intervals. For other increasing curves, check that their endpoint range overlaps the energy interval of every box. All inclusion decisions use rational arithmetic.

| Multiplier on reported uncertainties | Largest lower bound | Smallest upper bound | Common constant possible |
|---:|---:|---:|---|
| 1 | 709.84 | 632.01 | No |
| 1.5 | 684.84 | 653.37 | No |
| 2 | 660.35 | 675.14 | Yes |

The conventional relation $K=\sqrt{511^2+p^2}-511$ reaches every original box. So does $K=0.00045p^2+0.2p$. The latter violates zero slope at rest. At a narrower 1% momentum allowance, even $K=0.000165p^2+0.600p-130.6$ reaches all boxes over the measured patch. It fails the rest conditions. These are witnesses chosen after seeing the plot.

Radius calibration is shared. As a separate sensitivity test, allow 1% field variation and one plotting unit, then apply a common momentum multiplier in $[0.969,1.031]$. Every allowed constant scales by the same square, so the disjoint rest-parabola intervals stay disjoint. The conventional curve works at 1.025. The untrimmed feasible multiplier interval is approximately 1.016146 to 1.035053. These choices approximate the error structure. We have no raw covariance or statistical rejection level.

**Conclusion.** The rest-anchored raw-energy bet misses at the stated scale. The data cannot exclude every quadratic on the observed patch. They contain no moving clock, record price, head-count comparison or controlled writer. They cannot confirm the replacement hypothesis.

~~~text
python -B check.py
python -B check.py --pdf path/to/1108.5977.pdf
~~~

The second command additionally requires the stated PDF and pdfplumber 0.11.9. The PDF is not redistributed.
