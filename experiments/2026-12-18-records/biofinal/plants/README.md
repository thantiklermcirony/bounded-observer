# How much precision does a plant decision need?

[Eight follow-ups](../README.md) · [Reproduction and data access](../SOURCES.md)

**The mathematical guarantee has little room for measurement error.** For nine of twelve Xu water regimes, the earlier ±0.25 g assumption is exactly the largest per-mean uncertainty consistent with a worst-case half-gram guarantee at the chosen curvature cap. Even measuring every missing composition cannot overcome a larger allowance in those rows. The paper's summary statistics suggest substantially greater sampling uncertainty. This comparison warns against interpreting a chart result as a reliable prediction of a biological mean.

A separate test on archived field yields exposed the same distinction. One extra rate found 52 of 54 best *recorded averages* in the test year. But on the 33 curves where a separate replicate could be scored, only six choices matched its winner. A third replicate is itself noisy. It does not reveal the true optimum.

## Xu precision limit, a new post hoc result

Each condition starts with the seven digitised even grass counts j in 0…12, with reports Y(j) in grams of total dry mass per pot. Hold the curvature ceiling K = 2.725 g per squared one-plant count step fixed. Assume nonnegative latent responses f with |f(i−1)−2f(i)+f(i+1)| ≤ K. Each of the 13 counts can be reported with its own error of magnitude at most e. The even reports stay fixed as e varies. A decision chooses one count deterministically. Its regret is max f minus the value at that choice. No distribution, cancellation, or improved precision from repeated readings is assumed.

| Conditions | Largest e allowing regret ≤ 0.50 g with all 13 reports |
|---|---:|
| MW constant | 0.3875 g |
| L-HW heading | 0.4375 g |
| M-HW flowering | 0.5875 g |
| Every other row, nine in total | 0.2500 g |

The relevant sensitivity range starts at e = 0.25. For smaller allowances some rows can be infeasible at fixed K. The following statements apply whenever compatible responses exist. These thresholds also hold with adaptive access to the six missing readings if the budget permits all six. They say nothing about randomized expected regret or errors tied together by a shared calibration offset.

**Upper guarantee.** Selecting the largest report costs at most 2e. Alternatively, always choose count 10. An even rival j can then gain at most Y(j)−Y(10)+2e. An odd rival h can gain at most

    [Y(h−1)+Y(h+1)+K]/2 − Y(10) + c(h)e,

where c is 1 for 9 or 11, and 2 otherwise. This follows by inserting the curvature upper bound for the missing value. At 9 or 11 half the contribution of f(10) cancels. Take the larger of 0.25 and the minimum e at which any displayed bound for a rival reaches 0.50. This gives every entry above. In the three rows allowing more than 0.25, count 10 alone suffices up to the listed threshold.

**Matching obstruction.** For each row, `pairs.csv` contains two pairs of full response curves at e₀ equal to the listed threshold and at e₁ = e₀ + 0.1. In each pair the winner of f is 10 and the winner of g is the indicated different count b. Both fit the even reports. At every odd count the values differ by at most 2e, so their midpoint is a common report. The winners each lead every competitor by at least 0.50 at e₀ and strictly more at e₁. The rival b stays the same between the two pairs. For intermediate e interpolate the profiles linearly with weight (e−e₀)/0.1 on the second pair. All constraints persist by convexity and both leads exceed 0.50. For e above e₁ reuse that pair. Identical reports force a common decision, which must fail in one world. This proves sharpness for a continuum of e. The search in `xu_error.py` uses linear programming, then checks every witness inequality with rational arithmetic. No numerical optimality assertion is needed.

## What Table 1 says about variability

This is a conditional reconstruction for the nine water-change regimes only. Assume a conventional balanced 3 × 3 × 7 fixed-effects analysis of variance with five pots per cell, a common residual mean square and all seven factorial effects. The three constant regimes are excluded. Block adjustments or a different analysis could alter the interpretation. Figure 2 marks least significant differences, which are comparisons between means. It does not give the raw observations.

Let y be the 63 means and Pⱼ the balanced projection for effect j, centering the axes in that effect and averaging all others. In this model dⱼ Fⱼ s² = 5 ‖Pⱼ y‖² with s the fitted residual standard deviation. The seven implied s values from the digitised chart span 1.397–1.459 g. They use the same data. Set vⱼ = ‖Pⱼ y‖ and cⱼ = √(dⱼ Fⱼ / 5). The closest consistent set of effect lengths in squared distance uses s = (v·c)/(c·c). Rescaling each effect to length s cⱼ while keeping the grand mean reproduces every printed F with a maximum adjustment of 0.19015 g or less. One compatible s is 1.43868 g.

If chart errors are at most 0.25 and F values are rounded to 0.001, the centered total norm V changes by at most B = 0.25√63. By orthogonality every compatible s is between (V−B)/‖c₊‖ and (V+B)/‖c₋‖, where c₊ and c₋ substitute F ± 0.0005. The implied residual SD is within 1.40079–1.47666 g and the fitted standard error of a mean within 0.62645–0.66039 g. These are conservative compatibility bounds on estimates. The nominal individual 95% half-width at the compatible fit is 1.27 g assuming independent Gaussian errors and 252 residual degrees of freedom. No simultaneous coverage is claimed. A standard error is a scale, not a deterministic error ceiling. The comparison cannot prove a failure probability or validate K. Raw plot-level data and measurements at the absent counts remain essential to a biological test.

## Archived yield challenge

`PLAN.md` and `AMENDMENT.md` document the local plan and archive audit before scoring. This is a retrospective masked test on other crops and scales. It is neither a registered trial nor a direct validation of Xu's missing counts. No extrapolation between grams and tonnes is made.

The primary series has six target densities indexed 0…5, ten plants per square metre apart. The 1991 range was 10…60 and the 1992 range 20…70. For each site and variety hide indices 1 and 3. In 1992 this hides 30 and 50. Treat published means as exact for recovering the recorded best. Initially choose the best visible rate, breaking ties toward smaller rates. Among hidden rates h let m(h) be the mean of the two neighbours. Read h when m(h)+K/2 exceeds the best visible value B, then choose the best read value including the original four. This sufficient rule is guaranteed under the stated curvature bound. An unknown bound estimated from visible values need not hold.

| 1992 scoring on published means | Extra reads out of 108 | Best recovered out of 54 | Mean loss t/ha |
|---|---:|---:|---:|
| Visible only | 0 | 45 | 0.01442 |
| Read 30 | 54 | 47 | 0.00918 |
| Read 50 | 54 | 52 | 0.00524 |
| Uniform choice, expectation | 54 | 49.5 | 0.00721 |
| Read larger midpoint | 54 | 52 | 0.00424 |
| Minimum compatible common K from visible 1992 means | 66 | 53 | 0.00151 |
| Transfer full 1991 maximum K | 108 | 54 | 0 |

The 1992 minimum compatible K was 0.46118 t/ha per squared index step. Twenty of 54 curves exceeded it, with seven upper-bound violations among 108 hidden means, five at skipped rates. The missed winner was Gungurru at Mt Barker, loss 0.0818 t/ha. The actual maximum was 1.06653. The full 1991 cap 1.8449 covered every 1992 curve but saved no readings. At the three new locations, the midpoint choice and visible-only cap each recovered 27/27, compared with 26/27 initially. At returning locations the counts were 25, 26 and 19 of 27 respectively. These are clustered comparisons sharing locations, varieties, and trial layouts.

With only the first two replicate labels available for choices and the third reserved for scoring, the mean losses were 0.15406 t/ha with no additions, 0.14118 with one midpoint addition and 0.14695 with all six rates. The respective exact matches were 9, 6 and 6 out of 33. The midpoint rule gained on four, tied on 23 and lost on six compared with no additions. A post hoc leave-site check found the mean gain turned negative without Mt Barker (−0.02108 t/ha). The third replicate is a noisy within-trial holdout, not a new season. The 33 include only curves with all 18 labels and yields present exactly once. Among 1,420 archived lupin records 28 yields were missing, 21 in 1992. Twelve 1992 cells had repeated replicate labels. Site-year means use available observations and no imputation.

For McLeod barley the same visible-only cap failed on seven of eight curves and five hidden upper bounds. The policy still found all eight recorded bests using six extra readings. For the Petersen five-row mixture the minimum cap was 496.125 kg/ha per squared row step, versus 923.75 required. Neither hidden upper bound failed. One extra read identified the highest combined yield. This single series includes sole crops outside the blocks. A failure of absolute curvature can concern a valley while leaving a peak decision intact.

## Checks and secondary calculations

Let rₕ = 2(f(h) − m(h)), D = f(0)−2f(2)+f(4) and M = f(2)−3f(4)+2f(5). The curvature constraints reduce to |r₁|, |r₃| ≤ K, |D+r₁+r₃| ≤ 2K and |M+r₃| ≤ 2K. Eliminating r₁ leaves intervals for r₃ centered at 0, −D, −M with radii K, 3K, 2K. Pairwise overlap is equivalent to joint overlap. Thus the sparse lower limit is max(|D|/4, |M|/3, |M−D|/5). Drop the M terms for barley. Nonnegativity was checked separately and does not increase these sample minima. The common floor is the largest lower limit over the current study. `all_constraints` in the output tightens each hidden upper bound by projecting the joint constraints including nonnegativity. A separate numerical linear program verifies the formulas on each case. A tighter bound under a false cap can also fail.

**Post hoc cutoff.** For a fixed archive, take only curves where the hidden best strictly beats B. For each such curve compute the smallest 2(B−m(h)) over hidden maximisers and take the largest result across curves. To find every archived best with the strict midpoint rule one needs and suffices to exceed that cutoff. In 1992 the cutoff was 0.46826667, with 69 readings immediately above it. This uses hidden answers. It is an oracle benchmark within that rule, with no prospective guarantee. Covering all upper deviations alone required K ≥ 0.86911667 in the same archive. The distinction between recovering a winner, covering upward deviations and covering all curvature explains why a rule may score well under an invalid cap.

`replicate_sensitivity.csv` also records a necessary common error radius for two reports of the same latent yield. It is half the largest absolute difference between the first-two average and the third reading. This is sharp without smoothness by taking their midpoint. The resulting 0.3451 t/ha refers to this archive alone and is unrelated to the grams-per-pot threshold.

## Sources and attribution

- [Xu, Deng, Xu, Palta & Chen (2021), Table 1 and Figure 2](https://doi.org/10.3389/fpls.2021.723839), © 2021 the authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). `xu2021.csv` is the earlier digitisation of the red total-biomass points using panel-specific vertical scale calibration and marker centres, rounded to 0.1 g. The F statistics were transcribed into `xu_variation.py`.
- Kevin Wright's [agridat 1.27](https://cran.r-project.org/package=agridat), © 2025 agridat authors. See `NOTICE.txt`. `cell_means.csv` contains derived summary values. Optionally regenerate with `python acquire.py /path/to/agridat_1.27.tar.gz` or omit the archive path for CRAN download. The archive hash is pinned in the script. Only derived means are distributed here.
- [Verbyla et al. (1999)](https://doi.org/10.1111/1467-9876.00154), [lupin documentation](https://rdrr.io/cran/agridat/man/verbyla.lupin.html). The archive documents Blackwell Publishing permission, discarded columns at Mt Barker in 1991 and common randomisation across sites within year.
- [McLeod (1982)](https://doi.org/10.1080/03015521.1982.10427857), [barley documentation](https://rdrr.io/cran/agridat/man/mcleod.barley.html). Five seeding rates, 50…150 by 25, six-block means at eight South Canterbury site-years.
- Petersen, *Agricultural Field Experiments* (1994), p. 372, [sorghum and cowpea documentation](https://rdrr.io/cran/agridat/man/petersen.sorghum.cowpea.html). Tanzania, 0…5 sorghum rows out of five. The endpoint is the arithmetic sum of yields in kg/ha. It ignores price and nutritional differences.
