# A perfect fit that fails on the next particle

**Daniel John Murray · The Bounded Observer · R210 · Retrospective test**

[Guide](README.md) · [Continuum hypotheses](Shell.md) · [Exact interval proof](Transfer.lean) · [Calculation](transfer.py) · [Output](transfer.txt)

**A geometry can fit all seven central pion energies exactly, twice over, and still fail when asked to describe another particle.** Here we test how to separate a coordinate choice from a real change in a recorded dispersion law. The test uses published numerical simulations on a finite lattice. It is a negative control for the method. It gives no evidence that fundamental Lorentz symmetry fails.

## 1 · Data and assumptions

Source for [the pion entries](Table6.csv) and [the selected rho entries](Transfer.csv) is the [MILC Collaboration, Table 6 and §3.3](https://arxiv.org/pdf/hep-lat/9712010#page=21), in [Quenched hadron spectroscopy with improved staggered quark action](https://arxiv.org/abs/hep-lat/9712010). The two actions are Kogut–Susskind (KS) and Naik, each at the table's single lattice spacing and simulation parameters. The authors study deviations from continuum dispersion and the improvement from changing the action. Their vector operator also singles out the third direction. No equality of lattice artefacts between the pion and the rho is expected.

All entries used were visible before analysis. We take the printed representatives as the listed momenta when testing an unrestricted drift. If a reported energy instead averages opposite orientations, the directed fit is only a mathematical interpolation of the printed list. Inversion symmetry itself would rule out a physical drift. We compare the three positive pion rays for which $k$ and $2k$ are both tabulated. Use both rho rows matching those same first vectors, and the zero mode for each mass. No unpublished covariances or continuum extrapolations are assumed.

## 2 · What holds on one ray without assuming spatial angles?

Choose units of lattice energy and integer momentum labels. Let $m,a,b$ be the pion energies at zero, $k,2k$. For zero drift the homogeneous quadratic prediction is $b^2-m^2=4(a^2-m^2)$. It works in any linear coordinates with any spatial metric. Changing units or refitting angles cannot fix a failure of this identity.

As a diagnostic, divide the two printed squared speeds at each pair of momenta. The factor used to quote the speed cancels along each ray. The exact quadratic prediction is one in every column.

| Action | $(0,0,1)$ | $(0,1,1)$ | $(1,1,1)$ |
| --- | ---: | ---: | ---: |
| KS | 0.88335 | 0.83471 | 0.84315 |
| Naik | 0.93338 | 0.90273 | 0.96937 |

An even looser explanation allows one nonlinear change in the factor by which the spatial momentum doubles, the same for every ray. This makes the ratios equal to each other, with no requirement that they equal one. It gives up ordinary linear momentum addition. If each printed squared speed can vary by $z$ times its quoted error plus half a unit of the last printed place, the minimum $z$ for a common ratio is about 2.671 for KS and 1.393 for Naik. [The interval check](lattice.py) divides positive intervals and looks for intersection. [Results](lattice.txt) also show which rows can accommodate one. These sensitivity factors are not probabilities.

## 3 · Free the drift too

Allow the general tilted quadratic law of [Shell](Shell.md) with no symmetry between $k$ and $-k$ imposed. On one line write $u=u(k)$ and $D=A(k,k)-u^2$. Then

$$
 a^2-2ua=m^2+D,\qquad b^2-4ub=m^2+4D .
$$

Solving gives

$$
 u=\frac{4a^2-3m^2-b^2}{4(2a-b)},\qquad D=a^2-2ua-m^2.
$$

All six denominators are positive. All six $D$ values are positive. The three rays form a basis. In that basis define the linear drift by these three values and the form $D$ by the diagonal matrix of the three inferred positive numbers. Set $A=D+u u^T$. This is a positive, subcritical geometry reproducing all seven central energies for each action separately. It is one of many extensions off the measured rays. It predicts $E(-k)=a-2u$, often a large splitting. No claim is made that the fit respects the known symmetries of these simulations.

## 4 · Keep the geometry, change only the rest mass

For a rho rest energy $r>m$ the **same** geometry forces

$$
 x=E_\rho(k)=u+\sqrt{r^2+(a-u)^2-m^2}.
$$

The off-diagonal freedom in $D$ has no effect on this prediction. The last two columns below use only the energies, allowing each independently three times its printed error plus half a last place. They show the minimum prediction and maximum reported energy in those boxes.

| Action | Direction | Predicted centre | Printed centre | Prediction floor | Reported ceiling |
| --- | --- | ---: | ---: | ---: | ---: |
| KS | 001 | 1.31536 | 1.2620 | 1.28901 | 1.34350 |
| KS | 011 | 1.39926 | 1.2980 | **1.36915** | **1.33750** |
| Naik | 001 | 1.37478 | 1.3489 | 1.35371 | 1.37295 |
| Naik | 011 | 1.45322 | 1.3850 | 1.41456 | 1.44250 |

To minimize the prediction choose the smallest $a,r$ and largest $m,b$. Indeed $2a>b$, $a-u>0$ and $b/2-u>0$ on all these boxes. The last inequality follows from $(2a-b)^2<3m^2$. Differentiating the rational drift shows it increases with $a$ and decreases with $m,b$. At fixed $u$ the predicted output increases with $a,r$ and decreases with $m$. At fixed other arguments it increases with $u$ since $r>m$. The proof uses only a one-sided exclusion. A row without exclusion is not evidence of equality.

**The KS 011 case cannot be repaired by any choice of the other metric coefficients within this model.** [Lean](Transfer.lean) verifies the contradiction in an even larger box, with $0\le m\le0.536$, $0.745\le a\le0.750$, $1.082\le b\le1.103$, $r\ge1.220$, $1.258\le x\le1.338$. It treats these inequalities as assumptions. The [numerical check](transfer.py) relates them to the printed inputs. No probability coverage of these error boxes is asserted.

## 5 · Consequence for the programme

Report a shared geometry only after fixing it on one set of records and transferring it to independent channels. A perfect reconstruction within a channel can reflect the freedom given to the fit. Here known finite-spacing effects provide a place to see that failure. The [continuum theorem](Shell.md) uses stronger hypotheses and requires more measurements than this table supplies. A decisive physical comparison would need independent calibration of directions and gains, reverse momenta, several species, control of systematic errors and a continuum or direct laboratory setting. This analysis establishes a concrete rejection in the printed simulation data, with no inference that the Bounded Observer framework outperforms lattice field theory.
