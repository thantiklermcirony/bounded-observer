> **Earlier paper from R226.** Included for context. Navigation is local and separate R226 calculation links have been removed. [R227 guide](README.md)

# The exceptional dimension of a counted stream

**Daniel John Murray · The Bounded Observer · R226 · Analytical draft for independent review**

[Guide](README.md) · [Four dimensions](Carrier.md) · [Warped metrics](Joint.md) · Exact checks (R226)

What happens if we let the dimension vary? In five spacetime dimensions, the same material stream can be expanding in one fit and contracting in the other.

**Claim.** In the counted stream plus kinetic field model below, in every integer spacetime dimension $N\ge3$ **except five**, the relative metric is unique if a fit exists. In five dimensions a second metric can occur, and there are at most two. This classifies an inverse problem. It neither selects dimension four nor provides evidence for a hidden dimension.

## 1 · Retain the actual premises

Use [Carrier §2](Carrier.md) in dimension $N$, with a fixed common nonzero gravitational coupling and both fits satisfying Einstein's equation with their own cosmological constants. The pressureless component has positive constant mass per particle in each fit and obeys its own geodesic and continuity equations. The shared particle current is an $(N-1)$-form, nonzero somewhere. Compare the same wave map, which can be constant. Use the common labelled events, smooth connected region and same conformal class. Write $d=N-1$.

The assumed scalar probes use $Y_g=\Box_g-c_NR_g$, $c_N=(N-2)/(4(N-1))$. For $\tilde g=sg$ the normalized principal part obeys
$$
 s^{(N+2)/4}Y_{\tilde g}\left(s^{-(N-2)/4}f\right)=Y_g f.
$$
This follows by expansion as in Amplitude (R226). The same gain removal as in [Scale](Scale.md) now adds $c_NR_g$ to the scalar coefficient after removing the drift. Thus for rank-two measured rows every different metric requires
$$
 s=A+B R,\quad B\ne0,\qquad s\tilde R=C+D R,\quad AD-BC\ne0.
$$
The determinant implies $\tilde R$ varies wherever $R$ varies along a curve. We do not assume the four-dimensional quartic bound in other dimensions.

## 2 · The dimension enters twice

Put $u=s^{-1/2}$, $`m'_0=\lambda m_0`$. The volume density multiplies by $s^{N/2}$ and a unit velocity by $s^{-1/2}$. Hence the particle density is multiplied by $s^{-d/2}$ and the covariant dust stress by $\lambda u^{N-3}$. The kinetic stress stays fixed. Taking Einstein's trace gives

```math
 R=\frac{2N\Lambda}{N-2}+\kappa\mathrm{tr}_g K
       -\frac{2\kappa}{N-2}\rho .
```

The second trace multiplied by $s$ and the difference of the trace-free parts give
$$
 \kappa\rho(1-\lambda u^{N-3})=l_0+l_1 s,\qquad
 (\nabla^2u)^\circ=
 \frac{\kappa u}{N-2}\rho(\lambda u^{N-3}-1)
       (U^\flat\otimes U^\flat)^\circ . \tag{1}
$$
Here $l_0,l_1$ are some constants. The trace-free Ricci change is $(N-2)(\nabla^2u)^\circ/u$. If $du$ vanishes throughout the material region, the right side of the second equation vanishes everywhere, even in vacuum. Writing $\nabla^2u=\psi g$ gives $(N-1)d\psi=-\mathrm{Ric}(\nabla u,\cdot)$. As in Carrier, vanishing of $du,\psi$ on an open patch propagates to the whole connected domain. Thus a nonconstant solution requires a material patch with $du\ne0$.

On that patch equality of the geodesic paths gives $\nabla u$ parallel to the flow. The wave map transformation adds $(N-2)d\Psi(\nabla\log\sqrt{s})$, so the map is constant along the flow. Equations (1) make the spatial Hessian coefficient a function of proper time as in Carrier. Thus locally $g=dt^2+a(t)^2h$ with $h$ negative definite, and $u=u(t)$. Along one flow line set $x=1/a$. The kinetic trace is $k x^2$, the density is $b x^d$, $b>0$, and
$$
 s(x)=p+q x^2+r x^d,\qquad
 p=A+\frac{2NB\Lambda}{N-2},\quad q=B\kappa k,\quad
 r=-\frac{2B\kappa b}{N-2}\ne0.
$$
Because $s$ varies, $x$ ranges over an interval. Squaring a necessary consequence of (1) gives the polynomial identity
$$
 s^{N-3}\big(\kappa b x^d-l_0-l_1s\big)^2
        =(\kappa b\lambda)^2 x^{2d}. \tag{2}
$$

## 3 · Three separate exclusions

* **$N\ge6$.** The degree of $s$ is $d$. The left side of (2) has degree at least $(N-3)d>2d$, since the bracket cannot vanish identically.
* **$N=4$.** The left side has odd degree and the right side even degree.
* **$N=3$.** Now $s=p+Q/a^2$ with $Q=q+r\ne0$ by variation. The trace reversal of the dust has zero contraction with its own unit velocity in this dimension, since $1-1/(N-2)=0$. The kinetic term also vanishes in that direction because $d\Psi(U)=0$. Thus $`\mathrm{Ric}_{tt}=2\Lambda`$ and $a''=-\Lambda a$. The corresponding statement holds in the second metric. Write $\tilde a^2=p a^2+Q$, $d\tau/dt=\tilde a/a$. If $p=0$, the second metric is a product and its scalar curvature is constant along the line, contrary to rank two. Otherwise write $z=a^2$, $a'^2=\eta a^2+E$, $\eta=-\Lambda$. The elementary differentiation from [Joint §2](Joint.md) gives

```math
 -\tilde\Lambda(pz+Q)^3=pz\,[\eta pz^2+3\eta Qz+2QE].
```

The constant term gives $\tilde\Lambda=0$, then $\eta=E=0$ contradicts variation. This last case needs the dynamics, since the polynomial (2) alone has lost its scale factor.

## 4 · Five is a real exception

For $N=5$ the bracket in (2) is a nonzero constant by degree. Consequently $s$ is a positive constant times $x^4$, so $p=q=0$. In particular the second projective direction must be
$$
 [s]=[R-10\Lambda/3],
$$
where brackets identify proportional functions and the orientation is chosen for positivity. This condition from one material patch fixes the candidate everywhere since $A,B$ are global constants. Even if the reference cosmological coefficient was unknown, the reference fields and current fix it. At a nonzero current the Einstein equation separates its metric term and the nonproportional dust tensor once the kinetic field and $\kappa$ are fixed. Thus at most two directions are possible.

For existence take a flat four-dimensional spatial slice and
$$
 g=dt^2-a^2d\mathbf y^2,\qquad
 H=\dot a/a>0,\qquad H^2=1+a^{-4},\qquad
 \Lambda=-6,\quad \kappa\rho=6a^{-4},\quad \kappa>0.
$$
Equivalently $a^2=\sinh(2t)$ on $t>0$. The kinetic map is constant. We have $\dot H=-2a^{-4}$, $G_{tt}=6H^2$ and $G_{ij}=(3\dot H+6H^2)g_{ij}$. This solves the dust equations with constant comoving count. The curvature is $R=-20-4a^{-4}$.

Now choose $s=a^{-4}$. Then $d\tau=a^{-2}dt$, $\tilde a=1/a$, $\tilde H=-a^2H<0$, $\tilde H^2=1+\tilde a^{-4}$ and $\kappa\tilde\rho=6\tilde a^{-4}$. The second solution uses the same mass, same cosmological coefficient and coupling. Since $\tilde\rho\tilde a^4=\rho a^4$, the current is identical. Nevertheless the sign of the expansion of the future-directed matter is reversed.

Finally $s\tilde R=-20s-4$. A reference scalar row $m^2+bR$ can be rewritten as
$$
 (96b-5m^2)s+(5b-m^2/4)s\tilde R .
$$
For $(m^2,b)=(1,1),(2,1)$ both refitted mass squares are positive and the measured rows independent. The gains $s^{3/4}$ restore the normalized equations. The exact checks (R226) also substitute into the proper-time operators directly.

The exception needs these restricted records. A freely transported absolute time standard, a measurement of the sign of expansion using material lengths, different allowed probe constants or interactions with the stream can distinguish the solutions. The pressureless material model is an assumption throughout. No property of conscious observers entered this dimension count.
