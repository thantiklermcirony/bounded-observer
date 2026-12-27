# Two records predict a third

**Daniel John Murray · The Bounded Observer · R242 · A test with bounded measurement errors**

[Guide](README.md) · [Try the test](index.html) · [Example records](trial.csv) · [Analysis](windows.py) · [Replay](windows.txt)

This is the shortest test in this edition. It uses no asymptotic quantum states and requires no measurement of a third derivative. A source of independent **blank** speed readings at matched area is needed for the cross-check. The three main intervals only need areas, signal readings and clock times.

## 1 · Decide the comparison before collecting the last interval

Use the homogeneous solutions and the clock conventions of [Clock §§4–5](Clock.md). Let $f$ be the unwrapped signal, $v$ its local balanced axial speed, $A$ the area per material cell and $Y$ a monotonic physical clock. The oriented signal is chosen so that

$$
 w=\frac{1}{v}\frac{df}{dY}>0.
$$

The interval mean is $\int df/v$ divided by the clock duration, so the derivative need not be estimated point by point. The signal and clock currents give $w=c A/(1-\lambda+\lambda A)$ for a positive constant $c$ on the same run. Let $A_0$ be any recorded reference area. Write $a=A/A_0$ and $p=\beta(A_0)$ where $\beta$ is the squared transverse speed **around a blank at that strain**. For the saturated mixture,

$$
 w=w_0 F_p(a),\quad \beta=p F_p(a),\qquad
 F_p(a)=\frac{a}{1+p(a-1)} .
$$

Thus only area **ratios** are needed to predict $p$ and subsequent readings. Inferring the numerical Lagrangian coefficient itself still requires the original unit-area calibration. At every pair of intervals the following two ratios should agree,

$$
 \frac{\langle w\rangle_J}{\langle w\rangle_I}
 =\frac{\langle\beta\rangle_J}{\langle\beta\rangle_I}.
$$

Each mean uses the same clock weights, including when using an independent table of blank speeds as a function of area. An axial speed on the biased crossing is not a blank transverse speed.

Use three ordered windows $I,J,K$ with successively larger, disjoint area ranges. Fit $p$ only from $I,J$. For each $p$, form the predicted ratio $\langle F_p\rangle_K/\langle F_p\rangle_I$ **using the measured area history in $K$**. This predicts the corresponding signal ratio and blank speed ratio, leaving both available for a check. It does not forecast the future expansion history. A pure change in source gain during $K$ could also spoil the test.

## 2 · A broader one-sided prediction

For the class of [Compression §2](Compression.md), use the homogeneous weak-signal limit with a fixed polarization and no spatial signal gradient. The blank clock supplies $`A\,dY/dt=y`$ and the linear current gives $`Ah(1/A)\,df/dt=p_0`$ in conformal time. The axial velocity tends to one. Dividing the two currents gives $w=c/h(1/A)$ to leading order, with a common small amplitude scale that cancels in ratios. Then

$$
 \frac{c_\perp^2(A)}{w(A)}=\frac{g(1/A)}{c}
$$

is nondecreasing as area grows. Integrate the pairwise comparison over the two clock intervals, assuming nonzero readings. Consequently

$$
 1\le\frac{\langle w\rangle_K}{\langle w\rangle_I}
 \le\frac{\langle c_\perp^2\rangle_K}{\langle c_\perp^2\rangle_I}.
$$

The first inequality uses $h=\alpha+(1-\alpha)/A$ with $0\le\alpha\le1$. The reference reading $c_\perp^2(A_0)$ cannot exceed the fitted weight fraction $\alpha A_0/(1-\alpha+\alpha A_0)$. At constant area all these ratios are blind. At nonzero bias the general inequality requires a bound on nonlinear corrections. The finite-amplitude equality in §1 has instead used the explicit mixture action and divided by the actual $v$.

## 3 · Reproducible interval test

[windows.py](windows.py) accepts a CSV with the exact header of [trial.csv](trial.csv). Use decimal numbers or rational fractions. The two columns per observable are lower and upper bounds. Each record describes one cell in clock time.

| Field | Meaning |
|---|---|
| window | I, J or K in order of increasing area |
| dt | Positive duration in a common clock unit, assumed known |
| area_lo, area_hi | Envelope of **all** relative area values during the cell |
| rate_lo, rate_hi | Bounds on the cell average of $w$, in common units |
| speed2_lo, speed2_hi | Bounds on the clock-weighted average blank transverse speed **squared** over the same areas |

For fixed $p$, $F_p$ is nondecreasing in area. For each ratio, use lower later and upper earlier areas for the lower bound and reverse those choices for the upper bound. Both bounds decrease as $p$ increases because the logarithmic derivative $(1-a)/(1+p(a-1))$ decreases with $a$. Each window derivative is a positive weighted mean of those derivatives. Strict ordering of the allowed area ranges is checked. A ratio of means is essential when the cells have unequal durations or different weights.

Intersect the $I,J$ reading with those bounds by monotone bisection. Keep the outer endpoints after 34 steps. Use those endpoints to enclose the $I,K$ predictions. Computation up to display rounding uses rational arithmetic. A disjoint pair excludes the corresponding test under the supplied bounds. Interval overlap alone does not prove that the same trajectory fits every cell or that unmodeled systematics are absent.

~~~console
python -B windows.py
python -B windows.py trial.csv
~~~

With no argument the program regenerates the synthetic observations in memory from [clock.py](clock.py), compares them with the included CSV, then checks both controls. With a path argument it tests only the supplied data. Both modes use the standard library for the intervals. Regeneration also needs SymPy for the clock calculation.

## 4 · A numerical challenge

The simulated example uses 300 equal steps of the self-gravitating positive-direction trial in [Clock §7](Clock.md). Use cells 0–89, 105–194 and 210–299, with the first cell numbered zero. Integrated signal rates use a trapezoidal estimate in unwrapped phase. The speed table is synthetic from the input law and area. The illustrative half-widths are $10^{-5}$ beyond the area endpoints, $0.0002$ for rates and $0.00005$ for squared speeds, before rounding to seven decimals. These are stipulated input bounds for the test. There is no certified enclosure of the underlying numerical evolution, sensor error or real experiment. The reference cell has $A_0=1$.

| Quantity | Result |
|---|---|
| First two intervals infer $p$ under saturation | 0.4945460 to 0.5053557 |
| Predicted final signal ratio | 1.1260548 to 1.1305790 |
| Withheld synthetic reading | 1.1281799 to 1.1284016 |
| Blank speed ratio | 1.1280829 to 1.1284985 |
| Altered last reading | 1.1563843 to 1.1566116 |

Only the final rate bounds were multiplied by 1.025 for the last row. The calibration and all area measurements remain fixed. The altered record fails the equality and violates the arithmetic ordering. The general weak-field conclusion in §2 should only be applied to a weak experiment. This synthetic crossing is a finite-amplitude control for §1.

The exercise establishes that the proposed readings can be inconsistent with the model. Only independent observations could establish how well a physical system passes it.
