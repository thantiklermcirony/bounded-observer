# The observer's measuring grid

**The Bounded Observer · R242 · Daniel John Murray · 26 December 2026 UTC · Research in progress**

[Interactive experiment](index.html) · [Main result](Return.md) · [Proof file](Record.lean) · [Reproduce the work](Checks.md)

Picture a grid that stretches while a signal travels through it. An observer inside the grid uses a clock and the grid itself to measure what happened. Is the changed reading a property of the signal, of the apparatus or of both?

This edition puts the apparatus into the equations. **One exact agreement at one size can determine a whole family of readings.** There is also an example where a single comparison gives perfect agreement for the wrong reason. The fourth panel of the [experiment](index.html) lets you move between the two cases.

## The shortest route through the argument

1. **A failure.** [Tilt](Tilt.md) tests a law from R241. A signal pointed across the measuring material makes two disturbances amplify each other beyond a finite slope. The action still looks regular. [Compression](Compression.md) explains why a wider group of laws fails if signal energy always disappears with the material and every static slope is admitted.
2. **A replacement.** In the weak model of [Compression §2](Compression.md), test both signs of the signal bias and the response to stretching the material while varying a signal. Stability requires the cell's kinetic weight to be affine in area. The squared speed of a signal crossing a blank grid cannot exceed the logarithmic slope of that weight. [Mixture](Mixture.md) constructs a material that meets this bound and passes the local wave test at arbitrary tilt on its admissible branch.
3. **A result independent of that construction.** [Return](Return.md) shows that reciprocal transverse stiffness is concave in material density. If the speed reaches the bound anywhere, it stays on it everywhere. Approximate agreement instead gives a quantitative band. Two gravitational comparisons at the same size but different expansion rates can establish contact within the model. A second derivation using a repeatable area change leaves a measurable ambiguity.
4. **A prediction across settings.** [Bridge](Bridge.md) computes how the rate of change of squared speed also appears in the gravitational wave equations and in the leading probability of a specified collision. Section 5 shows why arbitrary higher signal interactions drop out of the two-signal tree calculation. The collision requires a separately matched flat massless sector.
5. **A way to be wrong.** [Windows](Windows.md) fits two clock intervals and uses the measured area history to predict a third signal reading. The withheld synthetic ratio passes. Increasing only that reading by 2.5% breaks agreement. [Selection](Selection.md) finds different stable actions with all three leading readings identical. Comparing the two signal polarizations under an applied bias separates them within a class of positive mixtures.

## The law in one line

At contact let $p$ be the measured squared transverse speed in light units at area $A_0$. Take $x=A/A_0$. Then

$$
 \boxed{v(x)=\frac{px}{1-p+px},\qquad
 \frac{dv}{d\log x}=v(1-v).}
$$

Thus the ratio $v/(1-v)$ scales exactly with area. A grid with squared speed one half at contact gives two thirds at double its area. The relationship is curved when graphed as speed squared against area. The ratio makes it linear. Neither coordinate convention settles the physical law. Independent measurements of the weight and the speed do.

| What is supplied | What follows |
|---|---|
| Bounded internal records alone | A motivation for comparing readings. No particular material or gravitational equation is selected here. |
| The local strain law, signed weak tests on the full density range and a metric light bound | Affine kinetic weight, speed ceiling, concave reciprocal stiffness and limits on deviations |
| Contact with that ceiling at one positive area | The complete blank speed curve and the two-signal terms on arbitrary admissible material backgrounds |
| Einstein gravity, the stated clock and transverse symmetry | A comparison of normalized wave potentials and curvature, including a control for false agreement |
| A matched axial scattering theory and the regular leading amplitude prescription | A coefficient for a specified two-to-four output in the flat sector |
| Finite records with supplied uncertainties | A test of consistency, subject to calibration and the stated error model |

The underlying metric has Lorentzian signature. Local orthonormal axes are physical frame choices. The material symmetry, the internal metric for signal components and the fixed flat geometry of the separate scattering trial are explicit inputs. This work gives no inference that space itself has a particular global curvature. It does not derive Einstein gravity or quantum mechanics from the existence of a bounded observer.

## What remains of the old law

Results from the earlier and revised calibrations should be compared at matching conditions.

| Question | Reading |
|---|---|
| What moves when the grid gravitates? | [Rods](Rods.md) restores the metric twist, tests the physical rod mode and explains why the scattering limit is delicate. [Clock](Clock.md) gives the revised stress, reversal test and nonlinear clock evolution. |
| Can the original signal coupling be fixed by two-body consistency? | [Conversion](Conversion.md) derives a channel diagnostic. [Channels](Channels.md) constructs alternatives that evade a proposed selection rule. |
| What else can the original collision produce? | [Production](Production.md) tests a different set of outgoing labels. The calibration in [Bridge](Bridge.md) changes the leading swap. |

Symbols are local to the papers. In the earlier model $\eta$ is a partial projection. In the new mixture $\lambda$ is the part independent of material density. In the general weak class $\alpha$ is the slope of the kinetic weight. The squared speed $v$ of [Return](Return.md) is called $\beta$ in the saturated model. The symbol $v$ in [Clock](Clock.md) and [Windows](Windows.md) is the axial speed on the biased trial.

## What the proof file says

The most informative declarations in [Record.lean](Record.lean) are **compression_forces_flat**, **from_two_blanks**, **one_scale_rigidity** and **calibrated_prediction**. The last one exposes the reduced hypotheses and the conditional scattering limit in its signature. Read [Checks](Checks.md) for the division between formal mathematics, analytical physics and numerical examples. There are no laboratory observations in this edition.

The remaining physical question is whether one dynamical apparatus admits the two matching regimes with a controlled error. Even a positive answer would leave the measured constants, the nonlinear response beyond this class and the physical identification of the material unexplained.
