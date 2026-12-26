# A moving body need not find the global minimum

**Daniel John Murray · The Bounded Observer · R216 · Analytical draft for review**

[Guide](README.md) · [Main theorem](Law.md) · [Model](Motion.md) · [Formal estimates](Local.lean)

The budget obstruction in [Law §4](Law.md) applies to a larger class of records. A record may sit at a local energetic minimum. It can even have a finite number of independent directions along which the quadratic energy variation is negative. We do not ask how it finds the best possible state.

## 1 · The weaker requirement

Take the same mixed model, so only the sum $Q$ of the two charges is conserved. At each velocity $b$ strictly inside both cones ask for **some** nonzero finite-energy profile of the form

$$
 \phi_i(t,X)=e^{i\omega t}U_i(X-bt)
$$

with $`0<Q\le M_0`$ for one finite bound $M_0$ independent of $b$. Also require finite negative index of the second variation of

$$
 \mathcal A=F_b-\omega Q
$$

on the tangent space to fixed charge. The index is the supremum of dimensions of linear subspaces on which the second variation is strictly negative away from zero. It need not be uniformly bounded between trials. Identical conclusions hold for the tangent space to fixed charge **and** momentum, or for any additional finite-codimension restriction. Negative index measures energetic directions. It does not count exponentially growing dynamical modes.

**Theorem.** The above requirement holds exactly when the two wave cones coincide. It also suffices to omit the index condition and ask for $|\omega|\le\tau(b)$, the linear continuum threshold of [Motion](Motion.md). More precisely, existence of such a uniformly charge-bounded family with either restriction separately is equivalent to coincidence. This extends the resource part of the main theorem. The quadratic rate equivalence there still concerns the limiting rates of minimizers.

A minimum of $F_b$ at fixed charge has index zero on that tangent space. For local energy minima at fixed charge and momentum use their Lagrange multipliers $b,\omega$ as the velocity and frequency. The constraints are independent at every nonzero profile. Indeed varying the momenta in a supposed linear dependence would require a constant directional derivative of each field to equal a constant imaginary multiple of it. A nonzero spatial direction would confine the spatial Fourier transforms to a measure-zero plane, impossible in $L^2$. With the direction zero, the coefficient of the charge must vanish. The constrained second derivative is the Hessian of the augmented functional on the tangent space. These variations are legitimate in the energy space since the Hessian of the potential is bounded and its third derivatives are bounded, with cubic remainders controlled by the $H^1$ embedding in $L^3$.

## 2 · Why a rate above threshold has infinite negative index

A translated rotating solution is a critical point of $\mathcal A$, by substituting the profile or using the two commuting generators in [Motion §4](Motion.md). At a critical point with $Q=q>0$, amplitude variation gives

$$
 F_2-\omega q=\gamma\int B,\qquad
 B=\frac{xy(2+S)}{(1+S)^2},\qquad x=|u|^2,\quad y=|v|^2,\quad S=x+y. \tag{1}
$$

Here $F_2$ includes the linear mixing and excludes the attraction. Since $4B\le S$, coercivity gives $\omega q>0$ for a nonzero state.

If $\omega>\tau$, choose a smooth compact phase-space test $Z$ of positive charge with $F_2(Z)/Q(Z)<\omega$. Such a test exists by the definition of the infimum and density. Around the vacuum the second variation in that direction is $2(F_2(Z)-\omega Q(Z))<0$ because the attraction has zero Hessian at zero.

Translate this same test far away from the profile. Its quadratic cost is translation invariant. The correction from the background tends to zero. Indeed the Hessian of $W$ vanishes at zero and is bounded by a constant times the field norm using its bounded third derivatives. On the translated support the profile's $L^2$ norm tends to zero, and the test is bounded with fixed compact support size. Thus every sufficiently distant translate still gives a negative direction. Choose arbitrarily many with disjoint supports. All Hessian cross terms vanish by locality. Their span is negative definite and intersection with any fixed finite-codimension tangent space loses at most that many dimensions. This contradicts finite negative index.

Consequently finite index implies $0<\omega\le\tau$. This argument uses trial perturbations arbitrarily far out in the same unbounded medium. It would require revision for a cavity, a nonzero background at infinity or restrictions on the support of allowed perturbations.

## 3 · Same divergence with a weaker premise

Take the exposed patch and $a=\tau_1^2\downarrow0$ of [Law §§3–4](Law.md). Write $M=\int S$. Equation (1) and $\omega\le\tau$ give

```math
 F_2-\tau q\le\gamma\int B,\qquad 3M/8\le\omega q\le\tau q\le\sqrt{2a}\,q .
```

The pointwise replacement for $W$ in the lower bound is

$$
 B\le\min(2x,1)y .
$$

Indeed $(2+S)/(1+S)^2\le2$ and $x(2+S)\le S(2+S)\le(1+S)^2$. Thus in the Fourier split of [Law §4](Law.md) the coefficients of the low field and high remainder are unchanged. The term that costs charge now has weight $\min(2x,1)$, whose $L^{3/2}$ norm is at most $(2M)^{2/3}$. The same absorption proves

```math
 q\ge c\,\gamma^{-3/2}a^{-3}.
```

In the explicit case of [Limit §4](Limit.md) even its constant $10^{-15}$ can be retained. The coefficient $0.026$ grows by at most $2^{2/3}$ and is still below $1/16$. The upper bound is furnished by the stable minimizers already constructed. Equal cones admit a fixed finite charge at every velocity, with index zero on the constrained tangent and $\omega<\tau$ by strict binding. Conversely any unequal cones have an exposed patch, so neither uniform-budget condition can hold.

The key implication no longer depends on optimal selection of the moving state. It still asks for motion of a special form throughout an entire open range of velocities. The negative-index argument does not exclude all dynamically stable states above the linear threshold. It also leaves open records that change shape, use an external energy supply or need to move over only a restricted range. Extending a law for these fields to ordinary matter would require independent physical evidence.
