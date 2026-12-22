[All studies](../../ORDER.md) · [Original source](../../collection/Live-Relay/Equations.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A pulse that changes the geometry and writes a record

[Guide](README.md) · [Four readings](Four.md) · [Cost](Focus.md) · [Source](../../collection/Live-Relay/collision.py)

## 1. Choice of law

Take the [Einstein, clock, position and shifted gauge system](../Reading-Law/Dynamics.md) in $8\pi G_{\rm N}=1$ units with $P=2p>0$. Use a spacetime patch with two periodic transverse labels of unit coordinate period and fields

```math
 ds^2=-E\,du\,dv+r^2(dx^2+dy^2),\qquad E=e^{2\lambda},\qquad
 \phi=(z(u,v),x,y),\quad T=T(u,v).
```

The material transverse labels are angles with fixed periods. This changes the topology of the earlier cover and leaves the local field equations intact. The material metric is $dz^2+e^{2pz}(dx^2+dy^2)$. The original ordinary field is zero, with shifted form $(g/P)e^{Pz}dx\wedge dy$. The finite transverse area matters for the energy accounting. This patch alone specifies no global exterior.

For each detector channel add two ordinary Maxwell potentials and one real pseudoscalar $\chi$ with mass $m$. In addition to canonical Maxwell and massive scalar terms, include
$$
 -\frac h2\int\chi\sum_{i=1}^2 F_i\wedge F_i,\qquad F_i=dA_i .
$$
The sign fixes the record convention. This metric-independent interaction exchanges energy between waves and detector with no stress term of its own. The kinetic terms give the same principal light cone since the extra equations involve only first field derivatives. Neither this interaction nor the mass is forced by the observer principle.

Collisions of gravitating electromagnetic and axion waves have a precedent in [Halilsoy and Sakalli](https://arxiv.org/abs/gr-qc/0303102). [Beyer et al.](https://doi.org/10.1103/PhysRevD.101.095018) discuss a different photon-collision setting. This calculation concerns a deliberately symmetric instrument, the recovery of geometry from its outputs and its sensitivity to missing resources. It makes no claim that a suitable particle has been observed.

## 2. Exact symmetry reduction

For each channel put
$$
 A_1=(Xdx+Ydy)/\sqrt2,\qquad
 A_2=(-Ydx+Xdy)/\sqrt2 .
$$
The amplitudes depend on $u,v$. The ninety-degree rotation is essential. For one field the transverse stress contains the traceless symmetric part of the product of the two incoming polarizations. The rotated copy contributes its negative. Both copies contribute the same sign of the pseudoscalar drive. Explicitly $\sum F_i\wedge F_i=-2dX\wedge dY\wedge dx\wedge dy$. The longitudinal Maxwell equations vanish by transverse independence and absence of $uv$ and $xy$ components in these new two-forms. The remaining equations commute with the copying rotation. Thus the omitted variations are satisfied. A single generic Maxwell field would source transverse shear.

Write
$$
 f=e^{2pz}/r^2,\qquad U=\frac{g^2 f^2}{2P^2},\qquad
 V=\tfrac12 m^2\sum\chi^2,\qquad W=f+U+V,\qquad
 Q=(T,z,\chi_1,\ldots,\chi_N).
$$
The reduced matter Lagrangian per coordinate transverse area is

```math
 r^2 Q_u\cdot Q_v-E r^2 W/2
 +\sum\{X_uX_v+Y_uY_v+h\chi(X_uY_v-X_vY_u)\}.
```

Define $\mathcal D q=q_{uv}+(r_u q_v+r_v q_u)/r$. Then

```math
\begin{aligned}
 \mathcal D T&=0,\qquad \mathcal D z=-E(2pf+4pU)/4,\\
 \mathcal D\chi&=\frac{h}{2r^2}(X_uY_v-X_vY_u)-Em^2\chi/4,\\
 X_{uv}&=-h(\chi_uY_v-\chi_vY_u)/2,\qquad
 Y_{uv}=h(\chi_uX_v-\chi_vX_u)/2 .
\end{aligned}
```

A detector driven by prescribed waves while leaving these Maxwell equations free would generally violate the model.

The orbit stress has mixed component $EW/2$, and the transverse pressure is $2Q_u\cdot Q_v/E+U-V$. The warped metric gives
$$
 r_{uv}=-r_u r_v/r+Er W/4,\qquad
 \lambda_{uv}=-r_{uv}/r-Q_u\cdot Q_v/2-E(U-V)/4.
$$
For $i=u,v$ the two remaining Einstein equations are
$$
 C_i=r_{ii}-2\lambda_i r_i+
        \tfrac r2 |Q_i|^2+\tfrac1{2r}\sum(X_i^2+Y_i^2)=0.
$$
The curvature term of a round sphere in [the radial equations](../Sourced-Room/Dynamics.md) is absent. On the evolution equations $\partial_v(rC_u)=\partial_u(rC_v)=0$. Differentiate the first constraint, use $r W_r+2W=2(V-U)$ at fixed fields and use the skew cancellation below for the light and detector terms. The pulse changes the metric through the null constraints even at $h=0$.

## 3. A useful cancellation

Let $P_i=(X_i,Y_i,r\chi_i)$ for a single channel and $e_3=(0,0,1)$. For $(i,j)=(u,v)$ or $(v,u)$,
$$
 \partial_jP_i=\frac h{2r}P_u\times P_v
      -\left(\frac{r_i}{r}P_j^3+\frac{Er m^2}4\chi\right)e_3 .
$$
Here $P_j^3$ denotes the third component. The cross product has zero inner product with either input, so the coupling cannot directly amplify the length of either three-component vector. This norm comes from positive kinetic energy. It implies no flatness of the spatial metric. For $\psi=r\chi$ one also has
$$
 \psi_{uv}=\frac h{2r}(X_uY_v-X_vY_u)
        +\left(\frac{r_{uv}}r-\frac{Em^2}4\right)\psi .
$$

## 4. What actually gets stored

Prepare $\chi=0$ on both incident null segments. Set $Y=0$ on the $u$ axis and $X=0$ on the $v$ axis. A single incident wave cannot write a record by itself. The exact transformation $(X,Y,\chi)\mapsto(-X,Y,-\chi)$ in just one channel leaves all stresses, metric variables, the clock and other channels invariant. With the same reference and orientation, the sign of the record can encode a bit invisible to gravity throughout the interaction. An orientation-sensitive local interaction is required to read a sign. Gravitational observations alone cannot do it.

The record is a dynamical field value. Continuity preserves a nonzero sign on a neighbourhood, with no promise of indefinite memory. In the [two-channel example](../../collection/Live-Relay/collision.txt) the sign persisted to twice the pulse duration. The two channels use complementary profiles as defined in [Four](Four.md). The code checks sign reversal, channel shutdown, both constraints and a scan of pulse energy. Equal gravitational outputs for opposite bits do not mean that operating the detector has zero gravitational cost.
