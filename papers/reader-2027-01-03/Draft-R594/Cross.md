# A clock comparison that distinguishes the two tetrahedra

**R594 · Independent Hamiltonian check with a physical phase reference**

[Exact calculation](wavecheck.py) · [Transcript](wavecheck.txt) · [The homogeneous blind spot](../Draft-R593/Moments.md)

Constant twist reveals a subtle problem. A change of orientation and origin can exchange the two proposed answers. Vary the twist speed along the torus, preserving the constraints, and the geometry itself marks two places to compare. The difference in their spacetime scalar curvatures recovers the signed bias to leading order.

## 1. Initial data and an ambiguity

Use Gaussian proper time, signature $+---$, $G=\kappa T$, no cosmological constant, and an initially flat three-torus. Set $h(0)=I$, $B=h^{-1}\dot h/2$, and prescribe

```math
 B(0,z)=HI+s Q(\phi(z)),\qquad
 Q(\phi)=
 \begin{pmatrix}\cos\phi&\sin\phi&0\\
 \sin\phi&-\cos\phi&0\\0&0&0\end{pmatrix}.
```

Take $s,H>0$. The four unit-mass streams with momenta $p_i=\pm1$, $p_xp_yp_z=+1$ have comoving weights $(1+\beta)/2$ each. The four opposite streams have weights $(1-\beta)/2$ each, $-1\le\beta\le1$. Momentum is the canonical covector of the positive spatial metric. Add one homogeneous unit-mass stream at rest with weight one. Initially $\rho=9$, pressure is $2I$, and total spatial momentum vanishes.

For every smooth periodic $Q$ of this form the momentum constraint holds because the trace and $B_{iz}$ are constant. The scalar constraint reduces to $3H^2-s^2=9\kappa$. These freely chosen gravitational data include a cost in the initial expansion rate.

On a square transverse torus with $\phi=kz$, rotate the transverse coordinates by $\pi/2$ and translate $z$ by $\pi/k$. Each operation negates the transverse block of $Q$. Together they preserve the initial geometry and exchange the two tetrahedra. A sign measured against an unlabeled coordinate origin on that example cannot distinguish the worlds.

## 2. Pressure from canonical transport

Write $E=\sqrt{1+p^TLp}$, $L=h^{-1}$, $D=1/\sqrt{\det h}$. For one stream let $n$ be its comoving number density divided by its initial weight. Before any crossing within the stream its velocity is $v=Lp/E$. The Eulerian equations include

```math
 \partial_t n=-\partial_z(nv^z),\qquad
 (\partial_t+v^z\partial_z)p_z=-\partial_z E\big|_p .
```

The transverse momenta are conserved. With $E_0=2$ for a moving stream and $A=p^TB(0,z)p$ formed with its initial momentum, initial uniformity gives $[t]n=[t]p_z=0$. Since $[t]L=-2B$, we have $[t]E=-A/E_0$ and $[t]v^z=-2Hp_z/E_0+p_z A/E_0^3$. Therefore
$$
 [t^2]p_z=\frac{\partial_z A}{2E_0},\qquad
 [t^2]n=-\frac{p_z\partial_z A}{2E_0^3}.
$$
The first effect bends the trajectory. The second changes the number of trajectories arriving at the event.

Mixed pressure is $P=D\sum w n Lpp^T/E$. All purely metric factors through degree two are common to the biases. In particular $\dot B(0)=-3HB(0)+\kappa(2+(9-6)/2) I$ by the spatial equation on the initially flat slice. Denote the coefficient of $\beta$ by a subscript odd. By antipodal pairing it suffices to sum over the four positive-product momenta. With $e$ the unit $z$ vector,
$$
 [t^2]P_{\rm odd}=
 \sum_{p_xp_yp_z=1}\frac{\partial_z A}{2}
 \left(\frac{ep^T+pe^T}{E_0^2}
       -\frac{2p_zpp^T}{E_0^4}\right)
 = s\phi'\cos\phi\ \frac{\mathrm{diag}(-1,-1,3)}{2}.
$$
Indeed $`\partial_z A=2s\phi'\cos\phi\,p_xp_y`$ on the support. One negative term comes from reciprocal energy and one from compression. In $\rho=D\sum w n E$ the energy shift from the force cancels compression exactly. Odd total momentum also vanishes through this order. Using $`R=\kappa(\mathrm{tr}\,P-\rho)`$ gives
$$
 [t^2]R_{\rm odd}=\frac{\kappa s}{2}\phi'\cos\phi .
$$
This is a coefficient of $t^2$. The second proper-time derivative is twice as large.

## 3. Marking both locations within the solution

Choose $q>0$, $`0<a<1`$ and
$$
 \phi'=q(1+a\cos\phi),\qquad
 L_z=\int_0^{2\pi}\frac{d\phi}{q(1+a\cos\phi)}
 =\frac{2\pi}{q\sqrt{1-a^2}} .
$$
Take one winding. On the initial slice $`|\nabla B|_h^2=2s^2(\phi')^2`$ marks a unique fastest plane at $\phi=0$ and a unique slowest one at $\phi=\pi$. The two are physically ordered, even without a transverse reference axis. The rest stream supplies proper time and an initial slice locally identifiable by its normalized density being one, since its time derivative there is $-3H$.

Compare $R$ on the two normal worldlines at equal elapsed proper time from that slice. The common part of the scalar through degree two agrees at these planes. Indeed the metric jets to that order depend algebraically on $B(0)$ and the isotropic initial stress, and the quarter-turn exchanges the two local shear values while preserving the symmetrized gas. The gradient contributions calculated above are purely odd. Thus

```math
 \boxed{\quad R_{\rm fast}(t)-R_{\rm slow}(t)
   =\beta\kappa s q\,t^2+O(t^3).\quad}
```

This recovers the bias relative to this preparation. Sending $a$ to zero keeps the coefficient finite but destroys the ability to identify the two planes from the extrema. The contrast in their marking scalar is $8s^2q^2a$, a separate calibration limit at finite precision.

## 4. Independent check and scope

The [script](wavecheck.py) expands the inverse metric, determinant, individual on-shell energies, velocities and stresses using rational arithmetic. It tests 80 phase and gradient combinations. At $\kappa=1/3$, $s=12/11$, $H=13/11$, $q=5/4$, $a=3/5$, the period is $2\pi$. The scalar difference coefficient is $5\beta/11$ in five tested cases. Omitting force or compression creates opposite spurious density terms at the fast plane.

This comparison assumes the prepared initial geometry, calibrated matter, a smooth short-time solution and Einstein evolution. There is no numerical remainder bound at a prescribed finite time. The rest stream gravitates. A device that measures curvature, identifies extrema, communicates the two results and stores them with its own stress accounted for is a further problem.
