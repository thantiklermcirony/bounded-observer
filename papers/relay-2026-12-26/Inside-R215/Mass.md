# Adding mass does not by itself trap these waves

[Guide](README.md) · [Massless calculation](Escape.md) · [Attraction and charge](Bind.md)

Here is a second escape statement, with a narrower set of paths. Suppose all fields have zero mixed time-space coefficient in the same lab, their positive definite spatial matrices $B_i$ may differ, and the observer is at rest. Let $V=V_2+V_4$ with both homogeneous parts nonnegative of the indicated degrees, including arbitrary positive semidefinite quadratic mixing. Use the same decaying finite-energy setting as [Escape](Escape.md). Then the time average of the energy in **every fixed ball** tends to zero. This applies to the linear chain in R214. A plane wave of infinite total energy does not satisfy the hypotheses.

## 1 · An identity that removes the mass term

Write $X=f(x)x$ with $f=w\chi$ from [Escape §3](Escape.md) centered at zero. Choose a fixed smooth cutoff with three bounded derivatives. Write $`D=\mathrm{div}\,X`$ and use

$$
 K=\int\sum_i \partial_t u_i (X\cdot\nabla u_i+D u_i/2).
$$

The spatial operator in parentheses is skew under integration by parts. The term quadratic in velocities therefore vanishes on differentiating. Integrating the spatial terms once, then integrating the derivative of $u_i^2$ once more, gives

```math
 K'=-\sum_i\int (B_i\nabla u_i)\cdot(DX\,\nabla u_i)
 +\tfrac14\sum_i\int (B_i:D^2D)\,u_i^2-\int D V_4 .
```

Here $DX$ denotes the Jacobian of $X$, symmetric for this radial choice, and $D^2D$ the Hessian of its divergence. The potential terms combine to $D(V-u\cdot\nabla V/2)=-D V_4$. Replacing the variable divergence correction by $3f/2$ would miss terms where $f$ changes.

## 2 · Bounding the error

On $r\le T$ one has $DX=w I+O(\sigma w)$, $D=3w+O(\sigma w)$ and $r^2 |D^2D|\le C\sigma w$. For instance $D=3w-\sigma w r^2/(R^2+r^2)$ there. Two applications of $r\partial_r$ to the nonconstant part obey the same $C\sigma w$ bound, as does the first radial derivative multiplied by $r$. For $r\ge T$ all these quantities with the indicated radial factors are $O(\eta)$ or zero. As before $\eta=(R/T)^\sigma$.

Use weighted Hardy for the interior error and ordinary Hardy on the shell. With
$Z(t)=\int w(\sum_i|\nabla u_i|^2+V_4)$ this yields

$$
 K'\le -(c-C\sigma)Z(t)+C\eta E,\qquad |K|\le CT\eta E
$$

for constants $c>0$ and $C$ independent of $T,R$ and $0<\sigma\le1/2$. The omitted exterior of $Z$ costs at most $C\eta E$. Choose $\sigma$ sufficiently small. The time average of $Z$ is $O(\eta E)$. Weighted Hardy gives the same estimate multiplied by $C R^2$ for the integral of $\sum_i u_i^2$ inside radius $2R$. Thus the averaged local mass energy vanishes at fixed $R$.

## 3 · Recovering the velocity

Choose a smooth cutoff $\theta$ equal to one on radius $R$ and zero beyond $2R$. Differentiate $\int\theta\sum_i u_i\partial_t u_i$. The result is the localized squared velocity minus the localized gradient energy with full coefficient, minus $\int\theta(2V_2+4V_4)$, minus the term $\sum_i\int u_i\nabla\theta\cdot B_i\nabla u_i$. The cross term has vanishing time average in absolute value by the preceding estimates. The endpoints of the differentiated expression are bounded by $C R E$ using Hardy and Cauchy–Schwarz. This proves the velocity assertion and completes the argument.

A common constant drift can be removed by a common comoving chart, for an observer moving with that drift. Arbitrary unequal tilts and a moving observer with masses are outside this proof. Even in the stationary case the argument requires the stated signs of the potential terms. A binding interaction will change that part of the identity.
