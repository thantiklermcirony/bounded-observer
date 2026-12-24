[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R111/Meter/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A signal with no preset midpoint or beam subtraction

[Research guide](../README.md) · [Preparation](../../Inside-R110/Through/README.md) · [Loaded evolution](../../../../papers/observation-2026-12-24/Inside-R111/Meter/loaded.py) · [Bounds](../../../../papers/observation-2026-12-24/Inside-R111/Meter/loaded.txt) · [Register errors](Errors.md) · [Delivery](../Transfer/README.md)

## 1. The histories

Take the stationary preparation of R110 Through with two modifications. The stationary phase gate is replaced by the registers in section 5. Add two equally populated null streams travelling in opposite directions, with total load $\beta=1/1024$ as in [Transfer](../Transfer/README.md). The common register mass gives $\lambda=1/64$. All settings are independent of which sign arrives. Two transverse translations are symmetries. The line element is
$$
ds^2=L^2(-dT^2+dx^2)+A(dy^2+dz^2).
$$
The material measures transverse area stretch $A$ calibrated to one initially and longitudinal stretch $\ell=L/L_0$. Set $B=\log L$, $R=A'$, $`dj=d\tau/L_0=\ell\,dT`$ at a stationary material element. A prime denotes a $T$ derivative unless attached to an explicitly named kernel.

The [field model](../../Inside-R110/Main/README.md) uses $`d\phi^2+e^{-\phi}dX^2+dw^2+H\,dZ^2`$ with $Z=x$ locally. In the unsaturated region $H=H_0+f(\phi)e^w(X^3-X)$, $H_0=1/5$. The kinetic metric has a positive extension, and $f$ has compact support in the scalar clock value. The initial data at $T=1$ differ only in a compact sign seed. At $x=1.5$ the front first arrives at 2.25, finishes by 2.5 and leaves $X=\pm1$. Both histories have identical gravitational data up to $T=4$. The stationary rest energy and both beams are present from the beginning. Their early addition to $B$ is $(\lambda+\beta)(T-1)$, with the common initial additive constant chosen to match $L(4)=L_0$ in the inner slab. In particular $A=T$ before activation. No new data are inserted at 4.

After activation retain the material pressure switch $s_0(A)$ of [Through, section 1](../../Inside-R110/Through/README.md). For $|x|+T-4<3$ the homogeneous equations of that experiment hold with the added beam term
$$
R'=\lambda\ell s_0,\qquad
B'=\frac{3AE/4+\lambda(1-s_0+s_0\ell)+\beta}{R}-\frac R{4A},
\quad E=\phi'^2+e^{-\phi}X'^2+w'^2+H.
$$
The trace-reversed transverse source of the beams vanishes. The two fluxes cancel in the momentum constraint but their energies add. During the readout $s_0=1$. Differentiating the longitudinal equation using $E'=-2R(E-H)/A$ gives
$$
V=AB'-R/2,\qquad V'=\kappa A H+\beta,\qquad \kappa=3/2.
$$
Equivalently the difference of the longitudinal and transverse orthonormal Ricci components is $(\kappa H+\beta/A)/L^2$. No sensor couples to a Ricci component.

## 2. What has to be seen

[The directed calculation](../../../../papers/observation-2026-12-24/Inside-R111/Meter/loaded.py) uses [integer Taylor arithmetic](../../../../papers/observation-2026-12-24/Inside-R111/Meter/intervals.py). It adapts the earlier [interval method](../../Inside-R110/Main/Bounds.md) by including $\beta$ in both the first layer and every longitudinal constraint, integrating in $r=(\phi-\log4)/(3/20)$ until exit and in $A$ thereafter. In the initial layer $0\le r\le 2\cdot10^{-8}$, the pressure switch is enclosed by $[0,1]$. The trial box contains the entire step, with $dA/dr>1/2$ proving completion of the switch, as in [Through, section 5](../../Inside-R110/Through/README.md). The two resolutions use orders 10 and 11 with 200 and 256 active steps. Every step between endpoint area intervals permitting any intersection with the first window contributes its entire first-exit box. Increasing $A$ justifies omitting the other steps.

| Fact on the central solution | Plus seed | Minus seed |
|---|---:|---:|
| Area on exit from the interrogation | 4.740129046 to 4.740129047 | 4.882873983 to 4.882873985 |
| $H_0-H$ on $[4.75,4.77]$ | 0 | strictly between 0.0004 and 0.0011 |
| $H_0-H$ on $[4.91,4.93]$ and $[4.96,4.98]$ | 0 | 0 |

The [enclosures](../../../../papers/observation-2026-12-24/Inside-R111/Meter/loaded.txt) also ensure positive clock velocity, $0.99<\ell<3$ and $R<1.08$ until $A=5.2$. The inequality $R\ge1$ follows from its differential equation. The coupling remains unsaturated. Once inactive it stays inactive throughout this period. The table is specific to this loading and preparation.

## 3. Obtain the three numbers locally

The design uses three clocks with the same rate factor $c$ and a common longitudinal gain $a$. Both may independently lie in $[0.96,1.04]$. The area reference and the timing of the material switches are assumed accurate. For each window starting at $u=4.75,4.91,4.96$, respectively, start a local coordinate $q$ at zero. Set
$$
\frac{dq}{dj}=c h_u(A)A^{-3/2}.
$$
Here $h_u$ rises from zero to one on $[u+0.001,u+0.0015]$ via the quintic $10t^3-15t^4+6t^5$ on unit argument, remains one, then falls to zero by the reversed quintic on $[4.9805,4.981]$. Each clock has a compactly supported weighting function
$$
k(q)=[4t(1-t)]^6,\qquad t=(q-0.00025)/0.001
$$
on $0\le t\le1$, zero elsewhere. During the rise, $dq/dA\le1.04\cdot3/10$, so $q$ is below 0.00025 at the end of the rise. On the flat part $dq/dA\ge0.96\cdot0.99/(1.08\cdot11.2)$. The remaining 0.0185 of area before $u+0.02$ suffices to reach $q>0.00125$. Thus each weight lies entirely inside the required window, with $h_u=1$. The three moment registers on each clock finish by $A=4.98$. Clock motion outside their supports does not affect the answer.

Measure $F=a\ell/\sqrt A$ and form $W=A^{5/2}/(a\ell)$. In each window accumulate

```math
N=\int k''(q)F\,dq,\quad D=\int k(q)W\,dq,\quad M=\int k(q)W/A\,dq .
```

The programmed second derivative is that of the known gate. The instrument takes no derivatives of the incoming data. It uses local stretches, current clock coordinate and elapsed proper time. The [five-sample alternative](../Weak/README.md) explains how related information can be obtained from discrete samples.

Inside the support the two derivatives of the smooth physical signal satisfy
$$
\frac{dF}{dq}=\frac ac V,\qquad
\frac{d^2F}{dq^2}=\kappa (a/c)^2 W\left(H+\frac{\beta}{\kappa A}\right).
$$
Twice integrating by parts gives $\int k''F=\int k F''$ since $k$ and $k'$ vanish at both ends. This step is [checked for real interval integrals in Lean](../../../../papers/observation-2026-12-24/Inside-R111/Bridge.lean). For $X_i=M_i/D_i$, $Y_i=N_i/(\kappa D_i)$ and $G=(a/c)^2$, it follows that

```math
Y_i=G\bar H_i+G(\beta/\kappa)X_i,\qquad
\bar H_i=\int kWH\,dq/D_i.
```

Here $X_i$ is an averaged reciprocal area and has no relation to the writing field $X$. The weights defining $\bar H_i$ are nonnegative and have nonzero total mass. Both gain errors can change the weights. The enclosure over the whole window is why the result survives that change.

## 4. What the observer can infer

For the two late readings the pairs $(X_i,Y_i)$ lie on the same straight line with intercept $GH_0$ and slope $G\beta/\kappa$. This line is fitted from the measurements. Since $X_1>X_2>X_3$, the instrument computes
$$
C = Y_2+\frac{X_1-X_2}{X_2-X_3}(Y_2-Y_3)-Y_1=G(H_0-\bar H_1).
$$
No values of the beam intensity, baseline $H_0$, predicted durations or gains are used on the left. The beam term is eliminated because of its specific reciprocal-area dependence. A third reading is necessary to reject an **arbitrary affine** background with unconstrained intercept and slope using distinct abscissas. Any two observations with distinct abscissas fit a line. This is not a minimum number for binary classification with prior bounds on the slope. The [two-window test](../Weak/README.md) uses such bounds.

Send the phase $\theta=3750 C$. For the plus seed it is zero. For the minus seed it lies between 1.2 and 4.95 radians, since $`0.8<G<1.2`$. The bounds and the choice of windows use knowledge of the class of responses. The instrument still requires a calibrated area and matched rates between operations.

## 5. Include the registers in the stationary material

One way to generate these integrals is to use four classical canonical pairs per window. Their positions are $q,N,D,M$ and their momenta $P_i$ start at zero. Write the vector of position rates in $j$ units, ordered as above, as
$$
f=c h_u(A)A^{-3/2}(1,k''F,kW,kW/A).
$$
Use a single material energy per element with $m L_0=10^{18}$, $\kappa n m L_0=1/64$ where $n$ is the coordinate density. This mass normalization changes the element density from R110 while keeping $\lambda$ fixed. The Hamiltonian is
$$
L_0 {\cal H}=mL_0[(1-s_0)/\ell+s_0]
                   +\sum_{i=1}^{12}\tanh(P_i) f_i .
$$
Use standard canonical kinetic terms $`\sum P_i\,dq_i`$ in the action. Hamilton's equations preserve $P_i=0$ exactly and give the prescribed rates. The added energy and its stretch derivatives vanish on this prepared trajectory. The receiver spins and beam couplings in [Transfer](../Transfer/README.md) have zero conjugate source on the same solution. Consequently the original stress equations, including the stationary material mass, apply. Wherever the phase formula is used in a coupling, choose smooth bounded extensions of the reciprocals outside the certified denominator bands. Contact is spatially and temporally confined, beginning after the moments freeze. There is no singular use of an initial zero denominator.

Even for arbitrary register momenta, at the stated event stretches the auxiliary energy is bounded by using $|\tanh P_i|\le1$. At fixed positions the rates contain at most one power of $\ell$ or its inverse. For $4.75\le A\le5$, $|F|<1.5$, $W<60$, $|k''|\le528\cdot10^6$ and $|A\partial_A(c h_u A^{-3/2})|<3000$. Thus each rate, its scaled longitudinal derivative and its scaled area derivative are bounded in magnitude by $3\cdot10^{12}$. The sum is below $10^{-3}$ of the rest term in this region. Via the [material work law](../../Inside-R110/Through/README.md) these are bounds on the additional density and directional pressures in rest-density units. During the earlier pressure switch all added rates vanish. The original switch estimate applies with the spin term removed. This check is on a fixed range of stretches.

The canonical model uses prepared, reversible internal coordinates with continuous precision and a specified stretch-dependent energy. It supplies neither a microscopic realization nor a cost bound for preparation, maintenance or reset. A nonzero momentum multiplies the corresponding velocity by $\mathrm{sech}^2 P_i$ and can feed other momenta through derivatives of the rates. The effect of such perturbations on the full coupled system remains open. [Errors](Errors.md) treats particular measurement errors on the stated mean histories.
