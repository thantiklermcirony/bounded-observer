[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R111/Meter/Errors.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Which errors survive the internal comparison?

[Meter](README.md) · [Rational and symbolic tests](../../../../papers/observation-2026-12-24/Inside-R111/Meter/meter.py) · [Bounds](../../../../papers/observation-2026-12-24/Inside-R111/Meter/meter.txt) · [Independent integration](../../../../papers/observation-2026-12-24/Inside-R111/Meter/replay.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R111/Meter/replay.txt)

## A completed-register guarantee

The [physical registers](README.md) have three final moments per window. The kernel mass is $128/375375$, so the stretch bounds imply $`0.004<D_i<0.021`$, $`0<X_i<0.22`$ and $`0<Y_i<0.25`$. Suppose each of the nine completed numbers $N_i,D_i,M_i$ has absolute error at most $\eta=5\cdot10^{-9}$. These are readout errors with the physical history held fixed. Division gives
$$
|\Delta X_i|\le e_x=\frac{1.22\eta}{0.004-\eta},\qquad
|\Delta Y_i|\le e_y=\frac{(2/3+0.25)\eta}{0.004-\eta}.
$$
The late reciprocal-area gap is at least $1/4.93-1/4.96$. The difference $X_1-X_2$ is at most $1/4.75-1/4.93$. After the errors the denominator remains above 0.0012 and the absolute extrapolation ratio stays below 7.

Write the ideal line as $b+mX$, with $|m|<0.001$. The first point is lower than that line by the desired contrast $C$. Relative to the **same line evaluated at the perturbed abscissas**, each residual changes by at most $e_y+0.001e_x$. The linear part still cancels identically. Thus the phase deviation is bounded by
$$
3750(1+7+7+1)(e_y+0.001e_x)<0.07.
$$
This leaves 0.03 radian for transmission and receiver phase errors in the [128-spin test](../Transfer/README.md). Neither component is an estimate of actual hardware reliability.

## A failure hidden by constant gain tests

An unknown constant longitudinal gain can be substantial and still preserve the decision. The clock must keep it constant across the measurement. The second derivative weight amplifies rapidly varying errors.

Here is a concrete counterexample. Leave the clock coordinates and area exact. In the early window alone let the measured stretch be multiplied by $`1+z\,\mathrm{sign}(k'')`$, applied consistently to every use of that stretch. The same history and all later measurements remain unchanged. Direct differentiation of $k=[1-(2t-1)^2]^6$ shows that its inflections are at $2t-1=\pm1/\sqrt{11}$ and

```math
\int |k''(q)|\,dq=\frac{96000}{\sqrt{11}}(10/11)^5\in(17000,18100).
```

The first numerator increases by $`z\int|k''|F\,dq`$. Each denominator moment changes by at most $z/(1-z)$ relative to itself, for $0\le z<1$. At $z=10^{-8}$, the increase of $N_1/\kappa$ is at least $0.4(17000)z/\kappa$ because $F>0.4$. This exceeds
$$
0.021\left[1.2(0.0011)+(0.25+0.001\cdot0.22)\frac{z}{1-z}\right],
$$
an upper bound on the original minus deficit in $N_1/\kappa-bD_1-mM_1$ plus both denominator effects. That expression was negative and is now positive. By continuity some intermediate distortion places the first point on the line. The meter then sends zero for the minus history. This is ambiguity of the transmitted phase, not equality of all underlying observations. Smooth approximations of the sign pattern preserve the strict endpoint inequality.

In contrast, an arbitrary relative error in this stretch channel of at most $10^{-13}$, with clocks, gates and area exact, contributes at most $1.5(18100)10^{-13}$ to a numerator and at most $0.021(10^{-13})/(1-10^{-13})$ to a denominator moment. These fit inside the register budget. The sufficient tolerance and failure example are not claimed to be a sharp threshold. Slowly varying drift can behave differently. The [finite sample design](../Weak/README.md) makes a different tradeoff.

## Independent numerical check

The [second implementation](../../../../papers/observation-2026-12-24/Inside-R111/Meter/replay.py) integrates the original scalar and metric equations in area using an adaptive high-order solver, including the pressure switch. It advances the auxiliary phase separately and integrates the two expressions for the contrast using Gaussian quadrature at 12 and 24 nodes per piece. The stretch calculation uses a constant subtraction justified by $\int k''=0$. The field value is used only in the independent comparison. The estimated phases must agree within 0.003 radian. The nominal minus phase is about 2.794 radians. In that run the sign-shaped perturbation erases the transmitted phase near 0.70 parts per billion. These floating-point values illustrate the analytic results. The directed passage and separation bounds use [a different algorithm](../../../../papers/observation-2026-12-24/Inside-R111/Meter/loaded.py).
