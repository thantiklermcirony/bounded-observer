# Three regions and a wave

**Daniel John Murray · The Bounded Observer · R176 · Main physics · Research in progress**

[Interactive comparison](index.html) · [Main paper](Matched.md) · [Scalar proof in Lean](ClockSlice.lean) · [Reproduce](Checks.md)

A clock is made of matter. Can it measure both the expansion of a region and a wave crossing it, without borrowing a universal time standard?

[Start with three regions](index.html). Give each the same matter and clock state, but different spatial curvature. Use the first two to predict the third. Give the clock less of the same total energy. The prediction can fail even when the geometry and total energy agree perfectly.

## The result in two readings

Let $E$ be one third of the fractional rate of volume change per tick of a material scalar, and $Y=-R/6$ with $R$ the intrinsic spatial scalar curvature. Under the smooth one-clock assumptions in [the paper](Matched.md), on a common connected curve of matched isotropic data, $E^2$ is affine in $Y$. If the slope is positive the same coefficient determines the local tensor wave speed squared in those clock units,

$$
 c_{\mathrm{tensor}}^2=\frac{E_2^2-E_1^2}{Y_2-Y_1}.
$$

Two different curvatures set the prediction. A third checks the line. A wave probes a different aspect of the dynamics. A positive slope selects the Einstein relative sign in this model. A zero slope leaves alternatives. A negative slope gives the opposite sign and fails the real tensor propagation test on that branch.

The [exact example](matched.txt) has slope one quarter, hence speed one half in its chosen units. It solves the initial constraints across the regions and the spaces between them. That number is specific to the example. The calculation recovers a relationship compatible with general relativity. It supplies no observation that favors the programme over general relativity.

**The slower clock can be corrected.** Measure the local tensor speed with the same clock used for expansion. The [ratio calculation](Matched.md) recovers the gravitational source term even if different clocks run at different rates. In the example the speed changes from one half to five sixths. Both corrected readings give 3. This second test requires an independent measurement of the wave and an already selected positive branch.

## Can the observer recover a matter law?

[Follow one expanding region](Track.md). A whole family of scalar laws agrees on the initial geometry, expansion and tensor speed. Their scalar signals propagate at different speeds. If the only matter is a regular shift-symmetric scalar with a fixed clock calibration, the change in tensor speed per tick with volume determines the scalar to tensor speed ratio. For two of these models the initial tensor speed is one half. When the volume doubles the speeds are **1 and approximately 0.791**. These are predictions within the chosen examples.

An exact interval of suitable readings fixes a local extension of the matter law to small gradients. The [finite counterexample](track.txt) matches both the source and the clock rate at five volumes while changing the scalar signal response at each one. This is a limit on identification from point readings.

## How far this goes beyond R175

[R175](https://github.com/thantiklermcirony/bounded-observer/blob/af74785e4d65fb474db332822057bc246c7a7e2e/papers/relay-2026-12-25/Inside-R175/One.md) imposed a particular dependence on the scalar curvature. The new work allows the **whole spatial Ricci tensor** to mix with metric momentum and scalar matter. The arguments approach different versions of this problem. Read the hypotheses of the chosen route.

| Question | Argument | What it costs |
|---|---|---|
| What can one chosen material clock enforce? | [Control](Control.md) derives a smooth local Einstein form after canonical momentum shifts on its active branch. | Unit advance across independently variable preparations, nonzero momentum transport and the stated matrix conditions. A matched nonzero response supplies the local branch witness. |
| What if we can change the clock rate? | [Surface](Surface.md) gives a two-rate route and a rank test. | Both prescriptions must preserve the same admissible data. A constant change of units adds nothing. |
| What if the rate is unknown? | [Expansion](Expansion.md) treats an unspecified lapse on each prepared neighborhood and finds three local alternatives. | Analyticity near isotropy, regularity and one of the stated conditions on matter or reflection. |
| What can we compare in one world? | [Matched](Matched.md) derives a finite comparison, constructs one connected slice and computes the principal tensor operator. | Full matter matching, the same clock convention, access to the prescribed preparations and the smooth classification for the first route. |

**Where it can fail.** A clock may keep running at zero momentum response. A different law with curvature squared can pass all lapse tests. [One explicit boundary](Surface.md) has zero response to both metric arguments. [Another example](Control.md) passes one advancing clock but fails a second. Equal energy alone fails even in the ordinary scalar example.

The work still assumes three spatial dimensions, a dynamical metric, canonical variables and brackets, real scalar fields, the standard spatial generator, specific derivative order and local data access. The general classification is written mathematics. Lean checks the stated scalar implications. A dynamical device must still identify matched states and compare the rates including its own stress, timing error and record costs. The observed matter sector, global evolution and empirical validation remain open.
