# Can another finite system cancel the ground energy exactly?

**R330 · A moving branch point obstruction · Written theorem for review**

[Why try a second system?](Select.md) · [Finite model](Four.md) · [Illustration](branch.py) · [Numbers](branch.txt)

In the finite chain a change on one end can alter the price of a change at the other. One might try to give every chain a second finite system with its own internal dynamics, chosen so their two ground energies cancel this dependence. How much freedom would that require?

## Statement

In [the fixed-number chain](Four.md) replace the two endpoint hoppings by positive real amplitudes $z,y$ that vary independently in an open rectangle. The chain length $n\ge2$ is fixed. Its ground energy is

```math
 E(z,y)=-\mathrm{tr}\sqrt{M(z,y)},\qquad
 M(z,y)=\mathcal L+\mathrm{diag}(z^2,1,\ldots,1,y^2).
```

Let $G(z,y)$ be the lowest eigenvalue of an additional finite Hermitian matrix $D_y(z)$. For each fixed $y$, require its entries to be rational functions of $z$ without poles in the tested interval. Dependence on $y$ is arbitrary. The additional matrix may have internal interactions of any range. Require the two systems' energies to **add** and both to be in their ground sectors.

**Theorem.** On every such rectangle the total $F(z,y)=E(z,y)+G(z,y)$ has infinite separation rank. In other words it cannot be any finite sum $\sum_{j=1}^r f_j(z)g_j(y)$, including $f(z)+g(y)$. In particular at least one four-setting contrast must survive. This rules out exact cancellation by this class of independent sectors. The statement permits different finite companion dimensions at different $y$.

## 1. The point that moves

Use complex continuation in $z$ to test functional equality. No complex control setting is required. Continue $z^2$ algebraically, without conjugation. With $C(y)$ the trailing block on sites $2,\ldots,n$, the Schur complement gives

```math
 \det M(z,y)=\det C(y)\,[z^2+\beta(y)],\qquad
 \beta(y)=1-(C(y)^{-1})_{11}.
```

The matrix at $z=0$ is positive definite because the positive right endpoint fixes the constant mode of the connected Laplacian. Thus $\beta>0$. Differentiating the inverse gives $`\beta'(y)=2y[(C^{-1})_{1,n-1}]^2>0`$. The corner entry is nonzero by the tridiagonal cofactor, also for a single trailing site.

At $`z_*=i\sqrt{\beta(y)}`$ the continued matrix is real symmetric and positive semidefinite with one zero by the Schur complement. Its other eigenvalues are simple and positive. A nonzero off-diagonal along the path makes an eigenvector uniquely determined by its first entry and the recurrence. Since the determinant has a simple zero, one eigenvalue has a simple zero too. A sufficiently small loop around $`z_*`$ changes the sign of exactly one square root.

## 2. Why a second ground sector cannot hide the sign change

For any fixed right setting, the total ground is an eigenvalue of the Kronecker sum of two finite matrices with entries rational in $z$. Its algebraic branches can be followed along paths avoiding a finite set. To see this, remove repeated factors of the characteristic polynomial over the field of rational functions. Exclude the poles, any leading-coefficient zeros and the zeros of the resulting nonzero discriminant. Elsewhere the distinct roots continue locally by the implicit function theorem. The real ground is one such branch near a regular real base point. Persistent multiplicity does not cause difficulty.

Suppose the slices $F(\cdot,y)$ span a finite-dimensional space. Choose a basis consisting of finitely many actual slices. Their combined exceptional set is finite. Pick another positive $y$ for which the moving $`z_*`$ avoids that set. On a real interval about a regular base point the new slice equals a fixed linear combination $H(z)$ of the basis branches. The companion therefore satisfies

```math
 \det\big[(H(z)-E(z,y))I-D_y(z)\big]=0 .
```

Continue this identity from the base point along a path to a small circle around $`z_*`$, once around it and back along the reverse path. Avoid the exceptional points of the basis, the poles of the companion, and all collisions and zeros of eigenvalues of the chain along the route. The latter set is finite by simplicity at positive real settings. The enclosed point itself may be a pole of a companion entry. The entries are still single-valued on the punctured circle.

The linear combination $H$ returns unchanged since every basis branch is regular around the circle. The chain energy returns **higher** by $2\sqrt{\lambda_j(M)}$ at the original positive real base point. Transport along the path and its reverse only selects which of the initially positive square roots changes sign. The continued determinant identity now requires an eigenvalue strictly below the companion's original ground energy at that same real point. This contradicts Hermiticity and ground occupation. Thus the slice span is infinite, as claimed.

This reasoning uses elementary finite algebraic perturbation theory. See [prior work](Prior.md). It does not postulate an observer with access to complex hopping amplitudes.

## 3. A finite exact test if resources are bounded

For this part assume for each $y$ the **combined** matrix has size at most $N$ and polynomial entries in $z$ of degree at most $d\ge1$. To rule out separability as $f(z)+g(y)$ a sufficient rectangular grid has

```math
 \#\,z>dN^2,\qquad \#\,y>dN(N-1)/2
```

distinct positive values in the domain. This deliberately loose bound concerns exact data. It is not a proposed experiment with noisy readings.

Fix one tested right setting $y_0$. Its characteristic polynomial after removing repeated irreducible factors may be taken monic with polynomial coefficients, by factorization of the monic polynomial over the polynomial ring. Its discriminant is nonzero and has degree at most $dN(N-1)$. Indeed roots grow at most as $O(|z|^d)$ by the matrix norm, and the discriminant is the product of squared root differences. The coefficients are real because the original matrix is Hermitian for real $z$. Thus conjugate nonreal exceptional points occur in pairs. At least one tested $y$ has $i\sqrt{\beta(y)}$ outside this exceptional set in the upper half-plane. The argument in Section 2 rules out equality $F(z,y)=F(z,y_0)+c$ on any real open subinterval for that pair and any constant $c$.

If the observed table were separable, such a constant would work at every sampled $z$. Form the difference of the combined matrices acting on separate factors, subtracting $cI$ so these equalities correspond to eigenvalue zero. This polynomial matrix of size at most $N^2$ has a nonzero maximal generic-rank minor of degree at most $dN^2$. Its generic rank is positive by the absence of an interval of equality. Every ground equality must be a zero of that minor. Otherwise the rank, hence the number of coinciding eigenvalue pairs counted with multiplicity, is locally constant. By continuity every unequal pair at the given real point remains unequal nearby. All equal pairs, including the two grounds, would have to remain equal nearby, a contradiction. Counting the zeros proves the test.

## 4. Ways the conclusion really fails

* **Only two choices.** For $y=1,2$, add an independent copy with the other right setting $3-y$. The total is identical at both settings for all positive $z$. In [the calculation](branch.txt) the same prescription, tested also at $y=1.5$, leaves a four-setting residual of about 0.008076 for $n=2$ and $z=1,2$. No experiment confined to the original two settings could have found it.
* **Any prescribed finite set without a resource bound.** At each tested $y$, add one copy for every other tested right setting. The total is the same sum at all those settings. This uses growing resources and arbitrary dependence on $y$. Thus the finite grid criterion needs the dimension and degree restrictions.
* **An unrestricted scalar function of the whole system.** The one-dimensional companion $+\mathrm{tr}\sqrt M$ cancels the chain exactly. It is real analytic on the positive rectangle and fails the rational-entry premise. Polynomial approximations have arbitrarily small error on compact rectangles by truncating the square-root series about a common upper spectral limit. Degree must be counted before interpreting precision as evidence.
* **Other physical mechanisms.** Coupling the systems so that the total energy no longer adds, selecting a different occupied sector or using unbounded ladders evades the argument. [The oscillator example](Select.md) gives exact ground cancellation with infinitely many levels. It does not establish a physical requirement for such ladders.

The [script](branch.py) checks monotonicity of selected rational branch locations, follows individual roots on 36 small complex loops and exhibits the two-setting failure. The exact statement is the written argument. An infinite separation rank is a property of a family of responses as the controls vary. It does **not** imply an infinite number of internal states in the example, which has finitely many.
