[All studies](../../ORDER.md) · [Original source](../../collection/Flow/Preparation.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What did the motionless start really exclude?

[Guide](README.md) · [Original test](../Departure/Sky.md) · [Initial constraints](Counterflow.md) · [Results](../../collection/Flow/summary.txt) · [Frequency limits](Interpolate.md) · [Next measurement](Shape.md)

The preceding calculation excluded a particular *combination* of assumptions at $Y=10600$. Every component had to start at rest with an isotropic distribution in one common entropy and number pattern. We can keep the rest condition and remove the common loading. Then the obstruction no longer applies. **A requirement for initial motion does not follow from those microwave summaries.**

We test initial conditions in a specified linear system. The expansion, early photon opacity, baryons, pressureless matter approximation, freely streaming massless species, primordial reference power and gravitating reference coordinates are inherited from [Evolution](../Departure/Evolution.md). Relative number and velocity modes are familiar in cosmology, including [the compensated neutrino velocity mode of Bucher, Moodley and Turok](https://arxiv.org/abs/astro-ph/9904231). Our trial states are imposed on a finite slice with input functions of frequency. They are not asserted to extend as regular early modes to arbitrarily high redshift.

## 1. Give the fields independent initial data

Write $p$ for the photon and baryon plasma, $c$ for cold material and $n$ for the massless free species. Use
$$
 W_p=3BY+4GY^2,\quad W_c=3C_cY,\quad W_n=4NY^2,\quad J=W_p+W_c+W_n.
$$
For the three species use the weights $W_i$ to define mean scalar loading $z$ and mean velocity $v$. The input vector is
$$
 Z=(z,v_p,v_c,v,e_p,e_c,q_2).
$$
The velocities are $V_i=v+v_i$, the individual loadings are $\zeta_i=z+e_i$. The last component is an independent neutrino quadrupole. Set $v_n=-(W_pv_p+W_cv_c)/W_n$ and likewise for $e_n$. Thus all relative changes cancel from the weighted means. With the reference fields initially at rest, the spatial potential and ordinary fields satisfy
$$
 P=-\frac{3J(z+H_c v/b)}{2b^2+3J},\qquad
 \delta_b=3(P+\zeta_p),\quad \delta_c=3(P+\zeta_c),\qquad
 g_0=P+\zeta_p,\quad \nu_0=P+\zeta_n .
$$
The dipoles are $V_p/\sqrt3,V_n/\sqrt3$. All other moments are initially zero unless retaining higher neutrino moments from an earlier integration. The common velocity is allowed to perturb the expansion. Compensated velocities preserve its uniformity on the starting slice. [Counterflow](Counterflow.md) gives an exact finite completion for the pressureless and radiation inputs and explains the separate issues with an oscillating field. [PhaseFlux](PhaseFlux.md) constructs resolved scalar momentum without requiring a monotone velocity between the nodes. Its subsequent evolution is open.

For a given degree the seven inputs multiply the **same** random scalar. They are amplitudes per unit of that scalar, with common power from [the previous calculation](../Departure/Test.md). Velocities of magnitude one here are transfer coefficients. These formulas do not assign a material species unit physical speed. [The implementation](../../collection/Flow/basis.py) solves once per column and forms all signed products. For example a temperature response is $T=\sum_i T_i Z_i$. Its power contains the cross terms $2T_iT_j Z_iZ_j$. Incoherent addition of independently squared columns would answer a different question.

## 2. A deliberately difficult prediction check

First, fit only the 90 **conventional unlensed control** band powers covering orders 90–989, standardized using the [Planck R3 quoted uncertainties](../Departure/Checks.md). No measured central values enter these fits. The background and primordial power were previously calibrated using conventional cosmology. The public data and conventional theory are not independent. The fits and choice of families are exploratory.

With $x=b/H_c(Y)$, $r=x^2/(1+x^2/9)$, use three coefficients per selected column. Add

```math
 (a_0+a_1 r/4+a_2 r^2/16)
 \begin{cases}
 \sqrt r & \text{velocity column},\\
 r & \text{density column}
 \end{cases}
```

to the baseline $(1,0,\dots,0)$. Minimize the sum of standardized squared residuals plus $0.01^2\sum a_i^2$ with local least squares from zero. [These coefficients](../../collection/Flow/parameters.txt) were fixed before evaluating the finer-scale comparison. The same formulas and parameters were applied to the next 99 band powers over orders 990–1979. These are new evaluation bands, not a blinded experimental sample. The numbers below are maximum absolute deviations from the conventional **theory** in units of public errors, not detection significances.

| Family | Columns allowed to change | First 90 | Next 99 |
|---|---|---:|---:|
| Rest | none | 54.31 | 36.67 |
| Power | 0 | 9.58 | 27.64 |
| Relative | 0, 1, 2 | 1.69 | 62.17 |
| Bulk | 0, 3 | 1.26 | 54.11 |
| Split | 0, 4, 5 | 0.35 | 28.90 |
| Fixed mean loading | 1, 2, 4, 5 | 0.17 | 27.06 |
| Mixed | 0, 1, 2, 4, 5 | 0.19 | 35.17 |

The finer signals break the apparent agreement in every case. [The predictions](../../collection/Flow/detail.txt) include TT, TE and EE in square microkelvin. The first fit used the previous control calculated with a shorter multipole range. The [extended control](../../collection/Flow/control.txt) recomputes the conventional prediction through order 1979. The small changes to the control are included in the reported comparisons.

## 3. How much of an earlier history can a small record hold?

Instead of adjusting fields against sky targets, evolve the given common zero-motion start from $Y=10^6$ to $10600$ at **six frequencies**. [History](History.md) shows how to interpolate the scalar fields by sums of $\cos(bd)-1$ and the velocities by sums of $\sin(bd)$. [The extended calculation](../../collection/Flow/transport.py) uses the same frequencies and distances for higher neutrino moments, treating odd orders with sine and even orders with cosine offsets. The interpolation includes a constant one in the common loading. It stores six real weights per retained transfer component. It does not encode the random realization of the sky in six numbers.

At the later time, reconstruct the monopoles and dipoles and keep successively more of the angular distribution of the free radiation. Discard initial photon polarization, slip, higher photon moments and marker motion. Re-evolve all the coupled fields to recombination. We compare with the actual earlier run on the same frequency range, ending at $b=40$.

| Highest initial free-radiation order retained | Largest deviation in the 99 finer bands from the earlier run |
|---|---:|
| 2 | 1.705 |
| 3 | 0.962 |
| 4 | 0.283 |
| 6 | 0.094 |
| 10 | 0.01182 |

In the independent longer emission calculation the maximum through all 189 bands at order ten is 0.01281. The angular order here specifies the **initial** moments. The subsequent hierarchy is longer. The comparison is numerical, finite and on the tested background. An interpolation trained from a known earlier solution does not derive that solution's initial conditions.

## 4. Can the motionless explanation recover?

Yes, by allowing different material proportions that depend on wavelength. After inspecting the comparison above, change the basis of functions. Use distances $j\chi/m$ for $j=1,\dots,m$, with $\chi=0.2725616183$ rulers, the radiation-and-matter approximation to the conformal interval from $10^6$ to $10600$. Use cosine offsets for changes in loadings and sines for velocities. This also lets us quantify how much signed weight is needed for short ranges. The range is chosen. We have not shown that a physical history builds the required field.

Fit all 189 conventional primary band powers. Add to the same loss the squared errors in the eight signed late velocity transfer amplitudes divided by the positive amplitude of the [external case 1 control](../../collection/Imprint/plasma.txt), each with weight $50^2$. The same common scalar spectrum is used. Initial fits used $0.4\le b\le40$. The [second fit](../../collection/Flow/longer.py) extends the primary integration to 80 and raises the coefficient penalty from $0.01^2$ to $0.2^2$. It retains four or six distances for the three density channels. These are **refits**, with no withheld primary bands remaining. They use external velocity targets. Actual BOSS measurements and PR4 lensing powers are separate comparisons.

| Name | Columns | Distances | Primary cutoff | Sum of absolute fit coefficients | Worst primary difference |
|---|---|---:|---:|---:|---:|
| Rest4 | 0,4,5 | 4 | 40 | 117.63 | 0.486 |
| Move4 | 0,1,2 | 4 | 40 | 59.87 | 2.517 |
| Joint3 | 0,1,2,4,5 | 3 | 40 | 23.96 | 0.343 |
| Cos4 | 0,4,5 | 4 | 80 | 31.86 | 0.657 |
| Cos6 | 0,4,5 | 6 | 80 | 31.27 | 0.549 |

The worst differences use each recipe's fitted bandlimit. The [direct audit](../../collection/Flow/audit.txt) restarts Rest4, Move4 and Joint3 as prepared combinations instead of adding basis responses, changes the angular truncation, time integration and frequency quadrature, and extends the calculation to $b=80$. Rest4 then changes from 0.495 to 2.541 in the direct run. Joint3 stays near 0.174 in that run. Its worst value in the main calculation includes the small-order temperature band most sensitive to the emission window. [The lensing test](Lensing.md) independently shows why ignoring extra short wavelengths can matter.

The [summary](../../collection/Flow/summary.txt) also compares all bands against measured central values after adding the same conventional lensed-minus-unlensed correction to each primary prediction. The Euclidean length of the vector of 189 residuals divided by their individual errors is 14.62 for the early history, 14.98 for Cos4 and 14.61 for Joint3. This diagnostic does not account for covariance or include the correct model-dependent nonlinear lensing. It should not be used for model rankings or a probability of truth.

The [two-cap analysis](Bias.md) explains the nuisance choices. With a common Gaussian displacement of width $`2\,h^{-1}`$ Mpc, and two tracer-bias coefficients fitted for each preparation in the north and applied in the south, Cos4 scores 33.41 and 28.11 against a chosen ceiling of 36. There is no joint likelihood or independent review here.

**Conclusion.** Early dynamical evolution gives a compact sufficient explanation in this example. Adjusting a later state can imitate a large set of its observables. The [three-scale forecast](Shape.md) is designed to break the remaining agreement. A derivative of the inferred power spectrum with respect to its measured scale gives different information from another overall normalization.
