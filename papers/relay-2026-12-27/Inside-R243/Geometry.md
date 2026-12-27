# One signal on a gravitating, moving grid

**Daniel John Murray · The Bounded Observer · R243 · Local law of response**

[Guide](README.md) · [Finite pulses](Pulse.md) · [Worked example](Tilt.md) · [Return law](Observer.md) · [Checks](Checks.md)

A source that acts briefly changes a later reading. Can an observer inside the experiment determine the size of that change without defining particles in the distant past and future? In the linear signal sector the answer is yes. A coefficient that appeared in an idealized collision in R242 also fixes a response in a finite region of curved spacetime.

## 1 · Inputs and physical variables

Use signature $+---$, a spacetime with two commuting transverse translations and the metric

$$
 ds^2=g_{ab}dy^a dy^b-S_{ij}(dx^i+B^i_a dy^a)(dx^j+B^j_b dy^b).
$$

The two by two base metric $g$ is Lorentzian. The positive matrix $S$ is allowed to change size and shape. Use unit coordinate periods on the transverse torus. The proper area per cell is $A=\sqrt{\det S}$. Two material labels wind once, $X^i=x^i+\chi^i(y)$, and $W=d\chi-B$ is invariant under $x\mapsto x+\ell(y)$. Define

$$
 M=S^{-1}-Wg^{-1}W^{\mathsf T},\quad b=\sqrt{\det M},\quad
 \gamma=g-W^{\mathsf T} S W,\quad
 L=Ab=\sqrt{\det\gamma/\det g}>0 .
$$

Here $M>0$ is part of the domain. The determinant identity follows by moving the rectangular factors through the determinant. Subtracting a positive form from $g$ leaves at least one negative direction. The determinant then makes $\gamma$ Lorentzian. It is the metric along constant material labels. A vector null for $\gamma$ is timelike or null for $g$.

Take the R242 weak constitutive class. The action density for zero signal is $`-a\,{\rm tr}M/2-Tb`$ with positive $a,T$. Allow a canonical scalar clock and Einstein gravity. Consider any smooth solution with constant signal and an admissible material plane. For one transverse-independent linear probe $\psi$ set $C=d\psi\cdot d\psi$, $J=dX\cdot d\psi$ and $P=J^{\mathsf T}M^{-1}J$ with the full metric. The signal part of the action at quadratic order is

```math
 \mathcal L_2=\tfrac12 g_s(b)\,C+\tfrac12[h(b)-g_s(b)]\,(C+P).
```

The subscript on $g_s$ distinguishes the transverse stiffness from the metric. Here $h=\alpha+(1-\alpha)b$ is the affine kinetic law, $0<\alpha<1$ and $`0<g_s\le\alpha`$. The weak joint stability condition makes $1/g_s$ concave in density. Its excess above $1/\alpha$ is nonnegative. A zero anywhere in the interior forces zero everywhere by taking two endpoints on opposite sides of that zero and using concavity. This is the contact result used below. It requires the stability hypotheses on the claimed domain.

The first signal variation of every other equation vanishes at constant signal, since the signal enters quadratically. The second variation need not vanish. Thus the probe equation is an exact **linearization about the coupled solution**. The detector and source are external tests of this response. No finite-strength decoupling or quantization of the geometry has been used.

## 2 · Two metrics enter one wave equation

The inverse update formula gives $\gamma^{-1}=g^{-1}+g^{-1}W^{\mathsf T} M^{-1} Wg^{-1}$. Therefore $C+P=\gamma^{ab}\partial_a\psi\partial_b\psi$. For any Lorentzian two-metric $r$ write $`J_r=\sqrt{-\det r}\,r^{-1}`$. Its determinant is $-1$. Integrate over the transverse unit cell. The kinetic matrix density in $`\tfrac12\int K^{ab}\partial_a\psi\partial_b\psi\,d^2y`$ is exactly

$$
 K=A g_s J_g+\frac{A(h-g_s)}{L}J_\gamma .
$$

At contact $g_s=\alpha$, so with $X=\alpha A$, $Y=1-\alpha$, $B_0=X+Y$, $\beta=X/B_0$,

$$
 K=XJ_g+YJ_\gamma .
$$

The area entering $\beta$ is the area of the chosen transverse cell. The material density is $L/A$. They are reciprocal only at $L=1$. A tilt experiment distinguishes them. The physical setup fixes which translations are averaged. Changing that choice changes the experiment.

The quantity $I=\sqrt{-\det K}$ is a scalar under changes of the two base coordinates. This uses the density factor in two dimensions. The same field normalization and same cell must be used on every trial. Define $c=\tfrac12{\rm tr}(J_g^{-1}J_\gamma)$. Direct expansion of the two by two determinant gives

$$
 I^2=X^2+2cXY+Y^2,\qquad
 \boxed{\frac{I^2/B_0^2-1}{2(c-1)}=
 \beta(1-\beta)=\frac{d\beta}{d\log A}}\qquad(c>1).
$$

For a derivation of the sign, use local null coordinates $`g=D\,du\,dv`$ and set $p=W_u^{\mathsf T}SW_u/D$, $q=W_v^{\mathsf T}SW_v/D$, $z=W_u^{\mathsf T}SW_v/D$. Then

```math
 L^2=(1-2z)^2-4pq,\qquad
 J_g=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 J_\gamma=\frac1L\begin{pmatrix}2q&1-2z\\1-2z&2p\end{pmatrix}.
```

The internal inequality $z^2\le pq$ and $L^2>0$ force $1-2z>0$. Hence $c=(1-2z)/L\ge1$, strictly if $pq>0$. This is an explicit use of the positive **transverse** metric. The base geometry is Lorentzian. No global Euclidean geometry or preferred inertial observer has been introduced.

One moving direction alone can change the characteristic times while leaving $I=B_0$. The excess requires both directions. Writing $K$ as a metric density with determinant $-1$ would discard the scalar being tested. Ray arrival times alone cannot fix it.

## 3 · A sign test outside contact

Consider a frame with $W_t=0$, $W_z\ne0$. In orthonormal base coordinates, $\gamma=\mathrm{diag}(1,-L^2)$ with $L>1$. Then

$$
 K^{tt}=Ah=X+YL,\qquad
 -K^{zz}=A[g_s+(h-g_s)/L^2].
$$

In this case $c=(L+1/L)/2$. The local squared axial speed $s=-K^{zz}/K^{tt}$ and the determinant satisfy

$$
 v=\frac{L^2s-1}{L^2-1}=\frac{g_s}{h},\qquad
 I=Ah\sqrt{s}.
$$

If the affine weight is calibrated independently, predict $`I_*^2=(X+YL)(X+Y/L)`$ before the probe. The discrepancy is

```math
 \boxed{I_*^2-I^2=(X+YL)A(\alpha-g_s)(1-L^{-2})\ge0.}
```

This gives a one-event alternative to the two gravitational comparisons in R242. A measured value above the ceiling rejects the joint hypotheses. Exact equality at one such tilt forces contact on the entire tested density interval by concavity, provided the contact density is interior. An error interval that includes equality gives only bounds. When $L$ is close to one, dividing by $1-L^{-2}$ can magnify noise severely.

If only $s$ and $I$ are measured, one may recover $h=I/(A\sqrt{s})$ and $g_s=hv$. For $b\ne1$ and known normalization $h(1)=1$, $\alpha=(h-b)/(1-b)$. At unit density that slope measurement is blind. A truly predictive version calibrates the weight and geometry separately, then holds out the probe response.

## 4 · The link to a collision

In an unperturbed cell at fixed area use unit flat base metric and normalize each displacement by $\sqrt{AH}$ with $H=a+T$ and $S=AI$. For small material waves let $P$ and $Q$ be the squared norms of the right and left canonical displacement gradients. To leading order $p=P/H$, $q=Q/H$. The scalar obeys

$$
 c-1=\frac{4pq}{L(1-2z+L)},\qquad
 \frac{I}{B_0}=1+2\beta(1-\beta)pq+O(|W|^6).
$$

The first excess in the kinetic scale is fourth order in the material gradients. Multiplying by the two probe legs gives the same order and the same fraction as the R242 six-leg calculation. [The finite pulse derivation](Pulse.md) extracts a reflected signal at this order. [Dual](Dual.md) examines how the physical flux replaces a coordinate displacement. A wave response, an in-out amplitude and a count of particles are different observables. Their relative normalization and dynamical assumptions matter.

For a blank Einstein solution with isotropic transverse metric, zero tilt and scalar clock, put $R=\sqrt A$, $C_X=\kappa H/A$ and $z_0=(\nabla R)^2/(\kappa H)$. The normalized potential ratios of R242 are $U_s/C_X=-\beta+\beta^2 z_0$, $U_r/C_X=3(1-z_0)$. Consequently $-(U_s+\beta^2 U_r/3)/C_X=\beta(1-\beta)$ at matched area. These particular formulas are for the blank. Substituting the same curvature components directly on a shearing or tilted solution would need a separate derivation.

[From local response to a finite measurement](Pulse.md) · [How the observer records it](Observer.md)
