[All studies](../../ORDER.md) · [Original source](../../collection/Area-Detector/Room.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A clock and two receiving regions in one reduced Einstein system

[Guide](README.md) · [Quantum records](Records.md) · [Metric resolution](Metric.md) · [Four-dimensional lift](Lift.md) · [Earlier local model](../Local-Clock/Geometry.md)

Can the matter carrying a record enter the gravity equations, carry positive classical energy, and still produce a quantitative quantum reading? Here is one solvable symmetry reduction. A fixed pair of field combinations defines an input and a receiving channel. Only the input is displaced at launch. The receiving channel develops a delayed sign in two separated regions. Its changing sensitivity comes from the area of the symmetry orbits, which also serves as a clock. The stress of both channels enters the two remaining local equations for the metric.

This is a reduced action with a chosen material response. It has one spatial direction of variation. We impose the symmetry before quantization, choose the area-time branch and use a specified normal ordering. Whether this extends to causal and stable four-dimensional perturbations is a separate question in [Lift](Lift.md).

## 1. Geometry without an unobserved absolute origin

Take periodic coordinates $x,y,z$ of period $2\pi$ and divide by the free glide
$$
 (x,y,z)\longmapsto (-x,y+\pi,z).
$$
There are no fixed points in three dimensions. On configurations independent of $y,z$ the base in space is $[0,\pi]$. Smooth invariant fields extend evenly at both ends. Mark the end $x=0$ as the launch end. The other end is $x=\pi$. This is a choice of global sector and a mark. The quotient removes continuous longitudinal translations. The glide reverses orientation, so the spatial three-manifold is nonorientable. Volume densities suffice for the action here. No chiral matter or spin structure is used.

Use the metric on the cover
$$
 ds^2=\gamma_{ab}dx^a dx^b+R(dy^2+dz^2)
$$
in units with a fixed transverse scale understood. $R$ is the local area density of the two marked Killing generators in that normalization. It remains smooth even at the two exceptional orbits where the global periods shorten. Proper time is determined by the base metric. The labels of the two generators, the normalization of area and the two ends are supplied. A point laboratory which has to discover the global identifications is a different problem.

Use the Einstein reduction of [chapter 21 §1](../Local-Clock/Geometry.md) with equal transverse scale factors. Polarization is set to zero consistently for sources with equal transverse pressures and zero off-diagonal terms. For established treatments of area-time reduction and the importance of field variables in quantization see [Corichi, Cortez and Mena Marugán](https://arxiv.org/abs/gr-qc/0603006). Our matter law and glide are additional choices. After transverse integration take

```math
 S=\int\sqrt{-\gamma}\left\{
 K\left[R\mathcal R_\gamma+\frac{(\nabla R)^2}{2R}\right]
 -\frac12(\nabla Y)^2-\frac12 W(R)^2(\nabla F)^2
 \right\}d^2x,\qquad W(R)=1+R/6 .
```

Here $K>0$ is the ratio of the gravitational action scale to the chosen matter normalization. We use $K=10^6$ and $\hbar=1$ for the numerical example. All times, lengths, fields and energies below use the reduced units. The spatial integral is **once** over the interval. One can derive the equations on the cover first and then restrict. The gluing leaves no physical mirror stress or external driving term.

Both kinetic terms have zero base stress trace. The trace equation is $\Box_\gamma R=0$. Where $dR$ is timelike put $t=R$ and use its harmonic conjugate longitudinally, with conformal metric $\gamma=e^{2\sigma}(-dt^2+dx^2)$. We choose the sector of conjugate period $2\pi$ on the cover. The spatially constant initial normalization of $\sigma$ is an independent datum. We do not quantize a continuous global period and its conjugate as simultaneous sharp data. Work on $1\le t\le5$.

## 2. The kinetic law pays for its own stress

Write $Z=W F$, $h=W'/W=1/(6+t)$. Vary the matter fields before the substitution. The waves obey

```math
 Y_{tt}-Y_{xx}=0,\qquad
 (W^2 F_t)_t-W^2 F_{xx}=0,\qquad
 Z_{tt}-Z_{xx}=(W''/W) Z=0 .
```

All characteristics are the original base null characteristics. The affine law is chosen because it makes $Z$ free. Neither affinity nor its slope is selected by the observer premise. More generally $W''=0$ is necessary and sufficient for **this** point rescaling of a positive kinetic weight to remove the potential exactly. The first derivative term fixes the rescaling up to a constant. Requiring universal absence of that potential would be a further hypothesis.

Varying the metric gives

```math
 \begin{aligned}
 E&=\tfrac12[Y_t^2+Y_x^2+(Z_t-hZ)^2+Z_x^2],\\
 J&=Y_tY_x+(Z_t-hZ) Z_x,\\
 \sigma_t&=E/(2K)-1/(4t),\qquad \sigma_x=J/(2K).
 \end{aligned}
```

Direct differentiation gives $J_t=E_x$ using $h'=-h^2$. At the endpoints $J=0$. The remaining area equation follows from the diffeomorphism identity since $dR\ne0$. It would be inconsistent to charge the metric only for the freely propagating variable $Z$ and ignore the term $-hZ$. For $E_0,J_0$ given by the free expressions with $h=0$,
$$
 E-E_0=-\tfrac12\partial_t(hZ^2),\qquad
 J-J_0=-\tfrac12\partial_x(hZ^2),\qquad
 \sigma=\sigma_{\rm free}-hZ^2/(4K)
$$
with a common integration convention. For fixed smooth classical data on this compact interval all the quantities are bounded and the lapse remains positive. The finite-regularity pulses below give the identities by energy convergence or by their explicit characteristics.

For one base field $\phi$ with coefficient $W^2$, varying the base and both transverse scales yields, up to common positive units and a factor $e^{-2\sigma}$,
$$
 \rho=p_x=\frac{W^2}{2R}(\phi_t^2+\phi_x^2),\quad
 j=\frac{W^2}{R}\phi_t\phi_x,\quad
 p_y=p_z=W W'(\phi_t^2-\phi_x^2).
$$
For example $\delta S_m/\delta R$ gives $W W'(\phi_t^2-\phi_x^2)$ in conformal coordinates. The volume factor in the four-dimensional interpretation is $R$. The base block has rest energy $\sqrt{\rho^2-j^2}=W^2|\phi_t^2-\phi_x^2|/(2R)$ whenever it can be brought to rest. The null limit has vanishing transverse pressure. The dominant energy condition therefore holds for all gradients precisely when $2R|W'/W|\le1$. For $Y$ this is automatic. For $F$ the ratio is $2t/(6+t)\le10/11$ on our collar. Adding the two future-causal flux vectors preserves the condition. This is a classical statement on the symmetry sector. It is neither an assertion of positive local normal-ordered quantum stress nor a stability theorem for the underlying marks.

## 3. What is being read

Set $W_0=W(1)=7/6$ and use the fixed input and output coordinates
$$
 A=(Y+W_0 F)/\sqrt2,\qquad B=(Y-W_0 F)/\sqrt2.
$$
Their kinetic form is diagonal and canonical at launch. Later it contains a cross term proportional to $1-(W/W_0)^2$. The conjugate of $B$ is $\Pi_B=[Y_t-(W/W_0)(Z_t-hZ)]/\sqrt2$. These coordinates and their calibration are part of the apparatus definition. The observable $B$ and $\Pi_B$ initially commute with input displacements generated by $A$. The later response is the commutator of the **same fixed output** with the earlier input. A different output $(Y-W(t)F)/\sqrt2$ would have no such response for the chosen preparations. A field redefinition can diagonalize the evolution. It cannot change a specified source-to-output experiment when both source and output are transformed with it.

Take zero mean fields at launch. Shift the input momentum by $s g(x)$ with sign $s=\pm1$. Equivalently the mean velocities of $Y,Z$ are both $s g/\sqrt2$ at $t=1$. Use
$$
 \delta=1/4,\quad G=32,\quad
 g(x)=\frac{G}{\delta}\big[1+\cos(\pi x/\delta)\big]\ \ (0\le x\le\delta)
$$
and zero beyond. Its integral on the interval is $G$. The shift of the initial classical energy is $\int g^2/2=3G^2=3072$. It is localized in the launch region, with zero initial flux. Both signs have the same initial metric data. All matter fields reverse sign together for the two classical means. Their full classical stresses and geometries agree for the entire evolution, including the detector contribution.

For $u=t-1$, extend $g$ evenly and periodically. Define $V(u,x)=\tfrac12\int_{x-u}^{x+u}g(r)dr$. Then the means are
$$
 Y=Z=sV/\sqrt2,\quad
 B=\frac{s}{2}\frac{u}{7+u}V,\qquad
 \Pi_B=\frac{s}{14}(V-uV_u).
$$
On the receiver strip $\pi-1/2\le x\le\pi$, there is no response before $u=\pi-3/4$. At $u=\pi$ every interval in this formula contains a full period and $V=G$. Throughout $3.95\le u\le4$ the interval contains two full bumps of mass $2G$ apiece, giving $V=2G$ and $V_u=V_x=0$. The directly travelling free pulse has left this strip, yet the receiver has
$$
 \langle B\rangle=sG u/(7+u),\qquad \langle\Pi_B\rangle=sG/7 .
$$
The local canonical momentum stays constant during the plateau. Its total integral over all space remains zero, as the shift symmetry of $B$ requires. Other regions carry the compensation. The record can be used within this interval. A return on the compact space prevents extrapolating the plateau indefinitely.

[Records](Records.md) quantizes this transmission. [Metric](Metric.md) treats the stress and the resolution at which logarithmic metric observables exist. An important restriction is that conformal cancellation lets the waves ignore the base lapse in area coordinates. The reconstructed lapse changes proper times. This one direction of decoupling is why a joint calculation is possible here, and why replacing the areal clock by an arbitrary proper-time alarm is a substantive extra problem.
