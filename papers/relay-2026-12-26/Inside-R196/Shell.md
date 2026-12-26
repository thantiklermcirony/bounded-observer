# When one sharp frequency is enough

**Daniel John Murray · The Bounded Observer · R196 · Continuum theorem**

[Guide](README.md) · [Main result](Transport.md) · [Lattice counterpart](Range.md) · [Formal core](Single.lean) · [Calculation](shell.py) · [Results](shell.txt)

Can the clock stay sharp merely because outgoing waves cancel each other? At one momentum, emission in one spatial dimension into two particles can leave only two directions to cancel. [A working clock](Carrier.md) takes advantage of exactly that. With three outgoing particles, even on a line, energy and momentum conservation usually leave a *curve* of possible exits. We can sometimes prove that **no finite set of displaced copies of a common source can cancel the entire curve**.

This removes the independent tuning requirement of [Window](Window.md) within a specified class. It allows arbitrarily strong repeated scattering within the same finite list of source shapes. It does impose a spatial structure on the source. Section 5 gives an explicit failure with a compactly supported source outside this class.

## 1 · Conditions and result

Fix the total momentum, charges and a single setting. Write the free outgoing energy $K_0$ as multiplication by a real function $k\mapsto W(k)$ on $L^2(\mathbb R^d,dk)$ in *relative momentum* coordinates, $d\ge2$. Let $E$ lie strictly inside this continuum. Assume the level set has zero volume and includes a regular open patch that is real analytic, algebraic and strictly curved. Specifically we need a patch given locally by one polynomial equation with nonzero gradient, and a point where no difference of two distinct translations below is normal to the surface. A patch of the smooth boundary of a strictly convex body suffices.

Let $g$ be square integrable and continuous, nonzero on a smaller such patch, and $a_j$ distinct displacements in the conjugate relative positions. Define a map from a finite coefficient space by

$$
 (U c)(k)=g(k)\sum_{j=1}^n c_j e^{i a_j\cdot k}.
$$

The dot denotes the pairing of translations with their Fourier labels. No common spatial metric between particle species enters here. Let the complement and source of the [port](Window.md) be

$$
 K=K_0+U C U^\dagger,\qquad C=C^\dagger,\qquad v=Uc,\qquad c\ne0.
$$

**Conclusion.** For every bare energy, there is no normalizable eigenstate at $E$ with nonzero port amplitude. The conclusion uses one setting. A finite list may contain extra translations solely for scattering. It can depend on the fixed total momentum, as can the coefficients. The proof does not require weak coupling.

## 2 · Why displacements cannot conspire on the whole patch

Choose a point as above and a tangent vector $w$ whose pairing with each nonzero difference is nonzero. Only finitely many proper hyperplanes in the tangent space are excluded. On a strictly convex smooth boundary any fixed normal direction gives at most one support point per orientation. Take the two-dimensional plane spanned by $w$ and a normal at the chosen point. The implicit function theorem on the polynomial equation gives an analytic arc $k(t)$ of algebraic functions with $k'(0)=w$. All differences $f_j-f_l$ of the phases $f_j(t)=i a_j\cdot k(t)$ for $j\ne l$ are nonconstant.

Here is the needed independence argument. Work over the field of complex algebraic function germs in $t$. It is closed under differentiation by implicit differentiation of the minimal polynomial. If a nontrivial relation among $e^{f_j}$ existed, take one with fewest terms and divide through by its first term. Its form is

$$
 1+\sum_{j>1} b_j(t)e^{f_j(t)-f_1(t)}=0.
$$

Differentiation would yield a shorter relation after multiplying by $e^{f_1}$, so every differentiated coefficient $`b'_j+b_j(f'_j-f'_1)`$ must be zero. Thus each nonzero term would be constant. This would make $e^h$ algebraic for a nonconstant algebraic germ $h=f_j-f_1$.

That is impossible. A polynomial relation between $t$ and $h$ makes $t$ algebraic over $\mathbb C(h)$ because $h$ is nonconstant. Transitivity would make $e^h$ algebraic over $\mathbb C(h)$. Clearing denominators and using an open set of values of $h$ would give an identity $P(z,e^z)=0$ with a nonzero polynomial $P$. Divide by the highest exponential and take $z$ to positive real infinity. The other terms decay exponentially and cannot cancel the leading nonzero polynomial. This proves independence, in particular for constant coefficients.

## 3 · Repeated scattering

If $y$ is square integrable and $(E-K_0)y=U d$, then $U d$ must vanish everywhere on the patch. Any nonzero value persists on a neighborhood, and integration in the local energy coordinate would include the divergent integral of $1/(x-E)^2$. By section 2 this forces $d=0$. The zero-volume hypothesis now gives $y=0$.

An eigenstate with port amplitude $\alpha$ would obey

$$
 (E-K_0)y=U(c\alpha+C U^\dagger y).
$$

Apply the preceding result. We obtain $y=0$ and $c\alpha=0$. Hence $\alpha=0$. The same proof for a bank of ports requires the surviving bare eigenvector to lie in the kernel of the source matrix. [Single.scatter](Single.lean) formalizes this last linear step over real vector spaces, including the underlying real spaces of complex ones.

There is a useful more general criterion. If finitely many source and scattering profiles restricted to the shell are linearly independent, the proof in section 3 goes through unchanged. Full column rank of their values at a finite list of regular points suffices by continuity. Section 2 establishes one family without numerical rank estimation.

## 4 · What a finite measurement sees

Restrict a regular patch to a compact coordinate rectangle with nonempty relative interior and continue it to nearby energies $x$. With the column $`a(k)_j=e^{-i a_j\cdot k}`$ define

```math
 B(x)=\int_{W=x,\ {\rm patch}} |g|^2 a(k)a(k)^\dagger\,\frac{d\sigma}{|\nabla W|}.
```

This is simply the Jacobian for integration first over energy and then along the level surface. By independence $B(E)$ is positive definite. Continuity gives $B(x)\ge\beta I$ for some $\beta>0$ on $[E-\epsilon,E+\epsilon]$. Constants can depend strongly on the momentum and the spacing of the sources.

At $z=E+i\eta$ write $y=(z-K)^{-1}Uc$, $d=c+C U^\dagger y$, $M=U^\dagger(z-K_0)^{-1}U$ and $`q=1+\|C\|\|M\|`$. Then $y=(z-K_0)^{-1}U d$ and $`\|c\|\le q\|d\|`$. Consequently

```math
 X=\|y\|^2\ge\frac{2\beta\arctan(\epsilon/\eta)}{\eta}\|d\|^2,\qquad
 A\le\left(1+\frac{2\beta\arctan(\epsilon/\eta)\|c\|^2}{\eta q^2}\right)^{-1}.
```

With bounded **full** free profile density near $E$, $`\|M\|`$ grows at most logarithmically as $\eta$ decreases. Integrate $1/\sqrt{(x-E)^2+\eta^2}$ locally and use finite total mass outside. Thus $\eta q^2\to0$. For $0<\eta\le\epsilon$ one can fix $b=\pi\beta/2$ in [Single.Test](Single.lean) and use $w=\eta$. The finite inequality in that file also applies at one resolution. A uniform positive score is impossible in the fine-resolution limit. The exact eigenvector argument in section 3 does not need the full density bound.

## 5 · Why this applies to three massive particles, and how it can fail

For [the three-particle model](Transport.md) the sum of three massive square roots of positive quadratic polynomials in momenta has positive definite Hessian in the two independent relative momenta. Each one-variable massive branch has strictly positive second derivative and the relative linear forms span the dual space. The sum is coercive, and a linear drift is allowed when coercivity remains true. Every energy strictly above the minimum gives a compact smooth strictly convex curve. Its free density for continuous bounded profiles is locally bounded there.

For $W(k)=D(k)+\sum_{j=1}^3\sqrt{Q_j(k)}$ with affine $D$ and positive quadratic $Q_j$, a polynomial defining the shell is

```math
 F_E(k)=\prod_{\sigma\in\{-1,1\}^3}
 \left(E-D(k)-\sum_j \sigma_j\sqrt{Q_j(k)}\right).
```

All odd powers of each radical cancel. On the physical shell all factors except the all-positive choice are strictly positive, so the polynomial has nonzero gradient on the regular patch.

**A deliberate failure.** Take any nonzero smooth compactly supported spatial profile and write $g$ for its Fourier transform. Use the source $`v=F_E\,g`$ and free complement. Multiplication by this polynomial corresponds to a finite differential operator and preserves compact spatial support. Yet $y=v/(E-W)$ is square integrable since the offending factor cancels. The factors left over grow at most polynomially. Taking $e=E-\langle v,y\rangle$ makes $(1,y)$ an exact eigenvector. The inner product is real. This is a source designed for a specified energy. It is outside the common nonvanishing profile class. Even strict finite extent alone does not remove the loophole.

[The numerical check](shell.py) samples shell restrictions, makes the Gram matrix poorly conditioned by moving sites together and verifies both cancellation and the finite scattering inequality. Samples illustrate the argument. The proof is the algebraic and spectral reasoning above.
