# Parallel check on a falling row

[Guide](README.md) · [Scope](Checks.md)

This separate calculation applies the R274 inverse to simulated optical records from a collaborator's prescribed spherical model. The mass falls from 6 to 4 over advanced times 40 to 80. At each integer proper time from 0 through 85, compare two signed optical correlations for fixed label pairs centered at 85, with label separations 1 and 2. The sensor width is 0.06. Starting radius, time rate and initial expansion are independently calibrated. The field uses one spatial dimension. Its covariance is simulated without shot noise.

An earlier initialization placed some outer labels after the mass had started changing while still using mass 6. The corrected geometry starts at proper time −60, before the transition for every label. The optical state starts at zero on that corrected slice. The following results replace the earlier values.

| Grid step | Point at 75, gap 2 | Tapered mean at 75, gap 2 | Tapered mean at 85, gap 1 | Tapered mean at 85, gap 2 |
|---|---:|---:|---:|---:|
| 1/12 | 3.6939 | 4.0455 | 3.8822 | 4.2319 |
| 1/16 | 4.6723 | 4.0133 | 3.8855 | 4.2265 |
| Target | 4.0000 | 4.0003 | 4.0000 | 4.0000 |

**Small spacing errors do not ensure a reliable point estimate.** The maximum fractional error in the inferred separations on either grid was below 0.96%. The four-tick tapered means varied less across grids, but at time 85 the wider pair remained about 5.7% high. The estimates have finite-separation and sensor biases. Simulated positions help place the sensors. The effect of the prescription for the frozen inner region has yet to be bounded.

The separate private optical supplement regenerated all 344 records after fresh extraction, with zero numerical difference on the reference machine. The collaborator's source files and the optical records are excluded from the main archive. The seven-setting experiment uses different mathematical inputs. These simulations do not show that the falling web implements that experiment.
