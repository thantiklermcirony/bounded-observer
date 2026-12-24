# From a three-body decay to a round-trip clock reading

[R95 overview](../README.md) · [Independent calculation](check.py) · [Checked values](results.txt)

**One ideal clock at a beam splitter can read the leading gravitational memory through a finite light round trip.** For a sharp wavefront the change builds up over two light crossings of the arm. The full leading signal is available in a finite window. A finite-distance calculation below keeps the source’s changing gravitational field, both freely falling endpoints and the clock.

This is a classical first-order calculation in asymptotically flat spacetime. It assumes Einstein gravity, prescribed outgoing trajectories, a weak field at the instrument and negligible backreaction from the detector. It supplies a forward response for the R94 Witness example. It does not establish a detectable signal from individual quantum decays or a relation to the homogeneous expansion alone.

## 1 · A conserved event

Use signature $-+++$ and coordinates $(T,\mathbf x)=(ct,\mathbf x)$. Divide energies by $Mc^2$ and momenta by $Mc$, where $M$ is the physical parent mass. The parent has dimensionless four-momentum $C=(1,\mathbf0)$. The products have $P_i=(E_i,\mathbf p_i)$, $\mu_i^2=E_i^2-|\mathbf p_i|^2$, with $\mu_1=\mu_2=0$, $\mu_3=1/4$. For photon energies $E,F$ the required opening angle satisfies

$$
\cos\theta=1-\frac{E+F-15/32}{EF},\quad
P_1=(E,E,0,0),\quad P_2=(F,F\cos\theta,F\sin\theta,0),
\quad P_3=C-P_1-P_2 .
$$

Rotate all three together for a different orientation. The incoming worldline is $\mathbf x=0$ for $T<0$. The outgoing worldlines are $\mathbf x_i(T)=T\mathbf p_i/E_i$ for $T>0$. Use the distributional source

$$
\frac{T^{\alpha\beta}}{Mc^2}=
C^\alpha C^\beta\Theta(-T)\delta^3(\mathbf x)+
\Theta(T)\sum_i\frac{P_i^\alpha P_i^\beta}{E_i}\delta^3(\mathbf x-\mathbf x_i(T)).
$$

Each interior divergence vanishes by transport. The vertex coefficient of the divergence is $\sum_iP_i^\beta-C^\beta=0$. Dropping the recoil worldline while retaining the photons would generally violate the field equations. Free straight trajectories suffice as zeroth-order input.

## 2 · Retarded field and the leading sky tensor

Subtract the reference solution in which the parent remains at rest. This means matching initial instruments before the decay signal and comparing their subsequent proper times. The reference includes the static parent tide. Set $R=|\mathbf x|$, $u=T-R$, $\ell=4GM/c^2$. The retarded Lorenz-gauge solution of the linearized Einstein equation for the difference is

$$
\delta\bar h^{\alpha\beta}=\ell\Theta(u)
\left[\sum_i \frac{P_i^\alpha P_i^\beta}{D_i}-\frac{C^\alpha C^\beta}{R}\right],
\qquad
D_i=\sqrt{(E_i T-\mathbf p_i\cdot\mathbf x)^2-\mu_i^2(T^2-R^2)} .
$$

Indeed the retarded intersection $s$ solves $T-s=|\mathbf x-\mathbf x_i(s)|$. The Green function distance times its source-time Jacobian times $E_i$ is $E_i(T-s)-\mathbf p_i\cdot(\mathbf x-\mathbf x_i(s))=D_i$. This extends the explicit one-null-product source of [Tolish and Wald, equations 42–46](https://arxiv.org/pdf/1401.5831#page=13). The metric difference used below is $`h_{\alpha\beta}=\delta\bar h_{\alpha\beta}-\eta_{\alpha\beta}\delta\bar h^\gamma{}_\gamma/2`$.

At fixed $u$ and direction $\mathbf n=\mathbf x/R$ away from the outgoing rays, $D_i/R\to E_i-\mathbf n\cdot\mathbf p_i$. The leading trace-reversed jump annihilates the covector $(-1,\mathbf n)$ by four-momentum conservation. Only the transverse traceless part contributes to leading transverse tidal curvature. With $\Pi=I-\mathbf n\mathbf n^\top$ and $`\mathrm{TT}(A)=\Pi A\Pi-\Pi\,\mathrm{tr}(\Pi A)/2`$,

```math
\boxed{\displaystyle
H(\mathbf n)=\mathrm{TT}\left(\sum_i\frac{\mathbf p_i\mathbf p_i^\top}{E_i-\mathbf n\cdot\mathbf p_i}\right),
\qquad
\Delta h^{\rm TT}_{ij}=\frac{4GM}{Rc^2}\,H_{ij}.}
```

The parent at rest has zero spatial TT contribution. This contains both the null and the ordinary recoil memory, as distinguished in [Tolish, Bieri, Garfinkle and Wald](https://arxiv.org/abs/1405.6396). In a local plane-wave frame $`R_{0i0j}^{(1)}=-\partial_T^2 h^{\rm TT}_{ij}/2`$ at leading order.

**There is a finite angular cap.** Each projected, trace-subtracted dyad has operator norm $|\Pi\mathbf p_i|^2/2$. Dividing by its denominator and summing bounds

```math
\|H\|_{\rm op}\le\frac12\left(1-\frac{\mu_3^2}{E_3-\mathbf n\cdot\mathbf p_3}\right)
\le \frac{15}{32}.
```

Here the sum of $E_i+\mathbf n\cdot\mathbf p_i$ is one and $E_3-\mathbf n\cdot\mathbf p_3\le1$. This bound does not define a unique polarization on a photon ray. The finite-distance field there is singular and the approximation is nonuniform near it.

## 3 · A gauge-invariant finite-baseline observable

Use a free splitter at zeroth-order position $A=R\mathbf n$ and a free, instantaneously returning transponder at $B=A+L\mathbf b$, $|\mathbf b|=1$. Their coordinate positions are $\mathbf z+\delta\mathbf z(T)$ for $\mathbf z=A,B$. Relative to the reference, both deviations and velocities vanish before the front. To first order,

$$
\delta\ddot z^i=\tfrac12\partial_i h_{00}-\partial_T h_{0i}.
$$

Dots here differentiate in $T$. For $h=\Theta(T-r)f$ at a fixed endpoint $\mathbf z$, $r=|\mathbf z|$, the post-front displacement is

$$
\delta z^i(T)=-\frac{z^i}{2r}(T-r)f_{00}(r,\mathbf z)
+\int_r^T \left[\frac{T-s}{2}\partial_i f_{00}(s,\mathbf z)- f_{0i}(s,\mathbf z)\right]ds .
$$

The first term comes from the spatial derivative of the front. Omitting it changes the result even at leading order.

Denote the unperturbed emission, turnaround and reception times by $T_0,T_1=T_0+L,T_2=T_0+2L$. The outgoing and returning light paths are $(T_0+s,A+s\mathbf b)$ and $(T_1+s,B-s\mathbf b)$, $0\le s\le L$, with tangents $k_\pm=(1,\pm\mathbf b)$. Define $`I_\pm=\int_0^L h_{\alpha\beta}k_\pm^\alpha k_\pm^\beta\,ds`$ along these paths. The change in the splitter’s elapsed proper time is

```math
\boxed{\displaystyle
c\,\delta\tau=
\mathbf b\cdot[2\delta\mathbf z_B(T_1)-\delta\mathbf z_A(T_0)-\delta\mathbf z_A(T_2)]
+\frac12\left[I_++I_--\int_{T_0}^{T_2}h_{00}(s,A)\,ds\right].}
```

This follows by varying each null interval. The straight unperturbed path is stationary under variations fixing the endpoints, so bending contributes through endpoint displacements at first order. The final integral converts coordinate time to proper time. Under $x^\alpha\mapsto x^\alpha+\xi^\alpha$, $h\mapsto h-2\partial_{(\alpha}\xi_{\beta)}$ and $\delta\mathbf z\mapsto\delta\mathbf z+\boldsymbol\xi$. Each half light integral changes by the endpoint difference of $\xi^0\mp\mathbf b\cdot\boldsymbol\xi$. The spatial terms cancel the test-mass changes. The remaining time difference cancels the clock change. Initial data must be transformed with the coordinates. See also the curvature formulation of [Koop and Finn](https://arxiv.org/abs/1310.2871).

## 4 · Finite observation time

In the radiation zone take $R\to\infty$ with the arm length, retarded sampling times and directions fixed. Use a local TT frame. The free endpoints then have fixed coordinates at leading order and the splitter clock has $h_{00}=0$. In the two ray integrals the phase arguments are $u-2L+(1-\nu)s$ and $u-(1+\nu)(L-s)$, where $u=T_2-R$ and $\nu=\mathbf n\cdot\mathbf b$. This is the single-bounce response of [Finn, equations 3.29–3.33](https://arxiv.org/pdf/0810.4529#page=9) specialized to a step. No short-arm expansion relative to the rise time is needed.

Define $B_d(v)=\min(1,\max(0,v/d))$ for $d>0$, with $B_0=\Theta$. Then

```math
\frac{c\,\delta\tau}{2L}
=\frac{\ell}{R}\frac{\mathbf b^\top H\mathbf b}{4}
\left[B_{(1+\nu)L}(u)+B_{(1-\nu)L}(u-(1+\nu)L)\right]+o(\ell/R).
```

For $\nu=\pm1$ transversality gives zero leading response. For a receiver averaging over $[u_1,u_2]$, replace each shifted ramp by the corresponding difference quotient of its primitive $`[v_+^2-(v-d)_+^2]/(2d)`$, with $v_+=\max(v,0)$. For $d=0$ the primitive is $v_+$. Compare one window ending before $u=0$ with another starting after $u=2L$. The leading fractional change is $`\ell\,\mathbf b^\top H\mathbf b/(2R)`$. Subtract two equal-arm readings to obtain the differential response. One arm alone sees one projection, with blind directions.

A controlled smooth source can be built by convolving the entire conserved event, including its reference, with a normalized compact distribution of vertex displacements. The leading step becomes the cumulative law of $\delta T-\mathbf n\cdot\delta\mathbf x$. Average the ramps over that law and widen the two windows’ separation by its support width. The plateau is unchanged. This regularization illustrates a finite rise. A microscopic emission waveform is extra input.

## 5 · Checks and limits

Run **python -B check.py** with NumPy. The [replay](results.txt) checks pure coordinate changes, the TT projection and the angular bound. It then propagates the R94 Witness photon pair $(6/25,9/25)$ with recoil using the full retarded field in §2, the moving endpoints and both light legs in §3. For $\mathbf n\parallel(1,2,3)$ it tests three arms and five time windows. The worst absolute difference from §4 in units of $\ell/R$ falls from 0.008877 at $R/L=32$ to 0.000134 at $R/L=2048$. This is a numerical convergence test for selected geometries.

The finite-distance formula retains first-order near-field effects. The plateau is an asymptotic statement at fixed retarded times. Waiting indefinitely at fixed radius can expose other tidal and velocity effects. The instrument must stay clear of the matter and light trajectories. The ideal delta-function vertex cannot be used to infer high-frequency gravitational radiation energy by squaring distributions. Nonlinear gravitational memory, cosmological propagation, quantum source correlations, noise, transponder dynamics and subtraction of the real background require separate models.
