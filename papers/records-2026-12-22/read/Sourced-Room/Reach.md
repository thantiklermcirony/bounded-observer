[All studies](../../ORDER.md) · [Original source](../../collection/Sourced-Room/Reach.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much space can a finite expansion allowance support?

[Guide](README.md) · [Density allowance](Minimum.md) · [Geometry](Geometry.md) · [At rest](Uniform.md)

A prescribed hyperbolic space in [chapter 11](../Common-Cone/Observables.md) permitted the mean **gauge** energy of a uniform source to saturate as the radius increased. That calculation did not pay for the gradients of the three fields producing the source or solve the Einstein constraints. Here are three distinct limits on the continuation of that preparation. Use the [same matter model and units](Minimum.md) and $a>0,\ s\ne0$ throughout. All bounds concern initial data.

## 1. A local bound without any shape assumption

If $\mathcal R\le\mathcal R_{\max}$ and $`|\theta|\le 3H_*`$ then the Hamiltonian constraint bounds $`\rho\le\mathcal R_{\max}/2+3H_*^2`$. Apply the sharp density test in [Minimum §5](Minimum.md). This gives an upper bound on the label size $F$ even for anisotropic configurations. That test is sharp under a matter cap. Imposing extra bounds on curvature may exclude its attaining geometry.

## 2. A finite area radius from expansion alone, for spherical layers

Suppose the intrinsic metric is $d\ell^2+r(\ell)^2d\Omega^2$ from a regular centre. Assume the radial scalar triplet of [Uniform](Uniform.md), and $`|\theta|\le3H_*`$. Extrinsic curvature need not be pure trace. Gauss and Cauchy–Schwarz give a mean magnetic energy on each sphere at least $(s\chi^3/(3r^2))^2/2$ even if the gauge flux is distributed nonuniformly. Put $x=(\chi/r)^2$ and use $\chi'=1/x$. Then the sphere mean satisfies
$$
 \langle\rho\rangle\ge w^2/2+m(r),\qquad
 m(r)=\min_{x>0}\left[\frac{a^2}{2}(x^{-2}+2x)+\frac{s^2r^2}{18}x^3\right].
$$
This is a bound at fixed area radius, a different minimization from the one at fixed reading $f$. Its unique stationary point solves $x^3+s^2r^2 x^5/(6a^2)=1$ and gives $m=a^2(5x^{-2}+4x)/6$. In particular $m$ increases, starts at $3a^2/2$ and diverges. Dropping just the tangential strain and minimizing the two remaining terms gives the simpler bound
$$
 m(r)\ge C r^{4/5},\qquad C=\frac{5 a^{6/5}|s|^{4/5}}{6^{7/5}} .
$$

Set $p=r'$. The Hamiltonian constraint gives

```math
 1-p^2-2rp'\ \ge\ r^2 (m(r)+w^2/2-3H_*^2).
```

Multiply by $p$ on an outward branch and integrate from the regular centre. Then

```math
 rp^2\le Q(r)=r+H_*^2 r^3-\int_0^r x^2(m(x)+w^2/2)\,dx .
```

The same bound holds on an outward branch starting at a local minimum $r_0>0$. There $Q'(r_0)\ge0$, and $Q'$ is positive until a single sign change because $m$ increases. Hence $Q(r_0)\ge0$. Integration gives $rp^2\le Q(r)-Q(r_0)$. Any reached larger radius must be passed on an outward segment or its closure. Thus all area radii obey

```math
 \boxed{ H_*^2+\frac1{r^2}\ge
  \frac{w^2}{6}+\int_0^1 t^2 m(tr)\,dt
  \ge\frac{w^2}{6}+\frac{5C}{19}r^{4/5}.} \tag{1}
```

The left side decreases and the middle term increases without bound. Their equality specifies a unique finite ceiling. This excludes a sequence of arbitrarily large area radii at any fixed finite mean-curvature allowance. It need not be the optimal ceiling. The proof uses the local Einstein constraint even if the actual room never attains the energy minimum.

## 3. A complete spherical end cannot evade this by distorting the labels

One can drop radial alignment of the triplet. Suppose a complete spherical slice with a regular centre runs out to infinite proper distance and $r(\ell)>0$ for all $\ell>0$. Allow any smooth scalar map with positive constant Jacobian, even without assuming global injectivity. Keep $`|\theta|\le3H_*`$. Define

```math
 M(\ell)=3H_*^2+\mathcal R/2=3H_*^2+r^{-2}-3q^2-2q',
 \qquad q=r'/r .
```

It bounds the density at every point, so $M\ge3a^2/2$ by the arithmetic-geometric mean of the squared singular values. The flux law gives $`|s| V\le\sqrt{2M}\,V'`$ for the enclosed volume $V$.

First $r$ is bounded away from zero on any tail. Beyond some fixed positive distance, $V$ has a positive lower bound, so $M\ge c/r^4$ for a positive constant. Where $r$ is sufficiently small this gives $2rr''\le-1$ by the curvature formula. Entering that region downward would then force collapse at finite proper distance. Remaining there indefinitely is also impossible. Hence eventually $r^{-2}$ is bounded. Now $2q'\le C_0-3q^2$. If $q$ fell below a sufficiently negative threshold, $q'\le-q^2$ would force blow-up in finite distance. Thus $q$ has a lower bound on the tail and integration of the displayed formula gives $`\int_0^L M\,d\ell=O(1+L)`$.

Consider the normalized chart $X=\phi/a$ with unit volume Jacobian. Its largest singular value is at most $\sqrt{2M}/a$ and its smallest is at least $a^2/(2M)$. Every path escaping to infinity must have image length at least the divergent radial integral $\int^\infty a^2 d\ell/(2M)$, by Cauchy–Schwarz and the preceding integral bound. Thus the pullback of the flat label metric is complete. As a local isometry from this complete connected metric to Euclidean three-space, $X$ is a covering and hence a diffeomorphism. Equivalently, finite straight paths lift without escape and the target is simply connected.

By following radial segments the image of a proper ball of radius $L$ fits inside a Euclidean ball of radius $O(1+L)$, since $`\int_0^L\sqrt M\,d\ell=O(1+L)`$. Unit Jacobian implies $V(L)=O((1+L)^3)$. But integrating $V'/V\ge |s|/\sqrt{2M}$ from any positive starting distance gives exponential growth by Jensen's inequality applied to $M^{-1/2}$. This contradiction forbids the complete end. It is specific to the hypotheses on source, expansion, matter and geometry. A room of finite extent or a field chart which stops being regular outside it evades the argument.

## 4. A counterexample when expansion has no budget

Take a Euclidean slice $r=\ell=\chi$ with the same matter and $\rho=\rho_0+s^2r^2/18$. The extrinsic eigenvalues
$$
 v=\pm\sqrt{\rho_0/3+s^2r^2/90},\qquad b_K=v+rv_r
$$
give zero momentum discrepancy and $v^2+2v b_K=\rho$ exactly. This is a complete initial slice with unbounded expansion magnitude and unbounded energy density. The [minimum family](Geometry.md) is another such example with lower proper energy at fixed label size. Neither supplies a uniform, infinite room at finite expense.

### What survives

The earlier flat and hyperbolic laws remain correct for their prescribed backgrounds. Self-gravity introduces a restriction on how much of either background can be realized by this particular apparatus. None of these bounds derives the curvature of the observed universe or forbids other sources and measurement schemes.
