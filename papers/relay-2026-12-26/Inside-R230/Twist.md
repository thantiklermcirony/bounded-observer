# One line, unchanged tides, arbitrarily different inferred energy

**Daniel John Murray · The Bounded Observer · R230 · Analytical draft for review**

[Guide](README.md) · [Independent algebra checks](twist.py) · [Results](twist.txt)

Imagine a falling observer who keeps a perfect record of the tidal field for one second. Change the surrounding geometry so little that every curvature component changes uniformly by a vanishing amount. Keep the entire curvature tensor **exactly unchanged on the observer's trajectory**. Could the gravitational equation now demand arbitrarily negative energy averaged over that very second?

For any genuine higher derivative law in the class below, **yes**, somewhere. Excluding this effect selects Einstein's equation up to two constants. This route uses no Einstein-generated histories. It starts with a demanding physical assumption about the response of a local law to finer and finer spatial structure.

## 1 · A precise conditional theorem

Let $E^{ab}[g]$ be a smooth symmetric tensor formed naturally from a four-dimensional Lorentz metric of signature $+---$ and finitely many of its derivatives. Orientation is allowed. Assume it is defined for every smooth metric jet of this signature, with no other fields or preferred frame, and obeys $\nabla_a E^{ab}=0$ for **every** metric. Here a jet is the list of derivatives at one event up to a specified order. A local diffeomorphism-invariant pure metric action gives such a conservation identity by varying along compactly supported infinitesimal coordinate changes. An action is optional.

Use the convention $E^{ab}=T^{ab}$ for the required source, with coupling included in $E$. For any short timelike unit geodesic segment $\gamma$ of $g$, let $u$ be its velocity. For a fixed smooth nonnegative gate $w$ of interior support and positive integral, form

```math
 L[g,\gamma,w]=\int_\gamma w(\tau) E^{ab}[g]u_a u_b\,d\tau .
```

**Regularity premise.** For each such experiment and every sequence of smooth metrics $g_j$ converging to $g$ in $C^2$ on a fixed compact tube and agreeing there with $g$ through order two **on the line**, these signed integrals are bounded below along the sequence. The tube may be local. The curves, proper times and gates are identical for every member. The lower bound may depend on the experiment and sequence.

**Theorem.** In this class the premise holds if and only if, for real constants $a,b$,

$$
 E^{ab}=a\left(R^{ab}-\tfrac12 Rg^{ab}\right)+b g^{ab}.
$$

Either one-sided bound works. The premise is weaker than continuity of the inferred energy. The result includes $a=0$. A gravitational response and its attractive sign need separate input.

**Physical cost.** This concerns evaluation on arbitrary metrics, whether or not a chosen material can produce them. Such evaluation is called *off shell*. The premise assumes a spatially pointlike line, unrestricted transverse resolution in the family of geometries and a law valid down to arbitrarily short distances. It is distinct from uniqueness of evolution on ordinary initial data. It is also distinct from energy inequalities for actual quantum states on a given background. Finite memory alone gives none of these assumptions. Section 4 shows why spatial averaging matters.

## 2 · Why a genuine higher derivative fails

Write the metric derivatives at order $r$ as $z=g_r$, keeping lower derivatives fixed. Suppose $E$ has order $r\ge3$. For a symmetric matrix $h$ and a covector $p$ put $X=h\otimes p^{\otimes r}$ and $D=D_z$. The coefficient of a change $h\otimes p^{\otimes(r+1)}$ in the highest metric derivatives in the divergence identity gives

$$
 p_a DE^{ab}[X]=0. \tag{1}
$$

This highest derivative identity is standard. See [Anderson and Pohjanpelto, Lemma 9](https://arxiv.org/abs/1202.5811) and [Navarro Garmendia and Navarro Garmendia, Lemma 2.1](https://arxiv.org/pdf/2612.24992). We need its exact consequence along a single direction.

Differentiate (1) with respect to $p$ in direction $q$ to obtain

```math
 q_a DE^{ab}[X]+p_a DE^{ab}[Y]=0,\qquad
 Y=h\otimes \left.\frac{d}{ds}(p+sq)^{\otimes r}\right|_{s=0}.
```

Differentiate this in $z$ along $X$. The term with $p_a$ vanishes by differentiating (1) in $z$ along $Y$ and commuting the two derivatives. Since $q$ is arbitrary, $D^2 E[X,X]=0$ **at every jet**. Consequently

```math
 E(z+sX)=E(z)+s\,DE(z)[X] \quad \text{for all real }s . \tag{2}
```

This exact identity avoids any expansion at a large value of a derivative.

If the order really is $r$, some $DE[X]$ is nonzero with $p$ spacelike. Indeed the expression is polynomial in $p$, the spacelike set is open, and pure powers span the symmetric tensors. At that event $DE[X]$ annihilates $p$ by (1). Thus its restriction to the Lorentzian three-plane perpendicular to $p$ is nonzero. A symmetric quadratic form vanishing on the open timelike cone of that plane would vanish throughout it. Choose a future unit timelike $u$ in the plane with $DE^{ab}[X]u_a u_b\ne0$. Reverse $h$ if necessary to make the result negative.

Realize the jet by a smooth metric locally, for example by its Taylor polynomial near the event. Take the geodesic through it with initial velocity $u$. Use adapted coordinates $(\tau,x,y,z_3)$ with this line at spatial zero, and $dx=p$ at the chosen event. The highest derivative increment transforms tensorially when lower jets coincide. Thus $h$ can be expressed in these coordinates and extended smoothly as $h(\tau)$. The coefficient stays strictly negative on a short fixed segment by continuity. Choose $w$ there.

Let $\psi$ be smooth of compact support, equal to $s^r/r!$ near $s=0$. Multiply the following perturbation by a fixed smooth cutoff equal to one in a neighbourhood of the gated segment and supported in the coordinate tube.

```math
 g_\varepsilon-g=\varepsilon^{r-1/2}\,\psi(x/\varepsilon)\,h(\tau).
```

The $C^2$ difference is $O(\varepsilon^{r-5/2})$, tending to zero even for $r=3$. These remain Lorentz metrics for small $\varepsilon>0$. Every derivative through order $r-1$ agrees on the line. At order $r$ the difference on the gate is exactly $\varepsilon^{-1/2}h(\tau)\otimes dx^{\otimes r}$. By (2) the change in $L$ is a strictly negative constant times $\varepsilon^{-1/2}$. The lower bound fails. Flipping $h$ gives the positive divergence.

This argument removes every true finite order above two. It needs a spatial perturbation only. The duration of observation never shrinks.

## 3 · The remaining second-order step

This is the second-order Lovelock classification. See [Navarro and Navarro](https://arxiv.org/abs/1005.2386) and the orientation discussion in [§2 of the later preprint](https://arxiv.org/pdf/2612.24992). Here is the short argument in the dimension needed.

Use $r=2$ and take the $`m`$th derivative of $E$ with respect to the second metric derivatives, for $m=1,2$. Evaluate it as the scalar polynomial

```math
 T_m(u,v_1,p_1,\ldots,v_m,p_m)
 =u_a u_b\,D^m E^{ab}[v_1^2\otimes p_1^2,\ldots,v_m^2\otimes p_m^2]
```

where every argument is a covector and squares denote tensor squares. It is homogeneous of degree two in each argument. Adding a multiple of $p_i$ to $u$ preserves it by (1) and differentiation. Adding a multiple of $p_i$ to $v_i$ also preserves it. Indeed a coordinate change with identity first derivative, zero second derivative and third derivative proportional to $V\otimes p_i^3$ adds a multiple of $(v\otimes p_i+p_i\otimes v)\otimes p_i^2$ to the second metric derivatives, where $v=g(V,\cdot)$. Such a change fixes the lower derivatives and tensor components at the event. Differentiate this invariance to get the assertion in each slot.

For a polynomial of degree two separately homogeneous in $a,b$, invariance under $a\mapsto a+tb$ implies symmetry in $a,b$. In fact for nonzero $t$,

$$
 U(a,b+ta)=U(-b/t,b+ta)=U(-b,a+b/t).
$$

The left side is polynomial in $t$ with a finite limit at infinity, so equals its limit $U(b,a)$. Applying this to each allowed pair, the transpositions through $u,p_i,v_i$ generate all permutations. Hence $T_m$ is symmetric and unchanged under adding a multiple of any argument to another.

For $m=2$ there are five covectors in dimension four. A linear dependence lets one argument be reduced to zero. Therefore $T_2=0$, and polarization gives $D^2 E=0$. For $m=1$ the coefficient is now independent of all second derivatives. In a normal frame it is a Lorentz-invariant polynomial on triples. For triples spanning a spacelike three-plane, orthogonalize by the allowed additions and rescale to unit lengths. Oriented frame changes and sign flips of individual arguments give the same value on all orthonormal spacelike triples. Thus $T_1$ is a constant times the Gram determinant there, with the sign absorbed into the constant. Equality extends from this open set to every triple by polynomiality.

There is consequently at most one independent second derivative coefficient. The divergence-free Einstein tensor realizes a nonzero one. For example a perturbation of $g_{00}$ by $x^2/2$ at flat spatial zero changes the transverse $22$ component of that tensor. Subtract the corresponding constant multiple. A tensor of order at most one in normal coordinates can depend only on the metric and orientation there, leaving a constant multiple of the metric by Lorentz invariance. This proves necessity. For the converse, agreement of the two-jets already makes the integrands identical.

## 4 · Example and failure of a physically weaker test

Take $ds^2=f(x)d\tau^2-dx^2-dy^2-dz^2$, with $f=1+\varepsilon^{7/2}\psi(x/\varepsilon)$ and $\psi(s)=s^4/24$ near zero, smoothly cut off. Then

$$
 R=\frac{f''}{f}-\frac{(f')^2}{2 f^2},\qquad R(0)=R'(0)=0,\qquad R''(0)=\varepsilon^{-1/2}.
$$

The line at spatial zero is geodesic and has the same tidal readings as flat space for the entire experiment. The inverse metric variation of the $R^2$ action is

$$
 E_{ab}=2R R_{ab}-\tfrac12g_{ab}R^2+2(g_{ab}\Box R-\nabla_a\nabla_b R).
$$

On that line $E_{00}=-2\varepsilon^{-1/2}$. The [exact table](twist.txt) shows the contrast with the shrinking curvature scale $\varepsilon^{3/2}$.

Now replace the line by a **fixed smooth spacetime weight** $W^{ab}$ of compact support and integrate $E_{ab}W^{ab}$ with the metric volume measure. For $R^2$ both derivatives on $R$ can be transferred by parts onto the test tensor. The resulting integral depends continuously on $g$ in $C^2$ on that support. Thus this higher derivative action **passes** the corresponding test with every such fixed weight. The same transfer works for smooth algebraic curvature actions under fixed smooth metric variations by the definition of first variation. A device that always averages over a finite smooth spatial profile has a real loophole. The line theorem supplies no experimental exclusion for it.

### A sharp scale test with smooth detectors

There is a version using only nonzero spatial widths. Its price is comparison across arbitrarily small widths. In the adapted chart let $\mathbf x=(x,y,z_3)$, let $U$ be a fixed smooth extension of the observer velocity and take a fixed smooth nonnegative profile $\chi$ of unit integral supported in the unit spatial coordinate ball. Keep the time gate fixed. Define

```math
 L_\ell[g]=\int w(\tau)\ell^{-3}\chi(\mathbf x/\ell)
          E_{ab}[g] U^a U^b\,d\tau\,d^3\mathbf x .
```

The profile here is a prescribed density in the chart. One can include smooth metric normalization and volume factors as well. At a fixed smooth background define

```math
 S_\ell=\sup_{\|k\|_{C^2}\le1,\ j^2_\gamma k=0}
 \left|\left.\frac{d}{ds} L_\ell[g+sk]\right|_{s=0}\right|.
```

Use smooth perturbations of compact support in a fixed tube with all their derivatives through order two zero on the line. The norm is the maximum coordinate-component norm through order two there in fixed units. Changing smooth coordinates on the compact tube changes the norm by bounded factors.

If the true differential order is $r\ge3$, every fixed experiment has $S_\ell=O(\ell^{2-r})$. **Some experiment has $`S_\ell\ge c\,\ell^{2-r}`$ for all sufficiently small $\ell$**, with $c>0$. At order two or less the upper bound is $O(1)$.

* For the upper bound, linearize at $g$. Each term is a smooth coefficient times a derivative of $k$ of order $m\le r$. For $m>2$, move $m-2$ derivatives by parts onto the coefficients, velocity and weights. Each spatial derivative of the normalized profile contributes at most one inverse width in its integral norm. Time derivatives incur no inverse width. This proves the bound uniformly in $k$.
* For the lower bound, use the nonzero coefficient in section 2, with $h$ constant in adapted components on a sufficiently short segment. Take $k=c_0\ell^2\psi(x/\ell)h$ with fixed cutoff as before, $\psi(s)=s^r/r!$ on $[-1,1]$, and a fixed $c_0>0$ small enough for the norm constraint. Throughout the spatial profile the order $r$ perturbation is $c_0\ell^{2-r}h\otimes dx^{\otimes r}$. Multiplying the integrated response by $\ell^{r-2}$ and rescaling $\mathbf x=\ell\mathbf y$, the terms of lower order tend to zero. The leading term tends to $c_0$ times the nonzero signed line coefficient previously found. The supremum therefore has the claimed lower bound.

For $R^2$ at flat space choose $k_{00}=\ell^2\psi(x/\ell)$ with $\psi(s)=s^4/24$ throughout the profile, all other components zero. The perturbation norm is uniformly bounded, allowing a width-independent normalization. Before normalization the first variation of $R$ there is $x^2/(2\ell^2)$, so that of $E_{00}$ is exactly $-2/\ell^2$ throughout the profile. With a unit-integral gate this is also the integrated answer. The [exact table](twist.txt) gives five widths.

In particular, bounded sensitivity as width decreases also selects the Einstein form. In this linear test, every probe has smooth finite support. The derivative is of the required source under prescribed changes of geometry. Neither arbitrary preparations of $k$ nor a device coupling to that source have been demonstrated. No single resolution determines the exponent.

## 5 · Which functions of the four invariants survive?

Take the metric action with integrand $\sqrt{|g|}F(R,P,G,Q)$, in the conventions of this package. Here $Q=R_{ab}R^{ab}$, $G=R_{abcd}R^{abcd}-4Q+R^2$, and $P=\tfrac12\varepsilon^{abcd}R_{ab}{}^{ef}R_{cdef}$ with $\varepsilon^{0123}=1$ in an oriented orthonormal frame. Assume $F$ is smooth on all of $\mathbb R^4$. The theorem forces

$$
 F=aR+bP+cG+d .
$$

To prove this stronger statement about the integrand, take an oriented bivector basis $(01,02,03,23,31,12)$. The all-lowered curvature matrix has blocks

```math
 \begin{pmatrix} A&B\\ B^T&C\end{pmatrix},
 \qquad A=A^T,\quad C=C^T,\quad \mathrm{tr}\, B=0 .
```

These are exactly the algebraic symmetries including the first Bianchi identity. Any such curvature is accessible at a metric jet. In normal coordinates prescribe the quadratic term $-R_{acbd}x^cx^d/3$ in $g_{ab}$. With lower and other second metric derivatives fixed, $A$ varies by $-\delta g_{ij,00}/2$ while $B,C$ stay fixed. The coefficient of the pure fourth time derivatives in the spatial Euler equations is the Hessian of the density in these six accelerations, up to invertible changes of component convention. Indeed only the twice-time-differentiated partial derivative of the density with respect to $g_{ij,00}$ contributes. By section 2 it must vanish. Thus $D_A^2 F=0$ for the composite function.

Write $`D=C-A,\ L=C+A,\ d_0=\mathrm{tr}\,D`$, and $B=S+W$ for the symmetric and skew parts. Use the positive component inner product on the spatial blocks. Direct contraction gives

```math
 \begin{aligned}
 R&=2d_0,\qquad P=8D:S,\\
 Q&=|L|^2+d_0^2-4|W|^2,\\
 G&=-8(A:C+\mathrm{tr}\,B^2)
 =2|D|^2-8|S|^2-2Q+2d_0^2 .
 \end{aligned}
```

Only $Q$ has a second derivative in $A$. With $J=D_A(R,P,G,Q)$ and $F''$ its ordinary four-variable Hessian,

```math
 0=J^T F'' J+F_Q D_A^2 Q,\qquad
 D_A^2 Q[H,H]=2|H|^2+2(\mathrm{tr}\,H)^2.
```

The map $J$ has at least two kernel directions. Any nonzero one forces $F_Q=0$. At any rank-four representative surjectivity then forces $F''=0$.

**Every four-tuple has a rank-four representative.** The rows of $J$ correspond to $-2I,-8S,-8C,2(L-d_0 I)$. Choose three orthonormal traceless symmetric blocks $E_1,E_2,E_3$. At any target values take $d_0=R/2$ and

```math
 \begin{aligned}
 S&=t E_1,\qquad D=d_0 I/3+\frac{P}{8t} E_1+v E_2,\qquad L=\ell E_3,\\
 v^2&=(G+2Q-2R^2/3)/2+4t^2-(P/(8t))^2,\qquad
 |W|^2=(\ell^2+d_0^2-Q)/4 .
 \end{aligned}
```

Large positive $t,\ell$ allow $v>0$ and real skew $W$. Set $C=(L+D)/2,\ A=(L-D)/2$. The four rows are independent and the contractions hit the target. This includes vanishing invariants, for which flat space itself would be a poor test. It follows that $F_Q=0$ and $F''=0$ everywhere. The converse holds because the oriented Pontryagin and Euler densities have zero bulk variation in four dimensions. Their curvature two-form products vary by exterior derivatives by the connection Bianchi identity, using the trace and the invariant alternating tensor respectively.

**Consequence for the scale test.** This action uses metric derivatives only through order two, so its Euler tensor has order at most four. Vanishing of all fourth derivative coefficients alone was enough for the acceleration argument. Thus every function outside the displayed affine class has genuine order four somewhere. At a suitable background and orientation the sensitivity is then bounded above and below by positive constants times $\ell^{-2}$. In this class excluding even that rate in every experiment suffices. Any nonzero multiple of $Q$ added to the displayed affine form is among the excluded terms.

The [short calculation](twist.py) checks the contractions directly on twenty algebraic jets, the Jacobian by exact differences, and rank eleven for the map from $F_Q$ and the ten Hessian entries into the twenty-one symmetric acceleration entries there. The universal proof is analytical. The checks use no empirical data and are separate from Lean.

This argument determines neither the microscopic matter laws nor a physical cutoff. A real resolution limit, further fields, a restriction to dynamically producible metrics or a nonlocal equation can all change the conclusion. The immediate question is which transverse structures a material recorder can actually distinguish or support.
