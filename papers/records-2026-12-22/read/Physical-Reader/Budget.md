[All studies](../../ORDER.md) · [Original source](../../collection/Physical-Reader/Budget.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much work can the clock supply?

[Guide](README.md) · [Finite calibration theorem](Calibration.md) · [Reading the bits](Write.md) · [Calculation](../../collection/Physical-Reader/credit.py) · [Results](../../collection/Physical-Reader/credit.txt) · [Selected algebra](../../collection/Physical-Reader/Budget.lean)

Inside a finite experiment, the gradients of a ruler and the forward motion of a clock behave differently. A localized change cannot extract net energy from an initially uniform **spatial** gradient of free rods under the conditions below. It can draw from the **temporal** gradient of a free clock. The size of the region that can respond before the deadline limits that draw.

## 1. An endpoint inequality

Use a flat laboratory and units $R=c=\hbar=1$ until restoring scale. Assume the time-independent total dynamics includes all controllers. All interactions vanish on the two endpoint slices. Initially $T=t_s t$ and $\mathbf R=b_s\mathbf x$, with $t_s,b_s>0$. Assume free canonical labels at the endpoints, initially unperturbed, and a compact perturbation at the final time in volume at most $V$. Assume no flux in from infinity. Uniform background contributions cancel in energy differences. If $`\Delta Q=\int\delta\dot T\,d^3x`$, then
$$
 \Delta E_{\rm labels} = t_s\Delta Q
 +\tfrac12\int \left[(\delta\dot T)^2+|\nabla\delta T|^2+
 \sum_j((\delta\dot R_j)^2+|\nabla\delta R_j|^2)\right]d^3x .
$$
Each rod's cross term integrates to zero because it is a total spatial derivative. Cauchy–Schwarz and completing a square give
$$
 \Delta E_{\rm labels}\ge t_s\Delta Q+\frac{(\Delta Q)^2}{2V}
 \ge-\frac{Vt_s^2}{2}.
$$
Thus the **net gain** of everything else obeys
$$
 \boxed{ W_{\rm net} \le \tfrac12 V S_T R^4 \quad\text{in units }\hbar c/R.} \tag{1}
$$
Here $S_T$ is the squared physical clock slope in inverse fourth powers of length and $V$ is measured in units of $R^3$. For multiple canonical clocks use the norm squared of their slope vector and rotate into its direction. Requiring the clock to retain at least a fraction $p\in[0,1]$ of its speed throughout the final affected volume reduces this maximum by a factor $1-p^2$. To see this, minimize the final local clock kinetic energy subject to that speed constraint. A uniform clock stopping everywhere in the volume would be needed for the most generous bound to be attained.

Equation (1) holds classically under these assumptions. For quantum means require a representation around the same backgrounds, free endpoint energies bounded below by their mean-field energies after a common vacuum subtraction, and no initial excess label energy. These are global free-field energy conditions. Negative local energy density relative to vacuum need not be forbidden. Other incoming energy stores must be counted, including any prepared probe energy that is spent. Expansion, boundary work and persistent interactions require another balance law. The [nonlinear expanding example](Switch.md) displays an extra term.

## 2. Why arbitrary input amplitudes cannot be read this way

Use the [specified massive readouts](Receiver.md), fixed gain $B$, common spatial smearing $h$, mass $m=2/3$ and free evolution after collection. For a probe mean field $\varphi$, spatial Cauchy–Schwarz gives
$$
 |\langle h,\varphi\rangle|^2 \le K\langle\varphi,(-\Delta+m^2)\varphi\rangle,
 \qquad K=\langle h,(-\Delta+m^2)^{-1}h\rangle\simeq0.464581531 .
$$
The [replay](../../collection/Physical-Reader/credit.py) integrates the Yukawa kernel over the two radial variables. Hence the sum of the squared pointer means is at most $2B^2 K E_{\rm probes}$.

Take a free massless input with initial value $x$ constant on a ball containing the full experiment and zero velocity there. Taper smoothly to zero far away. The remote gradient shell can have arbitrarily large energy. With maximum propagation speed one and a fixed common deadline, put it far enough out that its free development stays disjoint from the future of every interaction up to the final slice. For a coherent preparation the free outgoing mean retains all of this displaced energy in the shell. The signal free energy is bounded below by that of its mean, so the shell cannot power the probes. The argument uses a global energy bound and disjoint mean-field support.

Both normalized targets equal $x$ in mean. With fixed other available incoming energy $E_0$, absolute error at most $\epsilon$ in each mean would require

```math
 2(|x|-\epsilon)_+^2
 \ \le\ 2B^2 K(E_0+V S_T R^4/2).
```

A fixed finite budget cannot cover all $x$. For coherent inputs [the calibration theorem](Calibration.md) strengthens this statement to *any open interval* if the same device always returns to free operation within the same region and time at all amplitudes.

## 3. A smaller volume by free propagation

A source confined to $|x|\le1$, $0\le t\le1.5$ can disturb the clock within radius 2.5 at the end. This gives the first, conservative estimate in [credit.txt](../../collection/Physical-Reader/credit.txt). **A sharper bound is available.** Take just the outgoing clock disturbance and propagate it as a free wave to a reference time $s$. Both its quadratic energy and the integral of its velocity are unchanged. This calculation changes no physical history. The retarded formula at the endpoint, propagated freely, gives

```math
 \delta T_{\rm free}(s)=\int \frac{\sin((s-t)|\nabla|)}{|\nabla|}\,J_T(t)\,dt
```

for the actual compact source $J_T$. The same reasoning holds for rods. Finite propagation confines the two free Cauchy data inside a ball of radius

```math
 a(s)=\sup_{\rm sources}\,[r+|t-s|].
```

Thus (1) holds with $V=(4\pi/3)\min_s a(s)^3$. The endpoint speed refinement uses the physical endpoint volume unless a bound on the free representative's velocity is also known. The new argument requires free canonical label propagation outside the sources and a fixed flat causal cone. For quantum means apply it to differences of mean fields, with any extra positive outgoing fluctuation energy discarded.

Collection alone gives $s=0.75$, $a=1.75$. Append [the finite write](Write.md) centred at $3$ with half-duration $d$ and spatial radius bounded by $h_0+|t-3|$, where $h_0$ is the output bump radius. In the examples here the earliest and latest events control the common radius,

```math
 a_*=(1+3+2d+h_0)/2,\qquad s_*=a_*-1 .
```

For the write alone choose $s=3$, giving $a_w=h_0+2d$. The exact support of a real material controller could exceed the target windows. Its whole support must be included.

## 4. A stronger test for a second operation

Suppose a free interval separates collection and writing. Let $D_1\ge0$ be the quadratic wave energy of the clock and rod disturbances after collection, **excluding** the term linear in $\Delta Q$. Use the free representative of these disturbances at $s=3$. The change from the write is supported in the smaller ball of radius $a_w$ there. Outside it the two free representatives agree. Inside it the final kinetic and gradient energies of the clock and rod perturbations are nonnegative. The constant rod cross term for the change integrates to zero. Bounding the initial clock velocity cross term by Cauchy–Schwarz gives

```math
 W_{\rm write}\ \le\
 U_w+2\sqrt{U_w D_1}+D_1,\qquad U_w=\tfrac12 S_T R^4 (4\pi/3)\,a_w^3 .
```

For quantum means include all initial excess label fluctuation energy in $D_1$ and assume the final excess above the mean is nonnegative. This follows by using the mean-field inequality and adding the available initial excess. The result places a **minimum** on prior wave energy,

```math
 D_1\ge\big(\sqrt{W_{\rm write}}-\sqrt{U_w}\big)_+^2.
```

A clock acting as a battery can spend earlier stored energy. The smaller bound with $D_1=0$ is an isolated-write diagnostic. It does not automatically follow from a small net energy change during collection.

## 5. Connect to the same sky data

Use [the expansion inequality and statistical assumptions](../Quantum-Slice/Resolution.md) from the preceding edition. Take free canonical homogeneous reference fields in a spatially flat expanding universe with conventional Einstein normalization, and other net density nondecreasing with redshift. Assume the six archived radial ratios have unbiased Gaussian marginals with the quoted errors, neglect calibration systematics and use a common ruler $r_d=147$ Mpc for illustration. With $x=1+z$, $\Delta_p=x_j^p-x_i^p$, let $`D^+_{ij}`$ be the simultaneous upper limit on the increase in $(H r_d)^2$ from the six two-sided intervals with joint coverage at least 95%. For squared temporal and per-axis spatial slopes require

```math
 S_T\Delta_6+3 S_R\Delta_2 \le 12D^+_{ij}/(16\pi(\ell_P r_d)^2).
```

The most generous time-only late ceiling is $3.57143\times10^{14}\ {\rm m}^{-4}$ from redshifts 1.321 and 2.330. Allocating half of each separate single-sector allowance of that pair to each sector overspends three other pairs by up to 4.29%. Using 0.475 instead gives a peak fraction of 0.99074 across all 15 pairs. This checks necessary pair inequalities. It supplies no global cosmological fit.

The separate **early** example assumes the same free clock normalization throughout formation of the whole sound horizon above $x=1000$, sound speed at most one and nonnegative other density. The [integrated travel bound](../Quantum-Slice/Resolution.md#6-a-stronger-test-if-the-same-clock-predates-the-acoustic-ruler) gives $`S_T\le3/(16\pi(\ell_P r_d)^2\,1000^4)`$, about $1.11044\times10^7\ {\rm m}^{-4}$. This scenario has no assigned confidence level. Both applications assume a local lab small enough to neglect expansion while using the present cosmic gradients.

## 6. Which designs survive this necessary test?

Assume the clock fields supply the entire specified net work. At fixed dimensionless protocol use $R_{\min}=(2W_{\rm net}/(V S_T))^{1/4}$. The original calculation at the physical endpoint in [credit.txt](../../collection/Physical-Reader/credit.txt) is deliberately retained. The smaller free representative in [redesign.txt](../../collection/Physical-Reader/redesign.txt) strengthens the two late radii from 0.126 to 0.164 mm for collection and from 4.99 to 7.72 mm through the original short write. The table uses the sharper estimate throughout.

| Operation | Required work in $\hbar c/R$ | Late radius, mm | Split radius, mm | Early radius, mm |
|---|---:|---:|---:|---:|
| Original collection only | 2.93 | 0.164 | 0.198 | 12.38 |
| Original two writes, $d=0.25$ | $3.564\times10^7$ | 7.723 | 9.302 | 581.57 |
| Smaller gain, $d=0.25$ | $7.133\times10^5$ | 2.905 | 3.499 | 218.74 |
| Smaller gain and wider output, $d=0.25$ | $1.223\times10^5$ | 1.812 | 2.183 | 136.47 |
| Same wider output, $d=1.25$ | $1.223\times10^5$ | 1.405 | 1.692 | 105.81 |

Rows through both writes use a common illustrative 2.94 collection cost plus the [phase write energy](Write.md). The directly computed state-dependent collection changes are 2.931 and 2.937. A finite free excitation from the switched incoming vacuum would add nonnegative work to the prescribed run. The table treats the specified loads as inputs. The physical radius here controls the whole family of experiments, including the probe mass in physical units. It is distinct from the width $\ell$ of a sharp averaging ball in [Joint](Joint.md).

At $R=2.30$ mm with the split, the last two protocols use about 81.1% and 29.3% of their common allowances. The short write alone has an additional requirement,
$$
 D_1\ \ge\ (\sqrt{122308.61}-\sqrt{8524.65})^2\simeq66253.45
 \quad\text{in units }\hbar c/R. \tag{2}
$$
The [difference response](Load.md) in the wider receiver gives quadratic energy about $8.0\times10^{-5}$, computed by integrating $\omega|n_J|^2$ for the forced label waves with the actual slope divisors. This is **only one contribution**. There is no upper bound on $D_1$ from that calculation. If earlier wave energy is negligible the short pulse fails. When $d=1.25$ the write allowance alone reaches 255254. This removes the particular work obstruction. It does not establish that the controller can extract the energy in the right place or keep accurate time. See [the redesign](Write.md) for the simultaneous changes in coupling, gain and shape.

No component here identifies these material fields in nature. The tests concern specific conditional instruments. A new reservoir, different cosmic history, additional material support, changed readout task or longer deadline can change the conclusion.
