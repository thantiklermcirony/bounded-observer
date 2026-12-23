# Independent test protocol

[Guide](README.md) · [Timing comparison](Limit/README.md) · [Two quantum meters](Limit/Two.md) · [Checks](Checks.md)

These proposals separate a mathematical replication, a physical analogue and a test of the broader hypothesis. No experimental outcome is claimed.

## 1. A numerical challenge

Implement the two-field lattice independently, using the full 64-site update and retaining all angular momenta. Reserve one process for preparing a one-sided signal from site 16. Give the analyst the clock definition, zero-angle reference and units, withhold $q,v,\alpha,\kappa$, and deliver only the two turns at sites 8 and 0 at ticks 8 and 16 respectively. The settings are $`q\in\{1,0,-1,-2\}`$, $5.94\le v\le6.06$, $0.7\le\alpha\le1.3$, $0\le\kappa\le5$ and $z=1$. Use the same timing rule throughout the run.

Freeze the [four finite intervals](Limit/README.md) before running the challenge. Include boundary values, an interior sample, both signs of the allowed independent reading errors, and the matched pair from the [display](Demo/index.html). Choose enough precision to make computational error negligible or reserve part of the measurement allowance for it. Report all invalid or wrong labels. A verified out-of-band ratio under the hypotheses refutes the corresponding bound. To check the matched pair, use the unrounded nested root search. The six printed parameter decimals are illustrative.

The [full-ring implementation](Limit/ring_check.py) also included here checks the matched pair, the corners and 4,000 seeded interior examples with both extreme error directions. [The results](Limit/ring_results.txt) are an internal cross-check by a different calculation. External replication remains open.

As a control, change sites outside the initial past without changing its marginal data or the evolution rules. The joint distribution of the two records must be unchanged. Separately inject a second signal or an uncalibrated angular gain. The guarantee no longer applies. Record how much contamination changes a decision. Early data and failures should be retained.

## 2. A possible physical analogue

A programmable chain implementing two conjugate coordinates per site could test the transfer equation. First calibrate the force law, angular gain, travel time, dispersion and the disturbance from both sensors in independent runs. Specify an error model for any imperfect actions. Repeat the comparison without adjusting the decision intervals to fit the answers. A failure would challenge the instrument or the effective transfer model. A chain programmed with a selected geometry cannot independently establish that nature selected that geometry. The enormous quantum construction here is an existence argument, not a laboratory proposal.

## 3. A test that reaches beyond the engineered family

An independent physical realization would need independently identified field variables, a measured constitutive law, calibrated velocities and separated records of the same disturbance. Reconstruct the angular scale on one part of the path. Use the inferred scale to predict new ratios at withheld distances, with a common normalization. Compare against flat, spherical, variable-curvature and alternative propagation laws using the same nuisance-parameter allowances. Decide in advance which errors would invalidate the measurements and which would reject the law. This programme has yet to identify a natural system that independently satisfies those premises.

Even success on that experiment would establish a relation in that physical sector. A universal claim requires the selected dynamics to explain why the sector, observers and calibration devices coexist, and survive comparisons in other sectors.
