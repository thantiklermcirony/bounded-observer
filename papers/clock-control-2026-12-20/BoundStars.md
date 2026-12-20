# Does the energy that holds a star together fall with the star?

[Mass ratios](Drift.md) · [Two alloys](Measured.md) · [Calculation and timing audit](BoundStars.py) · [Replayed numbers](BoundStars.txt)

**The question.** Two bodies can have identical microscopic laws and very different amounts of gravitational binding. Does a common calibration for elementary particles survive when they assemble into stars? A pulsar and a nearby white dwarf both fall toward a more distant white dwarf in the triple system PSR J0337+1715. The pulsar supplies an exceptionally regular sequence of radio pulses. Its orbit makes a small differential acceleration visible in the pulse arrival times.

**Result.** In the model below, this measurement constrains a particular derivative of a *ratio of whole-body masses*. At an assumed difference of 0.10 in the binding sensitivities, the two reported timing models give limits of $2.29\times10^{-5}$ and $1.46\times10^{-5}$ on the corresponding response of a dimensionless gravitational coupling. The assumption about the interiors matters. We also reproduce the frequency and approximate size of the timing response from two circular orbits and check it against 27,110 rows of archived timing-model derivatives. Those rows tell us how a violation would appear. They do not establish a violation.

## 1. From the load on a clock to the pull on a star

**[P] In a reciprocal long-range scalar model the fractional free-fall difference equals a directional logarithmic mass-ratio derivative.** The physically relevant derivative includes the direction in which the external source drives the fields. Use the slowly moving point-body action $`-c^2\int M_A(\varphi)\,d\tau_*`$, with a common metric and a dimensionless scalar. The effective mass includes the body's internal equilibrium at fixed conserved particle numbers and other fixed labels. Assume adiabatic response on a smooth branch, negligible tides for this term and no separate long-range body forces. Let $\alpha_A=\partial_\varphi\log M_A$. In the weak external field use $`d\tau_*/dt=1+U_*-v^2/(2c^2)`$ to leading order. The dimensionless potential $`U_*`$ of a positive mass is negative. Expand in the external potential and scalar perturbation, retaining the usual kinetic term. Variation gives

```math
 {\bf a}_A=-c^2(\nabla U_*+\alpha_A\nabla\varphi).
```

Supply the independent source rule $`\delta\varphi=\alpha_O U_*`$ for source O. It uses the same charge to generate and respond to a massless unscreened field. The exchange coefficient between A and O is then symmetric, $`G_{AO}=G_*(1+\alpha_A\alpha_O)`$. This is a model of reciprocity. Neither the worldline action nor the universal speed of a perturbation fixes the field equation by itself.

Let both white dwarfs and all weak partners in the timing model have charge $a$. Write P for the pulsar, I for its inner companion and $`z=(1+a^2)U_*`$ for the potential calibrated with weak bodies. Comparing the coefficients of the same external field, after accounting for the ordinary spatial gradient across the binary, gives

$$
 \boxed{\Delta=\frac{G_{PO}}{G_{IO}}-1
 =\frac{a(\alpha_P-a)}{1+a^2}
 =\frac{d}{dz}\log\frac{M_P}{M_I}.} \tag{1}
$$

The last equality follows from $d\varphi/dz=a/(1+a^2)$. A common change of mass unit cancels. The load here is a way to label the scalar variation along this source's field. No locally observable absolute metric potential in general relativity is assumed. The parameter uses the weak-pair coefficient as the denominator. Compare [Archibald et al., Methods](https://arxiv.org/pdf/1807.02059#page=21) for the scalar charge product and [Voisin et al., section 3.3](https://arxiv.org/pdf/2411.10066#page=6) for the fitted pair convention. Transferring a timing limit to (1) assumes the remaining timing effects of the model, including propagation, spin and post-Newtonian terms, are negligible within the errors or already represented in the fit.

## 2. The cost of making a composite observer

Measure mass in units of a weak reference $m_0$ and let $g=G_{\rm int}m_0^2/(\hbar c)$ describe internal gravitational strength. Use fixed dimensionless structural coordinates $x$, for example a radius in units of $\hbar/(m_0 c)$. Suppose all nongravitational dimensionless parameters are constant. Let

```math
 M_A/m_0=H_A(x_A(g),g),\qquad \partial_x H_A(x_A(g),g)=0,\qquad
 s_A=\frac{g\,\partial_g H_A}{H_A}.
```

**[P]** On a differentiable stationary branch, the implicit derivative of the internal structure drops out because its coefficient is zero. Thus

```math
 \Delta=(s_P-s_I)\,\eta,\qquad \eta=d\log g/dz . \tag{2}
```

This is a condition for the [mass calibration](Drift.md) to extend to a body with self-gravity. Even fixed constituent mass ratios leave the dimensionless strength $g$ open. Conversely, for an unequal pair of sensitivities, requiring the composite ratio to be fixed under this load forces $g$ to be stationary, provided it is the only varying input. With several inputs the result is a row of sensitivities applied to their derivatives. Any direction in the common null space of all the measured rows escapes.

For $H_A=B_A(x)+gW_A(x)$ with $W_A<0$, $s_A$ is the signed fraction of the energy in the gravitational term. This need not equal the net change in mass from assembly. For example take $H=21/4+1/x^2-g/x$ at $g=1$. The stable radius is two. The mass is five and the gravitational term is $-1/2$. Hence $s=-1/10$, while the fractional change relative to the unbound energy, with the final mass in the denominator, is $-1/20$. The calculation checks 54 equilibrium examples. This illustrative energy is not an equation of state for a neutron star. Real strong-field sensitivities require a specified gravity and stellar model. In particular a weak-field parametrization need not extend linearly to the pulsar.

**Published limits.** The analysis of [Voisin et al., equations 7 and 8](https://arxiv.org/pdf/2411.10066#page=9) reports two 95% bounds for the same observations. We use their separately reported bounds on the absolute value.

| Treatment of long-term timing structure | Reported upper bound on $\lvert\Delta\rvert$ | Conditional upper bound on $\lvert\eta\rvert$ for $\lvert s_P-s_I\rvert=0.10$ |
|---|---:|---:|
| PL3, a red-noise model | $2.29\times10^{-6}$ | $2.29\times10^{-5}$ |
| Planet hypothesis | $1.46\times10^{-6}$ | $1.46\times10^{-5}$ |

These are alternative fits. Do not combine them as independent tests. The planet is a hypothesis. The 0.10 scale follows the rough binding comparison in [Archibald et al.](https://arxiv.org/pdf/1807.02059#page=21). The last column treats that sensitivity difference as known exactly for illustration. A defensible upper bound with uncertain interiors needs a lower bound on $|s_P-s_I|$ and a budget for omitted effects. The symbol $\eta$ in (2) is the derivative defined here. It need not agree with the weak-field Nordtvedt parameter.

## 3. Which part of the radio timing record can see the difference?

**[P] Circular approximation.** Let $n,N$ denote the inner and outer angular frequencies, $`0<N<n`$. Take coplanar circular motion and only the uniform anomalous outer acceleration. Write $w=n-N$. In axes rotating with the inner orbit take $x$ radially out and $y$ in the direction of motion. Let the initial relative longitude vanish. The anomalous force per unit mass has amplitude $F=\Delta N^2 a_b$ where $a_b$ is the orbital radius of the inner center of mass about the triple center. Linearizing the inverse-square inner orbit gives

$$
 \ddot x-2n\dot y-3n^2x=F\cos wt,\qquad
 \ddot y+2n\dot x=-F\sin wt .
$$

Indeed the radial derivative of the inner inverse-square acceleration is $2n^2$ and the tangential derivative is $-n^2$. The centrifugal term adds $n^2$ in both directions. Taking the forced solution $x=A\cos wt,\ y=B\sin wt$ gives

$$
 A=\frac{(1+2n/w)F}{n^2-w^2},\qquad
 B=\frac{F-2nwA}{w^2},\qquad
 \frac{A+B}{2}=-\frac{3n^2F}{2w^2(n^2-w^2)} .
$$

In fixed coordinates $e^{int}(x+iy)$ contains frequencies $N$ and $2n-N$. The first can be absorbed in the outer circular motion. The second carries the last coefficient above. This frequency is known from [Archibald et al., Methods](https://arxiv.org/pdf/1807.02059#page=16). Multiply by the pulsar's share $q/(1+q)$ of the relative orbit, where $q=M_I/M_P$, and by $\sin i/c$ for light travel time. At $r=N/n$, the absolute gain in seconds per unit $\Delta$ is

$$
 {\cal G}=\frac{3r^2}{2(1-r)^2[1-(1-r)^2]}
 \frac{q}{1+q}\frac{a_b\sin i}{c}.
$$

Using [Table E.2](https://arxiv.org/pdf/1807.02059#page=19) with periods 1.6293932 and 327.25685 days, $q=0.137405$ and projected radius 74.672629 light seconds gives **1.224395104 cycles per day and 34.109 ns per part per million**. This ignores eccentricity, precession, ordinary three-body tides and relativistic corrections. The authors describe a response of about 30 ns. Their orbit integration and timing fit are more complete.

**A replay with the archived model.** The [Archibald et al. archive](https://doi.org/10.5281/zenodo.1241122) supplies approximate dates, residuals, uncertainties and fitted derivatives. We used all 27,110 rows of the primary residual CSV. Its dates lack precision for a new timing fit. We use the dates for the trigonometric columns and to split the record chronologically. This tests an existing model response. The later fit with the planet hypothesis is a separate analysis. The derivative describes sensitivity, even in the absence of a violation.

1. Divide the phase derivatives by the phase uncertainty in each row. Use the 39 columns other than the one called delta to define the nuisance space. Normalize nonzero columns before computing the singular value decomposition. Keep singular values above $10^{-10}$ of the largest. Let $P$ project orthogonally off the retained columns.
2. Form $y$ by applying $P$ to the weighted delta derivative times $10^3/365.953363080$ to convert phase per unit to nanoseconds per part per million. The denominator is spin frequency in Hz. For each integer $j$ from −3 to 3 form the cosine and sine of $2\pi[2(t-T_I)/P_I+j(t-T_O)/P_O]$, with days and ascending-node dates from Table E.2. Apply the same row weights and $P$ to both columns to get $B_j$.
3. Fit $y$ on the two columns, using the saved $G=B_j^tB_j/(y^ty)$ and $h=B_j^t y/(y^ty)$. The fitted coefficients are $b=G^{-1}h$. For any proposed coefficients the fraction of squared signature explained is $2h^tb-b^tGb$. Projection of both signal and template matters. Fitting an unprojected wave to the projected derivative gives only 24.52 ns per part per million in the full sample.

| Sample | Retained nuisance columns | Amplitude in ns per part per million at $j=-1$ | Fraction explained |
|---|---:|---:|---:|
| Full | 39 | 34.398 | 0.848 |
| First half by date | 35 | 36.219 | 0.935 |
| Second half by date | 37 | 34.616 | 0.645 |

The six other individual frequencies explain at most 0.133 in the full sample. The large fitted coefficient at $j=0$ in [the output](BoundStars.txt) multiplies a nearly removed template and explains only 0.027. Transferring the two coefficients from early to late gives 0.625, and late to early gives 0.897, with nuisance projection done separately. The halves share the original full timing model. The difference in fit quality is a warning against claiming exact waveform recovery. With the chosen orientation the simple sine of coefficient $-1000{\cal G}$ and zero cosine gives 0.825 in the full sample. These comparisons are retrospective.

The weighted residual projected along this derivative corresponds to a signed displacement of about −0.062 parts per million relative to a fit that **already includes** the violation parameter, in the stored sign convention. Treating row errors as independent gives a formal scale of 0.191 parts per million. Neither number replaces the authors' estimate or systematic analysis. The [original 2018 limit](https://doi.org/10.1038/s41586-018-0265-1) was 2.6 parts per million at 95%. The newer limits in section 2 come from different data.

## 4. A blind direction and a second observation

A source with $a=0$ gives $\Delta=0$ even if $\alpha_P$ is large. With several canonically normalized scalar fields the numerator in (1) becomes the inner product of the source charge and the charge difference. Every perpendicular difference is invisible to this acceleration test. These internal field coordinates and their kinetic normalization are assumptions. They do not supply a spatial metric.

A binary also loses energy to any propagating scalar dipole. For a concrete scale take **another** binary, PSR J1738+0333. In the nearly circular, massless scalar theory [Freire et al., equation 21](https://arxiv.org/pdf/1205.1450#page=13) give the leading contribution

```math
 \dot P_b^{D}\simeq-\frac{4\pi^2}{P_b}
 \frac{G_* M_c}{c^3}\frac{q'}{1+q'}(\alpha_p-\alpha_c)^2 ,
 \qquad q'=M_p/M_c.
```

Here the mass ratio is in the opposite order to our inner ratio above. Put the weak-body charge to zero so $`G_*=G_N`$. The [2012 inputs, Table 1 and equations 6–7](https://arxiv.org/pdf/1205.1450#page=8) give period 0.35479073987 days, companion mass 0.181 solar masses, $q'=8.1$, and an excess period derivative over the general-relativistic prediction of $`2.0^{+3.7}_{-3.6}`$ femtoseconds per second. The coefficient of minus the squared charge difference is $1.0220\times10^{-9}$. A charge difference of 0.01, invisible to the triple comparison for that source choice, would give about −102 fs/s if realized in this binary.

For a scale check only, fix the masses at their central values, assign the full excess to this dipole and take the lower edge two quoted negative errors below the central excess. The resulting loss budget of 5.2 fs/s gives $|\alpha_p-\alpha_c|\le0.00226$. This is an illustrative inequality with no assigned confidence level. A physical fit needs the mass uncertainties, orbit and propagation model, other radiation, corrections and any drift in gravitational strength. Charge can vary with mass and the stellar equation of state. No transfer from one neutron star to the other is implied. Universal equal charges escape both differential tests.

**[H] A consistency test for a candidate interaction.** Compute the effective masses, their environmental derivatives, the source field and radiative coupling for the actual stars before comparing with timing. Under the stated one-parameter timing approximation a predicted magnitude above both bounds in section 2 falls outside both reported 95% regions. A model whose other timing effects matter needs its own fit. Even exact agreement would leave the common coupling, charge components outside the measured direction and the field equations underdetermined.

## 5. Reproduction and credit

Run `python -B BoundStars.py` offline. It uses the standard library and the saved projection moments. For a fresh calculation of all nine sets of moments use NumPy and run `python -B BoundStars.py path_to_csv` with [the primary residual CSV](https://zenodo.org/records/1241122/files/tuned2_aligned_pulses_1400_nosun2_primary_residuals.csv?download=1). The script verifies the SHA-256 digest, row count, ranks, residual diagnostics and the comparison with an unprojected wave. The 30.6 MB source file is external. Neither path reruns the original three-body solution.

The projection moments and associated data-derived results in this note, [the calculation](BoundStars.py) and [output](BoundStars.txt) are adaptations of A. M. Archibald, N. V. Gusinskaia, J. W. T. Hessels, A. T. Deller, D. L. Kaplan, D. R. Lorimer, R. S. Lynch, S. M. Ransom and I. H. Stairs (2018), [Zenodo 1241122, version 1](https://doi.org/10.5281/zenodo.1241122), shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). We selected and weighted the derivatives, removed nuisance directions, split the dates and computed the comparisons above. No endorsement by the original authors is implied.
