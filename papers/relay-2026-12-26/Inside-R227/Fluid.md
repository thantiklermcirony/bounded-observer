# Can a counted fluid distinguish expansion from contraction?

**Daniel John Murray · The Bounded Observer · R227 · Analytical draft for independent review**

[Guide](README.md) · [Prior counted stream](Carrier.md) · [Exact calculations](fluid.py)

The count of particles crossing each surface can distinguish two wave-compatible metrics for dust. What if the particles exert pressure? **A broad class of fixed pressure laws still determines a unique relative ruler. A single analytic law with positive pressure and subluminal sound speed can also fail.** For one fluid with the same law and gravitational constants, a density calibration plus the sign of expansion at one regular event suffices. The example below shows exactly why the sign matters.

## 1 · What a second fit must preserve

Use a smooth connected four-dimensional patch of labelled events, signature $(+---)$ and $G+\Lambda g=\kappa T$. The constants $\kappa\ne0,\Lambda$ may differ between fits unless specified. Assume the rank-two scalar wave data of [Carrier](Carrier.md), with unknown independent gains, constant mass squares $m_i^2\ge0$ and curvature coefficients $b_i$. In the true representative the reduced rows are $m_i^2+b_iR$. A nonproportional second metric $\tilde g=s g$ requires
$$
s=A+B R>0,\quad B\ne0,\qquad s\tilde R=C+D R,\quad AD-BC\ne0 .
$$
In particular $\tilde R$ is a constant plus a **nonzero** multiple of $1/s$.

Let $n>0$ be particle density, $U$ the unit velocity, and take an isentropic fluid

```math
J=n\,\iota_U\mathrm{vol}_g,\quad dJ=0,\quad
\mu=\rho'(n)>0,\quad p=n\mu-\rho,\quad
T_{\rm f}=(\rho+p)U^\flat\otimes U^\flat-pg .
```

The count form $J$ is identical in the two fits. Consequently $\tilde U=U/\sqrt s$ and $y=\tilde n=n s^{-3/2}$. The density law is a function of the local proper density in each fit. In sections 1–2 other source terms may be present if their combined trace vanishes in each metric. Set
$$
F(n)=\rho-3p=4\rho-3n\rho'(n),\qquad R=4\Lambda-\kappa F(n).
$$
Here and below a constant energy density can be absorbed into the cosmological term. Taking both traces gives a necessary identity for constants $P,Q,\alpha,\beta$,

```math
\boxed{s=P+QF(n),\qquad s\,\tilde F(n s^{-3/2})=\alpha+\beta s,\qquad Q\alpha\ne0.} \tag{1}
```

Rank two forces $R$, hence $n$, to vary over an interval. The tilde denotes the *second* law, possibly the same one. Equation (1) is a rejection test. An identity in (1) alone does not solve the Einstein equations.

There is also a velocity test if the fluid is separately conserved. Write $D_\perp$ for derivatives projected orthogonally to $U$. The Euler equation gives the acceleration covector $a=D_\perp p/(\rho+p)=D_\perp\log\mu$. Conformal rescaling gives $\tilde a=a-D_\perp\log\sqrt s$ by the connection difference. Thus

```math
D_\perp\log\!\left(\sqrt s\,\tilde\mu(y)/\mu(n)\right)=0.
```

For $r=d\log s/d\log n$ and $c^2=dp/d\rho=d\log\mu/d\log n$ this reads
$$
\left[\tilde c^2-c^2+\tfrac12(1-3\tilde c^2)r\right]D_\perp\log n=0 . \tag{2}
$$
Any candidate with nonzero bracket at a measured spatial density gradient fails. In homogeneous flows the gradient vanishes and the test loses its power.

## 2 · Rigidity for finite sums of powers

Suppose both densities are finite sums of real powers $c_j n^{q_j}$ on the sampled intervals, with distinct $q_j>2/3$ and nonzero coefficients. The lists can differ. Units of density are fixed when taking powers. Drop terms with $q_j=4/3$ from the **trace**, since their pressure is $\rho_j/3$. If no terms remain in either trace the assumed rank two is impossible.

**Theorem.** A different ruler requires just one surviving power in each trace, with exponents $q,\tilde q$ satisfying
$$
\frac1q+\frac1{\tilde q}=\frac32,\qquad s=\text{constant}\cdot n^q .
$$
Thus a fixed list of surviving exponents gives uniqueness up to one global unit, even with unknown coefficients. For the same single power the only possible exponent would be $4/3$, already absent. Terms of opposite trace sign, and changes of sign of the total trace, are allowed.

**Proof.** Write $t=\log n$. The function $S(t)=P+QF(e^t)$ extends to an entire finite sum of exponentials. The left side of (1) is a sum of

```math
\tilde f_j e^{\tilde q_j t}\,S(t)^{1-3\tilde q_j/2}
```

with nonzero trace coefficients $\tilde f_j$. It equals $\alpha+\beta S(t)$ on the real interval. If $S$ has a complex zero, continue this identity from the interval along a path avoiding the isolated zeros and approach the chosen zero on a short straight segment. A local logarithm of $S$ continues along the path. The term with largest $\tilde q_j$ diverges in magnitude and dominates every other term since the exponents are real and strictly ordered. The right side stays bounded. This contradiction concerns analytic expressions fixed by the interval data and requires no physical extension of the patch.

Hence $S=e^h$ with $h$ entire, obtained by integrating $S'/S$. On $|t|=L$ we have $`\mathrm{Re}\,h\le c+dL`$ from the finite sum bound. The mean of $`\mathrm{Re}\,h`$ is its value at zero, so the mean of $`|\mathrm{Re}\,h|`$ is $O(1+L)$. For $k\ge1$ the $`k`$th positive Fourier coefficient of this real part on the circle is $h^{(k)}(0)L^k/(2k!)$. Letting $L$ grow kills all coefficients of $h$ of order at least two. Thus $S$ is one exponential with real exponent by positivity on the interval. Linear independence of distinct exponentials forces $P=0$ and just one active $q$.

Substitution gives powers $n^{q+\tilde q_j(1-3q/2)}$ on the left of (1). They are distinct and all exponents are below $q$. On the right $\alpha\ne0$, so $\beta=0$ and only one exponent, zero, can occur. This proves the theorem.

**A four-event version for a trace that changes sign.** Take the same $\rho=n+n^2$ in both fits. Then $p=n^2$, $F=n-2n^2$. Each pair $(1/8,3/8)$ and $(1/6,1/3)$ has equal trace within the pair. The two traces are $3/32$ and $1/9$. Thus each pair shares a trial value of $s$. Within either pair the difference of the left sides of (1) is
$$
(n_1-n_2)(s^{-1/2}-s^{-2}).
$$
It must vanish, forcing $s=1$ at two distinct traces, hence $Q=0$. More generally with these exact densities, $s\le M$ and absolute residual at most $\epsilon$ per event in the second identity of (1), one gets $|Q|\le1152M^2\epsilon$. Indeed $|s-1|\le|s^{3/2}-1|\le2M^2\epsilon/|n_1-n_2|$ in each pair. This bound holds with the first identity and the density values fixed. It is not a bound for arbitrary measurement errors.

## 3 · The reciprocal powers can really occur

In the following examples the fluid is the sole source, $\kappa=1$, and spatial slices are flat. For $g=dt^2-a^2d\mathbf x^2$, $H=\dot a/a$, one has
$$
G_{tt}=3H^2,\qquad G_{ij}=(2\dot H+3H^2)g_{ij},\qquad R=-6(\dot H+2H^2).
$$
Use $n=a^{-3}$ so $J$ is the coordinate spatial volume form. Take $\Lambda=-3$ in both fits and an expanding solution with
$$
H^2=1+\frac{25}{16}a^{-18/5},\qquad
\rho(n)=\frac{75}{16}n^{6/5},\qquad p=\rho/5 .
$$
Put $s=a^{-18/5}$ and $`d\tilde t=\sqrt s\,dt`$. Then $\tilde a=a^{-4/5}$ and $\tilde H=-4H/(5\sqrt s)$, giving
$$
\tilde H^2=1+\frac{16}{25}\tilde a^{-9/2},\qquad
\tilde\rho(y)=\frac{48}{25}y^{3/2},\qquad \tilde p=\tilde\rho/2 .
$$
Differentiating the two Hubble equations verifies both spatial Einstein equations. The common current gives $y=\tilde a^{-3}$. The curvatures obey $R=-12-15s/8$ and $s\tilde R=-12s+24/25$. The rows $(m^2,b)=(1,0),(2,1/12)$ become $(25/2,25/24),(395/32,25/24)$ respectively in the second fit. The gain $\sqrt s$ restores identical normalized scalar wave equations. The reciprocal powers therefore give an actual ambiguity when the pressure law can change.

## 4 · What a single calibration buys for an arbitrary smooth law

**Theorem.** Suppose the only source is one fluid with the same smooth $\rho(n)$ and the same $\kappa,\Lambda$ in both fits. At one event suppose $n=y$ and $dR\ne0$. Then either the metrics agree everywhere, or **the expansion of the counted flow has opposite nonzero signs at that event**. In the second case the metrics locally have homogeneous spatial slices of constant curvature, and the two scale factors are time reflections. The extra density calibration is independent of the count form.

**Proof.** A different fit has $s=1$ at the event and $`ds=B\,dR\ne0`$. As $F'(n)=\mu(1-3c^2)$, both $1-3c^2$ and $r$ in (2) are nonzero there. Also $\tilde c^2=c^2$ there. Thus the bracket is nonzero throughout a small neighbourhood and $D_\perp n=0$ there. The fluid is geodesic by Euler, $dn$ is timelike, and its levels have $U$ as unit normal. In proper-time coordinates along those normals $g=dt^2+g_t$, $U=\partial_t$, and $n,s$ depend only on $t$.

Put $u=s^{-1/2}$ and $h_{\rm f}=\rho+p$. The trace-free Einstein difference, using the conformal Ricci change $2(\nabla^2u)^\circ/u$, gives
$$
(\nabla^2u)^\circ=\tfrac12\kappa u(s\tilde h_{\rm f}-h_{\rm f})
(U^\flat\otimes U^\flat)^\circ .
$$
Here $\circ$ removes the metric trace. The coefficient depends only on $t$. The $tt$ entry then fixes the pure metric term of the Hessian as a function of $t$ only. Its spatial part $`\dot u\,\partial_t g_t/2`$ forces $g_t=-a(t)^2\gamma$ with $\gamma$ fixed and positive definite. The spatial Einstein equation has isotropic source. Since the time-dependent spatial Ricci terms of this warped metric are multiples of $\gamma$, its intrinsic $\mathrm{Ric}(\gamma)$ must also be proportional to $\gamma$. The contracted Bianchi identity makes the factor constant, and in three dimensions Ricci determines curvature. Write $\mathrm{Ric}(\gamma)=2K\gamma$.

Use common conformal time $d\eta=dt/a$ centred at the event and normalize $a(0)=1$. Put $`b=\sqrt s\,a`$. Conservation gives $n=n_0 a^{-3}$ and $y=n_0 b^{-3}$. Substitution in the temporal and spatial Einstein equations gives
$$
3(a'^2+Ka^2)=(\kappa\rho-\Lambda)a^4,\qquad
2aa''-a'^2+Ka^2=(-\kappa p-\Lambda)a^4 ,
$$
and the same equations with $b$ replacing $a$. At zero $a=b=1$ and $b'^2=a'^2$. Equality of first derivatives would give $ds=0$, so $b'=-a'\ne0$. The expansion scalars are $3a'/a^2$ and $3b'/b^2$. The spatial equation is the same smooth second-order equation for either factor and is invariant under time reflection. Uniqueness gives $b(\eta)=a(-\eta)$ locally. This proves the claim. A constant proportionality was already fixed by $n=y$.

Consequently **every such local ambiguity** lies in a simple family. Substituting $R=-6(a''+Ka)/a^3$ into $b^2/a^2=A+B R$ and reflecting yields
$$
a''+Ka=c a^3+d a b^2,\qquad b''+Kb=c b^3+d b a^2,\qquad
c=A/(6B),\quad d=-1/(6B)\ne0 .
$$
The material law and admissible wave masses must still be checked. This reduction leads directly to the next example.

## 5 · One analytic fluid law can also admit both rulers

Choose $K=c=\Lambda=0$, $d=\kappa=1$ and use conformal time $\eta$ on a small symmetric interval about zero. Solve the polynomial system

```math
a''=a\,b^2,\qquad b''=b\,a^2,\qquad
a(0)=b(0)=1,\quad a'(0)=2,\quad b'(0)=-2 .
```

Here $b$ denotes a second scale factor. Local analytic existence and uniqueness give $b(\eta)=a(-\eta)$. Both factors stay positive and monotone on a sufficiently small interval. Compare
$$
g=a^2(d\eta^2-d\mathbf x^2),\qquad
\tilde g=b^2(d\eta^2-d\mathbf x^2),\qquad s=b^2/a^2 .
$$
In both metrics take increasing $\eta$ as future and the unit comoving velocity. Define **one** analytic density law by eliminating $\eta$ locally from
$$
n=a^{-3},\qquad \rho(n)=3a'^2/a^4 .
$$
The elimination is valid since $a'\ne0$. Then
$$
p=n\rho'(n)-\rho=(a'^2-2aa'')/a^4 .
$$
These are precisely the temporal and spatial Einstein equations above with $`dt=a\,d\eta`$. Replacing $a$ by $b$ gives the same law at $y=b^{-3}$ on the same density interval by reflection. Both currents are $d^3\mathbf x$, and both Euler equations hold by homogeneity. At the central event $\rho=12$, $p=2$, $d\rho/d\eta=-84$, $dp/d\eta=-12$. Hence $\mu>0$, $`0<p<\rho`$ and $`0<dp/d\rho<1`$ hold on an open interval, with central sound speed squared $1/7$. Positive $\mu$ also lets us write the same local law as $p=p(\rho)$.

The acceleration equations give
$$
R=-6a''/a^3=-6s,\qquad s\tilde R=-6 .
$$
Every row $m^2+\xi R$ becomes $(-6\xi)s+(-m^2/6)s\tilde R$. Use $(m^2,\xi)=(1,-1/6),(2,-1/6)$, giving positive masses in both fits. The gain $\sqrt s$ again restores the recorded equations. The rows have rank two since $s'(0)=-8$. At $\eta=0$ even the densities and rulers agree, but the future Hubble rates are $+2$ and $-2$.

The two histories are related by time reflection. That reflection reverses the chosen future and exchanges labelled events. The claim concerns equality of the specified records **at fixed events**. An oriented measurement of material expansion or a second density reading at a labelled event off the central slice would distinguish the histories. The law was constructed for this example. No naturally occurring material with this law is asserted.

**A local test without a calibrated density meter.** Suppose an additional adiabatic compression measurement supplies $c^2=dp/d\rho$ and its direction of change along the future flow. For a known common law on an interval where $dc^2/dn\ne0$, the value gives $n$, and $U(n)=-n\nabla_a U^a$ gives the expansion sign from the trend. A positive clock conversion cannot change that sign. Here differentiating the system gives $\rho''(0)=702$, $p''(0)=106$. Thus the two histories predict the same $c^2=1/7$ at the crossing but opposite slopes $-10/147$ and $+10/147$ in $\eta$. Their common law has $dc^2/dn=5/441$ there. This additional reading implements the test of section 4. It is distinct from the internal-state response in [Trace](Trace.md).

## 6 · Keeping the kinetic field in the prior model

One useful extension survives when the fluid is no longer the only traceful source. Keep [Carrier](Carrier.md)'s same wave map $\Psi$, kinetic tensor $K$ and common coupling, with no other matter. Take $\rho=c n^{1+w}$ and $\tilde\rho=\tilde c y^{1+w}$ with $c,\tilde c>0$, $w>-1/3$, $w\ne1/3$ common. The separately conserved fluid has $p=w\rho$. **The relative metric is unique.**

Suppose $s$ varies. Put $u=s^{-1/2}$, $h=3(1+w)>2$, and $\lambda=\tilde c/c$. The trace of the kinetic source cancels on subtraction after multiplying the second scalar equation by $s$. Since $1-3w\ne0$, the two traces imply
$$
\rho(1-\lambda s^{1-h/2})=l_0+l_1s . \tag{3}
$$
Choose a patch with $ds\ne0$ and nonzero parenthesis. Euler now gives $(1-3w)D_\perp\log\sqrt s=0$ directly. By (3) density and pressure are constant across the flow, so the acceleration vanishes. The wave map difference gives $d\Psi(\nabla u)=0$. Finally the trace-free Einstein difference is
$$
(\nabla^2 u)^\circ=-\tfrac12\kappa u(1+w)(l_0+l_1 s)
(U^\flat\otimes U^\flat)^\circ .
$$
Here $\circ$ removes the metric trace. As in [Carrier §3](Carrier.md), use the geodesic normals to the levels of $u$ as proper-time lines. Then $U=\partial_t$ and $u=u(t)$. The temporal Hessian fixes its metric coefficient as a function of $t$ alone, and the spatial Hessian $u'\partial_t g_t/2$ gives $g_t=a(t)^2\gamma$ with $\gamma$ fixed.

Along one flow line write $x=1/a$. The map is time independent, so $`\mathrm{tr}_g K=kx^2`$, and conservation gives $\rho=d x^h$, $d>0$. Since $`R=4\Lambda+\kappa\,\mathrm{tr}_g K-\kappa(1-3w)\rho`$, the wave relation requires
$$
s=P+Qx^2+E x^h,\quad E\ne0,\qquad
d x^h-l_0-l_1s=\lambda d x^h s^{1-h/2} .
$$
The identity extends by real analyticity throughout the connected positive-$`x`$ interval where $s>0$ containing the sampled values. No finite positive endpoint can have $s=0$ since the right side would diverge. Thus $E>0$ and we can compare powers as $x\to\infty$. The left side has leading exponent in $`\{0,2,h\}`$ and cannot vanish identically. The right has exponent $h(2-h/2)$, strictly between zero and two for $`2<h<4`$ and negative for $h>4$. This contradiction proves the claim. The argument leaves the kinetic field plus a radiation fluid ($h=4$) undecided.

[The checks](fluid.py) use exact rational arithmetic for the finite test and reciprocal example, and formal Taylor coefficients for the common-law example. The local existence argument supplies the analytic solution. These are model comparisons, not experimental measurements.
