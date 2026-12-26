# Which patch of sky tests the missing direction?

**Daniel John Murray · The Bounded Observer · R213 · 26 December 2026 · Conditional data analysis**

[Two-way comparison](Alignment.md) · [Calculation](sky.py) · [Numerical output](sky.txt)

**A 9 TeV direction can matter more than a 218 TeV direction.** In a quadratic model where the electron front lies inside the photon front, we convert four Galactic HAWC spectral limits into a worst-direction bound. Adding HAWC's lower-energy Markarian 421 result tightens that bound by a factor of **30.5**. Removing the 218 TeV row from the expanded set makes no difference to this particular worst case.

The calculation also identifies a direction in which another observation would be useful. The radio galaxy M87 lies $6.68^\circ$ away. An independent observatory has reported a spectrum extending to about 20 TeV there. We use that result as a sensitivity check. This is a retrospective comparison of published summaries with different statistical conventions. It carries **no joint confidence level**.

## 1 · What a surviving photon can constrain

Use photon coordinates, with $E_\gamma(p)=|p|$. The spatial norm comes from that reference species. In the notation of [Alignment](Alignment.md) take the same quadratic symbol for an electron and a positron,

```math
 g_e(E,p)=E^2-2E\,d\cdot p-p^T Bp,\qquad B=B^T>0,\qquad
 E_e(p)=d\cdot p+\sqrt{m^2+p^T(B+dd^T)p}.
```

Here $g_e=m^2$ on the massive branch and $m$ is the rest energy. Assume fixed coefficients in one frame, additive four-momentum, no other recoil, no polarization or helicity splitting and access to the pair channel. For each unit momentum direction $n$ write

$$
 r_e(n)=d\cdot n+\sqrt{(d\cdot n)^2+n^T Bn},\qquad
 q(n)=g_e(1,n)=n^T D n-2d\cdot n,\qquad D=I-B .
$$

The front root $r_e$ is a limiting phase speed along a wave normal. In an anisotropic system the group velocity need not point along that normal.

At photon energy $E$, convexity makes $2E_e(En/2)$ the least pair energy at that momentum. Relative momentum can raise it continuously without bound. The pair channel has open phase space precisely when $E^2 q(n)>4m^2$. In squaring the inequality one needs $1-d\cdot n>0$, automatic when $q(n)>0$ because $B>0$. A sharp-loss interpretation of a directional lower limit $E_i$ therefore gives

$$
 q(n_i)\le h_i^2,\qquad h_i=2m/E_i .
$$

This inference needs a decay rate. Section 6 gives the explicit alternative with finite survival. Even with perfect energy data the inequality is one-sided. A faster electron front remains possible.

**Extra assumption for the all-sky test.** Require $r_e(n)\le1$ in every direction, equivalently $q(n)\ge0$ everywhere on the unit sphere. This supplies the missing sign and is stronger than the observations. It replaces part of the experimental burden of the two-way nine-direction test. The algebra below also works given the weaker prior $q\ge-\eta$ by using $q+\eta$ and $h_i^2+\eta$, then subtracting $\eta$ from the final bound on $q$.

## 2 · Four directions and an exact extremum

Let $z(n)=(1,n)^T$. Every nonnegative $q$ of the displayed type on the sphere equals $`\|Tz(n)\|^2`$ there for a real matrix $T$. To prove this, minimize $q$ on the sphere at $n_0$. Stationarity gives $Dn_0-d=\lambda n_0$. On the sphere,

$$
 q(n)-q(n_0)=(n-n_0)^T (D-\lambda I)(n-n_0).
$$

Every direction transverse to the tangent plane at $n_0$ is parallel to a nonzero chord from $n_0$. Thus $D-\lambda I$ is positive semidefinite by continuity. Take its square root acting on $n-n_0$ and append the constant $\sqrt{q(n_0)}$. This proves the representation even when a direction is exactly matched.

Form the intersection of slabs in four real coordinates,

```math
 \mathcal P=\{v=(v_0,w): |z(n_i)^Tv|\le h_i\ \text{for every }i\},
 \qquad Q=\max_{v\in\mathcal P} (|v_0|+\|w\|)^2 .
```

If the rows span four dimensions, this is a compact polytope. For any fixed $n$ with $Tz(n)\ne0$, project the output of $T$ onto the unit vector along $Tz(n)$. This gives a linear functional $v$ in $\mathcal P$ with $v^Tz(n)=\sqrt{q(n)}$. Thus $\max_n q(n)\le Q$. A convex function on a polytope attains its maximum at some vertex. Solve four independent signed boundary equations at a time and retain the solutions satisfying the other slabs.

**Sharpness.** For a maximizing $v$ take

$$
 d=-v_0 w,\qquad B=(1-v_0^2)I-ww^T .
$$

Then $q(n)=(v_0+w\cdot n)^2$ and its maximum is exactly $Q$. This is physical within the specified dispersion class whenever $`v_0^2+\|w\|^2<1`$, checked in the examples. The sharpness concerns the kinematic inequalities only. If the rows fail to span, any common null vector allows a nonzero square invisible at all the tested directions, scaled small enough for $B>0$.

There are also bounds on the mixed entries needed for contact in R212. For any unit $t$ tangent at $n_i$, $`\|T(0,t)\|\le\sqrt Q`$ by differencing $z(t)$ and $z(-t)$. Differentiate on the sphere to get

$$
 |g_e((1,n_i),(0,t))|=|t\cdot(Dn_i-d)|\le h_i\sqrt Q ,
$$

where the two-argument $g_e$ is the polarized form. Moreover $q(-n)-q(n)=4d\cdot n$, so $`\|d\|\le Q/4`$. Averaging the two directions gives $0\le D\le Q I$. Factoring $q$ into the two root differences yields, for $Q<1$,

$$
 0\le 1-r_e(n)=\frac{q(n)}{1-d\cdot n+\sqrt{(d\cdot n)^2+n^T Bn}}
 \le \frac{Q}{1-Q/4+\sqrt{1-Q}}.
$$

The speed bound is conservative. The sharp result above is for the quadratic discrepancy $q$.

## 3 · Applying published energy summaries

Use right ascension $\phi$ and polar angle $\theta=90^\circ-\mathrm{declination}$ in equatorial coordinates. The photon travels towards the observer, so $n=-(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta)$. Energies are used in the same reporting frame, neglecting small observer-motion corrections. The mass conversion uses $m=0.51099895069$ MeV. [NIST 2022 adjustment, pp. 1–3](https://physics.nist.gov/cuu/pdf/all.pdf)

| Row | Source | $\theta$ in degrees | $\phi$ in degrees | $E_i$ in TeV | $h_i^2$ |
|---:|---|---:|---:|---:|---:|
| 1 | eHWC J1825-134 | 103.45 | 276.41 | 244 | $`1.7544\,10^{-17}`$ |
| 2 | eHWC J1907+063 | 83.75 | 286.95 | 218 | $`2.1978\,10^{-17}`$ |
| 3 | Crab | 67.96 | 83.60 | 152 | $`4.5208\,10^{-17}`$ |
| 4 | eHWC J2019+368 | 53.26 | 304.94 | 120 | $`7.2533\,10^{-17}`$ |
| 5 | Mrk 421 | 51.80 | 166.11 | 9 | $`1.2895\,10^{-14}`$ |
| 6 | Mrk 501 | 50.30 | 253.47 | 12 | $`7.2533\,10^{-15}`$ |

Rows 1–4 use HAWC's individual 95% lower limits on a sharp cutoff, with smearing and spectral fits, and its published central directions. The code independently recovers the rounded leading conversions in Table II. The combined 285 TeV number presupposes a common cutoff across the sources and cannot be assigned to each direction. [HAWC, Table I](https://arxiv.org/pdf/1911.08070#page=4), [Table II](https://arxiv.org/pdf/1911.08070#page=5), [Table VII](https://arxiv.org/pdf/1911.08070#page=10)

Rows 5–6 use HAWC's separate two-sigma step-cutoff test on years of blazar emission. These are the reported maximum detection energies, distinct from the exponential scale in a source spectrum. The fits include attenuation by extragalactic background light. [HAWC, Fig. 1 and §2.2](https://arxiv.org/pdf/2106.03946#page=5), [Table 1](https://arxiv.org/pdf/2106.03946#page=7)

The calculation takes these summaries as simultaneous inputs to a conditional model. It does not identify individual showers, refit the spectra or establish statistical coverage. Detector response, backgrounds and source and propagation models must remain applicable. A change to pair production in air or on background light can require a fresh likelihood analysis.

| Directional inputs | Sharp $Q$ at nominal centres (rounded) | Bound on $1-r_e$ (rounded) | Four active rows |
|---|---:|---:|---|
| Galactic rows 1–4 | $`4.972\,10^{-13}`$ | $`2.486\,10^{-13}`$ | 1,2,3,4 |
| Galactic plus Mrk 421 | $`1.628\,10^{-14}`$ | $`8.141\,10^{-15}`$ | 1,3,4,5 |
| Galactic plus Mrk 501 | $`2.505\,10^{-14}`$ | $`1.252\,10^{-14}`$ | 1,3,4,6 |
| All six | $`1.628\,10^{-14}`$ | $`8.141\,10^{-15}`$ | 1,3,4,5 |

The four Galactic rows nearly lie in one affine plane of directions. The absolute determinant of their four-row matrix is 0.02710. Replacing row 2 with Mrk 421 changes it to 1.51580. The code checks both the upper bound from the active rows alone and a realizing vector obeying every row. For example, on the first ray the six-source mixed bound is $`5.35\,10^{-16}`$ after rounding up. An exact contact would require zero.

## 4 · Where the next measurement matters

With all six inputs the maximizing model reaches its largest discrepancy for incoming $n=(0.93322,0.15507,-0.32412)$. The corresponding source lies at right ascension $189.43^\circ$, declination $18.91^\circ$. That extreme model opens the electron pair channel there at **8.01 TeV**. This is a way of selecting a useful observing direction. An exactly matched model would never open the channel.

After computing that direction we looked for nearby published observations. LHAASO gives the M87 centroid as $(187.73^\circ,12.44^\circ)$, only $6.68^\circ$ away. Its full-time spectrum reaches about 20 TeV. The reported maximum energy under three background-light models ranges from 18.4 to 20.6 TeV. [LHAASO, §2](https://arxiv.org/pdf/2410.15353#page=4), [Table 1](https://arxiv.org/pdf/2410.15353#page=12)

At M87 the six-source extremizer would open at **8.06 TeV**. Adding a seventh constraint there at 10 TeV gives $`Q=1.245\,10^{-14}`$. Using the nominal 19.4 TeV gives $`Q=4.578\,10^{-15}`$, a factor of 109 tighter than the four Galactic rows alone. Both scenarios select rows 1,3,4,7. LHAASO's fitted maximum is **not** a lower confidence bound on a hard cutoff. The discriminating next test is a forward-folded sharp-loss fit for M87 around 8 TeV with the alternative interaction model, including the response of the atmosphere and detector.

## 5 · How the directional inference can fail

**Angular spread.** The Galactic analysis used bin radii $(0.4,0.9,0.6,0.8)^\circ$. The script constructs a plane cutting the sphere within $(0.2581,0.5808,0.3872,0.5160)^\circ$ of the four respective centres. Moving each ray onto that circle would destroy the spanning property exactly. The bin radii describe the analysis apertures. They are not uncertainties on four point-source positions. The construction shows why extracting directions matters for extended emission. [HAWC, Table V](https://arxiv.org/pdf/1911.08070#page=8)

A robust bound is available if each inequality holds for some true ray within angle $\alpha$ of its centre. Put $\rho=2\sin(\alpha/2)$. For any four independent nominal rows $J$, write $H_J$ for $\sqrt Q$ on those four rows and $K_J$ for the same quantity with all $h_i=1$. Each row error applied to $v$ has size at most $`\rho\|w\|`$. Apply the nominal inverse to the true readings and the errors separately. The triangle inequality yields

```math
 |v_0|+\|w\|\le H_J+\rho K_J\|w\|,\qquad
 Q_{\rm true}\le[H_J/(1-\rho K_J)]^2\quad(\rho K_J<1).
```

This holds for each projected functional in §2. With six sources even a common $1^\circ$ radius gives $`Q_{\rm true}\le1.913\,10^{-14}`$. This is a sensitivity calculation. A single hard cutoff fitted to an extended source with a range of true thresholds need not imply the input inequalities.

**Sign.** With no ordering, $B=(1+\lambda)I$, $d=0$ and any $\lambda>0$ pass all one-way bounds while the speeds separate. Even exact zeros on these six rays leave at least three homogeneous freedoms among the nine entries of $D,d$. Small nonzero perturbations keep $B>0$. With the intermediate assumption $q\ge-10^{-15}$ the shifted calculation instead gives $`q\le3.463\,10^{-14}`$ for the six nominal directions.

**Particle and energy assignment.** The same kinematic exercise for a hypothetical muon-pair channel gives $`Q=6.96\,10^{-10}`$ because the bound scales as the squared daughter mass. An electron bound does not calibrate other species. A non-photon primary or a polarization that escapes the loss invalidates the corresponding hard-cutoff input. Dropping Crab alone raises the six-row $Q$ to $`9.04\,10^{-14}`$. A common 7% energy reduction raises it to $`1.883\,10^{-14}`$. The latter stress test borrows the size of the combined Galactic systematic and does not assign it to the blazar sample. [HAWC, Table III](https://arxiv.org/pdf/1911.08070#page=5)

## 6 · Dependence on decay dynamics

Suppose the vacuum decay width in energy units is at least $`\kappa E[q(n)-4m^2/E^2]_+`$ on a final path of length $L$ at fixed energy and direction. Require a surviving fraction at least $s>0$ for this process with exponential attenuation. The bound becomes

$$
 q(n)\le (2m/E)^2+\frac{(-\log s)\hbar c}{\kappa E L}.
$$

For scale, the leading isotropic electromagnetic rate in [Hohensee et al., Eq. 12](https://arxiv.org/pdf/0904.2031#page=3) has $`\Gamma/E=(\alpha/6)q_*\sqrt{1-z}(2+z)`$ above threshold, where $`z=E_*^2/E^2`$ and $`q_*=4m^2/E_*^2`$. This exceeds or equals $`(\alpha/3)q_*(1-z)`$. That example motivates the rate hypothesis. The [tilted Dirac calculation](Width.md) supplies the coefficient at tree level under a specified minimal coupling.

At 244 TeV over an illustrative $10^{16}$ m with $s=0.1$, the added term equals the original bound at $`\kappa=1.06\,10^{-20}`$. These path and survival assumptions are scenarios. Seeing a source alone cannot fix the fraction surviving without a luminosity model. If conversion is forbidden or arbitrarily weak, a kinematic opening need not produce an observable cutoff.

Run `python -B sky.py` from this directory for the deterministic replay. All inputs are in the script. The result is an exact optimization in a restricted model and an illustration of how direction can outweigh energy in selecting a test. It leaves exact agreement of the fronts, the global ordering and the underlying interactions open.
