[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R109/Finite.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A finite-time curvature test with an error margin

[R109](README.md) · [Local inverse calculation](Response.md) · [Interval proof](../../../papers/observation-2026-12-24/Inside-R109/Seed/interval.py) · [Enclosures](../../../papers/observation-2026-12-24/Inside-R109/Seed/interval.txt)

In a variant of [the finite seed](Seed.md), even the **same numerical velocity pattern in the same field coordinates** can uncover the stored difference. This example has a finite threshold. The written state changes during the probe. We do not claim a nondestructive measurement.

## 1. Two patches of one and the same material

Keep the Einstein wave-map equations. Set $T_0=1$, $a=1$, $\kappa=3/2$. Keep $h=dX^2+f(X)^2 dY^2$ but change the fibre profile. In $|X-1|\le0.6$ take $f=\cosh(X-1)$. In $|X+1|\le0.6$ take $f=\cos(X+1)$. Extend smoothly and positively by interpolating to 1 with smooth cutoffs supported in the respective 0.8 neighbourhoods. Thus at both landmarks $f=1$ and $f'=0$. Their Gaussian curvatures $K=-f''/f$ are $-1$ and $+1$. The two signs live in the **same** action. The prescribed kinetic geometry is a choice. Only the warp multiplying it is forced by the restricted transport question.

Use the compact seed of width $D=1/4$ and paths $(X,Y)=(\pm s,0)$ as before. They have identical speeds, so the full Einstein evolutions are identical in the metric. Take a station at $x_c=3/2$. It starts blank and is completely written by $T=5/2$. At $C=4$ the written slab extends to $|x|=3$. Throughout $|x-x_c|<6/5$ the initial seed was absent at $T=1$, and the field is now spatially constant.

Use the preparation of [Response](Response.md) with $\omega=1$, central angle $\pi/2$, phase $x-x_c$ and $\beta$ tapered smoothly to zero between radii 1.1 and 1.2. In the central interval the new velocity is exactly
$$
(\phi_T,X_T,Y_T)=(0,\tfrac12\cos(x-x_c),\tfrac12\sin(x-x_c)).
$$
Both signs use **the same three numbers at each site**. The squared target norm is $1/16$, the original value. The rotation needs no sign information. Keep the old velocities outside the support. The constraints and all initial stress components match. The site at $T=5$ depends only on the central part of this preparation since the longitudinal null speed is one. As in Response the preparation is a new initial-value experiment, with no autonomous mechanism to perform it.

## 2. Exact finite reduction inside the causal diamond

Use polar geodesic coordinates $(r,\theta)$ in $h$ about each recorded value. A constant-curvature disc has line element $dr^2+S_K(r)^2d\theta^2$ with $S_{-1}=\sinh$ and $S_{+1}=\sin$. For example these functions solve the radial separation equation $S''=-K S$ with $S(0)=0,S'(0)=1$. Each local patch admits these coordinates through the required radii. Equivalently the strips above are normal coordinates along a geodesic in the unit hyperbolic plane and the unit sphere with unwrapped longitudinal angle. Discs of radius 0.6 are inside the strips because $|dX|\le ds_h$.

Take $\theta=x-x_c$, $r=r(T)$, $\phi=\phi(T)$. The polar origin at $T=4$ is smooth in normal Cartesian coordinates via the exponential map and the displayed initial velocity. The angular equation holds identically. Put
$$
p=\phi_T,\quad v=r_T,\quad U=e^{-\phi},\quad
s=S_K(r),\quad c=S_K'(r),\quad n=1/T,\quad H=e^{-2(B-B_0)}
$$
where $B_0=B(4,x_c)$ is common. The angular and radial derivatives are orthogonal, so $B_x=0$ in this diamond. With primes in $T$ the exact equations become

```math
\begin{aligned}
n'&=-n^2,\quad U'=-Up,\quad
p'=-np-U(v^2-s^2)/2,\\
v'&=-nv+pv-sc,\qquad s'=cv,\qquad c'=-Ksv,\\
H'&=H\left(n/2-\tfrac32 T[p^2+U(v^2+s^2)]\right).
\end{aligned}
```

At $T=4$ use $(n,U,p,v,s,c,H)=(1/4,1/4,0,1/2,0,1,1)$. The energy combination $E=p^2+U(v^2+s^2)$ obeys $E'=-2n(p^2+Uv^2)\le0$. Thus $|p|\le1/4$, $|v|\le e^{1/8}/2<0.58$ through $T=5$. The solution stays inside the chosen patches.

## 3. What a receiver must resolve

At $T=5$ form the normalized longitudinal reading
$$
J=e^{2B_0}\mathrm{Ric}(n_x,n_x)=\tfrac32 H U s^2,\qquad n_x=e^{-B}\partial_x .
$$
The normalization is fixed before the intervention. The area clock, direction and initial length scale must be calibrated.

| Written value | Local fibre curvature | Enclosure of $J$ |
|---|---:|---:|
| $+1$ | $-1$ | $[0.043280786,0.043280787]$ |
| $-1$ | $+1$ | $[0.040488333,0.040488334]$ |

An observed value above 0.042 selects $+1$. Otherwise select $-1$. An absolute error up to 0.001 in the **normalized** quantity cannot change the decision. In the raw unit-frame curvature this tolerance is $0.001 e^{-2B_0}$, potentially extremely small. The tolerance covers a single scalar reading at the specified time. Timing uncertainty and control errors would need a further budget. The two-patch example differs from the exponential fibre used for the symbolic fourth-order check.

## 4. How to verify the enclosures

[The script](../../../papers/observation-2026-12-24/Inside-R109/Seed/interval.py) advances the polynomial system above, including $T'=1$. All interval endpoints are integers divided by $2^{100}$. Products, division by positive integers and conversion of rational steps round outwards. Given the interval state at the start of a step of size $h$, enlarge each component by $1/16$ to form a trial box. Check that the initial box plus $[0,h]$ times the interval vector field of that trial box is strictly inside it. By first exit this contains the entire solution over that step.

Repeated multiplication of truncated series and division of the coefficient at degree $j$ by $j+1$ gives normalized time derivatives. Evaluate Taylor coefficients through degree $d-1$ on the start box and bound the degree $d$ remainder coefficient on the entire trial box. Horner evaluation with outward rounding encloses each endpoint by Taylor's theorem. Runs with 32 steps at order 8 and 48 steps at order 9 give the same displayed enclosures. They share code. The proof relies on the displayed reduction and the correctness of the interval implementation, with no floating-point integration or extrapolation from the short-time asymptotic result.
