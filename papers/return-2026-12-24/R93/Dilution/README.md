# Dilution selects a clock that travels with its matter

[Map](../README.md) · [Local calculation](../Neighbour/README.md) · [Higher orders](../Higher/README.md) · [Lean](Dilution.lean) · [Log](Lean-log.txt) · [Tests](check.py) · [Results](results.txt)

**A clock carried by an exactly pressureless fluid cannot also transmit its own small waves if the same causal, stable description extends to arbitrarily low density.** This is a restriction on a specified local fluid action. It leaves independent signal fields available and says nothing about general quantum matter.

## 1. A necessary curvature sign

At fixed proper rate $y$ on the open pressureless branch, assume the [first-derivative fluid and regularity conditions](../Neighbour/README.md). Define $k=f''(y)>0$, $w=y f'(y)-f(y)>0$ and $K=nk,\ W=nw$. Write $G(n,y)$ for twice the energy coefficient in front of the squared spatial phase gradient $P$ in $L=n f(y)-GP/2+O(P^2)$, up to the action sign. Use $G\ge0$, $W-y^2G>0$ and restrict first to a connected interval of $G>0$. The aligned squared wave speed $v^2$ gives the useful variable

$$
T(n)=\frac1G-\frac{y^2}{nw}=\frac{1}{nk v^2}, \qquad
v^2=\frac{GW}{K(W-y^2G)}.
$$

Light speed is one. The causal requirement gives $T\ge 1/(nk)$. The leading discriminant test for a small relative gradient parallel to the propagation direction gives a second, independent condition. Nonreal speeds are unavoidable if

$$
\Delta=\frac{n^2G_n^2}{G}-\frac{n^2G_{nn}}{2}-\frac{G^2y^2}{nw}
=\frac{n^2G^2}{2} T'' >0 .
$$

Thus an admissible $T$ must be **concave**. This is only a necessary test. Real parallel speeds do not prove a well-posed evolution. The gradient neighborhood needed here can shrink with density.

## 2. No propagating interval survives dilution

Take any $`0<r<n<m`$ in the component. Compare the value at $n$ with the straight chord through $r,m$. By concavity and the causal lower bounds at the ends,

$$
T(n)\ \ge\ \frac{m-n}{m-r}\frac1{rk}+\frac{n-r}{m-r}\frac1{mk}
=\frac{m+r-n}{rmk}.
$$

Consequently

$$
\boxed{v^2(n)\le \frac{rm}{n(m+r-n)}.}
$$

If the component reaches arbitrarily low density, keep $n,m$ fixed and send $r$ down to zero. A positive speed is impossible. If its lower endpoint is $a>0$ inside the model's domain, continuity gives $G(r)\to0$ and $T(r)\to+\infty$ there. The same chord with actual $T(r)$ on the right contradicts finite $T(n)$. Thus on $(0,N)$ there is no component of $G>0$ anywhere. The proof only needs continuity of $G$ away from vacuum and two density derivatives on positive components. It needs no value of $G$ at vacuum.

For a **finite** density interval, the tightest point in the displayed bound is the arithmetic midpoint. If density changes by $D=m/r$, then $v\le 2\sqrt D/(D+1)$ there. A factor of four in scale factor for a conserved homogeneous count means $D=64$ and a cap of 0.2462 in light-speed units at that density. This is an illustration, conditional on validity throughout that range. The chord itself saturates the necessary inequality. Higher orders in tilt may still exclude it. For $w=k=y=1$, $T=4-(n-1)^2$ near $n=1$ even gives $\Delta<0$ and $v^2=1/4$ at the center. A finite range cannot be silently extended to vacuum.

## 3. Does this remove all spatial terms?

Vanishing $G$ removes the linear wave. The [higher-order analysis](../Higher/README.md) removes all Taylor coefficients given extra dilution of the coefficients and regularity. It gives an explicit counterexample when only the total cost vanishes. Analyticity at each density need not be uniform near zero.

Here is a separate sufficient condition that also covers nonanalytic functions. At fixed $y$, define the static action cost $C(n,p)=n f(y)-L(n,y,p^2)$ for signed parallel gradient $p$. Assume evenness, zero aligned cost, continuous zero cost in vacuum and joint convexity in density and signed gradient on a rectangle. This last hypothesis is stronger than checking real characteristic speeds. One justification would be nonnegative spatial second variation for every longitudinal rank-one variation at rest at every point of that rectangle. Varying one label gradient along its own axis makes $n$ affine while keeping the other two fixed, and the clock gradient can vary independently along the same axis.

Evenness and convexity give $0=C(n,0)\le C(n,p)$. Mixing $(2n,0)$ and $(0,2p)$ gives $C(n,p)\le0$ wherever both points exist. More generally mixing with weights $\lambda,1-\lambda$ works throughout the triangle $n/N+|p|/p_{\max}<1$ for a rectangle with upper edges $N,p_{\max}$. This conclusion requires the extra stability assumption throughout that region.

The [strictly advected branch](../Advection/README.md) implements zero cost by symmetry. It retains the familiar caustics of pressureless matter. Adding shear, finite pressure, a lower density cutoff, extra fields or higher spacetime derivatives changes this problem. The Lean file checks the two rational identities, curvature sign implication, chord bound, its dilute contradiction and the midpoint cost argument. The differential equations, concavity criterion and extension across components are derived on paper.
