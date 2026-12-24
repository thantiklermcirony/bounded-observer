[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R122/Relay/Inverse.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How many dimensions can one line of observers identify?

**Daniel John Murray · R122 · Conditional inverse theorem**

[Relay and material clocks](README.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R122/Relay/check.py) · [Error certificate](../../../../papers/records-2026-12-25/Inside-R122/Relay/dimension.py) · [Enclosures](../../../../papers/records-2026-12-25/Inside-R122/Relay/dimension.txt)

All the observers sit on a single line. They know how far apart their material markers were initially. They can compare a conserved local density with its initial value and register when the end of a reply reaches the last point in the source. Can they work out how many spatial dimensions expand around them?

**Four selected returns separate three dimensions from every other integer $d\ge2$ in a specified matter family. Changing that family can make even infinitely many returns ambiguous. One extra measurement of energy per carrier breaks the ambiguity under isotropic propagation.** This is an identification theorem for a model class and specified observations. Spatial dimension has not been deduced from a bare capacity limit.

## 1. The observation map

Assume homogeneous isotropic expansion, spatial flatness, the calibrated comoving travel intervals of the relay and a conserved comoving number tracer. Let $v=n/n_0=a^{-d}$ be its measured local proper density ratio. This is an assumed scalar reading, with the instrument responding to density by the same calibrated law in the competing models. No counting of directions is used as an input to the inverse calculation. Physical density metrology and measuring a crossing time from a finite-width record are separate requirements.

Along the expanding solution let $E(v)=H^2$. Use the alternative class
$$
 E(v)=A+Bv+Cv^{1+1/d},\qquad A>0,\quad B,C\ge0 .
$$
These terms represent a constant density, dust and freely redshifting isotropic massless streams. The expansion relation alone gives
$$
 \left|\frac{dv}{d\eta}\right|^2=F_d(v)
 =d^2\left(A v^{2-2/d}+B v^{3-2/d}+C v^{3-1/d}\right).
$$
Thus the length between readings $v_h>v_l$ equals $`\int_{v_l}^{v_h}F_d(v)^{-1/2}\,dv`$. The time variable inside this integral is eliminated by the calibrated null path and known gate widths. Independent calibration of the initial lengths matters. If only ratios of lengths are known, an overall rate scale remains free.

### General uniqueness

Two positive continuous fits with the same integrals over $k$ disjoint intervals must have equal $F$ at an interior point of every interval, unless already identical on one. A nonzero sum of $n$ real powers of positive $v$ with distinct exponents has at most $n-1$ distinct positive zeros. Divide out the lowest power, differentiate, and use Rolle's theorem and induction.

For fixed $d$ there are at most three powers in a difference, so three intervals fix all three coefficients. A fourth can falsify the fit. With $d$ unknown there are at most six powers. Six intervals force the whole curves to agree. The smallest exponent $2-2/d$ is present because $A>0$ and determines $d$. No assertion of a minimal number of intervals is needed. This gives uniqueness conditional on existence. Conditioning can be poor on narrow ranges or when an amplitude is too small to resolve.

## 2. A working example and a finite error margin

Use $m=1$, $r=2$ and $a_0=0.01$ in the relay. A single broadcast can visit six receivers. At each site the assigned left-going slice is distinct. Each such reply gets its own blank source register. Since the receiver strips do not overlap and the selected reply intervals have disjoint interiors, the reactions in the [action audit](Action.md) still apply. The same sign controls every reply. Readers have no direct connection to one another apart from the incident streams.

| Initial face gap | Reply completion $`0.1+2\,\text{gap}`$ | Local $v$ at completion |
|---:|---:|---:|
| 0.009550 | 0.119100 | 0.50000246 |
| 0.124501 | 0.349002 | 0.12500065 |
| 0.218853 | 0.537706 | 0.02699983 |
| 0.268248 | 0.636496 | 0.00800003 |
| 0.318124 | 0.736248 | 0.00100000 |
| 0.343117 | 0.786234 | 0.00012500 |

The initial value is one. In the synthetic calculation, fitting the first three returns at $d=3$ recovers $(A,B,C)=(1,1,2)$ and reproduces the remaining three to within $10^{-10}$ using unrounded inputs. These particular gaps were chosen to give a broad density range in the worked example. They are not a blind survey.

Only rows 1, 4, 5 and 6 are needed for a robust dimension decision on this example. Assume the following enclosures for the actual readings, including errors.

* By the first reading $v_0\in[0.499,0.501]$ and more than 0.118 conformal units have elapsed.
* Let $x,y,z$ denote the next three selected readings. They lie within 0.1% of $0.008,0.001,0.000125$ respectively.
* The intervals $x\to y$ and $y\to z$ have lengths in $(0.099,0.101)$ and $(0.049,0.051)$ respectively.

The ratio of these lengths is between 1.94 and 2.07. Since $E$ is nondecreasing, this ratio is at most
$$
 \frac{x^{1/d}-y^{1/d}}{y^{1/d}-z^{1/d}} .
$$
It increases with $1/d$ as a ratio of integrals of $\exp(t/d)$ on two ordered logarithmic intervals. For $d\ge4$ its largest possible value is below 1.70 with the stated errors.

For $d=2$, the first reading bounds $E(v_0)\le((1-\sqrt{0.499})/0.118)^2$. Hence $E(v)-A\le13v$ for $v\le v_0$, by the powers of the two material terms. The last interval then requires $E(y)\ge((\sqrt y-\sqrt z)/0.051)^2>0.16$, giving $A>0.146$. The two-length ratio must be at least
$$
 \frac{\sqrt x-\sqrt y}{\sqrt y-\sqrt z}
 \sqrt{\frac{0.146}{0.146+13(0.00801)}}>2.15.
$$
Both alternatives are excluded. [Ball arithmetic](../../../../papers/records-2026-12-25/Inside-R122/Relay/dimension.py) checks the endpoints of these estimates and encloses the four example densities by monotone quadrature. It does not assume noise vanishes.

## 3. Change the matter, reproduce every return

Allow other positive matter sources. In two dimensions put
$$
 E_2(v)=\tfrac94\left(v^{1/3}+v^{4/3}+2v^{5/3}\right).
$$
Then $4v E_2(v)$ equals the entire three-dimensional $F_3(v)$ in the example. The powers correspond to pressure ratios $-2/3,1/3,2/3$, all within the dominant energy range. No number of line echoes using only this density and timing law can tell the histories apart.

Even with actual dust and radiation retained, one can reserve small positive terms $b v+c v^{3/2}$ and reconstruct the remainder with a scalar. For $`0<b,c\le0.02`$ and $`0<v\le1`$ set $R=E_2-bv-cv^{3/2}$. The leading term alone ensures $R>0$, $vR'>0$ and $2R-vR'>0$ because $v,v^{3/2}\le v^{1/3}$ and the remaining positive powers are below two. Thus $w_R=vR'/R-1$ lies strictly between $-1$ and $1$. Up to the positive Friedmann normalization, $\dot\phi^2=vR'$ and $U=R-vR'/2$ give a monotone canonical scalar trajectory and a single-valued potential over this interval. These scalar histories can have different gravity normalizations. They mimic the restricted data, not all possible local observations or the construction of the detector.

## 4. One local check outside the ambiguous data

Allow a second scalar reading. Measure the energy per particle of an unscattered null stream relative to a fixed comoving rest standard, divided by its initial ratio. Call it $s$. In any isotropically expanding model in this class a conserved comoving momentum redshifts as $s=1/a$. The number tracer gives $v=a^{-d}$. Hence
$$
 d=\frac{\log v}{\log s}\quad (s\ne1).
$$
This check has no need for a particular mixture of matter or the absolute gravitational coupling. For row 4 take $v$ within 0.1% of 0.008. The two-dimensional mimic predicts $s\approx0.08944$ while three dimensions give about 0.2 and four dimensions about 0.299. Even $`0.19<s<0.21`$ now suffices to isolate the integer 3. An evolving rest standard, collisions, number loss or anisotropic redshifts would require new observables. For example an additional fixed compact direction contributes no dilution and would evade this count of expanding directions. The result tests an isotropic expansion model. It cannot establish the total number of possible coordinates of nature.

The density and energy probes are ideal readouts. The action supplies the return and its angular record. It does not supply an autonomous local computer, meter for every continuous variable or self-calibration of the initial separations. All six echoes in this example are simulated.
