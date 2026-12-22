[All studies](../../ORDER.md) · [Original source](../../collection/Departure/Sky.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can one spectrum explain three observations?

[Guide](README.md) · [Evolution](Evolution.md) · [Results](../../collection/Departure/certificate.txt) · [Separate fits](../../collection/Departure/trade.txt) · [Weights](../../collection/Departure/weights.txt) · [Lean](../../collection/Departure/Departure.lean)

A late, motionless start gives the wrong sky for the conventional initial power spectrum. That alone could mean the initial power was wrong. So give the initial power at **each** wavelength its own free, nonnegative value. The test that survives is a relation between measurements.

For the specified linear transfer model at $Y=10600$ with the frequency support below, the measured central values are on the wrong side of a linear inequality. The sign persists for the standard unlensed target. At $Y=21200$ the obstruction disappears in the sampled problem. This is a constraint on a preparation of the model. It is neither a determination of the epoch of origin nor a test of all possible bounded observers.

## 1. The measurements

Temperature power (TT), temperature coupled to E polarization (TE), and E polarization power (EE) are three views of the same primordial disturbances. TE can have either sign. All three must share the same input power in a single statistically isotropic scalar mode family. A change in power cannot rotate the two-component response $(T,E)$ at a given degree and angular order. Projection mixes many degrees, so a sign comparison at a single degree would be insufficient.

We use [Planck's public 2018 release at IRSA](https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/) with the [published analysis](https://arxiv.org/abs/1907.12875). Local originals are [TT](../../collection/Departure/sky_TT.txt), [TE](../../collection/Departure/sky_TE.txt) and [EE](../../collection/Departure/sky_EE.txt). For each channel take the 30 consecutive bins of width 30 covering integer angular orders 90 through 989. Use the central value and the quoted lower error, equal here to the upper error, in square microkelvin. Weight model $D_l$ by $l(l+1)$ within bins. This reproduces the stated centres within $10^{-5}$. It is a working bin approximation. It does not reconstruct Planck's likelihood.

For orientation, in the bin $810\le l<840$ the temperature power is $2521.91\pm20.52$. The TE and EE values are $-46.24\pm2.27$ and $12.68\pm0.59$. With the supplied power the late-start calculation gives $1504.06,-16.87,6.87$. The earliest calculation gives $2572.13,-48.05,12.09$. The conventional **unlensed** control gives $2572.98,-48.32,12.10$. Comparing the primary sky to the lensed data directly has known limitations.

## 2. What counts as the same input

Let $\Delta^X_{ln}$ be the line of sight transfer for a unit $\zeta_L$ in [Evolution](Evolution.md) and [Projection](Projection.md). Assign a statistically isotropic variance $P_n$ summed over the degeneracy at degree $n$, in a harmonic normalization with unit spatial mean square. The scalar chain has total directional norm one for a propagated unit monopole. The power at order $l$ has the factor $2l+1$ divided out of each product of two orthonormal chain entries. Hence the conventional angular spectrum is

```math
 D_l^{XY} = 2l(l+1)T_0^2\sum_n P_n\,\Delta^X_{ln}\Delta^Y_{ln},\qquad T_0=2.72548\cdot10^6\ {\rm \mu K}.
```

This follows by equating the angular variance contribution $(2l+1)C_l/(4\pi)$ to the corresponding response norm times the input variance. We choose the benchmark

```math
 P_n=\frac{10^{-10}e^{3.044}}{n+1}
 \left(\frac{\sqrt{w n(n+2)}}{0.05\,d}\right)^{0.9649-1}.
```

The power per logarithmic interval is supplied using the high-degree convention $\Delta\log(n+1)\simeq1/(n+1)$. It uses the same normalization and tilt as the [galaxy calculation](Test.md). In the free-power test every positive normalization factor can be absorbed into $P_n$. The sign test therefore does not require this tilt, amplitude or quadrature convention.

The [main table](../../collection/Departure/horizon.txt) samples every 64th degree and multiplies the summand by 64. The [unlensed and lensed comparison](../../collection/Departure/standard.txt) uses [CAMB](../../collection/Departure/standard.py) with its own initial conditions and perturbations. It supplies a control with the same external plasma parameters, fitted angular scale and conventional fluctuation amplitude. It cannot count as independent evidence for them.

## 3. The obstruction

Stack the 90 binned observables in channel order. Divide entry $j$ by its quoted error $s_j$ to give the dimensionless measurement $y_j$. Let $a_{nj}$ be the corresponding vector from one degree alone in the same units, including any convenient positive normalization. Predicted means are
$$
 \hat y_j=\sum_n p_n a_{nj},\qquad p_n\ge0.
$$
Let $h$ be the [published integer weights](../../collection/Departure/weights.txt) divided by the sum of their absolute values, 999,999,999. Define $J(v)=\sum_j h_jv_j$. For each degree let $d_n$ be the sum of its 60 standardized TT and EE entries. These are positive sums on the tested range. The numerical quantity to check is
$$
 q_n=J(a_n/d_n) .
$$
If all $q_n\le0$, then $J(\hat y)\le0$ for **every** allowed power spectrum. Moreover
$$
 \max_j|y_j-\hat y_j|\ \ge\ J(y)-J(\hat y)\ \ge\ J(y).
$$
The first inequality uses $\sum |h_j|=1$. The input can be arbitrarily jagged or concentrated on a single degree. The result also survives any independent change to each normalized response vector whose maximum absolute coordinate change is smaller than that vector's negative margin. [Lean](../../collection/Departure/Departure.lean) verifies the finite sum, stability and error-box argument in spectral_dual, stable_column and one_history. It assumes the signs and measured bound. It does not verify the Boltzmann integration.

[The calculation](../../collection/Departure/certificate.py) gives the following numbers.

| Target or check | Value |
|---|---:|
| Planck central values, evaluated from decimal inputs as rational numbers | +2.137852 |
| Conventional unlensed control | +2.678529 |
| Conventional lensed control | +2.181831 |
| Planck plus the conventional unlensed minus lensed difference | +2.634550 |
| Motionless start at 10,600 with supplied spectrum | −1.485490 |
| Motionless start at 1,000,000 with supplied spectrum | +2.625660 |

Thus for the computed late-start responses the worst residual must exceed **2.137 quoted errors** even if one can choose each degree's power separately. An omitted additive component would have to contribute more than 1.137 to this statistic to bring every entry within one quoted error. This is a deterministic statement about central values and a chosen tolerance. It is **not** a 2.137-sigma rejection. The inputs are correlated, noisy estimates. The theoretical cone concerns ensemble means. The lensing shift shown here is a diagnostic with a fixed conventional template. In a changed model the lensing power would have to be recomputed.

### Why the numerical checks matter

* A first separator designed with a coarse degree spacing and a nominal safety margin of $5\cdot10^{-5}$ failed at 20 of 15,653 more finely sampled degrees. One positive response suffices to invalidate that argument. That separator was discarded.
* [The revised design](../../collection/Departure/design.py) uses the conventional unlensed control as the objective, the quoted error scales for standardization and a grid spaced by eight degrees. It maximizes $h\cdot y_{\rm control}$ with $`\|h\|_1\le1`$ and negative normalized constraints, adding troublesome degrees in stages. It was developed after inspecting the comparisons. This is exploratory, without a blind statistical calibration.
* For $0.4\le b\le40$ all **125,227** allowed integers $1264\le n\le126490$ were projected using the interpolated source. The largest normalized response is $-3.865488\cdot10^{-5}$ at $n=39048$. The inputs to the final dot products are rounded on a $10^{-9}$ mesh and multiplied as signed integers with an explicit overflow bound. The induced score error is at most $5\cdot10^{-10}$ apart from prior floating point errors. [Block maxima](../../collection/Departure/certificate.txt) cover the full range.
* The longer calculation at 4,407 sample points through $b=45$ gives a maximum $-3.929780\cdot10^{-5}$. Temperature bands move by at most 0.226 quoted errors, TE and EE by less than 0.026 in the two endpoint histories. A separate attempt with order 42 was stopped after prolonged execution. It provided no result.
* [Direct re-solves](../../collection/Departure/spot.py) skip frequency interpolation at [92 local maxima](../../collection/Departure/peaks.txt) above $-10^{-4}$ and both endpoints, using order 38, relative tolerance $4\cdot10^{-8}$ and the longer emission window. The [largest response](../../collection/Departure/spot.txt) is $-3.607881\cdot10^{-5}$ at $n=29560$. Numerical convergence tests reduce concern about interpolation. They do not certify uniform errors in the underlying differential equations.

## 4. A control that can escape

For a constructive comparison, take the 1,957 sampled degrees of the primary table. At each sampled degree allow a multiplier between zero and ten on its nominal contribution. Minimize the largest absolute residual in quoted errors. [Trade](../../collection/Departure/trade.py) evaluates the returned nonnegative spectra explicitly.

| Channels required to use one spectrum | $Y=10600$ | $Y=21200$ |
|---|---:|---:|
| TT alone | <0.00001 | <0.00001 |
| TE alone | <0.00001 | <0.00001 |
| EE alone | <0.00001 | <0.00001 |
| TT and TE | 0.5931 | <0.00001 |
| TT and EE | 1.4653 | <0.00001 |
| TE and EE | 2.3457 | 0.0775 |
| TT, TE and EE | **3.2267** | **0.5586** |

Numbers are numerical optimization results with the stated cap. The minimax value for the first column's last row is distinct from the rigorous conditional lower bound of 2.137 applying to the larger, uncapped computed set. In the second history one set of powers even reproduces the 90 unlensed control values to numerical precision. Selecting those powers from the data does not explain them. These free fits do not reapply the galaxy constraints and give no shared-spectrum success claim for the galaxies.

## 5. The test with fixed power

For all 90 coordinates define $D(a,b)=\sqrt{\sum_j((a_j-b_j)/s_j)^2}$ on unstandardized band powers. It is a descriptive distance, without cross-covariance. The [full comparison](../../collection/Departure/certificate.txt) also gives a best overall rescaling and the distance after it. At $Y=10600$ the best multiplier is 1.519 and still leaves distance 90.5. At $Y=10^6$ the distance to the conventional unlensed control is 0.617, with maximum discrepancy 0.360 quoted errors. The distance to the public lensed central values is 15.34 in the latter case, falling to 10.28 using the conventional shift. The corresponding linear velocity power differs from the control by at most 0.113% on the eight survey nodes. That agreement is expected as the motionless start approaches the growing solution under the assumed physics.

## 6. Boundaries of this conclusion

* Only a common isotropic scalar loading, vanishing starting velocities and directional stresses, the stated thermal history and the specified initial geometry are tested. Extra independently populated entropy or velocity modes change the response set. Modes outside the tested band could evade it. The same applies to statistical anisotropy or a different background.
* This comparison omits late sources into the beam, nonlinear evolution and model-dependent gravitational lensing. It uses public binned spectra with quoted errors and a fitted acoustic scale. A physical rejection needs a calibrated analysis using the correct windows, full covariance, foregrounds, calibration uncertainties and nuisance parameters.
* A positive result for a conventional control cannot identify the underlying geometry. The proposed material coordinates, relativity, particle species, interaction rates and initial spectrum still require independent justification. The calculation isolates a dependence on **preparation time and motion**. It does not measure a universal error of Euclidean geometry.

The next physical test is to allow independent initial velocities **within** a fixed gravitational and thermal model, propagate their cross-correlations and test whether the minimum additional contribution to $J$ survives late propagation and lensing. This gives an explicit target for a mechanism that prepares the initial record.
