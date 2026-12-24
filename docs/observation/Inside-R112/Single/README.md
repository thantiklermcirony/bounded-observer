[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R112/Single/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# An explicit nonlinear bound for one transverse field

[R112](../README.md) · [Launch and matter](../../Inside-R111/Nonlinear/README.md) · [Linear pulse](../../Inside-R111/Across/README.md) · [Coefficient checks](../../../../papers/observation-2026-12-24/Inside-R112/Single/check.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R112/Single/results.txt)

**Result.** For the single real field $X$ with launch amplitude $10^{-10}$ the two classes $0\le\eta\le1$ and $10\le\eta\le12$ remain distinguishable at elapsed proper time $0.541\pm0.009$ with absolute field error at most $1.5\cdot10^{-11}$. The decision rule is to choose the low class if the change in $X$ exceeds $10^{-10}/6$. The gravitational response is included. The ideal geodesic reader has no stress. The pulse is a sheet uniform in $x,z$ on a finite torus. This restriction permits a quantitative result where the earlier three-dimensional argument gave an unspecified small interval.

The main step is to use the exact conserved current of $X$ to estimate the waveform. This removes a derivative of the narrow pulse from the error bound.

## 1. Initial data and exact reduction

Use the [R111 scalar action and winding periods](../../Inside-R111/Nonlinear/README.md), $\kappa=3/2$, $q^2=1/96$, $U=qx$, $Z=x$, and the dormant field $w=0$. Keep the same initial slice $T=3$, $X=\sigma=\pm1$, with $f$ supported on $[-0.006,0]$ as in [Across](../../Inside-R111/Across/README.md), omitting both spectator cutoffs. Take
$$
X_T=\epsilon f(y),\qquad
\phi_T=\tfrac13\sqrt{1-3\epsilon^2 f(y)^2},\qquad 0<\epsilon\le10^{-10}.
$$
All other initial data are unchanged. The launch identity $\phi_T^2+X_T^2/3=1/9$, zero initial flux and vanishing three-form preserve the Einstein constraints exactly.

Use conformal coordinates on the $t,y$ plane,
$$
ds^2=e^{2a}(-dt^2+dy^2)+e^{2b}dx^2+e^{2d}dz^2 .
$$
A bar denotes the background. Set $t(3)=0$, $dt/dT=c_0=L/\sqrt T$ with $L$ from Across. The background is
$$
\bar a=\bar d=\tfrac12\log T,\quad \bar b=\log L,\quad
\bar\phi=\log T,\quad \bar X=\sigma,\quad \bar Y=qT .
$$
Divide the launch velocities by $c_0(3)$ to get the $t$ velocities. In the perturbed problem $T(t)$ merely labels coordinates. The observation uses proper time. The common slab ends at $t(3.27)<0.34$.

Put $s=(a,b,d,\phi,X,Y)$, $v=s_t$, $p=s_y$, $[i,j]=v_i v_j-p_i p_j$ and $\Box=\partial_t^2-\partial_y^2$. Define
$$
r=e^{b+d},\quad E=e^{-\phi},\quad P=e^{2(a-b)},\quad W=P(1/5+q^2E),\quad
\lambda=\eta e^{-2a-2b},\qquad D=v_\phi p_X-p_\phi v_X.
$$
The matter action density reduces to
$$
\tfrac r2\big([\phi,\phi]+E([X,X]+[Y,Y])-W+\lambda D^2\big).
$$
The winding equations hold by $x$ independence of the currents along $x$. The trace-reversed three-form stress has only a $zz$ component, equal to $e^{2d-2a}\lambda D^2$. For the metric above, $`e^{2a-2b}\mathrm{Ric}_{xx}=\Box b+[b+d,b]`$, and similarly for $d,z$. Also $`\mathrm{Ric}_{tt}-\mathrm{Ric}_{yy}=-2\Box a-\Box(b+d)-[b,b]-[d,d]`$. Thus

```math
\begin{aligned}
\Box b&=-[b+d,b]+\kappa W,\\
\Box d&=-[b+d,d]+\kappa\lambda D^2,\\
\Box a&=[b,d]-\tfrac\kappa2\big(W+\lambda D^2+[\phi,\phi]+E([X,X]+[Y,Y])\big),\\
\Box Y&=-[b+d-\phi,Y].
\end{aligned}
```

The missing base Einstein equations propagate. Indeed the residual in trace-reversed form has only two equal diagonal base entries and the mixed base entry. It is trace free. Stress conservation and the contracted Bianchi identity give zero divergence. In null base coordinates this says the two null diagonal residuals multiplied by $r$ have zero derivative along the opposite null direction. Both vanish initially.

For the $(\phi,X)$ pair write
$$
A=(p_X,-p_\phi)^\top,\quad B=(-v_X,v_\phi)^\top,\quad
M=\mathrm{diag}(1,E),\quad h=-2a-b+d.
$$
For positive coupling $h$ differs from $\log(r\lambda)$ by a constant. Varying the reduced density, using $p_t=v_y$, gives on this pair

```math
\begin{aligned}
(M+\lambda AA^\top)v_t+\lambda(AB^\top+BA^\top)v_y-(M-\lambda BB^\top)p_y&=N,\\
N&=\binom{-[b+d,\phi]-E([X,X]+[Y,Y]-q^2P)/2}{-E[b+d-\phi,X]}
-\lambda D(h_t A+h_y B).
\end{aligned}
```

In particular the pair couples through the first derivatives of the other fields and its own principal coefficients.

## 2. A first-exit bound by characteristics

Write the equations solved for $S_t$ as
$$
S_t+Q(S)S_y=F(S),\qquad S=(s,v,p).
$$
Use vector maximum norms and induced row-sum norms. Work up to first exit from

```math
\|S-\bar S\|_\infty\le m=10^{-6},\qquad \|S_y\|_\infty\le n=0.0005.
```

The explicit background and $`1.154<c_0<4/3`$ give the following outward bounds,

```math
0.30\le E\le0.34,\quad 0<P\le0.751,\quad 0\le\lambda\le1.01,\quad
0.22\le v_\phi\le0.29,\quad |v_X|,\ |p_i|\le m,
```

```math
0<v_a,v_d<0.15,\qquad 0<v_b<0.6,\qquad 0<v_Y<0.09.
```

The switch at $\log4$ stays inactive. The two symmetric time blocks $M+\lambda AA^\top$ and $M-\lambda BB^\top$ are uniformly positive since $\lambda B^\top M^{-1}B<0.29$. Multiplying the compatibility equations by the latter gives a symmetric hyperbolic system. The local existence and continuation argument in [R111](../../Inside-R111/Nonlinear/README.md) applies in one space dimension. In particular the first-order $H^3$ energy stays finite on this box, since its differentiated estimate is linear in the energy with coefficient bounded by the state and first-derivative bounds. The initial $C^2$ piecewise polynomial profile is in $H^3$.

Here and below [check.py](../../../../papers/observation-2026-12-24/Inside-R112/Single/check.py) verifies scalar bounds with rational intervals. Its function **box** evaluates the equations and their directional derivatives on the displayed box. Supplying every tangent coordinate independently in $[-1,1]$ bounds the induced norm. For $DQ$ it also applies the matrix to an independent unit-box vector. The inverse of $M+\lambda AA^\top$ is evaluated by the rank-one formula. The bounds are

```math
\|F_S\|<3,\quad |F_{v_\phi}|<0.23,\quad
\|Q\|<1.4,\quad \|DQ\|<30 ,
```

where $F_{v_\phi}$ denotes the acceleration component of the source.

**A frame without a singularity at coincident speeds.** The coupled characteristic polynomial matrix is
$$
(c^2-1)M+\lambda(cA-B)(cA-B)^\top .
$$
Define $h_i(c)=v_i+c p_i$ and $j(c)=h_X(c)/h_\phi(c)$. For each unit speed $c=\pm1$ use polarization $k=(1,j(c))^\top$. For the positive and negative roots $c_+,c_-$ of
$$
c^2-1+\lambda\left(h_X(c)^2+h_\phi(c)^2/E\right)=0
$$
use $k=(-E j(c),1)^\top$. In each case the right column on $(v,p)$ is $(k,-k/c)^\top/2$ in block notation. Use the ordinary unit-speed columns for the four other waves and identity columns of speed zero for $s$. These form $R$, with $J=R^{-1}$. All propagating speeds have $0.84<|c|\le1$. At zero coupling the columns still diagonalize the system.

The estimates needed along any characteristic $\mathcal D=\partial_t+c_i\partial_y$ are

```math
\|R\|<1.2,\qquad \|J\|<2.01,\qquad
\|J|_{(s,v)}\|<1.01,\qquad \|\mathcal D J\|<0.67 .
```

The restricted norm applies to vectors with zero $p$ component. For reproducibility the steps in **frame** are as follows.

* Drop the off-diagonal polarizations, leaving the speeds unchanged, to obtain $R_0$. The difference has norm at most $12m$ since $|j|<10m$. The two inverse rows on $X$ are $2c_+(1,c_-)/(c_+-c_-)$ and $-2c_-(1,c_+)/(c_+-c_-)$. The root sum is $2\lambda A^\top M^{-1}B/(1+\lambda A^\top M^{-1}A)$, of magnitude below $3m$. Invert the small perturbation by the geometric-series bound.
* From $\mathcal D S=F+(c_i I-Q)S_y$ one has $|\mathcal D v_X|\le3m+2.4n$, $|\mathcal D v_\phi|\le0.23+2.4n$, $|\mathcal D p_i|\le2n$. Here the $X$ acceleration vanishes on the background. Implicit differentiation of the root equation gives $|\mathcal D c_\pm|<0.60$, using $|\mathcal D\log(\lambda/E)|\le1.8$ for positive coupling. Differentiating the sum formula gives $|\mathcal D(c_++c_-)|<0.003$. The polarization derivatives are below 0.011. The zero-coupling bounds follow directly.
* Consequently $`\|\mathcal D R_0^{-1}\|<0.605`$ and $`\|\mathcal D(R-R_0)\|<0.014`$. Differentiate $J=R_0^{-1}-R_0^{-1}(R-R_0)J$ to obtain the stated bound.

For $V=S-\bar S$ the source is $F(S)-F(\bar S)$ since $\bar S_y=0$. For $V=S_y$ it is $F_S V-DQ[V]V$. Both vanish in the $p$ rows. Transport each row of $JV$ along its own characteristic. The integral growth bound for its maximum norm has rate at most
$$
1.2\big(0.67+1.01(3+30n)\big)<4.5 .
$$
The growth factor is below 4.7 through the slab. At launch the two untransformed differences have norms at most $320\epsilon$ and $640000\epsilon$, with zero $p$ components. These follow from the explicit profile and the square root adjustment. Hence throughout,

```math
\boxed{\|S-\bar S\|_\infty\le1900\epsilon,\qquad
\|S_y\|_\infty\le3700000\epsilon .}
```

Both improve the first-exit bounds, proving continuation.

## 3. From the exact current to a waveform error

Write $m_o=1900\epsilon$, $J_X=rE$, $K=r\lambda$, $p_0=\bar v_\phi$ and $C=\sqrt{1-\eta/(T L^4)}$. The exact conservation law is
$$
\partial_t(J_X v_X-KD p_\phi)-\partial_y(J_X p_X-KD v_\phi)=0.
$$
Let $u_1$ be the unit linear pulse of Across in these coordinates. The finite transverse cutoffs there were identically one in the entire domain needed for the receiver. The uniform sheet gives the same linear reading. The difference $W_X=X-\sigma-\epsilon u_1$ has zero initial data and obeys
$$
\partial_t(\bar J_X W_{X,t})-\partial_y(\bar J_X C^2 W_{X,y})
=\partial_t f_1+\partial_y f_2 ,
$$
$$
f_1=(\bar J_X-J_X)v_X+KD p_\phi,\quad
f_2=(J_X-\bar J_X)p_X-KD v_\phi+\bar K p_0^2 p_X .
$$
Indeed $\bar J_X=c_0$ and $\bar K p_0^2/\bar J_X=1-C^2$. Since $J_X\le1.34$, $K\le4.5$, their changes are at most $4.02m_o$ and $18m_o$. Expanding $D$ gives $|f_1|\le6m_o^2$, $|f_2|\le12m_o^2$, and $f_1(0)=0$.

Set $`\rho=\int_0^t C\,dt`$, $H=\sqrt{\bar J_X C}$, $V=H W_X$. This is the same travel coordinate and multiplier as [Across section 2](../../Inside-R111/Across/README.md). The transformed equation is
$$
V_{\rho\rho}-V_{yy}=(H_{\rho\rho}/H)V
+H^{-1}\big(\partial_\rho f_1+\partial_y(f_2/C)\big).
$$
There $\rho\le0.36$, $H\ge1$, $`|(1/H)_\rho|\le0.52`$ and $|H_{\rho\rho}/H|\le1.5$. Integrate over a backward wave cone with the one-half wave kernel. The potential contributes at most $`0.1\|V\|_\infty`$. Integrating the other terms by parts gives two side integrals for each flux and a volume term from $1/H$. The base term vanishes. Thus

```math
0.9\|V\|_\infty\le
\left(\rho_{\max}+0.52\rho_{\max}^2/2\right)\|f_1\|_\infty
+\rho_{\max}\|f_2\|_\infty/0.84 .
```

In particular $`\|W_X\|_\infty<10m_o^2`$. This estimate does not differentiate the flux error.

## 4. A clock on a falling path

Start the geodesic normal to the launch slice at the position of Across, $|y_0-0.29|\le0.0005$. Its $x,z$ momenta remain zero. Writing $u=dy/dt$ gives
$$
u'=-(1-u^2)(a_y+a_t u),\qquad d\tau/dt=e^a\sqrt{1-u^2}.
$$
Since $a_t>0$, $|u|\le t m_o$ and $|y-y_0|\le t^2m_o/2$. The proper time differs from the background at equal coordinate time by at most $0.7m_o$, using $e^a<2$. The background elapsed time at the end exceeds 0.589. At the test proper time the coordinate-time error is at most $0.7m_o/1.7$ since the background rate exceeds 1.7. Sampling the actual $X$ at the displaced event therefore adds less than $m_o^2$ by the state bound.

It follows that the normalized change differs from the linear reading by at most
$$
11(1900)^2\epsilon<0.004 .
$$
The linear reading is greater than $1/3$ in the low class and zero in the high class. This proves the initial claim since $0.15+0.004<1/6$. Exact nonlinear silence and an exact nonlinear front have not been established.

**A measurement of the coupling.** The same comparison holds at every proper time from 0 to 0.585. At its upper end the linear pulse covers even the far edge for every allowed placement and $\eta$. Indeed $r_{12}(3.27)>0.30268$ in the notation of Across, the upper bound on the endpoint proper time is 0.58966, and the background transverse coordinate speed per proper time is at most $2/3$. Take the same $10^{-10}$ launch and a continuous reading with absolute error at most $5\cdot10^{-13}$. The total normalized deviation from the linear trace is below $0.004+0.005<0.01$. A crossing of $1/6$ in normalized units exists. With its proper time measured to 0.001, [the finite-crossing inversion](../../Inside-R111/Across/README.md) gives $|\widehat\eta-\eta|<0.78$ under the same calibration assumptions. This uses no identification of the nonlinear front.

Run **python -B check.py** with the standard library. The script checks inequalities in the written argument. There is no discretized nonlinear evolution or experimental data. The amplitude is a sufficient value in the fixed units and the noise allowance is a requirement on a supplied reader. Pulse preparation, reader construction and the extension to compact support in all three spatial directions remain separate problems.
