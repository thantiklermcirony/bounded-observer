[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R110/Main/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# An autonomous interrogation inside spatial Einstein gravity

[R110](../README.md) · [What the pointer measures](Identity.md) · [Carrier](Carrier.md) · [Numerical proof](Bounds.md)

## 1. A definite question

Can a finite seed leave two records with identical gravitational histories, and can a device in the original initial data later tell them apart? In this particular Einstein–matter system it can. It uses the energy of a spatial gradient and an evolving local field. No velocities are changed by hand after initialization.

The answer has a precise limitation. The device is a material interaction specified as part of the action. It comes with an initial gradient, a calibrated field scale and a prepared carrier. This construction addresses their mutual consistency. It does not explain how such matter first forms.

## 2. Equations and preparation

Take $c=\hbar=1$, $\kappa=8\pi G=3/2$ in model units, two compact transverse directions of coordinate area $\mathcal A$ and $T\ge1$. Use
$$
ds^2=e^{2B(T,x)}(-dT^2+dx^2)+T(dy^2+dz^2).
$$
Thus $T$ can be specified by the area of the symmetry orbits. The matter fields $\Psi=(\phi,X,w,Z)$ have action $`-\tfrac12\int\sqrt{-g}\,G_{ij}g^{ab}\partial_a\Psi^i\partial_b\Psi^j`$ and kinetic metric
$$
d\Sigma^2=d\phi^2+e^{-\phi}dX^2+dw^2+H(\phi,X,w)dZ^2 .
$$
Here $\phi$ times the interrogation, $X$ carries the stored sign, $w$ is a second field initially blank, and $Z$ labels the material along the device. The coordinate $z$ on the torus is unrelated to $Z$. Define
$$
r=(\phi-\log 4)/d,\quad d=3/20,\quad
f=\alpha[4r(1-r)]^3\quad(0\le r\le1)
$$
and $f=0$ outside. Take $\alpha=3/10$ and
$$
g(X)=X^3-X,\qquad H=H_0+\Sigma(f e^w g(X)),\qquad H_0=1/5 .
$$
Take $\Sigma$ to be the integral from zero of a smooth cutoff between zero and one, one for $|s|\le0.15$ and zero for $|s|\ge0.19$. This keeps the kinetic metric positive everywhere. [Bounds](Bounds.md) verifies that the central solution uses the identity region. The clock function is twice continuously differentiable across both joins. There is no explicit coordinate time in the material law.

For fields independent of $y,z$ put $W=\Psi_T$, $S=\Psi_x$, $E=|W|^2+|S|^2$, $m=\langle W,S\rangle$ in the target metric. Include a right-moving carrier with null matter stress $\rho(u)du^2/T$, $u=T-1-x$. Section [Carrier](Carrier.md) derives this term and its normalization. The coupled equations are
$$
D_TW=D_xS-W/T,\qquad D_TS=D_xW,
$$
$$
B_T=\frac{\kappa T}2 E-\frac1{4T}+\kappa\rho(u),\qquad
B_x=\kappa T m-\kappa\rho(u).
$$
In particular a common incoming packet changes the geometry even when its internal spin has no mean force. The wave map is independent of $B$ because $\sqrt{-g}g^{TT}=-T$ and $\sqrt{-g}g^{xx}=T$.

For verification, direct contraction gives

```math
\mathrm{Ric}_{TT}=-B_{TT}+B_{xx}+\frac{1}{2T^2}+\frac{B_T}{T},\quad
\mathrm{Ric}_{xx}=B_{TT}-B_{xx}+\frac{B_T}{T},\quad
\mathrm{Ric}_{Tx}=B_x/T .
```

The transverse components vanish. The wave equation implies $m_T=E_x/2-m/T$ and $E_T=2m_x-2|W|^2/T$. This proves compatibility of $B_T,B_x$ and the remaining Einstein equation. All spatial and time constraints hold. Only the two symmetry directions have been suppressed.

## 3. A finite seed, a material gradient and a moving quantum register

At $T=1$ take these data, identical for both experiments except for a compact sign seed.

* $\phi=0,\ \phi_T=1$. The second field starts with $w=w_T=0$.
* $Z=x$ on $[-6,6]$ and $Z_T=0$. Continue smoothly with bounded nonnegative derivative to constants beyond $|x|=7$. Take its continued values outside the read window.
* Use a monotone step $F$ from zero at $-1/4$ to one at 0. For example on that interval take $F=10s^3-15s^4+6s^5$, $s=1+4u$, using $u$ as the argument. Set $X$ and $X_T$ to the initial value and derivative of
$$
X=\sigma\left[F(T-1-x)+F(T-1+x)-1\right],\qquad \sigma=\pm1 .
$$
* Place the [moving register](Carrier.md) on incoming rays with $u$ close to 2.54, centred initially at $x=-2.54$. Its preparation is independent of the sign.

Integrate the $B_x$ constraint with a common normalization, and take $B_T$ from the other constraint. There is no adjustable initial metric sign. All additional initial gradients, front and carrier energies are integrable on the slice, with fixed finite torus area. The homogeneous scalar background has infinite total energy on the noncompact line.

Until $T=4$ in the relevant initial domain, $\phi=\log T$, $w=0$, $Z=x$ and the displayed formula for $X$ is exact. The derivatives of its two fronts do not overlap because the two arguments sum to $2(T-1)\ge0$. Hence its gradient is null on each front. Its source for $\phi$ vanishes, and $Te^{-\phi}=1$ gives an ordinary longitudinal wave equation. The constant $Z$ coefficient causes no acceleration of $\phi$. The clock function and its first two derivatives start at zero.

Write $\Phi'=\kappa(F')^2$, $\Phi(-\infty)=0$, $\epsilon=\Phi(0)$ and $N'=\kappa\rho$, $N(-\infty)=0$. On this domain the exact metric function is
$$
B=\tfrac12\log T+\tfrac3{40}(T^2-1)
+\Phi(T-1-x)+\Phi(T-1+x)-\epsilon+N(u).
$$
The gradient term has derivative $3T/20$. The two signs give exactly the same $B$. At $x=1.5$ the record is initially blank. The front reaches that station at $T=2.25$ and the sign is fully written by $T=2.5$. It persists there without further input until the clock field activates the interrogation. The label $\sigma$ is never a parameter in the subsequent dynamics.

For completeness, finite propagation in $x$ follows by integrating $D_{T\mp x}(W\pm S)=-W/T$ along the two null directions, with $D_{T\mp x}=D_T\mp D_x$. The norm on a characteristic is controlled by the integral of the maximum of the two norms divided by $T$. The initial supremum therefore grows by at most a factor $T$ on a strip starting at 1. This bounds the values of $\phi,w,Z$ and then $X$ over finite intervals by the lower metric bounds on that range. In local coordinates the characteristic equations are semilinear with locally Lipschitz source. Iteration on short strips gives the unique solution, and differentiating once controls the classical derivatives by linear estimates. Integrate the compatible constraints for $B$. The uniform preparation regions suffice by finite propagation. The data do not have to be continued with an infinite gradient.

## 4. No restart at the probe time

On $T=4$ the slab $|x|<3$ has $\phi=\log4,\ X=\sigma,\ w=0,\ Z=x$. Except for $\phi_T=1/4$ the time derivatives vanish. In the diamond $|x|+T-4<3$ a unique continuation has $Z=x$, with $\phi,X,w$ spatially uniform. Indeed $\partial_x(TH Z_x)=0$ there and the other equations involve only $Z_x=1$. The incoming packet can make $B$ inhomogeneous without changing this reduction.

Write $p=\phi_T$, $v=X_T$, $b=w_T$ and $\bar B=B-N(u)$. The remaining equations, where the cap is inactive, are

```math
\begin{aligned}
p'&=-p/T-e^{-\phi}v^2/2-f_\phi e^w g/2,\\
v'&=(p-1/T)v-e^\phi f e^w(3X^2-1)/2,\\
b'&=-b/T-f e^w g/2,\\
\bar B'&=\tfrac34 T (p^2+e^{-\phi}v^2+b^2+H)-1/(4T).
\end{aligned}
```

This is a restriction of the original system. At the moment of activation the coupling has $g(\pm1)=0$ and $g'(\pm1)=2$. The initial push in $X$ is identical at equal displacement zero. As motion develops, the differing curvature of the coupling changes the response. The clock, writing field, gradient and output all exert stress. The record is disturbed in the read.

## 5. What is now available locally?

On the central solution the clock passes through the entire interaction interval. There is a precise secondary record
$$
P=T w_T,\qquad P'=-T f e^w g/2 .
$$
Both probes end before $T=4.9$. Through $T=5$ the pointer $P$ stays constant, even though $w$ is still moving. The interval proof gives the following conservative bands.

| Seed sign | End of interaction | Stored $P$ | Normalized duration $J$ |
|---|---:|---:|---:|
| $+1$ | 4.73449 to 4.73450 | 0.009206599 to 0.009206601 | 1.502829 to 1.502831 |
| $-1$ | 4.87231 to 4.87232 | 0.012291826 to 0.012291828 | 1.502397 to 1.502399 |

Here $`J=\int_4^5 \exp(\bar B(T)-\bar B(4))\,dT`$. This is normalized proper time at the fixed station $x=1.5$, since the incoming carrier has not reached that coordinate by 5. The [identity](Identity.md) gives the exact relation between the output and the geometry. The [carrier](Carrier.md) reads the pointer over a finite interval before 5 and retains a decision in a quantum spin. The [quantum clock](../Quantum/README.md) explores a different readout of proper time with its own loading. Its gravitating example uses different initial data.

A stronger setting is not guaranteed to work. In the negative branch at $\alpha=1/2$ the clock turns back before reaching the far edge of the interaction region. This prevents the same inference based on one monotone passage. The [bounds](Bounds.md) include that failed test. They do not rule out all later recovery.
