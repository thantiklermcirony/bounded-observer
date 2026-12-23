# How to try to break the record experiment

[Overview](README.md) · [Model](Record/README.md) · [Interval calculation](Record/Enclosure.md) · [Gate assumptions](Record/Gate.md) · [Reproduction](Checks.md)

These are proposed independent tests. Replaying the supplied programs checks reproducibility. A separate implementation can check the interpretation of the rules. Evidence about nature requires calibrated observations outside both.

## 1. Give the receiver only two numbers

Have one team implement the entire 64-site ring from the [distance](Diamond/README.md) and [record](Record/README.md) equations. Avoid importing the reference code or its tables. Record the implementation and test plan before seeing the comparison results. A second team writes a decoder that receives only the later angle and the signed difference of the two incoming log-scale readings. The decoder knows the instrument calibration and launch ranges. Withhold the early angle, the carrier word, launch parameters, geometry label and hidden trajectory. Randomize the order of trials.

Use all four labels and include endpoints of the speed and launch intervals. At speed 6 also solve for three different launches at curvatures 0, −1 and −2 giving the common final angle 0.0017. Give the angle-only decoder the same reported angle in all three trials. This prevents an accidental classifier from using the last digits of a numerical root. Compare against the two-number decoder.

1. Check the signed spatial period, both paths around every diamond and the clock charge including both carriers. Use interval arithmetic or repeat at higher precision to diagnose residuals.
2. Propagate the branch that writes an allowed early word. Keep its carrier cost fixed along each stream. Perturb each angular reading by up to $10^{-5}$ and the scale difference by up to $5\cdot10^{-7}$ in either direction. Include the quantization error within the angular budget.
3. Obtain the early turn by inverting equation (4) of [Record](Record/README.md) with the stated clipping rule and taking the unknown wave term as zero in the point estimate. Apply the four published ratio intervals unchanged. Require the report to be available only at the common future vertex on tick 18.
4. Return every invalid or incorrect result with the complete input, changed word, numerical precision and first failing step. One certified failure within the assumptions defeats the corresponding universal claim. Report out-of-budget trials separately, including unsuccessful meter outcomes.

## 2. Try controls with different expected failures

- **Freeze the area.** Run the same static wave with a compensated write and with no write. The record's contribution to the contrast must disappear at every stored fraction. The original wave's contribution can remain.
- **Remove one carrier.** Keep the changed clock and a nonzero stored fraction. The two local paths must now disagree by the missing cost. A decoder should reject the preparation.
- **Change the expansion history.** Compare one fourfold increase with two doublings, including a static step for the shorter schedule. The net bounded change agrees. The product that sets the quadratic coefficient takes the distinct values $25/16$ and $81/64$. Compare the record contribution after subtracting a no-write reference in each history.
- **Relax the assumptions.** Test the nonlinear costs in [Diamond](Diamond/README.md) first against path equality alone, then against all three currents. An admissible nonconstant radial weight passing both throughout a neighbourhood would challenge the selection theorem.

## 3. Test the physical assumptions separately

The [smooth comparison](Bridge/README.md) predicts that the absolute record signal shrinks with mesh spacing. Measure the errors in the raw log-scale difference before dividing by the step. Test an apparatus with a fixed noise floor and include the cost of improving it. Keep the calibration and the failure rule fixed while comparing models. A collapse of discrimination under fixed precision would delimit the usable range.

A laboratory analogue could test whether the compensated transfer and the predicted readout can be engineered. Establish independently that the measured scale responds to the clock and moving carriers as in equation (1). Programming that equation into the readout would make the test circular. To make a claim about gravity in nature, identify actual sources, rulers and clocks, derive the observable in physical units, and compare against a specified competing source model on withheld observations. This edition has no such data.
