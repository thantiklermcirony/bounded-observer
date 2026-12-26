# A finite test with the recorder left in the equation

**Daniel John Murray · The Bounded Observer · R231 · Conditional inference**

[Main theorem](Law.md) · [Weak variation and bounds](Weak.md) · [Worked example](Witness.md)

The inverse in [Weak](Weak.md) uses an integral unit convention and projects away unknown fluid terms. The [stream construction](Streams.md) allows much more general matter. Here we use the same reconstruction estimates for a different test, retaining the recorder and allowing arbitrary additional stress with nonnegative energy. We also recover the absolute scale by a smooth integral.

## 1 · Calibrate without estimating a point derivative of the density

Assume the calibrated recorder model of [Law §2](Law.md), a convex regular material patch with the uniform smoothness and pivot bounds of [Weak §1](Weak.md), and call the material counter coordinate $t$. Temporarily use any one integral anchor for the logarithmic metric scale. In these temporary units write $g_0$ for the metric reconstructed from the ratios, and $g=s^2g_0$ for the physical one. Set

```math
 Z=\frac{\sqrt{|\det g_0|}}{\sqrt{(g_0)_{tt}}},\quad
 \psi_i=r_i (g_0)_{tt}^{-1/4},\quad
 D=-\frac{\Box_{g_0}\psi_0}{\psi_0}.
```

The true fields equal $\pm s^{-1/2}\psi_i$. Thus $D=s^2(1+n)$. Number conservation in these coordinates gives $\partial_t(Zn)=0$, the constant volume factor $s^3$ dropping out. For a fixed smooth scalar $b$ compactly supported in the patch,

```math
 s^2=\frac{\int (\partial_t b)ZD\,dt\,d^3y}
           {\int (\partial_t b)Z\,dt\,d^3y}
```

whenever the denominator is nonzero. Such a test exists on a patch with nonzero expansion somewhere, because $\partial_t Z$ is then nonzero there. Pick $b$ nonnegative in a small region of one sign. For quantitative use, impose a known positive lower margin on the absolute denominator and on $s,n$. Near zero expansion, conditioning is a genuine issue.

The formula uses metric derivatives only through order two. In particular the temporary normalized metric is a smooth algebraic function of the phase-rate jets through order two and the anchored logarithmic scale. Its second derivatives use the rate jets through order four. Hence both integrals are of the class treated by [Weak §3](Weak.md). For deterministic phase error $\epsilon$ with rate derivatives bounded through order seven, each integral has error $O(\epsilon^{3/4})$. The denominator margin transfers the same estimate to $s^2$. Derivatives of the scale in space and time are identically zero. This is why calibration by a single smooth moment is useful.

## 2 · Test nonnegative hidden matter with a fixed window

Let the trial gravitational law be the inverse-metric variation of a smooth action algebraic in the curvature. Choose a smooth vector field $V$ timelike with a strict safety margin on the test region, and a smooth compactly supported $w\ge0$. A fit with weak-energy hidden matter requires

```math
 H_F=\int \sqrt{|\det g|}\,w\,(\mathcal E(F)-T^r)(V,V)\,d^4x\ge0 .
```

For $V=\partial_t$ timelikeness is built into the material coordinates. For an arbitrary preselected $V$ it must be certified. Compute the gravitational term directly by varying the density with inverse-metric variation $w V\otimes V$. Keep the volume variation. The test tensor is fixed, and two derivatives of the metric are enough. The recorder term uses its known stress with $n=D/s^2-1$, first field derivatives and the reconstructed unit velocity. This is an **unprojected** integral. The projected matrix from [Weak §4](Weak.md) does not apply to general hidden streams.

All local dependencies again involve at most the fourth rate jet, the anchored scale and smooth coefficients. Perturbing the single calibrated number $s^2$ separately adds $O(\epsilon^{3/4})$ under the same margins. The cancellation estimate of [Weak §3](Weak.md) applies without the projection because the extra algebraic volume term has the same regularity. For any fixed trial and fixed windows with sufficient regularity,

$$
 |\widehat H_F-H_F|\le C\epsilon^{3/4}.
$$

A computable upper bound for all relevant constants and quadrature errors is required before applying the inequality to actual data. If the upper endpoint is negative, no admissible history within the certified error class can fit the trial. If an ideal history has a strictly negative residual at one event, continuity gives a **fixed positive size** window with negative integral. For that particular window and uniform regularity bounds, sufficiently small error and a finite grid suffice. There is no uniform window radius over all the law and data families.

For an equation of order $r$ without a known action, direct point recovery remains available with more rate derivatives. A bound through order $r+3$ allows local polynomial reconstruction of rate derivatives through order $r+2$ with worst error $O(\epsilon^{1/(r+4)})$ by balancing the time-cell phase error with Taylor error at spacing $\epsilon^{1/(r+4)}$. This assumes the same scale, coordinate and inverse regularity conditions with enough derivatives. It gives no fixed noise threshold for the infinite family of admissible laws.

## 3 · Two quantitative exclusions

For the calibrated example and $F=R+\beta R^2$, the two event settings $L=\pm100$ impose

$$
 -\frac{7}{8}\frac{8388608}{1658503373}
 \le\beta\le
 \frac{7}{8}\frac{8388608}{1696939827}.
$$

The approximate interval is $[-0.00442570,0.00432545]$ in the model's dimensionless units. Only this energy projection was tested. No estimate of a real gravitational parameter follows. On finite windows use instead the measured linear expression $H_R+\beta H_{R^2}$. With absolute error bounds $e_0,e_2$, any fit must satisfy

$$
 \widehat H_R+\beta\widehat H_{R^2}+e_0+|\beta|e_2\ge0.
$$

Taking intersections of these inequalities across windows remains valid with correlated measurement errors. It does not require fitting a common density profile to unobserved matter.

More generally, the proof of [Law §4](Law.md) has a useful converse. On the strict source sector, genuine dependence of a trial equation on a higher derivative gives a line in jet space on which one timelike energy is affine with a nonzero slope. Some **finite** parameter on that line gives a strict negative reading. The stream construction produces a reference solution there. This may require a separate preparation for each competitor. For a compact parameter family with a strict failure for every member and joint continuity in parameters, the open failure sets have a finite subcover. Each witness window may be chosen with a strict margin and the neighbourhoods shrunk to retain half that margin before taking the finite subcover. With uniform derivative and calibration bounds, finitely many preparations and finite phase grids then suffice to reject the whole separated family. A family accumulating at a valid equation generally has no such uniform margin.

These are existence and error statements. Neither the attainable phase precision nor the required number of physical clocks has been established. The numerical [witness](device.txt) supplies local Taylor data and energy margins. It is not a full noisy end-to-end implementation.
