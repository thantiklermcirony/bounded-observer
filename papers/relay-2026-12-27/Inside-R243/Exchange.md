# What the geometry adds to the collision

**Daniel John Murray · The Bounded Observer · R243 · A finite gravitational response**

[Guide](README.md) · [Exact checks](exchange.py) · [Output](exchange.txt)

The measuring material moves. Its energy also changes the size and shape of the room. In the model below the change in size contributes to the same two-signal, four-material response studied in R242. There are **two contributions of opposite sign**. One follows from the area evolution equation. The other comes from Einstein's constraints along light rays. Omitting the constraints loses a cancellation at a particular, independently predictable speed.

## 1 · The prediction

Take a finite patch with longitudinal null coordinates $u=t-z$ and $v=t+z$. Let the two small material disturbances have leading twist profiles $r_+(u)$ and $r_-(v)$, each a vector of two canonical components. Set $U=|r_+'|^2$ and $V=|r_-'|^2$. Use a right-moving signal $f(u)$ and a left-moving test $g(v)$ of the same species. All four profiles are smooth with support inside their respective coordinate intervals. Write

```math
 I_0=\int UVfg\,dt\,dz,\qquad
 I_1=\int UV f'g'\,dt\,dz,\qquad dt\,dz=\tfrac12\,du\,dv .
```

At reference area $`A_*`$ let $H=a+T$, $`B_*=1-\lambda+\lambda A_*`$ and $`\beta=\lambda A_*/B_*`$. Thus $\beta$ is the squared transverse signal speed at zero signal. Keep $a,T>0$, $0<\lambda<1$. Use the abbreviations

```math
 b=\frac{\beta}{A_*},\qquad d=\frac{1-\beta}{H},\qquad
 e=\frac{1-\beta}{H^2},\qquad c=\frac{T}{H^2}.
```

Compare two calculations with the same gravitating blank, clock, incident twist data and canonical signal convention. In the first, allow the metric and clock to respond to the material. In the second, hold their values to their evolving blank profiles while retaining the twist dynamics. The second calculation is a reference subtraction. Freezing these fields with nonzero disturbances generally violates Einstein's equations.

For the response functional $\mathcal T$ defined below, the flat limit and the difference satisfy

$$
 \boxed{\mathcal T_0=4(e-d^2)I_1,\qquad
 \mathcal T_{\rm coupled}-\mathcal T_{\rm frozen}
 =2\kappa b(c-2d)I_0+O(\kappa^{3/2}).}
$$

This is a fixed-duration expansion in $\sqrt{\kappa}$ with fixed material parameters, fixed profiles and the family of blank data in §2. The coefficient is fourth order in material amplitude and bilinear in the signals. It gives a classical tree response. Conversion into an absolute particle probability would require further quantum and detector assumptions.

The leading change due to metric response vanishes at

```math
 \boxed{\beta_* = 1-\frac{T}{2H}=\frac{1+a/H}{2}.}
```

The quantity $a/H$ is the squared shear speed on the flat blank. At $a=T=1$ and $\lambda=1/2$, the coefficient of $\kappa I_0$ goes from $-1/4$ at area 1 through zero at area 3 to $1/32$ at area 7. This reversal applies to the indicated subtraction. Drift of the blank itself can be larger.

## 2 · What is allowed to move

Use [the contact model](Geometry.md) in the explicit R242 mixture of a signal action independent of the rods and an action projected onto the plane orthogonal to them. More explicitly, take the Einstein action $-\mathcal R_4/(2\kappa)$, signature $+---$, canonical scalar clock $Y$ and matter density

```math
 \mathcal L_m=\tfrac12(dY)^2-\tfrac a2\mathrm{tr}\, M-T b_M
 +\lambda[T-\mathcal V(C)]
 +(1-\lambda)b_M[T-\mathcal V(C+J^{\mathsf T}M^{-1}J)] ,
```

where $M=-dX\cdot dX^{\mathsf T}$, $C=d\psi\cdot d\psi^{\mathsf T}$, $J=dX\cdot d\psi^{\mathsf T}$, $b_M=\sqrt{\det M}$ and $\mathcal V(C)=\sqrt{\det(TI-C)}$. The two angular labels are $X^i=x^i+\chi^i$ with unit transverse periods. Keep the axially invariant modes. Write the metric as

```math
 ds^2=D\,du\,dv-A E_{ij}(dx^i+B^i_a dy^a)(dx^j+B^j_b dy^b),\qquad
 y^a=(t,z),\quad D=e^{2\sigma},\quad E=E^{\mathsf T}>0,\quad\det E=1 .
```

The area is $A$. The matrix $E$ contains both shape polarizations. The connection enters via $W=d\chi-B$ and $F=dW$. At isotropy put $\pi=A^2F_{tz}/(2\kappa D)$ componentwise. In general insert $E$ acting on $F_{tz}$ in this formula. These variables are invariant under translations of transverse coordinates depending on $t,z$. Use $`r=\pi/\sqrt{A_*H}`$ for the prescribed twist profiles. The normalization here is constant. The canonical signal variable is $`w=\sqrt{B(A)}\,\psi`$ with $B(A)=1-\lambda+\lambda A$ evaluated on the **actual** background of the signal, including the response of the area to the material.

### Coordinate and data conventions

Work at fixed finite null side lengths as $\varepsilon=\sqrt\kappa\downarrow0$. A zero-signal, zero-twist blank has $E=I$, $`A=A_*+O(\varepsilon)`$ and $D=1+O(\varepsilon)$ with first derivatives $O(\varepsilon)$. The timelike clock has bounded derivatives and a nonzero rate. Such blanks exist locally. For example use homogeneous conformal data $`A(0)=A_*`$, $D(0)=1$, $A_t(0)=q\varepsilon$, $q>0$, and $Y_t=y/A$, $y>0$. With $\Omega=\sigma+\tfrac14\log A$, the blank equations give

$$
 A_{tt}=2\kappa DH,\qquad
 2A_t\Omega_t=A_{tt}+\kappa y^2/A .
$$

They give the stated orders on each fixed patch for sufficiently small $\varepsilon$. The lapse equation remains regular in the scaled variable $A_t/\varepsilon$ there.

Anchor the incoming null coordinates at their intersection, fix the observer's longitudinal frame there, and keep $D$ on both incoming edges equal to its blank values. The two residual null reparametrizations allow this choice. Keep the corner area and its first derivatives, and the incoming clock and shape profiles, matched to the blank. The constraints then determine the area on the edges. In particular one may not hold the edge area profile fixed at the same time. Prescribe small characteristic traces of $r$ with a common amplitude $\xi$ and no higher-order incident correction. The incoming canonical signal is matched in $w$. Fixing the raw signal instead would change boundary terms.

All calculations below are derivatives about the blank. Reflection in the transverse labels makes $r$ odd in $\xi$ and the other background fields even. Write $A=A_{\rm blank}+\xi^2 A_2+\xi^4 A_4+\cdots$ with Taylor coefficients including the factorial divisors. Use the same convention for the other fields. At zeroth order in $\varepsilon$, $r_1=r_+(u)+r_-(v)$. The two profiles may belong to the same or different labels. A common transverse frame is used for each incident profile.

### The finite response being compared

Evaluate the quadratic signal action on the material and geometric solution at zero signal. This is enough for a linear signal probe since its stress starts at second order in signal amplitude. Let $K=K_0+\xi^2 K_2+\xi^4 K_4+\cdots$ be the variational operator for $w$, including density, with $K_0=-4\partial_u\partial_v+O(\kappa)$ on the blank. Use $G$ for the inverse of $K_0$ with zero incoming traces, $f_\kappa$ for the blank signal with incoming profile $f$ and $g_\kappa$ for the backward blank solution with outgoing test profile $g$. Then

```math
 \mathcal T=\int g_\kappa\left(K_4-K_2 G K_2\right)f_\kappa\,dt\,dz .
```

Indeed $K_0 w_4=-(K_4-K_2G K_2)f_\kappa$. Green's identity expresses $-\mathcal T$ as an outgoing boundary pairing with $w_4$. This fixes the overall sign convention. The inverse is retarded on a finite rectangle. At $\kappa=0$ it is $-1/4$ times a double integral from the incoming edges. No infinite-time prescription or division by a null invariant enters this definition.

## 3 · The source of the area change

The longitudinal part of the Einstein density after transverse integration and removal of divergences is

```math
 -\frac{1}{2\kappa}\left[
 2\,\partial A\cdot\partial\Omega
 -\frac A4\mathrm{tr}(E^{-1}\partial E\,E^{-1}\partial E)\right]
```

with flat longitudinal contractions, plus the twist term. To obtain the first term, the area and scalar curvature parts before conformal gauge are $\sqrt{-g}[A\mathcal R(g)+(\nabla A)^2/(2A)]$ inside the gravitational prefactor. Here $\mathcal R(g)=-2D^{-1}\Box\sigma$, $\Box=4\partial_u\partial_v$. The twist density is $A^2 F_{tz}^{\mathsf T} E F_{tz}/(4\kappa D)$. A first-order form replaces it by $`\pi^{\mathsf T}F_{tz}-\kappa D\,\pi^{\mathsf T}E^{-1}\pi/A^2`$. This removes the singular coefficient of the twist. [The dual calculation](Dual.md) gives the corresponding stationary expansion. After integrating by parts the equation for $W$ is algebraic with positive time stiffness at the blank.

Variation in $\Omega$ gives $`\Box A=-\kappa\,\partial_\Omega L`$ for the remaining reduced density $L$ in $`dt\,dz`$, at fixed $A$. For example the vacuum term $-DH$ gives $2\kappa DH$. The null constraints must be imposed separately. The $uu$ constraint is

$$
 A_{uu}-2\Omega_u A_u+\frac A4\mathrm{tr}[(E^{-1}E_u)^2]
 =-\kappa\tau_{uu}
$$

and likewise along $v$. Here $\tau$ is the reduced matter stress including the clock. One obtains the first two terms from $`2\sqrt A\,\nabla_u\nabla_u\sqrt A`$ and the third from the trace-free shape derivative. The Maxwell term in two longitudinal dimensions has no $uu$ stress.

### A short expansion that keeps the shape

Write $P=W_u$, $Q=W_v$, $L=P^{\mathsf T}EP$, $N=Q^{\mathsf T}EQ$ and $M_1=P^{\mathsf T}EQ$. The exact transverse material matrix is $M=(AE)^{-1}-2(PQ^{\mathsf T}+QP^{\mathsf T})/D$. Consequently

$$
 A b_M=\sqrt{(1-2A M_1/D)^2-4A^2 LN/D^2}.
$$

The pure material quartic term from $-DTA b_M$ is $2TA^2 LN/D$. The leading dual solution at $`A=A_*,D=1,E=I`$ has $`W_u=\partial_u r/\sqrt{A_*H}`$ and $`W_v=-\partial_v r/\sqrt{A_*H}`$. It follows from $AH W_t=-\pi_z$ and $AH W_z=-\pi_t$. Stationarity of the quadratic variational problem means the cubic correction to $W$ drops out of the quartic material density. Thus at the flat reference the quartic term is $2cUV$. Its dependence on the conformal factor at fixed $A$ is $D^{-1}$. The rod kinetic term has no $D$ dependence.

For clarity about orders, at each fixed Taylor order through four the material-induced changes of $A,\Omega,E,Y$ are $O(\kappa)$. The null constraints give $O(\kappa)$ data for the area by one-dimensional integration. The mixed derivative equations for $A,\Omega,E$ have matter sources multiplied by $\kappa$ and bounded coefficients after the first-order twist reduction. The shape kinetic term has no linear area source on the isotropic blank. The clock equation $\partial_a(A\partial^a Y)=0$ responds linearly to the change of area. These equations yield the orders by successive integrations at each Taylor degree. In more detail, the highest unknown at each degree solves the linearized blank equations. The equation for the twist has finite coefficients after eliminating $W$, since its kinetic matrix is nonsingular at $`A_*,H>0`$. In the even sector the gravitational equations multiplied by $\kappa$ have a nonsingular mixed-derivative principal block in $A,\Omega$ and the two shape components. The clock principal coefficient is $A$. On a fixed rectangle, writing each mixed derivative equation as a double integral and its first derivatives as single integrals bounds the solutions and derivatives by their sources and traces with a finite constant. One can subdivide into small rectangles so the first-derivative terms contract in the supremum norm and iterate finitely many times. Smooth data allow the same estimate after differentiation, using sufficiently many input derivatives for the four Taylor orders. This argument concerns the response coefficients around the blank. It makes no global existence claim for finite-amplitude data.

It follows at second order that

$$
 A_{2,uu}=-\kappa U+O(\kappa^{3/2}),\quad
 A_{2,vv}=-\kappa V+O(\kappa^{3/2}),\quad
 \Box A_2=O(\kappa^2).
$$

In the wave equation the vacuum perturbation is multiplied by $\kappa$, the twist potential already contains $\kappa$, and the rod kinetic term is conformally invariant. There is no conflict between a vanishing leading mixed derivative and nonzero pure derivatives. The two null constraints carry the latter. At fourth order the $\Omega$ derivative of the pure material quartic gives

```math
 \Box A_4=4\kappa c\,UV+O(\kappa^{3/2}) .
```

The clock kinetic term and the shape kinetic term are conformally invariant. The vacuum shape tension is stationary at $E=I$ under a trace-free variation. Higher corrections to the rod kinetic energy have zero $\Omega$ derivative as well. This identifies the entire leading trace source at the required order.

## 4 · How the constraints enter the signal

For one signal polarization the reduced two-signal term at zero $W$ is $2 B(A)\psi_u\psi_v$. Its first correction is

$$
 \frac{2(1-\lambda)A}{D}\left(L\psi_v^2+N\psi_u^2\right).
$$

To verify the chirality, expand the projected part $DA b_M[C+J^{\mathsf T}M^{-1}J]/2$ using $C=4\psi_u\psi_v/D$ and $J=2(P\psi_v+Q\psi_u)/D$. The $M_1\psi_u\psi_v$ terms cancel for **every** shape $E$. At fourth order in $W$ the coefficient of $\psi_u\psi_v$ from this projected expression is $4A^2 LN/D^2$. The cubic shift in the dual solution for $W$ can only change coefficients of $\psi_u^2,\psi_v^2$ at this order. Varying the on-shell action to first order in the quadratic signal source requires no further variation of $W$.

At the flat reference this gives the mixed density $2d(Uw_v^2+Vw_u^2)$ and the opposite-direction sixth-order term $4eUVw_uw_v$. Same-direction terms give zero when evaluated bilinearly on $f(u),g(v)$. In the flat limit $K_2 f=-4dV f''$ and $G K_2 f=d f'\int_{v_0}^{v} V$. Integration by parts gives $\int g K_2 G K_2 f=4d^2 I_1$, establishing $\mathcal T_0$.

There are two ways the dynamical geometry changes the opposite-direction answer to first order in $\kappa$.

**Area evolution.** In canonical variables the zero-twist operator is $-\Box+\Box\sqrt B/\sqrt B$. Writing $\Box\sqrt B/\sqrt B=\lambda\Box A/(2B)-\lambda^2(\partial A)^2/(4B^2)$, its fourth-order change is $2b\kappa c UV+O(\kappa^{3/2})$. Its second-order change is only $O(\kappa^{3/2})$ because $\Box A_2=O(\kappa^2)$ and the blank gradient is $O(\sqrt\kappa)$. Thus the response of the term $K_2 G K_2$ in the **canonical** convention starts beyond order $\kappa$.

**Null focusing.** In the mixed density, $\partial_v\psi=B^{-1/2}(w_v-\lambda A_v w/(2B))$. Keep the term linear in $A_{2,v}$ and its partner along $u$. The extra fourth-order density is

$$
 -2db\left(U A_{2,v} w_v w+V A_{2,u} w_u w\right)
$$

up to terms that give zero between the opposite signals or higher orders in $\sqrt\kappa$. The variational operator adds $2db(U A_{2,vv}+V A_{2,uu})=-4db\kappa UV$ to this accuracy. This is precisely the part missed if the area is computed only from $\Box A$.

All other order-$`\kappa`$ responses of the mixed term, including changes of shape, lapse and the cubic correction to the rod profile, multiply $w_u^2$ or $w_v^2$. They vanish on opposite chiral tests. A blank gradient accompanying one of these changes adds a further $O(\sqrt\kappa)$ factor. The pure sixth-order term already uses four rod factors, so it cannot receive a metric response at that degree. Finally $f_\kappa-f$ and $g_\kappa-g$ are $O(\kappa)$ at fixed duration since the blank canonical potential has that order. Combining the two surviving contributions proves §1 at the level of the stated expansion.

## 5 · Controls and limits

### Check without rescaling the propagating field

In $`\sqrt{B_*}\psi`$ the perturbation of the area contributes $K_{\rm area} f=-2b A_{2,v}f'$ on the right signal. At leading order write $A_2=a_U(u)+a_V(v)$, with $a_U''=-\kappa U$, $a_V''=-\kappa V$. The retarded solution is

$$
 G K_{\rm area}f=\frac b2 f(u)[a_V(v)-a_V(v_0)] .
$$

Combine that insertion with the flat mixed insertion on the other side. Each of the two orders contributes $-2db\kappa I_0$ after integrating by parts. The direct $A_4$ insertion gives $`2b\int A_4 f'g'\,dt\,dz=2b\kappa c I_0`$ at leading order. These are the same terms as before, redistributed between the exchange and the local response. Affine integration constants drop out. This is a check of the projected operators on compact tests. Applications that hold raw amplitudes fixed at the edges have to account for the change of canonical boundary data.

### Two pulses that distinguish the effects

Take the square $[-1,1]^2$. Choose both material profiles proportional to $P(u)=(1-u^2)^6$ on their own coordinate and zero outside. The finite polynomials have enough vanishing boundary derivatives for the displayed integrals. Then $U,V$ are even. Two choices of coherent signal and test give separate controls.

| Signal and test shape | Leading flat term | Leading metric response |
|---|---|---|
| $P(u)$ and $P(v)$ | Zero by parity | Proportional to $c-2d$ |
| $uP(u)$ and $vP(v)$ | Nonzero | Zero by parity |

For the second row the weighted mean of $u^2$ under $u^2(1-u^2)^{15}$ on the interval is $3/35$. The derivative of $uP$ contains the factor $1-13u^2$, whose mean is therefore $-4/35$. [The check](exchange.py) evaluates both rows exactly, including the integration measure. These are coherent tests of the supplied model. They do not prepare a state of two definite positive-frequency particles.

### Frequency comparison

For an algebraic momentum check, use two incident factors $\exp(-ipu),\exp(-iqv)$ and opposite outgoing rod products carrying $p,q>0$. Write $s=4pq$. On the selected Fourier coefficient $I_1=-pq I_0$. For the regular coefficient the ratio of the leading metric correction to the leading matter term is consequently

```math
 \frac{2\kappa H}{A_*s}\left(2-\frac{T}{H(1-\beta)}\right).
```

An independent way to get the same ratio is to divide the raw-field kernels by their rod pair factors. The two end insertions become $4dq^2-2b\kappa q/p$ and $4dp^2-2b\kappa p/q$. The intermediate inverse kinetic symbol is $-1/s$. The terms in $\kappa$ result from applying the two pure derivative constraints to the rod pairs. The direct terms, in the same units, are $-es+2b\kappa c$. Keeping first order reproduces the ratio. [The script](exchange.txt) checks this for 324 rational settings. No prescription of $1/0$ for a collinear propagator has been made.

Since $`\kappa H/A_*`$ is the transverse blank curvature, the comparison gives a reason to resolve frequencies above that geometric scale. The expression is a coefficient test, not an expansion uniform down to $s=0$. An increasing duration, a soft endpoint or a shrinking curvature radius can invalidate the fixed-patch estimates. The cancellation point removes this leading response only. It gives no bound on drift, an absolute event rate, loops, external states or detector noise. The use of Einstein dynamics, the compact transverse symmetry and the calibrated matter law are substantive assumptions.
