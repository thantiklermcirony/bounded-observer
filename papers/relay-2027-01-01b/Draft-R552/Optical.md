# Can published slit scans calibrate the reference?

**Daniel John Murray · Bounded Observer R552 · Exploratory reanalysis of public counts · 1 January 2027**

[Reanalysis](optical.py) · [Transcript](optical.txt) · [What the reconstruction assumes](Unsigned.md)

**Verdict.** The most direct calibration fails. These data illustrate why an observer needs evidence that two sets of records refer to the same setting. They do not supply the reference assumed in the reconstruction.

## Data and initial assumption

The [CUSAC double-slit demonstration](https://www.cusac.org/testing-reality/experiment-2) provides three public scans of a laser experiment. Its apparatus description gives an 808 nm laser and a translated photon-counting detector. The files give two-second counts for [one slit](https://www.cusac.org/testing-reality/documents/Single-slit---left-slit.csv), [the other slit](https://www.cusac.org/testing-reality/documents/Single_slit---right-slit.csv) and [both open](https://www.cusac.org/testing-reality/documents/double-slit---calib_123-1.csv). There are respectively 51, 51 and 121 rows. This is an instructional data source. A photon counter observing a laser does not by itself establish a single-photon input.

We joined on all 51 exactly shared printed positions, used the counts column and checked that halving it reproduced each rate. No rows were dropped from that join. We first treated printed positions as a common optical coordinate, raw counts as proportional to comparable rates on one scale and background as negligible. These are assumptions of the reanalysis. Equal exposure duration by itself does not establish them.

At each shared position write the counts $L,R,Z$. If one positive two-route matrix accounts for the three means, the proposed off-diagonal entry is $(Z-L-R)/2$ and

$$
 (\sqrt L-\sqrt R)^2\le Z\le(\sqrt L+\sqrt R)^2 .
$$

**23 of 51** plug-in triples fail, from printed position 20,200 to 22,400 inclusive at spacing 100. At 20,800 the singles are 1,646 and 1,286 and both open gives 33,902. Even the looser ceiling $2(L+R)=5,864$ fails. Under the counting model below the discrepancy exceeds 26,456 counts after taking simultaneous uncertainty bounds in the direction most favourable to this ceiling.

At 18,800 the counts 6,593, 4,873 and 4,441 suggest destructive interference on that same raw scale. We cannot retain only the favourable row and ignore the failed joint calibration. The overall mismatch does not isolate an instrument error, a different origin, a gain difference, a background or a change of conditions. It is no evidence here for a failure of quantum mechanics.

**Sensitivity to scale.** Fitting just one multiplier on the both-open counts, without shifting any positions, permits an interval from 0.0928202 to 0.1723148 by intersecting the 51 inequalities. These are algebraic point-estimate limits. Choosing a value within them to enforce the model cannot independently test the model.

## What survives under an explicit extra assumption?

Keep the two singles on a common position grid. Allow separate fixed positive gains $u,v,w$ for the three scans and an offset $\delta$ of the both-open scan. Suppose the corrected means obey the loose ceiling

$$
 wZ_{j+\delta}\le2(uL_j+vR_j).
$$

For instance this follows if a calibrated complementary output is nonnegative and the two outputs sum to twice the separate input readings. The demonstration does not supply such a complementary output. For any positions $i,j$ in range,

$$
 \frac{wZ_{i+\delta}}{uL_i+vR_i}\le
 2\frac{Z_{i+\delta}}{Z_{j+\delta}}\max\left(\frac{L_j}{L_i},\frac{R_j}{R_i}\right).
$$

The bound follows from the ratio of two positive weighted sums. It needs no fitted gain. Test the 21 offsets from 0 to 1,000 in steps of 50. This is the complete set of integer grid shifts retaining every single-slit row without interpolation. It does not include separate shifts for the two singles or unknown nonlinear position maps.

For each target, minimize the right side over the comparison position for each offset, then take the largest of these bounds over offsets. Printed target 19,100 gives an upper bound of 0.39538 from the point counts. With the simultaneous counting allowance the bound is 0.50912. Thus the chosen family of calibrations, **if valid**, requires a destructive comparison somewhere even allowing those gains and offsets. If the ratio is $b$, the corresponding sum-to-difference ratio would be $b/(2-b)$, bounded by 0.34149 in the latter calculation. There is no measurement here of the mixed-background identities or of repeated disjoint copies. We have not inserted this number into the main theorem as an empirical premise.

## Counting model and limitations

As a sensitivity calculation assume each raw count marginally follows a Poisson law with its own mean. For $N=223$ rows invert the two one-sided exponential tail bounds, retaining means $\lambda$ for count $x$ with

$$
 x\log(x/\lambda)+\lambda-x\le\log(2N/0.01).
$$

The joint set has coverage at least 99% under that model by a union bound. This covers the subsequent search over positions and the specified discrete offsets. It does not cover unmodelled changes in brightness, registration, detector response or background. In particular an independent calibration series would be needed before using these ratios quantitatively. This is an exploratory analysis.

A different experiment by [Kauten and colleagues, Tables I and II](https://arxiv.org/pdf/1508.03253#page=4) reports corrected higher-order interference results compatible with zero in its tested configurations. The contrast between raw and corrected measurements is relevant to the [mask assumptions](Masks.md). Neither study tests the whole cycle construction, all reversal identities, or the emergence of dynamics.

## Reproduce

Run **python -B optical.py --fetch** to read the three public CSVs and verify the SHA-256 digests pinned in the script. Alternatively use **python -B optical.py --folder PATH** with independently obtained copies under their original filenames. Compare with [optical.txt](optical.txt). This optional reanalysis is separate from the offline calculations. The research archive contains the analysis and summary, without redistributing the external files.
