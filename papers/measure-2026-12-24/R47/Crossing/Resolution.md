# What a family of crossings can measure

Assume a positive continuous expansion rate $H(y)$ on a compact interval with $y>0$. Write $f(y)=1/H(y)$ and $t=y^2$. In the weak probe limit suppose a difference of proper energies contributes phase $`\int \Delta E(y) f(y)\,dy/y`$, using increasing integration limits and a fixed convention for the phase sign. For energies $k y$ times affine functions of $t$, with known $k>0$, this gives a weighted integral of $f$.

## Choosing the three crossings

Take $B=1+2t$, $C=9$, $A=3t$. The paths split at $t=4$, one follows $B$ throughout, and the other follows $C$ until it switches to $A$ at $t=3$. They meet at $t=1$. The excess over $B$ on the second path is the smaller of $t-1$ and $8-2t$. Hence the unwrapped phase in this convention is

```math
 \Phi=k\int_1^2\min(y^2-1,8-2y^2) f(y)\,dy .
```

For crossings at $`0<L<M<R`$, choose $u,v>0$ with $u(M-L)=v(R-M)$. One realization is
$$
 B=b+vt,\qquad A=B+u(t-L),\qquad C=B+v(R-t),\qquad b\ge uL.
$$
The slopes are $v,u+v,0$ respectively in the order $B,A,C$. All radiation intercepts are nonnegative. Starting from $R$ and switching at $M$ gives the kernel

```math
 w(t)=\max\{0,\min[u(t-L),v(R-t)]\}.
```

With rotor slopes in a common integer unit, the required ratio $u/v=(R-M)/(M-L)$ must be rational. Integer loads can be made by summing unit excitations if enough rotors are available. For irrational ratios one can approximate the middle point, subject to available loads. Every interval admits the midpoint $M=(L+R)/2$ exactly with $u=v=1$. These choices assume tunable radiation intercepts. A fixed discrete radiation spectrum may restrict even the endpoints.

## Continuum and resolution

Let $`W=\int_{\sqrt L}^{\sqrt R} w(y^2)\,dy>0`$. The normalized phase $\Phi/(kW)$ is a positive weighted mean of $f$. Shrink the interval around any desired $y_0$ with $y_0^2\in[L,R]$, using one-sided intervals at the boundary. By continuity this mean tends to $f(y_0)$. Thus even the midpoint family determines the entire continuous function in the ideal limit. If $k$ has an unknown common scale, only $k/H$ is determined.

For a measured unwrapped phase with total error at most $\epsilon$, including the weak probe approximation, write $\rho=\max(|\sqrt L-y_0|,|\sqrt R-y_0|)$. Then
$$
 \left|\frac{\widehat\Phi}{kW}-f(y_0)\right|
 \le \sup_{|y-y_0|\le\rho}|f(y)-f(y_0)|+\frac{\epsilon}{kW}.
$$
For $u=v=1$, changing variables gives $(R-L)^2/(8\sqrt R)\le W\le (R-L)^2/(8\sqrt L)$. Narrowing the interval at fixed phase precision eventually magnifies noise. A quantitative local error needs an independent bound on variation. Positive bounds on $f$ can then be inverted in reverse order to bound $H$.

Both quadratures determine phase modulo $2\pi$. With fixed $k$ and unit slopes the ideal signal tends to zero as the interval shrinks, so the principal branch eventually suffices. For a particular finite experiment a bound $kW\sup f+\epsilon<\pi$ is sufficient. Alternatively track calibrated changes of strength from zero with adjacent phase differences safely below $\pi$ including errors. A single wrapped reading without such information need not select the integral.

## Exactly what finite readings leave free

Even exact unwrapped data from finitely many kernels allow **any positive value at a chosen point** if continuity and positivity are the only restrictions on $f$. To see this, collect the kernels including their strengths in a vector $v(y)$. The vectors away from the point still span the same finite-dimensional space by continuity. Select a basis there and replace each basis vector by the integral of $v$ against a narrow unit-area bump nearby, keeping independence and avoiding the chosen point.

Add a continuous bump at the chosen point with the height needed to reach the desired value. Its contribution to the data tends to zero with its width. Cancel that vector exactly by a linear combination of the fixed basis bumps. The compensating coefficients tend to zero, so positivity survives away from the point. Near the point continuity and a strictly positive target ensure positivity for sufficiently narrow support. This also works at endpoints.

With a specified finite model one can go further. Suppose $f(\sqrt t)$ is piecewise linear on a uniform $t$ grid and the two endpoint values are known. Measure one unit-slope tent centered at each interior node and extending to its two neighbors. Divide by the known peak heights and strengths and remove the endpoint contributions. The resulting matrix for the interior values has entries $`\int h_i(t) h_j(t)\,dt/(2\sqrt t)`$, where $h_i$ are the piecewise linear basis functions equal to one at node $i$ and zero at the other nodes. It is positive definite since the weighted square of any nonzero combination integrates to a positive number. This recovers those nodal values under the interpolation assumption.

All of this requires coherent splitting, switching and reunion at calibrated crossings, known or independently removable instrument phases, and a common background with controlled backreaction. Energy equality at a crossing alone supplies no switch. These data would measure a feature of the expansion history. Many matter laws can produce the same history.
