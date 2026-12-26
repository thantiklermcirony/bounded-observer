> **Earlier paper from R226.** Included for context. Navigation is local and separate R226 calculation links have been removed. [R227 guide](README.md)

# Does the ambiguity survive a massive observer?

**Daniel John Murray · The Bounded Observer · R226 · Main synthesis for independent review**

[Guide](README.md) · [Wave data](Scale.md) · [Two self-consistent backgrounds](Joint.md) · Algebra (R226)

In [Joint](Joint.md) the same dynamical matter fields and wave equations can admit two different assignments of proper time. Now include the mass of the material carrying the record. A common particle count need not give a common energy density if the volume assigned to the particles changes. Can this freedom rescue both geometries?

**In the following model even an arbitrarily dilute, nonzero smooth stream forces a unique relative metric in exact data.** Neither an absolute mass calibration nor known wave gains are needed. The count of particles crossing a surface must be shared. This result concerns a pressureless material carrier. Its capacity for memory, learning or subjective experience plays no role in the proof.

## 1 · A quick test when a source tensor really is shared

First keep [Joint](Joint.md)'s fixed covariant $T$, but allow different nonzero constant gravitational couplings. A different wave scale $s=A+B R$, $B\ne0$, requires

```math
 \left(T-\tfrac12\mathrm{tr}_g(T)g\right)(\nabla s,\cdot)=0 .
```

If this trace reversal is invertible and $T^\circ\ne0$ at **one event**, then both conditions persist in a neighbourhood. The scale is constant there. The trace-free Einstein equations on that open set give $\kappa'=\kappa$. Section 3 of Joint now requires $d(s^{-1/2})$ nowhere zero, a contradiction. The two conditions are invariant under changing the representative in the conformal class.

For example a positive density of freely moving massive material with stress $\rho U^\flat\otimes U^\flat$, $g(U,U)=1$, contributes $\rho(U^\flat\otimes U^\flat-g/2)$ to this trace reversal. In its orthonormal rest frame this is a strictly positive definite bilinear form, including on spacelike vectors. Add any number of positive kinetic scalar or wave map contributions $K$ and positive null streams. The sum stays positive definite, hence invertible and unable to be proportional to a Lorentz metric. This is a sufficient condition. It need not hold for general pressure, vacuum energy, binding stress or quantum sources.

The possible circularity is important. This argument fixes a tensor which the second ruler might have changed. The rest of the paper fixes a **count** instead.

## 2 · Model and record

Let two solutions on a connected oriented four-dimensional region have the rank-two linear wave data of [Scale](Scale.md). Work in signature $(+---)$. These probes are weak enough to be treated in the test-field limit. Let the remaining matter consist of

* a map $\Psi$ into the same positive definite target, with kinetic form $`K=\Psi^*m`$, satisfying the wave map equation of [Joint §4](Joint.md), and
* a smooth pressureless stream with unit velocity $U$, proper number density $n\ge0$, and constant rest mass $m_0>0$. It is separately conserved and follows geodesics where $n>0$.

The map can be constant. Use Einstein's equation with a common nonzero coupling $\kappa$ for the kinetic fields and the stream, and any constant cosmological coefficient in each fit. The two solutions have **identical** event labels, $\Psi$ and the three-form

```math
 J=n\,\iota_U\,\mathrm{vol}_g,\qquad dJ=0 .
```

Integration over an oriented three-surface counts signed crossings. Equality is required locally for every such surface. Only the product of number density and directed volume is compared. Set $\rho=m_0 n$. We allow a different positive rest mass $\tilde m_0=\lambda m_0$, $\lambda>0$. There is no prior knowledge of the speed of a clock on the stream. All fields are smooth, with $J\ne0$ somewhere.

**Claim.** The two metrics differ only by a global positive constant. In particular the cosmological term and the mass are not used as calibrated standards. With $\tilde g=s g$ the result gives $s=\lambda^2$.

## 3 · A varying ruler would have to follow the stream

Suppose for a contradiction that $s$ varies. By rank two,
$$
 s=A+B R,\qquad s\tilde R=C+D R,\qquad B\ne0 .
$$
Put $u=s^{-1/2}$. The volume form multiplies by $s^2$, the directed unit velocity by $s^{-1/2}$ since the same nonzero current identifies its line, and its covector by $s^{1/2}$. Thus

```math
 \tilde n=s^{-3/2}n,\qquad
 \tilde T_{\rm stream}=\lambda u\,\rho\, U^\flat\otimes U^\flat .
```

These formulas for density and stress extend by zero. The kinetic stress $`K-\tfrac12 g\mathrm{tr}_g K`$ is unchanged. Taking the traces of Einstein's equations gives

```math
 R=4\Lambda+\kappa\mathrm{tr}_g K-\kappa\rho,\qquad
 s\tilde R=4\tilde\Lambda s+\kappa\mathrm{tr}_g K-\kappa\lambda u\rho .
```

Consequently for some real constants $l_0,l_1$,
$$
 \boxed{\kappa\rho(1-\lambda u)=l_0+l_1 s .} \tag{1}
$$
The trace-free difference gives a second equation
$$
 (\nabla^2 u)^\circ=
 \tfrac12\kappa u\rho(\lambda u-1)
       (U^\flat\otimes U^\flat)^\circ . \tag{2}
$$

Suppose first there is an open patch with $\rho>0$ and $du\ne0$. The same stream curves must be geodesic up to reparametrization for both metrics. Projecting their conformal connection difference perpendicular to $U$ gives $\nabla u$ parallel to $U$. The difference of the two wave map equations gives $d\Psi(\nabla u)=0$, so the map is constant along the flow.

The nonvanishing gradient is timelike. Use the hypersurfaces of $u$ and flow along their unit geodesic normals. Locally there are proper-time coordinates with $g=dt^2+g_t$, $U=\partial_t$ and $u=u(t)$. Indeed the flow initially has zero cross terms and geodesic motion keeps them zero. The level surfaces stay orthogonal since $U^\flat$ is closed, by hypersurface orthogonality and unit geodesic motion.

Equation (2) says $\nabla^2u=\alpha g+\gamma U^\flat\otimes U^\flat$ with $\gamma=-u(l_0+l_1s)/2$ by (1). Its $tt$ entry gives $\alpha=u''-\gamma$. Both coefficients therefore depend only on $t$. The spatial entries are $u'\partial_t g_t/2=\alpha g_t$. Hence $g_t=a(t)^2 h$ for a fixed negative definite spatial metric $h$.

## 4 · The powers two and three rule out the alternative

Follow one flow line and put $x=1/a$. The map is constant along all flow lines in these coordinates, so its spatial derivatives have no time dependence and $`\mathrm{tr}_g K=k x^2`$. Conserved particle count gives $\rho=d x^3$ with $d>0$, since the comoving volume is proportional to $a^3$. Thus
$$
 s(x)=A+B(4\Lambda+\kappa k x^2-\kappa d x^3).
$$
This is a polynomial of **degree exactly three**. The coefficient of $x^3$ cannot vanish. Since $s$ varies on this line, $x$ takes an interval of values. Equation (1) requires
$$
 s(x)\big[\kappa d x^3-l_0-l_1s(x)\big]^2
       =(\kappa\lambda d)^2 x^6 . \tag{3}
$$
On an interval this is a polynomial identity. The right side is nonzero with even degree. The left side is either zero or has odd degree. This contradiction rules out a varying scale anywhere in the material. The square in (3) is used only for rejection.

Now $du=0$ throughout the nonempty open set $\rho>0$. There (2) forces $\lambda u=1$. On its complement the stream term is zero. Thus $\nabla^2u=\psi g$ everywhere. Divergence gives $3d\psi=-\mathrm{Ric}(\nabla u,\cdot)$. Along any smooth path these two equations are a homogeneous linear transport system for $(du,\psi)$ with zero initial data at a material point. Uniqueness of the linear ordinary differential equation propagates zero throughout the connected region. The constant case also gives $\lambda u=1$ by the trace-free equations directly. This proves the claim, even if the carriers occupy only a small open part of the region.

## 5 · A version with an unknown gravitational coupling

Suppose instead that the stream is the **only traceful matter**. Additional trace-free matter can be present in each fit. Its detailed equations need not agree for the following necessary test. Allow different nonzero constants $\kappa,\tilde\kappa$. Then
$$
 R=4\Lambda-\kappa\rho,\qquad
 s\tilde R=4\tilde\Lambda s-\tilde\kappa\lambda\rho/\sqrt s.
$$
If $s$ varied, $\rho$ would be a nonconstant affine function of $s$. Therefore $\rho/\sqrt{s}$ must also be affine in $s$. Squaring gives the square of a nonzero affine polynomial equal to $s$ times another square on an interval. The degrees again have opposite parity. Hence only one relative ruler works. This argument needs neither the separate geodesic premise nor the assumption that the trace-free component is a test field. It uses the massive stream's count and its rank-one stress law.

## 6 · What has changed for an internal observer?

Two kinetic-field backgrounds in [Joint](Joint.md) had equal matter values even with positive energy. A massive particle current has a different transformation law. A proposed second ruler must agree with the same counted crossings, the same propagation of the material and the same curvature source. Those conditions conflict through (3). The carrier can supply information **by participating in the dynamics**, even before it reads a clock.

The result does not say that observing creates a metric. A stream of non-observing grains would suffice. Adding material to an exact solution requires solving the new equations. There is no claim that dust can simply be pasted into the two example solutions without changing them, or that the rank-two observations exist in every solution. A counting apparatus would also require finite resolution, registration, stability and control of its own interactions.

A non-vacuous model with a stream is the expanding flat dust solution $g=dt^2-t^{4/3}d\mathbf y^2$ on $t>0$. Here $\Lambda=0$, $\kappa\rho=4/(3t^2)$, $J$ is a constant spatial volume form times a constant number density in comoving coordinates, $\Psi$ is constant, and $R=-4/(3t^2)$. Contraction gives $G_{tt}=4/(3t^2)$, $G_{ij}=0$. The wave rows $1,2+R$ have rank two. For an illustration where **waves alone actually admit several rulers in the presence of the stream**, see the next section.

## 7 · Two exact fits to the waves, one to the counted material

Set the reference cosmological coefficient to $+1$ in the sign and unit convention of (1) in [Joint](Joint.md). In a flat spatial patch let

```math
 g=dt^2-a(t)^2d\mathbf y^2,\qquad a^3=\sin^2(\sqrt3\,t/2),
 \qquad y=\kappa\rho=a^{-3}>1,\quad 0<t<\pi/\sqrt3.
```

Denote volume expansion by $\theta=3a'/a$. Direct differentiation gives $\theta^2=3(y-1)$, $\dot\theta=-3y/2$, $\dot y=-\theta y$. Thus $G_{tt}=\theta^2/3=y-1$ and $G_{ij}=(2\dot\theta/3+\theta^2/3)g_{ij}=-g_{ij}$. This is an exact solution with only dust, $\Psi$ constant and $R=4-y$.

Try $s=y-1=3-R$. Then $\Box s=\ddot s+\theta\dot s=3y^2/2$ and $|ds|^2=3s y^2$. The derivative terms in [Scale §2](Scale.md) cancel exactly, giving $s\tilde R=R$. For every observed row $m^2+bR$ one has
$$
 m^2+bR=(m^2/3)s+(b+m^2/3)s\tilde R.
$$
The new mass squares are nonnegative and gain $\sqrt{s}$ restores the entire wave equation. In particular $1,2+R$ give two independent rows. Both candidate metrics fit with the same unknown-in-advance wave model. At $y=2$ they even agree on the scale itself.

Now compare the same current $J$. The second gravitational trace would need
$$
 3-s=4\tilde\Lambda s-c f(s),\qquad
 f(s)=\frac{1+s}{\sqrt{s}},\quad c=\lambda\tilde\kappa/\kappa\ne0 .
$$

| Trial scale $s$ | Reference $y$ | Wave requirement $s\tilde R$ | Count factor $f(s)$ | Trial proper time per reference tick |
| ---: | ---: | ---: | ---: | ---: |
| $1/4$ | $5/4$ | $11/4$ | $5/2$ | $1/2$ |
| $1$ | $2$ | $2$ | $2$ | $1$ |
| $4$ | $5$ | $-1$ | $5/2$ | $2$ |

At the outer two events $f$ is equal. Any affine interpolation predicts $5/2$ in the middle, where the actual value is $2$. More directly the endpoint equations force $\tilde\Lambda=-1/4$ and $c=-6/5$, which miss the middle even allowing a negative coupling.

**A bounded error certificate.** Denote the three measured values in the third column by $w_1,w_2,w_3$. Every prediction $w_i=4\tilde\Lambda s_i-c f(s_i)$ obeys
$$
 -44w_1+75w_2-16w_3=0 .
$$
The wave values instead give $45$. With the two design columns fixed, **at least one absolute residual is at least $45/135=1/3$** in these units. This is sharp for unrestricted signs, attained at $\tilde\Lambda=-1/4,c=-4/3$. Requiring positive coupling only strengthens rejection. The bound concerns errors in the third column at these design points. If counts, event locations or the proposed scales also have errors, both columns must be bounded too. No real measurements are claimed. See the exact calculation (R226) and interactive comparison (R226).

### All three columns can have error

Put the numerical columns in the order $s,f,w$. Allow each of the nine numbers to change independently in **absolute** value by at most $\epsilon$ in this normalization. This even allows changes that violate the formula for $f$. The exact distance to a fitting table in this larger error model is $1/10$.

Indeed, write

```math
 M=\begin{pmatrix}
 1/4&5/2&11/4\\
 1&2&2\\
 4&5/2&-1
 \end{pmatrix},
 \qquad M^{-1}=\frac{1}{45}
 \begin{pmatrix}
 -56&75&-4\\
 72&-90&18\\
 -44&75&-16
 \end{pmatrix}.
```

For any nonzero vector $z$, absolute row sums give $`\|z\|_1\le(3+4+3)\|Mz\|_\infty`$. A fit with the altered columns would give $(M+E)z=0$ for some nonzero $z$, so $`\|Mz\|_\infty\le\epsilon\|z\|_1`$. Hence $\epsilon\ge1/10$. Conversely $z=(3,-4,3)$ gives $Mz=(-1,1,-1)$. Take $E=-(Mz)(1,-1,1)/10$ as an outer product. Every change is of magnitude $1/10$ and the altered columns obey the fit since the third component of $z$ is nonzero. This upper example again allows a negative coupling. With dependent errors or positive coupling the lower bound remains valid, but sharpness need not. These are absolute model units, not percentage errors.

## 8 · Why a small signal can remain difficult to detect

The obstruction is exact. In particular the leading coefficient of the cubic is proportional to the density normalization $d$. The argument makes no uniform accuracy promise as $d$ tends to zero. On a bounded interval of $x$, for fixed $A,B,\kappa,k,\Lambda,\lambda$, set $l_0=l_1=0$. Both sides of (3) are $O(d^2)$. Thus small absolute residuals in that polynomial alone cannot rule out a second geometry uniformly in the material density. Independent error estimates for stress, derivatives, event registration and wave data are essential.

Connections with existing inverse problems depend on the type of access. For example [Kurylev, Lassas, Oksanen and Uhlmann](https://arxiv.org/abs/1406.4776) study controlled local sources and propagation to a larger region. Here there is no active-source reconstruction from one neighbourhood. We assume local equation data throughout the region, plus matched field values and current records. We make no claim of historical priority.
