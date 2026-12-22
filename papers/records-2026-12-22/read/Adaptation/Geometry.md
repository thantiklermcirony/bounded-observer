[All studies](../../ORDER.md) · [Original source](../../collection/Adaptation/Geometry.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reading a collision from gravity

[Guide](README.md) · [Matrix action](../Winding/Kinetic.md) · [Plane reduction](../Correction/Levels.md)

**Two pulses carry internal directions. Their relative angle at a meeting can be recovered from local curvature.** The construction uses the transverse area to define a frame and subtracts the contribution of a physical clock. It requires no knowledge of the internal axes used to launch the pulses.

## 1. The exact sector

Use the [same action](../Winding/Kinetic.md) with $\kappa/(2K)=2$, $\Lambda=0$, no bath and $\tau=\mathrm{Tr}/4$. For $t\ge T>0$ and $x\in\mathbb R$ take
$$
 g=e^{2\sigma}(-dt^2+dx^2)+t(dy^2+dz^2),\qquad
 U=e^{icH_3\log(t/T)}\mathrm{diag}(W,W),\qquad
 H_3=\mathrm{diag}(I_2,-I_2),\quad c=\tfrac12 ,
$$
where $W(t,x)\in SU(2)$. The determinant is one, so the determinant potential and its first variation vanish. The clock commutes with both copies of $W$ and is orthogonal to their currents in the trace metric. Its current $`c\,d\log(t/T)`$ obeys the conservation law because $t\partial_t[c\log(t/T)]=c$. Each block obeys the same equation. This solves the unrestricted matrix equation when the block equation holds.

Represent $A=-iW^\dagger W_t$ and $B=-iW^\dagger W_x$ by their real coefficient vectors in the Pauli matrices $\boldsymbol{\sigma}$, with no factor of $1/2$. For duplicated blocks the normalized trace product is the ordinary dot product, since $\mathrm{Tr}(\sigma_i\sigma_j)=2\delta_{ij}$. In these conventions the field equation and the compatibility of mixed derivatives are
$$
 A_t-B_x=-A/t,\qquad B_t-A_x=2A\times B .
$$
Indeed the covariant divergence reduces to $\partial_t(tA)=\partial_x(tB)$, and the second equation is the matrix identity $B_t-A_x=i[B,A]$.

## 2. Propagation and the metric

Define the right and left currents and their ray labels by
$$
 P=(B-A)/2,\qquad Q=(B+A)/2,\qquad
 u=x-(t-T),\quad v=x+(t-T).
$$
Then $t=T+(v-u)/2$, $\partial_v=(\partial_t+\partial_x)/2$ and $-\partial_u=(\partial_t-\partial_x)/2$. Since $A=Q-P$, $B=P+Q$ and $A\times B=2Q\times P$, the exact system is
$$
 \boxed{\displaystyle
 \partial_v P=Q\times P+\frac{Q-P}{4t},\qquad
 -\partial_u Q=Q\times P+\frac{P-Q}{4t}.}
$$
The cross product rotates the currents without directly changing either norm. The terms proportional to $1/t$ can generate a current in the opposite direction even before two prepared pulses meet.

The [Einstein constraints](../Correction/Levels.md) simplify because $c^2-1/4=0$. They give
$$
 \sigma_t=2t(|P|^2+|Q|^2),\qquad
 \sigma_x=2t(|Q|^2-|P|^2),\qquad
 \sigma_v=2t|Q|^2,\qquad -\sigma_u=2t|P|^2 .
$$
Differentiating either null constraint using the current equations gives
$$
 \sigma_{uv}=-P\cdot Q,\qquad \sigma_{tt}-\sigma_{xx}=4P\cdot Q.
$$
This both checks compatibility and supplies the remaining base equation. The transverse Ricci components vanish. The mixed derivative already records a signed interaction between the currents. Section 4 gives a coordinate independent reading of it.

## 3. Launch data and finite evolution

On $t=T$ one can prescribe smooth compactly supported vector pulses $P_0,Q_0$, including disjoint supports. More generally bounded smooth integrable currents suffice on the line. To see the compatibility directly, put $B_0=P_0+Q_0$, $A_0=Q_0-P_0$ and solve
$$
 W_x(T,x)=iW(T,x)(B_0\cdot\boldsymbol{\sigma}),\qquad
 W_t(T,x)=iW(T,x)(A_0\cdot\boldsymbol{\sigma}).
$$
The first equation fixes the initial matrix given one reference value. The second sets its tangent velocity. Integration in spatial order matters when the axes change. The two end values exist for integrable $B_0$. Requiring them to agree would additionally require the ordered rotation along the line to be the identity. No such restriction is used here.

Choose one initial value of $\sigma$ and integrate $\sigma_x$. In particular

```math
 \sigma(T,+\infty)-\sigma(T,-\infty)
 =2T\int_{\mathbb R}(|Q_0|^2-|P_0|^2)\,dx .
```

Equal initial metric factors at both ends therefore require equal integrated squared norms. When supports are disjoint, changes of internal direction at fixed pointwise norms preserve all initial stress components and the initial gravitational data for the same metric normalization.

The characteristic equations have smooth sources for $t\ge T$. Along a right ray,
$$
 \frac{d}{dt}|P|\le\frac{|Q|-|P|}{2t},
$$
with the corresponding inequality for $|Q|$ along a left ray and upper one-sided derivatives at zeros. The largest initial norm in a backward cone bounds both norms throughout that cone by comparison. Characteristic integration gives local existence by contraction. Differentiating in $x$ gives linear estimates for the highest derivatives on each finite cone, so smooth evolution continues on every finite future interval. The mixed derivative identity reconstructs $W$ consistently from the two currents, and the constraints give finite $\sigma$ on finite patches. This statement concerns the specified symmetry sector.

## 4. The local score from stress or curvature

Use the specified translation planes. Their area density is proportional to $t$. Its logarithmic rate, the future area normal and the oriented longitudinal unit vector are
$$
 \zeta=\sqrt{-\nabla\log t\cdot\nabla\log t}=e^{-\sigma}/t,\qquad
 n=-\nabla\log t/\zeta,\qquad s=e^{-\sigma}\partial_x .
$$
Put $k_\pm=n\pm s$, so $g(k_+,k_-)=-2$. The two null directions have equal normalization relative to $n$. For the full current $J=-iU^\dagger dU$ the clock reading is

```math
 j=\tau(H_3J)=c\,d\log(t/T),\qquad
 \gamma^2=-g^{-1}(j,j)=c^2\zeta^2 .
```

Thus the clock contribution $\gamma^2=\zeta^2/4$ can also be inferred entirely from geometry once the clock calibration is specified. A constant normalization of the transverse cell drops out.

The block parts of $J(k_+)$ and $J(k_-)$ are respectively $2e^{-\sigma}Q$ and $-2e^{-\sigma}P$. The clock contributes $c\zeta H_3$ to each. Write $\mathsf T$ for stress, $p_\perp=\mathsf T(e_\perp,e_\perp)$ for either unit transverse pressure and $\mathcal R$ for the four-dimensional Ricci scalar. From $`\mathrm{Ric}_{\mu\nu}=2\tau(J_\mu J_\nu)`$ and $\mathsf T_{\mu\nu}/\kappa=\tau(J_\mu J_\nu)-g_{\mu\nu}\mathcal R/4$,

```math
 \begin{aligned}
 \frac{\mathsf T(k_+,k_+)}{\kappa}
 &=\frac{\mathrm{Ric}(k_+,k_+)}2
 =\gamma^2+4e^{-2\sigma}|Q|^2,\\
 \frac{\mathsf T(k_-,k_-)}{\kappa}
 &=\frac{\mathrm{Ric}(k_-,k_-)}2
 =\gamma^2+4e^{-2\sigma}|P|^2,\\
 -\frac{2p_\perp}{\kappa}
 &=\frac{\mathcal R}{2}
 =-\gamma^2+4e^{-2\sigma}P\cdot Q .
 \end{aligned}
```

The transverse **pressure** carries the sign after the clock correction. The transverse Ricci components themselves are zero.

At any event where both currents are nonzero define $D=P\cdot Q/(|P||Q|)$. The stress reading is
$$
 D=\frac{\gamma^2-2p_\perp/\kappa}
 {\sqrt{[\mathsf T(k_+,k_+)/\kappa-\gamma^2]
         [\mathsf T(k_-,k_-)/\kappa-\gamma^2]}} .
$$
Equivalently, using only the geometry of the specified planes and the calibrated sector,
$$
 \boxed{\displaystyle
 D=\frac{\mathcal R+\zeta^2/2}
 {\sqrt{[\mathrm{Ric}(k_+,k_+)-\zeta^2/2]
         [\mathrm{Ric}(k_-,k_-)-\zeta^2/2]}} .}
$$
Reversing $s$ interchanges the factors. A common change of internal axes preserves the dot product. The score describes the **actual currents at the meeting**, including any additional waves generated during propagation. Recovering which preparation produced them requires information beyond this local scalar. If either current vanishes the angle is undefined.

## 5. What this reading costs

The clock contributes $\kappa\gamma^2/2$ to the local energy density. The pulses add $\kappa e^{-2\sigma}(|P|^2+|Q|^2)$. These are densities on infinite symmetry planes. A finite patch and a volume convention are needed for total costs. At fixed $x$,

```math
 \frac{\zeta(t,x)}{\zeta(T,x)}
 =\frac{T}{t}\exp\!\left[-2\int_T^t
 r\big(|P(r,x)|^2+|Q(r,x)|^2\big)\,dr\right].
```

The same factor relates the local proper clock rates. A large $t/T$ lowers the rate even in the absence of pulses. Large integrated stress can lower it further. Proper durations and longitudinal lengths involve $e^\sigma dt$ and $e^\sigma dx$. A large initial $T$ can weaken the explicit mixing terms over a short coordinate interval while increasing the metric response at fixed coordinate currents. Over a long flight the coefficient $1/(2t)$ along either ray integrates to $\tfrac12\log(t/T)$.

The dimensionless score cancels a common scale in exact arithmetic. Weak physical signals or subtraction of almost equal clock and curvature terms can make the inferred angle sensitive to measurement error. The model supplies the source of the clock and a local relation between observables. It assumes the indicated geometry, calibration and access to local readings. An instrument with finite sensitivity and a mechanism storing or acting on the result would require their own accounting.
