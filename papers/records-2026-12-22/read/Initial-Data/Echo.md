[All studies](../../ORDER.md) · [Original source](../../collection/Initial-Data/Echo.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Same initial gravity, different light echoes

[Guide](README.md) · [Wave preparation](Waves.md) · [Equations and intervals](../../collection/Initial-Data/echo.py) · [Output](../../collection/Initial-Data/echo.txt) · [Interactive graph](../../collection/Initial-Data/index.html)

Two classical universes have identical initial metric, expansion, full spacetime curvature and stress fields throughout the initial region. A local observer at the origin also starts with the same values and first derivatives of four scalar fields. A difference in their **spatial variation beyond first derivatives** becomes visible later in a light echo. The comparison illustrates an information loss in keeping only instantaneous total stress. Both histories use the same Einstein equations and the same matter model.

## 1. Gravitating preparations

In normalized units set $\Lambda=0,\ \kappa=3/2$. Choose a spatially flat Bianchi I patch
$$
 ds^2=-dt^2+A(t)^2dx^2+B(t)^2(dy^2+dz^2).
$$
Spatial flatness is a choice for this example. The spacetime itself is curved. For context on spatial gradients of free fields in homogeneous cosmology see [Thorsrud](https://arxiv.org/abs/1905.11456). Use four free massless real scalars. For $k=+1$ or $-1$, choose
$$
 \Phi=(r(t)\sin(kx),\ 1/k-r(t)\cos(kx),\ y,\ z),
 \qquad r(0)=1/k,\qquad \dot r(0)=-1 .
$$
The two-component vector depends on position. Its time and longitudinal derivatives are orthogonal, and their norms are spatially uniform. This is a special case of the bend in [Waves](Waves.md). The other two scalar gradients keep the initial data full rank. At $x=0$ the first two scalar values initially vanish and their first derivatives are identical for both signs. For example the second scalar has initial second spatial derivative $k$ at that location. A measurement of that derivative would already separate the cases. Identical *complete* Cauchy data for matter are not being claimed.

Use $H=\dot A/A$, $K=\dot B/B$, $\Theta=H+2K$, $U=kr/A$, $V=-\dot r$, $C=1/B$. Initially $A,B,H,K,U,V,C$ are all one. Stress in an orthonormal frame has zero flux and
$$
 \rho=(V^2+U^2+2C^2)/2,\quad
 p_x=(V^2+U^2-2C^2)/2,\quad
 p_y=p_z=(V^2-U^2)/2 .
$$
The two initial universes therefore both have $\rho=2$ and zero pressure. The first two wave equations reduce to $\ddot r+\Theta\dot r+k^2r/A^2=0$. The last two are satisfied identically. For each spatial scale factor the orthonormal Ricci component is its rate derivative plus $\Theta$ times its rate. The trace-reversed scalar stress is the Gram matrix of the field gradients. The full system becomes
$$
 \dot H=\kappa U^2-\Theta H,\quad \dot K=\kappa C^2-\Theta K,\quad
 \dot U=-HU-(k/A)V,\quad\dot V=-\Theta V+(k/A)U,\quad\dot C=-KC .
$$
The momentum equations vanish. The remaining constraint is $Z=2HK+K^2-\kappa\rho=0$. Direct differentiation gives $\dot Z=-2\Theta Z$. It holds initially and thereafter. Thus each solution is self-consistent, including the stress of all four fields. The spatial and mixed curvature entries depend on $H,K$, and the electric entries on their first derivatives as well. All these agree initially.

## 2. What can an observer measure?

Write $\Delta$ for the $k=-1$ result minus the $k=+1$ result. At the initial point $\Delta\dot U=2$, so
$$
 \Delta\ddot H=\Delta A^{(3)}=4\kappa=6 .
$$
Meanwhile $\Delta B^{(3)}=0$. The difference in longitudinal length scales starts as $t^3$. An observer at $x=0$ sends a test flash at $t=0$ to a freely falling mirror at $x=d$. It is reflected immediately. Define $s=\int_0^t A^{-1}dt$. Outward and returning null paths have $dx/ds=\pm1$, so the echo arrives at $s=2d$.

The emitter measures its own proper time $T(s)$ with $T'=A$. Spatial translation symmetry conserves covariant longitudinal momentum along each ray. Reflection reverses it at fixed magnitude in the mirror frame. Thus the returned frequency divided by the emitted one is $f=1/A(T(s))$. As $s$ decreases to zero,
$$
 T_-(s)-T_+(s)=s^4/4+O(s^5),\qquad
 f_+(s)-f_-(s)=s^3+O(s^4).
$$
Indeed multiplying time derivatives by $A$ to form $s$ derivatives preserves the leading third derivative difference in $A$ since $A(0)=1$ and lower derivatives agree. Integrating or taking the reciprocal gives the two orders. The apparatus and pulse are ideal test bodies here. Adding their finite energy to these homogeneous solutions would require a further calculation.

## 3. A certified short path

For $d=1/50$, outward bounds in normalized units from [the calculation](../../collection/Initial-Data/echo.txt) are

| Reading | Lower | Upper |
|---|---:|---:|
| Return time for $+$ | 0.040805171469 | 0.040805171470 |
| Return time for $-$ | 0.040805811368 | 0.040805811369 |
| Later minus earlier | 0.000000639899 | 0.000000639900 |
| Higher minus lower frequency fraction | 0.000059110369 | 0.000059110370 |

An absolute timing error up to $0.0000003$ still permits a decision at threshold $0.04080549$. This is a model tolerance at known distance with exact preparations. It gives no laboratory noise estimate.

For a check independent of time stepping, multiply the differential system by $A$ and differentiate in $s$. The resulting polynomial system for $A,B,H,K,U,V,C,T$ has terms of degree one or three. All initial magnitudes are at most one. In each equation the sum of absolute coefficients is at most $11/2$. The coefficientwise majorant $Y'=(11/2)Y^3,\ Y(0)=1$ works by induction in Taylor order, since $Y^3$ dominates $Y$ coefficientwise. Its solution $(1-11s)^{-1/2}$ has coefficients at most $11^j$ in order $j$. The series converge absolutely for $11|s|<1$ and termwise differentiation there solves the initial value problem. The script uses exact rational convolution through degree 40 and bounds each omitted tail by $(11s)^{41}/(1-11s)$. At $s=1/25$ the same majorant gives $|A-1|,|B-1|\le Y-1<1$ on the path. Inverting the positive enclosures and subtracting outward gives the table. Longer paths in the graph are numerical integrations. Their sampled constraint residuals stay below $2\times10^{-11}$.

The prediction distinguishes **initial preparations** inside a known law. No disagreement with Einstein gravity or observation of new matter has been established. A reader with a record restricted to the initial geometry and total stress cannot predict the echo uniquely. A reader with the underlying field profile can. There is no violation of determinism.
