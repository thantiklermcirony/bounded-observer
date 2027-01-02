# The first spatial modes of a gravitating reader

**R597 · Two Killing fields, one spatial direction and both Einstein constraints**

[Forward equations](waves.py) · [Diagnostics](waves.txt) · [Reverse calculation](Reverse.md) · [Record bound](Band.md) · [Independent optical test](Witness.md)

R596 retained only global coordinates. Here pressure may vary along the twist axis. The transverse metric develops both polarizations, the gas moves, the null streams respond and the reader accelerates. A term that is tiny for a single Fourier wave can survive when the available wavelengths grow with the length of the room.

This is a first variation about the six [R595 histories](../Draft-R595/Material.md), followed by quantization of the constrained quadratic response. The optical launch inverse in Witness uses finite classical data. For context on the symmetry and use of area time see [Andréasson, Rendall and Weaver](https://arxiv.org/abs/gr-qc/0211063). Their matter and existence results are not assumed for this extra material.

## 1. Geometry

Write the positive spatial metric as a transverse block $g$ in the rotating coframe of [R594](../Draft-R594/Signal.md) and axial entry $e^{2u}$. Work in synchronous proper time with the initial slice fixed. Set

```math
 J=\begin{pmatrix}0&2\\-2&0\end{pmatrix},\quad
 \mathcal D g=g_z+gJ-Jg,\quad
 L=\tfrac12 g^{-1}\mathcal D g,\quad K=\tfrac12 g^{-1}\dot g,\quad B=\dot u .
```

The derivative $\mathcal D$ also acts on mixed matrices. Write $U=\mathrm{tr} L$, $\theta=\mathrm{tr}K+B$, $V=e^u\sqrt{\det g}$. The coframe rotation accounts for the commutator. Computing the spatial connection as in [Witness](Witness.md) gives
$$
 R_T=-e^{-2u}(\mathcal D L+(U-u_z)L),\qquad
 R_z=-e^{-2u}(U_z+\mathrm{tr}(L^2)-u_z U).
$$
Let $\rho,P_T,P_z,j$ denote total energy density, mixed transverse pressures, axial pressure and positive axial momentum density with lower spatial index. Put $s=\rho-\mathrm{tr}P_T-P_z$. The evolution and constraints are
$$
 \dot K=-\theta K-R_T+\kappa(P_T+sI/2),\qquad
 \dot B=-\theta B-R_z+\kappa(P_z+s/2),
$$
$$
 \mathrm{tr} R_T+R_z+\theta^2-\mathrm{tr}(K^2)-B^2=2\kappa\rho,\qquad
 -\partial_z\mathrm{tr}K+UB-\mathrm{tr}(LK)+\kappa j=0 .
$$
The paired transverse signs make the other momentum constraints vanish. No transverse momentum flux or off-block metric is supplied. The transverse block need not remain diagonal.

## 2. The currents

For a stream with mass squared 0 or 1, transverse coframe momentum $q$, longitudinal momentum $p$, set $v=g^{-1}q$,
$$
 E^2=m_g^2+q^Tv+e^{-2u}p^2,\qquad W=e^{-2u}p/E .
$$
With $\mathcal T=\partial_t+W\partial_z$, the transverse coordinate momenta are constant along the stream. The canonical equations are
$$
 \mathcal T q=WJq,\qquad
 \mathcal T p=(q^T L v+e^{-2u}p^2u_z)/E .
$$
A stream with conserved number per coordinate volume $w$ contributes
$$
 (\rho,P_T,P_z,j)=\frac wV(E,v q^T/E,e^{-2u}p^2/E,p).
$$
The local $w$ obeys $\partial_t w+\partial_z(w W)=0$. For an infinitesimal longitudinal displacement $\xi$ and momentum variation $p_1$ in the uniform background, $\delta w=-w\xi_z$, $\delta q=\xi Jq$, $\mathcal T_0\xi=\delta W$ and $\mathcal T_0 p_1=\delta(\mathcal T p)$ with the right side obtained from the force above. These relations include compression and streaming. At launch take transverse pairs $\pm(1,\epsilon)$, $p=\pm1$, of weight $1+\beta\epsilon p$. Axial rays have $q=0$, $p=\pm1$ and weight $45/128$ each.

For the reader let $D=1/V$ on the background, $f=(D-3/8)^2$ on the active side, $a=1/16$, $m=999/1024$, $\mu=m+a(f+Df')$. The independent comoving coefficient perturbation $A(z)$ is conserved to first order. The reader displacement $R$ and its momentum $P$ per initial coordinate volume obey
$$
 \delta D=D(-R_z-\delta\log V),\quad
 \dot R=e^{-2u}P/\mu,\quad \dot P=-\partial_z\delta p_r/D ,
$$
$$
 \delta\rho_r=\mu\delta D+Df A,\quad
 \delta p_r=D^2 f' A+a(2Df'+D^2 f'')\delta D,\qquad \delta j_r=DP .
$$
These follow by varying the [comoving action](../Draft-R595/Material.md), or from number conservation and axial momentum conservation. Pressure acts equally in all three spatial directions. The [fixed-metric calculation](Sound.md) gives the purely mechanical part of the same displacement equation.

The recorded proper-time action changes by

```math
 \delta S=\int_0^{t_f} f'(D)\delta D\,dt .
```

Background density has no spatial gradient, and velocity time dilation is second order about rest. The moving upper endpoint drops out since $f(3/8)=0$. A crossing that occurs slightly earlier or later changes the integrated response only at higher order. After crossing the internal generator becomes a scalar on the expanding background.

## 3. Physical launch variables for a wave

Use $e^{ilz}$, $l\ne0$. Fix initial area of the Killing orbits and proper axial distance on the slice. The first condition fixes the time displacement because $\mathrm{tr}K=9/4$ at launch, and the second fixes the nonconstant spatial relabeling. We then use unit lapse and zero shift. At launch $g=I,u=0$. Write

```math
 h=\delta g=h_1 E_1+h_2 E_2,\quad
 E_1=\mathrm{diag}(1,-1),\quad E_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
```

Canonical momenta for the metric are $\Pi_g=V(K-\theta I)g^{-1}/(2\kappa)$, $\Pi_u=V(B-\theta)/\kappa$. Pair the full matrices by component contraction. Write
$$
 \delta K=\kappa(\pi_1 E_1+\pi_2 E_2)+\tau I/2+(Kh-hK)/2 .
$$
The commutator makes $\delta(gK)$ symmetric. Substitution into the symplectic form gives $\sum_i dh_i\wedge d\pi_i$ on the launch slice. Terms proportional to $h$ in $\delta\Pi_g$ have a symmetric bilinear pairing with another $h$. The trace part pairs to zero. The matter pairs are $`(\sqrt{w}\,\xi,\sqrt{w}\,p_1)`$ and $(R,P)$. The stream calculation is the longitudinal particle action with conserved transverse momenta fixed. The stream displacements refer to material labels, so the integrated canonical weight uses the initial number. A passive orthogonal change groups identically moving streams into their sum and differences. The latter decouple from the source at this order.

Set $\delta L=\mathcal D h/2$ at launch. The two constraints then give

```math
 \tau=\frac{\kappa\,\delta j-\mathrm{tr}(K\delta L)}{il},\qquad
 \delta B=\frac{\kappa\delta\rho+\mathrm{tr}(K\delta K)-\theta\tau}{\mathrm{tr}K}.
```

The scalar curvature variation vanishes there. For a pure level source at fixed material density this gives $\delta B=25A/432$. For the compensated pressure experiment include $-ilR=-25 A/69$. One must solve the homogeneous constraint separately. We use the R596 fixed-shear prescription for that sector. These are linear constrained data. Nonlinear extensions of arbitrary traveling-wave data on a compact space can require additional global momentum conditions.

## 4. Independent checks and the meaning of the response

Let $X$ denote all initial canonical pairs for the wave, let $\ell_l=\partial_{X}\delta S$ be a row, and let $K_l=\partial_A\delta S$. The code evolves the full fundamental matrix including the source column. For instance if $H=g^{-1}\delta g$, at a general time $\delta L=\mathcal D H/2+[L,H]$. The two solvers use $\delta g$ and $H$ respectively. They do not share the spatial evolution code.

Write the evolved coordinate and momentum variations as column matrices $Q_t,P_t$ including all the metric components before reduction, and let $e_A$ extract the source. With $s_t$ the row of integrated responses, the check is

```math
 Q_t^\dagger P_t-P_t^\dagger Q_t=
 \begin{pmatrix}J_{\rm can}&0\\0&0\end{pmatrix}
 + e_A^\dagger s_t-s_t^\dagger e_A.
```

It follows from the linearized canonical action. In material coordinates the parameter derivative of the Hamiltonian is the proper-time rate times $f$. Its mixed derivatives supply exactly the source in the antisymmetric pairing. Equivalently, add the parameter as a fixed coordinate and $-s_t$ as its conjugate momentum, and apply symplectic conservation. The clock and material labels are fixed at launch. Bulk changes in lapse that only relabel the same histories drop out of the observable.

The [forward check](waves.txt) tests this identity, both constraints and momentum symmetry at eleven times for each of six biases and four wavelengths. It checks both early optical coefficients of [Witness](Witness.md), the negative-frequency reflection, smaller integration steps and the homogeneous control. These are floating-point diagnostics. [Reverse](Reverse.md) separately encloses the coefficients entering the decision proof with rational bounds.

**Interpretation.** On the specified initial section the response gives the quadratic quantum channel by the forced canonical evolution argument of [R596](../Draft-R596/Limit.md). The interaction generator is linear in the initial canonical variables times the source and quadratic in that source. The ordered product of its displacements has scalar phase given by half the integrated source derivative $K_l$, including gravitational and matter response. More explicitly the parameter derivative of the interaction unitary, multiplied on the left by its adjoint and by $i h$, is the integrated Heisenberg source observable. Its linearized coefficients are $s_t$. Translation along the axis decouples distinct frequencies. Reflection along the axis combined with a transverse reflection preserves the twisted background and exchanges paired streams, so the cosine and sine responses have equal scalar $K_l$ and no antisymmetric cross term. The two linear generators at the final time commute. This also follows from the displayed pairing with two source columns. For this statement the final polynomial in the sources is evaluated on the active side at $t_f$, with the internal coupling off beyond it.

We quantize this **quadratic response** on the linear physical pairs, without imposing the full nonlinear constraints as quantum operators. These calculations establish neither a unique vacuum nor nonlinear control of all spatial perturbations. They omit other directions and transverse momenta that break the pairing, all modes outside the specified projection, microscopic fluid structure and interactions between bands. The nearly two-orders-of-magnitude difference between the spatial and homogeneous phase coefficients at higher frequencies must not be extrapolated to arbitrarily short distances.
