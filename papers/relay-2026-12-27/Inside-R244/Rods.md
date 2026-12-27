# When the pulse is gone, the rods remember

**Daniel John Murray · The Bounded Observer · R244 · Main result**

[Guide](README.md) · [Control proof](Common.md) · [The clock's cost](Gravity.md) · [Recovering the action](Pressure.md) · [Calculation](echo.py) · [Output](echo.txt)

**Can one preset interaction return the signal to rest under any of a finite set of laws and leave distinguishable readings in the material carrying it?**

Yes, locally in the classical model below. One interaction works whichever candidate is true. Its design uses the list, the starting conditions and the undisturbed solution. The answer is the change of one rod length relative to another per tick of a physical clock. The clock and geometry are allowed to change.

## 1 · Put the source inside

Take the R243 untilted expanding background and allow the transverse lengths to separate. Here are all the equations needed independently. Adopt Einstein gravity with coupling $\kappa>0$, signature $+---$, a canonical clock field $Y$ and material labels $X^1=x,X^2=y$ of period one. Use proper time $s$ and let

$$
 ds_{\rm geom}^2=ds^2-R_x^2 dx^2-R_y^2dy^2-R_z^2dz^2,\qquad
 H_i=\dot R_i/R_i,\quad V=R_xR_yR_z,\quad \vartheta=\dot V/V .
$$

The $z$ direction can also be periodic. Write $r_i=R_i^{-2}$, $b=(R_x R_y)^{-1}$ and $c=\dot Y>0$. Take a signal doublet with rotations and reflections in its internal plane,

$$
 n(X^1)=(\cos kX^1,\sin kX^1),\quad k=2\pi N,\quad N\in\mathbb Z_{>0},\qquad
 \psi=q(s)n(x).
$$

Time and spatial gradients point in orthogonal internal directions. The stress is homogeneous despite the varying field. Add a covariant interaction $f(Y)\sin(n(X^1)\cdot\psi)$ supported between two clock readings. This bounded coupling is a new input. Manufacturing a profile is a physical resource. The fixed action governs all its arguments. Nobody switches the source during the trial.

Set $M=-dX\cdot dX^{\mathsf T}$, $b=\sqrt{\det M}$, $C=d\psi\cdot d\psi^{\mathsf T}$, $J=dX\cdot d\psi^{\mathsf T}$ and $C_\parallel=C+J^{\mathsf T}M^{-1}J$. The dots between gradients are metric contractions. Use

$$
 {\cal L}=-\tfrac a2{\rm tr}M-Tb+\tfrac12 dY\cdot dY+
 F+f(Y)\sin(n(X^1)\cdot\psi),\quad a,T>0 .
$$

Set $h=\alpha+(1-\alpha)b$, $0<\alpha<1$. Two examples are

* The quadratic law $F=\frac12{\rm tr}[gC+(h-g)C_\parallel]$, with constant $`0<g\le\alpha`$.
* The contact law $F=\alpha[T-\sqrt{\det(TI-C)}]+(1-\alpha)b[T-\sqrt{\det(TI-C_\parallel)}]$. On its regular positive branch the weak stiffness is $g=\alpha$.

Use $K=\dot q^2$ and $L=k^2 r_x q^2$. On the pattern the two matrices have eigenvalues $(K,-L)$ and $(K,0)$ in the rotating frame. The examples reduce respectively to

$$
 F=(hK-gL)/2,\qquad
 F=T[\alpha(1-\sqrt{(1-K/T)(1+L/T)})+(1-\alpha)b(1-\sqrt{1-K/T})].
$$

The first is a chosen completion of a weak law. Only a regular neighborhood of zero signal is needed. [Pressure](Pressure.md) considers a wider positive family.

The time current of the signal points along $n$ and its spatial current along the tangent. Differentiating that tangent in $x$ produces the radial term. The label torque vanishes since $n'\cdot n=0$. All spatial label currents depend only on time. Their time components vanish since temporal and spatial signal gradients are orthogonal eigenvectors of the contraction matrices. Contractions with one time and one spatial index vanish also in metric variation. This checks the momentum, angular and material equations omitted in the diagonal ansatz for the actions given above.

## 2 · Solve the equations that measure the result

Evaluate $\mathcal L$ on the pattern, set $p=2F_K\dot q$ and $g_{\rm eff}=-2F_L$. Varying $Y,q$ gives

$$
 \partial_s(Vc)=Vf'(Y)\sin q,\qquad
 \partial_s(Vp)=V[f(Y)\cos q-g_{\rm eff}k^2r_x q].
$$

Lapse and length variations give the energy density and principal pressures

$$
 \rho=c^2+\dot q p-{\cal L},\quad P_z={\cal L},\quad
 P_y={\cal L}+a r_y+b(T-F_b),\quad
 P_x={\cal L}+a r_x+b(T-F_b)+g_{\rm eff} L .
$$

Indeed $P_i={\cal L}+\partial{\cal L}/\partial\log R_i$ at fixed velocities. The temporal constraint and spatial Ricci equations give

```math
 \sum_{i<j}H_iH_j=\kappa\rho,\qquad
 \dot H_i+\vartheta H_i=\kappa[P_i+(\rho-\sum_j P_j)/2].
```

The field equations imply $\dot\rho+\sum H_i(\rho+P_i)=0$, so the constraint defect obeys $\dot E=-2\vartheta E$. Impose zero initial defect. For background see [Adam et al. on Bianchi I cosmology](https://arxiv.org/abs/2411.08560).

Write $\sigma=\log(R_x/R_y)$. Subtraction eliminates the explicit interaction and clock pressure,

$$
 \boxed{\ddot\sigma+\vartheta\dot\sigma+
 2\kappa a b\sinh\sigma=\kappa g_{\rm eff} L.}
$$

Start at $\sigma=\dot\sigma=0$. At the end read

$$
 {\cal R}=\frac{d\log(R_x/R_y)}{dY}=\frac{H_x-H_y}{c}.
$$

The named axes are the physical windings. The ratio is independent of time coordinates. A nonzero value persists for an interval by continuity. The restoring term means it need not persist forever. Reading it requires access to the two lengths and the clock.

## 3 · One control for all candidates

Take a finite nonempty list of regular actions from §1, or smooth variants preserving the reduction with the same blank evolution, the same kinetic weight, symmetry under simultaneous signal and drive reversal, and pairwise distinct **constant** weak stiffnesses $g_i>0$. Start on a common regular blank with $q=p=0$, $R_x=R_y$, $H_x=H_y$ and $c>0$. Choose a short clock interval of length $\delta$. There exists a nonzero smooth common profile supported in its interior which, in **every** candidate,

1. drives the signal away from zero and returns both $q,p$ exactly to zero by the end,
2. leaves positive $\mathcal R_i$ strictly ordered by $g_i$.

This is a local existence theorem for each fixed finite list. It assumes continuous tuning. It gives no uniform tuning tolerance over increasingly close laws.

**Proof.** Set the origin of $Y$ at the initial surface. Use the clock as independent variable. For sufficiently small profiles this is regular by smooth dependence of the finite system, positive $F_K$ near the blank and $c>0$. To first order the entire metric and clock stay on the blank. At linear order the radial equation is

$$
 (B q')'+g_i Wq=J,\qquad
 B=Vhc,\quad W=V k^2r_x/c,\quad J=V f/c,
$$

where primes here denote $Y$ derivatives and all coefficients are on the blank. Set $A=W^{-1}\partial_Y(B\partial_Y)$. For $n$ candidates and a real smooth nonzero bump $\phi$ supported inside $(0,1)$ let

$$
 u_\delta(Y)=\delta^{2(n-1)}\phi(Y/\delta),\qquad
 J_0=W\prod_j(A+g_j)u_\delta,\quad
 q_i^{(1)}=\prod_{j\ne i}(A+g_j)u_\delta.
$$

These are compact returns. [Common](Common.md) proves that this construction gives all such linear drives. It also proves that the linear map from the common profile to the $2n$ terminal values is onto. Choose $2n$ smooth profile variations $f_j$ mapping to a basis. For the true coupled equations set

```math
 f=\epsilon\,cJ_0/V+\sum_j d_j f_j
```

using **blank** coefficients in the design. The terminal vector vanishes at zero. Its derivative in $d$ is invertible. The finite-dimensional implicit function theorem supplies one common vector $d(\epsilon)$ making every terminal pair exactly zero. Its derivative at zero vanishes because $J_0$ already returns at first order. Reversing the profile and the signal together leaves the other equations unchanged, so the correction is odd and $O(\epsilon^3)$. After the support, uniqueness keeps the signal at rest. This step treats backreaction and the timing change in the same equations.

**Why the retained readings differ.** Let $G(\delta,Y)$ send a unit impulse in the proper-time shear acceleration to the final proper-time shear rate, using the linearized blank equation. This continuous kernel is one on the diagonal. The second-order term is

```math
 {\cal R}_i=\epsilon^2 g_i \int_0^\delta
 \frac{\kappa k^2 r_x(Y)G(\delta,Y)}{c(\delta)c(Y)}
 (q_i^{(1)}(Y))^2\,dY+O_\delta(\epsilon^4).
```

All other fields change at second order and multiply terms already of that order in the shear equation. Under $Y=\delta v$, each operator $\delta^2(A+g_j)$ tends with all coefficients and their $v$ derivatives to $(B(0)/W(0))\partial_v^2$. Thus every $q_i^{(1)}(\delta v)$ tends uniformly to the **same** function $(B(0)/W(0))^{n-1}\phi^{(2n-2)}(v)$, which is nonzero. In particular

```math
 \lim_{\delta\downarrow0}\lim_{\epsilon\to0}
 \frac{{\cal R}_i}{\delta\epsilon^2}=
 g_i\,\frac{\kappa k^2r_x(0)}{c(0)^2}
 \left(\frac{B(0)}{W(0)}\right)^{2n-2}
 \int_0^1|\phi^{(2n-2)}|^2\,dv .
```

First choose a sufficiently small fixed $\delta$ to separate all the coefficients. Then choose a small nonzero amplitude for that interval. This proves the two assertions. The order matters. The leading unscaled drive grows like $\delta^{-2}$, and short control intervals can be badly conditioned. A signal of fixed size at arbitrarily short times is no consequence of this result.

## 4 · A finite example and a failed shortcut

Use $\kappa=1$, $a=T=\alpha=1/2$, $k=4\pi$, $R_i=c=1$ and $(H_x,H_y,H_z)=(1,1,1/4)$ initially. The temporal constraint reads $1.5=1.5$. Take $\delta=0.32$. Compare the quadratic $g=3/8$ with either a quadratic $g=1/2$ or the nonlinear contact action. Each comparison uses its own common profile.

The [numerical trial](echo.py) uses a separate five-parameter family $(1-x^2)^4\sum_{j=0}^4 c_j T_j(x)$ with Chebyshev polynomials on $x=2Y/\delta-1$, zero outside. It is $C^3$ at the ends. The terminal derivative has four nonzero singular values ranging from $0.12341$ to $0.00004596$. Normalize the coefficient along its unit null vector and solve four coupled terminal conditions. Both laws receive exactly the same coefficient array. Reintegrate at tighter tolerance and continue 12% past the end.

| Nonlinear comparison | $3/8$ quadratic | $1/2$ contact |
|---|---:|---:|
| Maximum sampled absolute amplitude at scale 20 | 0.00094234 | 0.00101481 |
| End reading in millionths | 6.36276 | 8.99929 |
| Later reading in millionths | 6.24538 | 8.83366 |

All twelve integrations had absolute constraint defect below $5\times10^{-10}$ and absolute terminal signal and momentum below $3\times10^{-10}$ on the sampled tail. Using the linear profile alone in the weaker law left $3.29\times10^{-6}$ residual at scale 20. The [output](echo.txt) rounds the coefficients. Recompute them for the residual test. These are floating-point diagnostics. The local existence proof gives no certified radius reaching scale 20.

## 5 · What the return means

This construction solves a classical task inside a specified gravitating system. A whole family of possible dynamics can be tested using one physical interaction. The geometry carries the answer even when the signal vanishes. The clock can also carry a cost, as the related linear coupling in [Gravity](Gravity.md) shows. [Dynamics](Dynamics.md) is a **different** construction on the prescribed quantum background. Its chronologically ordered sources have phases that require independent calibration.

Exact reversal of a classical signal does not establish that a quantum field, the metric and a controller can all be restored coherently. A model with no common short list, unknown coefficients varying with density, finite manufacturing resolution or inhomogeneous perturbations needs new tests. Neither the full action nor the Einstein equations have been derived from the exchange axiom here.
