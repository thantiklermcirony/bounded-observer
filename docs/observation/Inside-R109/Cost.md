[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R109/Cost.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# The cost of copying a prepared value

[Seed](Seed.md) · [Checks](../../../papers/observation-2026-12-24/Inside-R109/Seed/check.py) · [Output](../../../papers/observation-2026-12-24/Inside-R109/Seed/results.txt)

A wider pulse can deposit the same field change with smaller peak gradient. There is a sharp cost once the front width and the exterior geometry are specified.

## 1. The geometric cost per front

Let $D$ be the conformal-coordinate width of one front, $`j=|dq/ds|_h^2`$ its squared speed in the fibre as a function of null coordinate $s$, and $d$ the fibre distance between the blank and written values. Then

```math
d^2\le\left(\int\sqrt j\,ds\right)^2\le D\int j\,ds
=\frac{D\epsilon}{\kappa T_0}.
```

The first inequality uses the definition of distance. The second is Cauchy–Schwarz. For the signs in Seed, $d=1$. The infimum $\epsilon=\kappa T_0/D$ follows by taking a straight unit fibre path in $X$ and a velocity nearly constant on the interval. More explicitly take a smooth cutoff between 0 and 1 equal to one except for boundary layers of total length $\eta D$, and normalize it to have integral one. Its squared integral is at most $1/[D(1-\eta)]$ because its square before normalization is at most itself. Equality in the sharp bound for a nontrivial smooth front is not attained with zero velocity at the joins.

There is no additional front cost for the duration of ideal retention. This does not include maintenance against perturbations, creating the initial seed or reading the result. The [stability calculation](Stability/README.md) shows why these qualifications matter.

## 2. Which energy is being compared?

Use the future unit normals to the $T$ slices and integrate the wave contribution to their matter energy. The density is $e^{-2B}R^{-2}(j(u)+j(v))$. The volume element is $`e^B R^2\,dx\,dy\,dz`$. Each of the two fronts has the other primitive equal to $\epsilon$ throughout its support. In the convention of Seed,
$$
E_{\rm pair}(T)=\frac{2\mathcal A}{\kappa T_0 R(T)} e^{-\epsilon}(1-e^{-\epsilon}).
$$
Indeed $P'=\kappa T_0 j$ allows direct integration. This expression is finite and redshifts. A naive comparison across different loads would be misleading. The factor $x(1-x)$ is unchanged when $x=e^{-\epsilon}$ is replaced by $1-x$. The exterior lapse in this convention changes with the load.

To compare fronts in the same unwritten exterior set $\Lambda=P(u)+P(v)-\epsilon$. This constant shift preserves the reduced equations. Now the exterior is the same homogeneous region for all loads, the normal lapse there is $R$ and the pair energy is
$$
E_{\rm pair}^{\rm matched}(T)=\frac{2\mathcal A}{\kappa T_0 R(T)}
(1-e^{-\epsilon})
\ \ge\ \frac{2\mathcal A}{\kappa T_0 R(T)}
\left(1-e^{-\kappa T_0 d^2/D}\right).
$$
This is monotone in the load. The bound is sharp as an infimum for the two signs. It is for this matter energy on a specified slice, with coordinate torus area, width and background fixed. The spatial metric inside the front changes during the comparison. No global conserved gravitational energy, universal cost per bit or laboratory power requirement is inferred.

## 3. What depends on a measuring convention?

At any given epoch the two remembered values differ by 2 in $X$, but the fixed-$`\phi`$ target distance is $2e^{-a\phi/2}=2/R$. Fixed absolute resolution in that distance is insufficient indefinitely. In contrast, the signs of the curvature excess $\mathcal I$ are stable under small coordinate errors near each recorded landmark. Measuring that curvature by [active response](Response.md) requires higher derivatives and calibrated input. Each kind of access has its own cost.
