# One person’s matches, taken separately

*Historical data check · Maxwell’s Cambridge observations, November 1854*

The project’s [colour example](https://github.com/thantiklermcirony/bounded-observer/blob/e88b4347f8107620b2e68c9223461f5ca2646c16/papers/one-law-2026-12-17/patterns/leaps.py#L18-L31) looks for a small number of dimensions in pooled matches. Its Cambridge series combines entries made by N, by X and jointly, and omits several matches attributed to X alone. I went back to the scan and asked which readings of **the same person** could stand in for each other. All calculations below are retrospective. The printed matches were known before I chose the tests.

## Three pairs that appeared to match

Maxwell’s [page 286, equation 6](https://wucj.lab.westlake.edu.cn/Others/Maxwell_1855_OCRtext.pdf#page=13) and [page 287, equation 9 and the white match](https://www.jimworthey.com/archive/Maxwell_1855_OCRtext.pdf#page=14) give these readings for X alone. Numbers denote percentages of a spinning disc.

| Reading | One side | Matched side |
|---|---|---|
| 6 | 58 green + 42 blue | 32 white + 68 black |
| 9 | 30 blue + 70 yellow | 83 green + 17 black |
| W | 56 blue + 44 yellow | 33 white + 67 black |

Ask whether matches can be substituted into other mixtures. This assumes a stable observer, transitivity and preservation of matches when mixed with the same other paper in the same proportions. It leaves the shape of perceptual space unspecified. We use black as a common paper, without assigning it zero physical light.

1. Mix each side of reading 6 half-and-half with black. This gives 29 green + 21 blue + 50 black matched to 16 white + 84 black.
2. Use $29/83$ of reading 9 to replace the green and its associated black. Use $16/33$ of W to replace the white and its associated black. Both substitutions fit within the black available. There are no negative or extrapolated mixtures.
3. The claimed match would now be between the following discs.

| Implied disc | Blue | Yellow | Black |
|---|---:|---:|---:|
| Left | 31.482% | 24.458% | 44.060% |
| Right | 27.152% | 21.333% | 51.515% |
| Difference in points | +4.330 | +3.125 | −7.455 |

Recomputing conservative bounds with every free fraction within half a disc point of its printed value leaves excesses of at least **2.83 blue points and 1.67 yellow points**. The bounds are componentwise. Their minima need not occur simultaneously.

If replacing black by more of both blue and yellow is strictly distinguishable in this range, the three matches cannot all be exact under those substitution rules. The additional distinguishability condition matters. A person might have a tolerance region or adapt between comparisons. Under the stronger two-coordinate additive model with independent blue and yellow, keeping the observed green share instead gives a required white share of 36.92% against 32% printed. Allowing all free fractions to move by the same maximum amount needs at least 2.0265 points of movement somewhere, using the total of the two coordinates alone.

**Scale of the uncertainty.** On page 286, the two observations by X in equation 7 differ by six points in the red setting and four in green. Maxwell himself comments on the effect of the colours on the retina. That does not supply an error estimate for equation 6. It does show why a rounding check cannot eliminate perceptual variation. No trial-level error model or calibrated significance follows.

## What transfers across observers?

Use only [Note II, equations 1 and 2, page 293](https://www.jimworthey.com/archive/Maxwell_1855_OCRtext.pdf#page=20) and [equation 4, page 285](https://www.jimworthey.com/archive/Maxwell_1855_OCRtext.pdf#page=12) for calibration. The first two are means from ordinary observers. The text on page 286 attributes the special calibration point to N. Calling equation 4 the N calibration follows that text. No joint N-and-X rows enter this fit.

The additive transfer hypothesis says that those three relations hold for X. For each requested match, take a linear combination eliminating the two absent paper colours, then normalize the full-disc side. This uses no geometric fit or distance between colours. For equation 7 the two entries for X are averaged. The score is the mean absolute error across twelve free dial settings, with equal weights for each setting.

| Match for X | Predicted settings in points | Printed settings in points |
|---|---:|---:|
| 5, red and white | 92.11, 10.20 | 93, 10 |
| 6, green and white | 58.34, 34.00 | 58, 32 |
| 7, red and green | 89.94, 30.51 | 87, 29 |
| 8, blue and yellow | 11.37, 14.24 | 11, 13 |
| 9, yellow and green | 69.10, 92.19 | 70, 83 |
| W, yellow and white | 41.67, 32.40 | 44, 33 |

The median absolute error is **1.07 points**, the mean **1.88** and the largest **9.19**, for green in equation 9. The identity of the five nonblack papers gives the best mean error of all 120 assignments of the ordinary-observer labels to the other records. Only five assignments predict physically possible settings throughout. The next best feasible assignment has mean error 13.12. This control asks whether the labels carry information. The 120 assignments are deliberately constructed comparisons with shared data. Their ranking supplies no probability for the truth of the One Law.

Maxwell’s own diagram anticipated cross-observer transfer. The result supports useful shared structure while exposing a limit of exact substitution. The project’s approximate rank calculation need not fail because of that limit.

## A discrimination experiment

For each observer, measure the three source matches afresh using repeated, randomized trials under fixed illumination. Build the two implied mixtures from an initial set of settings, freeze them and test them directly on separate trials. Include identical pairs and pairs with one controlled change in blue or yellow as controls. Randomize sides. Compare trials after a neutral interval with trials immediately following each source match. Record both discrimination and brightness ordering. Check the same observer on another day.

A reproducible dependence on the preceding comparison would argue for memory or adaptation in the observed state. Stable disagreement exceeding the repeatability of the source matches would challenge substitution. Indistinguishability even for the positive controls would leave the question unresolved. This experiment tests the claim that a recorded match can be reused in a new context. A separate prediction would be required for a comparison between the whole framework and conventional colour science.

See [maxwell_transfer.py](maxwell_transfer.py) for the transcribed inputs, fractions, error bounds and label control.
