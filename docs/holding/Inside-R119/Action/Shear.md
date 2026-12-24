[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R119/Action/Shear.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Four records can separate gravity from an unseen directional source

[Field equations](README.md) · [Simulation](../../../../papers/records-2026-12-25/Inside-R119/Action/shear.py) · [Results](../../../../papers/records-2026-12-25/Inside-R119/Action/shear.txt) · [Lean algebra](../../../../papers/records-2026-12-25/Inside-R119/Action/Shear.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R119/Action/Shear-log.txt)

Imagine reading four amplitudes against a fifth field that serves as a clock. The clock and the measuring waves themselves contribute to gravity. Can a change in the unseen matter be mistaken for a different strength of gravity?

In the model below the answer has a particularly simple test. **Each interval of clock readings gives one point. All those points must fall on a straight line. Its slope is the gravitational coupling. An additional directional stress gives an intercept.** An unknown isotropic fluid can change every recorded history and still cancels from this relation. The matter interaction is measured first, using its equation of motion independently of the gravitational field equation.

## 1. The four records

Use the scalar equations and regularity assumptions of the [expanding example](README.md) with $q=0$. The observer receives $Y,u,w_b,w_c$ against $r$, in calibrated field units with known $k,\ell_b,\ell_c$. No input value for the initial geometry, $C$, $\kappa$, $F_0$, $\eta$, $\Lambda$ or fluid law is needed. The unmeasured $a$ reference pair can still be present. Write
$$
 p=Y''/Y',\quad f=Y'(r_0)/Y',\quad Q_i=-w_i''/(\ell_i^2w_i),\quad
 W=k^2 Q_b u^2,\quad \alpha=1+\frac{u''-p u'}{k^2Q_b u}.
$$
Here $W$ includes the squared lapse. The reference equations give $f=F/F_0$, $p=\phi'$ and $Q_i=N^2/a_i^2$. As before
$$
 \xi=\frac{f\alpha Q_b Q_c}{p^2}=\frac{\eta}{F_0\Lambda^2}.
$$
Use a regular reference point for this ratio. Its constancy elsewhere is already testable. The definition of $D$ in the field equation and $abc=\Lambda N$ imply
$$
 D=\frac{\eta k^2 u^2}{a^2b^2}
   =F_0\xi\frac{k^2u^2}{Q_c}.
$$
Since $VP=\Lambda p$, changing variables in the dilaton equation now gives
$$
 (p+F_0\xi G)'=-F_0 Z,\qquad
 G=k^2u^2p/Q_c,\qquad Z=f(Y'^2+u'^2-W)/2 .
$$
For a smooth weight $\psi$ vanishing at the ends of an interval, integrate once to get

```math
 \boxed{F_0=\frac{\int\psi' p\,dr}{\int(\psi Z-\xi\psi'G)\,dr}},
 \qquad \eta/\Lambda^2=F_0\xi .
```

One nonzero denominator suffices. Additional intervals check the same value. This step required no Einstein equation. The unobserved axis drops out because its ordinary $q$ winding was set to zero. With nonzero known $q$, add $w_a$ and subtract $q^2Q_a$ inside the parentheses defining $Z$.

## 2. A straight line that can fail

Add any compatible homogeneous comoving isotropic stress, and optionally a free scalar of fixed spatial gradient along $b$ with nonnegative squared strength $J_b$. The extra energy density is $J_b/(2b^2)$ and its only trace-reversed spatial contribution is $J_b/b^2$ along $b$. Subtracting the two directional Einstein equations gives
$$
 -\tfrac12(\log(Q_b/Q_c))''=\kappa(R+J_b Q_b),
 \qquad R=\ell_b^2 Q_b w_b^2-\ell_c^2 Q_c w_c^2+F_0f(1-\alpha)W.
$$
This cancels every common spatial contribution, including pressure. There is no assumption that the fluid is small.

For every nonnegative weight with both $\psi$ and $\psi'$ zero at both ends and $\int\psi Q_b>0$, form
$$
 x=\frac{\int\psi R}{\int\psi Q_b},\quad
 y=\frac{-\int\psi''\log(Q_b/Q_c)}{2\int\psi Q_b}.
$$
Two integrations by parts yield $y=\kappa(x+J_b)$. No record needs to be differentiated more than twice. If $x_1\ne x_2$ and $\kappa>0$, the only possible parameters are
$$
 \kappa=\frac{y_1-y_2}{x_1-x_2},\qquad
 J_b=\frac{x_1y_2-x_2y_1}{y_1-y_2}.
$$
A third interval must pass the parameter-free test
$$
 (x_1-x_2)(y_3-y_1)=(x_3-x_1)(y_1-y_2).
$$
For the assumed matter model the slope must be positive and the intercept nonnegative. If $J_b>0$, no adjustment of $\kappa$ alone can put two distinct points on a line through the origin. If the test holds for every compactly supported weight with common constants, the weak directional equation follows. For continuous residuals, a residual of either sign on a small open interval would be detected by a positive weight there. A finite set of passing windows is a weaker claim.

## 3. Withheld windows

The [forward runs](../../../../papers/records-2026-12-25/Inside-R119/Action/shear.py) change gravity, the isotropic equation of state, initial scalar value, interaction, $C$ and the extra stress. Each run starts on the Einstein constraint. The energy density of the extra fluid varies as $V^{-(1+w)}$. The inverse has access only to the four recorded fields and their clock readings. Four separated windows use weights $(1-s^2)^6$ on $-1\le s\le1$ with half-width 0.006 in $r$. The first supplies $\xi,F_0$. The first two determine the straight line. The last two windows have disjoint sampling stencils from the fit. All four still come from one continuous trajectory in each run.

| Fluid $w$ | Actual $\kappa$ | Actual $J_b$ | Fitted $\kappa$ | Fitted $J_b$ | Max held-out error |
|---|---|---|---|---|---|
| 0 | 1.50 | 0 | 1.50000348 | 0.00000088 | 1.18 × 10⁻⁷ |
| 1/3 | 1.05 | 0 | 1.05000281 | 0.00000113 | 8.53 × 10⁻⁸ |
| 1/3 | 1.30 | 0.04 | 1.30000341 | 0.04000086 | 1.07 × 10⁻⁷ |
| 1 | 1.60 | 0.06 | 1.60000349 | 0.06000062 | 1.05 × 10⁻⁷ |

Error means $|y-\hat\kappa(x+\hat J_b)|$. If the extra stress is omitted and only the first point is used to set the slope, the largest discrepancy over remaining windows is 0.107 and 0.280 in the last two runs, versus less than 0.000005 in the first two. These are noise-free integrations with 55 decimal digits of working precision. The check uses three grids, conventional fourth-order Runge–Kutta, centered five-point differences and composite Simpson integration. The table uses 161 quadrature nodes per interval.

## 4. Where the test stops

A different physical stress with the same directional signature is indistinguishable here. A new term proportional to $R$ changes the fitted slope. Linear dependence between the two columns destroys identification. Uncalibrated field normalizations change the meaning of the fitted constants. Noise in the amplitudes can grow rapidly in the second derivatives. The result provides neither an observational estimate of Newton's constant nor a derivation of the Einstein equation. It gives an internal consistency check of one directional combination in a specified model.

Even a perfect fit still leaves the exact rescaling of the [classical model](README.md) with the corresponding rescaling of fluid densities. Only $\eta/\Lambda^2$ is fixed. The [quantum reference](../Scale/README.md) tests what an additional standard might buy, under separate assumptions.
