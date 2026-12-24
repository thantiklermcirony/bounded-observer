# How to read a proper clock from escaping photons

[Map](../README.md) · [Interactive spectra](../Demo/index.html) · [Internal masses](../Pair/README.md) · [Shape proof](../Shape/README.md) · [Lean](Escape.lean) · [Log](Lean-log.txt) · [Checks](check.py) · [Output](results.txt)

Two different internal calibration rules imply two widely separated **mean photon energy ratios** under the material assumptions of [Pair](../Pair/README.md). The ratio test survives recoil, arbitrary energy sharing between the photons, a missed partner and a common distribution of redshifts. It requires tags identifying the two preparations and unbiased photon sampling. No source of this kind has been identified.

## 1. Supply an exit channel

For a scalar particle at rest decaying to a scalar and a single real photon in vacuum, all momenta lie on the emission axis. The photon's helicity cannot be balanced by the scalar daughter. Equivalently the available momenta have zero contraction with a physical transverse polarization in the rest gauge. The internal label on the three-sphere supplies no spacetime angular momentum. Two photons are allowed. For a physical precedent for the channel see the [measurement in bare germanium-72 ions](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.133.022502). Its nuclear spectrum is unrelated to the proposed calibration ratios.

One possible low-energy interaction between charged-under-number but electrically neutral scalar level fields is

$$
\mathcal L_{\rm int}=(g_A\Phi_G^\dagger\Phi_A+g_B\Phi_G^\dagger\Phi_B+\mathrm{h.c.}) F_{\mu\nu}F^{\mu\nu}.
$$

The operators in Pair give the internal selection rules. This electromagnetic coupling is an additional assumption. There are no fitted values of $g_A,g_B$. Both must be nonzero for the proposed measurement. We use leading order, on-shell isolated particles in a local inertial frame, massless photons and the free masses. With invariant $s$ the positive squared mass of the photon pair, the polarization sum is proportional to $s^2$. The tensor is proportional to $`(k\cdot k')g_{\mu\nu}-k'_\mu k_\nu`$, transverse on both legs. Its squared contraction is $2(k\cdot k')^2$. Other allowed interactions can change the spectrum.

## 2. Keep the recoil

Let the gap be $d=a$ or $b$, the final mass $m$, the initial mass $M=m+d$, and photon energies $E,F$. Define the kinematic endpoint $u_d$ and the sum $S$,

$$
u_d=\frac{M^2-m^2}{2M}=\frac{d(2m+d)}{2(m+d)},\qquad S=E+F .
$$

Then $s=2M(S-u_d)=2EF(1-\cos\vartheta)\ge0$. The daughter has energy at least $m$, giving the elementary event bounds

$$
0\le E,F\le u_d,\qquad u_d\le S\le d.
$$

The standard three-body measure is flat in $E,F$ after angular integration, as in the [PDG kinematics review](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-kinematics.pdf#page=5). The [shape calculation](../Shape/README.md) works through the Jacobian. Integrating $s^2$ over the unobserved photon from $u_d-E$ to $T(E)=(u_d-E)/(1-2E/M)$ yields the contact spectrum of counts per unit linear energy,

```math
\frac{d\Gamma}{dE}\ \propto\
\left[\frac{E(u_d-E)}{1-2E/M}\right]^3,\qquad 0<E<u_d .
```

The squared pair mass at the upper limit is $s_{\max}=4ET(E)$. Since $M>2u_d$,

$$
d^2-s_{\max}=\frac{M(2E-d)^2}{M-2E}.
$$

Thus the peak is at $d/2$ exactly. This extends to a strictly increasing cumulative integral of any weight depending only on $s$. Equal heights on opposite sides even recover the two masses up to the redshift scale. A dependence on $(E-F)^2$ can move the peak. A blended spectrum can hide it. Energy flux and counts per logarithmic bin also give different maxima.

A common redshift rescales both energies by $1/(1+z)$. For comoving identical emitters and receivers on an expanding FLRW background with free metric photons, the local mass gap stays fixed while the received peak scales with the ratio of scale factors. Either peak can be compared to a local rest reference in the same channel. This construction does not explain atomic spectra.

Where the support reaches the kinematic boundary, the endpoint ratio for a single shared redshift also separates the cases. With $r=a/b$,

```math
\frac{u_a}{u_b}
=r\frac{(2m+a)(m+b)}{(m+a)(2m+b)}
\ \ge\ r\left(\frac{\sqrt r+\sqrt2}{\sqrt{2r}+1}\right)^2,\qquad
\frac{u_a}{u_b}<r .
```

Indeed the fractional deficit from $r$ is $(a-b)m/[(m+a)(2m+b)]$, maximized at $2m^2=ab$ by minimizing $2m+ab/m$. The real case has endpoint ratio below 1.5, the complex case at least $225/64$. Detector cutoff, smearing, weak support near an edge or multiple redshifts complicate that inference.

## 3. The stronger test needs no peak

Use two independently identified classes. A tag could come from preparing one transition at a time. Assigning it from the energy being tested would bias the answer. Let $g>0$ be the energy gain from propagation and calibration. For each class, count both photons or sample a photon without favoring either partner or any energy in the source frame. For an isolated scalar source the marginal orientation is isotropic at fixed energy. A narrow directional detector can therefore sample a marginal after correcting energy-dependent acceptance and propagation.

Suppose the two normalized event samples have the same mean gain $h$. The event sum bounds imply for their population mean single-photon energies $\mu_d$,

```math
h\,u_d\le 2\mu_d\le h\,d.
```

The argument averages $gS$ between $gu_d$ and $gd$ before dividing by two. It needs neither a line profile nor knowledge of the emission strengths. Only the means of the gains have to match, so a spread of redshifts is allowed. The word “mean” refers to a population, never a guarantee for a finite realization.

By [Pair](../Pair/README.md), $m\ge a/3$. The factor $u_d/d$ increases with $m$, so $u_a/a\ge5/8$ and $u_b/b\ge(2r+3)/(2r+6)$. Therefore

| Calibration assumption | $r$ | Allowed $\mu_a/\mu_b$ |
|---|---:|---:|
| Real four-mode | $3/2$ | $[15/16,9/4]$ |
| Complex three-mode | $9/2$ | $[45/16,45/8]$ |

**A population ratio strictly between 2.25 and 2.8125 rules out both versions under the test conditions.** Values inside one interval merely survive this test. For a known multiplicative mismatch bounded by $h_A/h_B\in[1/c,c]$ the gap persists when $c^2<5/4$. If each mean is biased independently by up to a fraction $\delta$, this is $\delta<9-4\sqrt5$, about 5.57%. Uncontrolled gain is serious. A contact example with true ratio 1.47389 appears at 2.94777 if the A sample has twice the gain, putting it inside the opposite interval.

For a variant with both photons recorded for each of two tagged decays under exactly the same gain, compare the two sums directly. The same interval bounds then hold per pair of events without a statistical argument, provided both photons in each decay experience the same energy scaling. In practice this suggests a controlled source and coincidence measurement.

## 4. A prospective sample-size example

If the choice really is between just these two alternatives, fix a decision boundary of 2.5 in advance. Use one photon per independent event, $N$ events per tag, $`0<g\le1`$ and mean gain $h\ge1/2$ shared by the tags. For the observation $\overline E_A-2.5\overline E_B$ the population mean is at most $-hb/12$ for the first model and at least $5hb/32$ for the second. Individual energies lie in $[0,rb]$ or $[0,b]$. By [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830), the probability of the wrong sign is at most

```math
\exp\left[-\frac{2N(h c_*)^2}{r^2+2.5^2}\right]
\quad\text{for}\quad c_*=1/12\ \text{or}\ 5/32.
```

Thus 12,000 per tag suffice for a worst-case one-sided bound below 1% in this example. The [replay](results.txt) includes synthetic detections. This is a sufficient count under bounded sampling with exact energies. It is not a power calculation against other models, a correction for a search over many candidate lines or a substitute for calibration. To test both models for failure, report a joint confidence region for the two means and check it against both allowed wedges. A forced binary choice can hide that both fail.

## 5. Cost to the material

Every decay removes mass $d$ from an excited carrier, creates a moving daughter and exports radiation. The source population cannot remain exact dust during significant emission. In a shell of comoving initial particles, a fraction $f$ excited and decaying in one transition exports photon energy between $f u_d$ and $f d$ per initial particle in that rest frame. The remaining released energy is daughter kinetic energy, at most $f d^2/(2M)$. Making $f$ small limits the mean energetic effect while also suppressing counts. A viable survey requires a source, abundance, rates, backgrounds and an instrument. None has been inferred from galaxy data.

[The combined finite-event theorem](../Tagged/Tagged.lean) uses exact weighted pair totals or the conditional expectation of picking one partner uniformly. The formal files check emission inequalities, the involution, the maximum of available invariant mass, the two separating mean bounds and their combination with the free spectral algebra. Neither a physical identification nor a quantum field theory of emitting clocks follows from the proof.
