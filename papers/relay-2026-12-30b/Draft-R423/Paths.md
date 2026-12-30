# A speed bound with no global energy cap

**Daniel John Murray · Bounded Observer R423 · 30 December 2026 · Written argument for review**

[Guide](README.md) · [Distance with a bandwidth cap](Distance.md) · [A matching order for the uncertain switch](Relay.md)

Consider two signals 0 and 1 with otherwise identical generators. Use one fixed decomposition into Hermitian terms on sets of sites. A single changed term supported on $S$ differs by $V=H_1-H_0$. Assume support size at most $k\ge1$ for every term, and at each site a sum of incident term norms at most $J$ at either signal. Let $E$ be one fixed effect, $0\le E\le I$, and let both trials use the same launch state. Count $D$ by the shortest overlapping chain of common terms from $S$ to the support of $E$, as in [Distance](Distance.md).

This is a finite version of the Lieb–Robinson argument. See [Nachtergaele and Sims on locality estimates](https://arxiv.org/abs/0712.3318). The aim here is to count the entire task with the same assumptions on both the lower bound and the instrument. There is no priority claim for the method.

Write $\tau^0_t(A)=e^{itH_0}A e^{-itH_0}$. For sets $X$ define

```math
 F_X(t)=\sup_{\|A_X\|\le1}
    \|[\tau^0_{-t}(A_X),E]\|,\qquad t\ge0 ,
```

using only operators on $X$ with identities outside. Since the scalar half of the effect does not affect commutators, $`F_X(t)\le 2\|E-I/2\|\le1`$.

Let $H_X$ be the sum of the terms of $H_0$ touching $X$. Only these terms can fail to commute with $A_X$. Differentiate the commutator in the display. By Jacobi, one contribution is the commutator of the evolving expression with the time-dependent Hermitian generator $\tau^0_{-t}(H_X)$, times a unit imaginary factor. Its propagator preserves the norm. The other term commutes $\tau^0_{-t}(A_X)$ against $[\tau^0_{-t}(H_X),E]$, up to sign and phase. Integrating in this rotating frame gives

```math
 F_X(t)\le F_X(0)+2\sum_{Y\cap X\ne\varnothing}
             \|h_Y\|\int_0^t F_Y(s)\,ds .
```

The sum includes the background term at $S$ if present. Revisiting it in a path cannot shorten the route. After such a visit the remaining terms would themselves connect $S$ to the detector.

Iterate from $X=S$ for $D$ steps. Every earlier initial term vanishes by distance. At each step the incident sum is at most $kJ$, including overlaps and long-range edges counted according to their norm. Bound the last functions by one and integrate over the ordered simplex. For $D=0$ use the starting bound directly. Thus

$$
 F_S(t)\le \frac{(2kJt)^D}{D!}.
$$

Duhamel comparison of the two Heisenberg evolutions gives

```math
 |p_1(t)-p_0(t)|\le \int_0^t \|[V,\tau_s^0(E)]\|\,ds
 \le \frac{\|V\|(2kJ)^D t^{D+1}}{(D+1)!}
 \le \frac{(2kJt)^{D+1}}{k(D+1)!} .
```

Here $`\|V\|\le2J`$. If the supports are disconnected, one may iterate to arbitrary depth and the difference is zero. This does not require product states or a global bound on the norm of the Hamiltonian. It allows a measurement across many sites, with distance computed to the **nearest** one.

To answer both signals with error at most $1/4$ requires contrast at least $1/2$. By $m!\ge(m/e)^m$, this forces $Jt\ge(D+1)/(4ek)$. The bounded-strength assumption is essential. A chain with growing strengths or a nonlocal output changes the comparison.

This inequality measures propagation relative to a specified set of physical interactions. Adding formally zero interactions does not speed propagation. Decomposing a nonlocal term as local ones is permitted only by proving equality or by bounding the resulting error and all extra controls. The graph has not been uniquely selected by the observable data.
