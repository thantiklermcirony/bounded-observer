[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R115/Law/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# When do several experiments determine a law?

[R115](../README.md) · [Wave comparison](../Weak/README.md) · [Repeat the launch](../Twins/README.md) · [Exact example](../../../../papers/observation-2026-12-24/Inside-R115/Law/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R115/Law/check.txt)

Knowing the coupling on every observed trajectory need not determine its value on the next trajectory. Here is an exact boundary for an extension of this same action. It quantifies the assumption behind a successful extrapolation.

## 1. Let a second field matter

Allow the wedge term in the wave action to have an unknown coefficient $\eta(\phi,Y)$. Here $Y$ is the existing scalar with ordinary kinetic term $-F(\partial Y)^2/2$. This extension permits breaking its constant-shift symmetry. It requires a common meaningful calibration of the origin of $Y$. If the shift is a gauge redundancy, laws depending on its absolute value are inadmissible. In that case the one-variable result in [Weak](../Weak/README.md) is the appropriate one.

Consider $r$ runs of the same theory. In each, $\phi$ increases over a common interval $I$. The histories give distinct curves $Y=y_i(\phi)$ on its interior. Assume the paired waves, $S>0$ on this interior, access to the local fields, volume and time, and no other $Y$ source. Known terms can be subtracted. Use exact histories here. This section does not assume a finite quantum read supplies those histories.

**Claim.** If the dependence on $Y$ is polynomial of degree at most $2r-1$, with arbitrary smooth coefficients in $\phi$, these runs determine the function on the strip. Degree $2r$ already admits a different law with identical complete field and metric histories on every tested path. With responses measured through order $m$ to independent transverse changes of each launch, the corresponding exact bound is $(m+2)r-1$, under the transversality hypothesis in section 3.

## 2. Why the same experiment gives a value and a derivative

The weighted wave identity gives the value $\eta(\phi,y_i(\phi))$ on each path. In using that identity over a subinterval choose weights of compact support in its interior. The second signal comes from varying $Y$ itself,

```math
 \frac{d}{dt}(VF\dot Y)=\tfrac12 V S\,\eta_Y .
```

This sign follows from the positive time kinetic term in the homogeneous Lagrangian. Hence the same trajectory also gives the partial derivative $\eta_Y$ there. Equivalently one may integrate this equation against compact test functions, moving the time derivative to the test. Even if the current is constant, its constancy is information. It says $\eta_Y=0$ on the illuminated part of the trajectory. Positivity can be relaxed to a dense illuminated subset with continuity.

At each fixed $\phi$, subtract two candidate polynomials. The difference and its first derivative vanish at all $r$ nodes. Each factor $(Y-y_i)^2$ divides the difference. The degree bound forces zero. This also gives a reconstruction by solving the square interpolation system for the coefficients. At an isolated crossing use continuity from neighboring slices. A repeated path on an interval counts only once.

Conversely from a low-degree law, for example a positive constant, form

```math
 \widetilde\eta(\phi,Y)=\eta(\phi,Y)+
 \varepsilon\,a(\phi)\prod_{i=1}^r(Y-y_i(\phi))^2 .
```

The change, both first partial derivatives and all derivatives along the tested curves of these zero quantities vanish there. The metric stress sees the same coefficient. The wave and winding equations see the same coefficient and its spacetime derivative. The two scalar equations see the same partial derivatives. Therefore the same paths solve the **entire** system in both theories, with the same initial conditions. No adjustment of material pressure is required.

Take $a$ smooth and supported strictly inside $I$ for a smooth extension beyond that interval. If the paths are analytic and the comparison is on their common analytic strip, one can simply take $a=1$ there. Small coefficients on a compact field domain preserve strict local regularity margins. There is no assertion of a globally controlled polynomial at arbitrarily large fields. The construction uses the observed curves to design a rival, but its equations after construction are local and have no time schedule.

## 3. What a controlled variation adds

Let a launch control $u$ vary smoothly near zero for each run. Compare the fields at the **same** $\phi$, using it as an internal coordinate. Require $\partial_u y_i(\phi,0)\ne0$ on the interval of interest, and suppose the history and its responses through order $m$ are available with the regularity to differentiate the two preceding equations. For example, change the launch value of $Y$ keeping its velocity fixed. In the shift-invariant baseline the trajectories translate by that exact change. More generally the nonzero derivative at launch persists for a short interval by continuity.

If two laws agree on these response data, let $D$ be their difference. The inferred value and the responses of the inferred partial derivative imply

```math
 D(\phi,y_i)=0,\quad
 \partial_u^j D_Y(\phi,y_i(\phi,u))\big|_{u=0}=0,\quad 0\le j\le m.
```

All quantities needed on the paths agree through order $m$, so either path family can be used when taking these jets. Equivalently use the derivative equation for $Y$ and the wave identity directly on the measured jets. The scalar coefficient of $D_Y$ is nonzero. Invertibility of $u\mapsto y_i$ now gives zeros of multiplicity at least $m+2$ in $Y$. This proves uniqueness below degree $(m+2)r$.

Replace the exponent two in the rival by $m+2$. The two vector fields for the reduced evolution then agree through order $m$ on the tested paths. Indeed the first-order system uses at most first field derivatives of the coefficient as a function of $\phi,Y$ and smooth inversion of a regular kinetic block. A variation in the measured fields of size $O(u)$ produces a change of order at least $u^{m+1}$ in the right-hand side. The difference of solutions is of the same order on the compact regular interval by the integral Lipschitz estimate, for identical controlled initial data. This proves sharpness even with the response data. No inference of an arbitrary smooth function outside the observed paths follows from a finite number of derivatives.

## 4. A prediction on a new launch

Take the constant baseline and the common launch $\phi_0$, with distinct $Y$ offsets. Use the local version $a(\phi)=1$ and change only the starting $Y$ again to a fresh value. The Hamiltonian constraint is unchanged since $W(0)=0$. In paired geometry, for $h_{bc}=\log(b/c)$,
$$
 \ddot h_{bc}+\theta\dot h_{bc}
 =\kappa(F-\eta P^2/a^2)W
$$
when the other stresses in these two directions agree. The two theories share all metric derivatives through order three. With $P_0\ne0$ and $`W''_0>0`$, the difference on the new run is

```math
 \Delta h_{bc}^{(4)}(0)=
 -\kappa P_0^2 a_0^{-2}W''_0
 \ \varepsilon\prod_i (Y_{\rm new}-y_i(\phi_0))^{m+2}.
```

First derivatives of the altered coefficient do not enter at this order because $W=W'=0$ initially. Thus the rival has an independent physical consequence even if every earlier metric and scalar value was identical. The new offset must be physically preparable. An arbitrary choice of coordinate origin is no experiment.

For two earlier offsets $-1,1$, no response data and $\varepsilon=1/100$, an unseen offset zero gives a change of $1/100$ in the local coupling. At $\kappa=3/2$, $P_0=3/20$, $a_0=2$ and $`W''_0=2/3`$ the change in the fourth derivative of the log axis ratio is $-9/160000$. The [rational replay](../../../../papers/observation-2026-12-24/Inside-R115/Law/check.txt) checks interpolation ranks, the first invisible polynomials and this prediction. It does not identify a physically preferred degree cap.

**Implication.** The act of observing both a wave and the field that can change its coupling doubles the number of polynomial coefficients identified per exact run, compared with interpolating values alone. Choosing a degree cap, asserting exact shift symmetry or establishing that a different probe scans the missing direction is additional work. This distinguishes a successful reconstruction from a derivation of a unique underlying dynamics.
