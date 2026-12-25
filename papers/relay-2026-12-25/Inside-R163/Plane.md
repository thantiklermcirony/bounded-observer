# Which part of the law survives composition?

**R163 · From two changes of a control to a quadratic geometry**

[Four paths](README.md) · [Record geometry](Geometry.md) · [Algebra checks](plane.py) · [Saved calculations](plane.txt) · [Formal scope](Checks.md)

The main experiment shows why the two-branch energy law needs a domain of application. Independent copies of a system obeying that law can violate its four-path inequality. Can one still infer a common metric from their response?

Consider a small change $Y$ viewed in a frame evolving under $X$. Its first change with time can point outside the original plane. Impose one condition on the **second** change. It has to lie in the real span of $X,Y$, for every choice of those two controls. This condition can fail in ordinary quantum mechanics. It is a proposed extra law to test.

The following elementary argument belongs to the mathematics of double commutators, Lie triple systems and angular momentum. We make no priority claim for the underlying structure. The issue here is which assumptions on a reader's controls can survive adding independent carriers. For related background on curvature-invariant subspaces see [Klein, Section 6](https://arxiv.org/pdf/0801.4127#page=18). For the usual angular momentum ladder see [Calixto, Guerrero and Sánchez-Monreal, Section 3](https://arxiv.org/pdf/math-ph/0612046#page=8). The argument below supplies its own normalization and proof.

## 1. An equivalence without a prescribed metric on the control labels

Let $S$ be a real linear space of traceless Hermitian matrices in fixed finite dimension, with at least one noncommuting pair. Control labels must be addable and scalable. The representation must be injective after removing scalar directions. Equivalently work with the actual matrix span. Use $[X,Y]=XY-YX$.

**Plane condition.** For every $X,Y\in S$ require

```math
[X,[X,Y]]\in\mathrm{span}_{\mathbb R}\{X,Y\}.
```

This is equivalent to a **unique** positive definite form $G$ on $S$ such that

$$
[X,[X,Y]]=4\big(G(X,X)Y-G(X,Y)X\big). \tag{1}
$$

The factor four fixes the scale convention. In particular $4G(X,X)$ is the coefficient of $Y$ for any $Y$ independent of $X$. Thus one need not measure a trace to recover the metric if these response coefficients are observable.

**Proof.** Use $h(X,Y)=\mathrm{tr}(XY)$ as an auxiliary inner product. Its positivity follows from Hermiticity. The finite Hilbert space and its positive adjoint structure are inputs. No Euclidean ruler is specified on the labels. For $D_XY=[X,[X,Y]]$, cyclicity gives

```math
h(X,D_XY)=0,\qquad h(Y,D_XY)=\|[X,Y]\|_{\rm HS}^2 .
```

For fixed nonzero $X$ every vector in the perpendicular subspace within $S$ is therefore an eigenvector of $D_X$. A linear map with this property is scalar there. Compare two independent vectors and their sum, or take the only line when the dimension is one. Since $D_XX=0$,

$$
D_XY=k_X\big(h(X,X)Y-h(X,Y)X\big),\qquad k_X\ge0 .
$$

For independent $X,Y$, pairing with $Y$ and reversing the roles shows that $k_X,k_Y$ times the same strictly positive Gram determinant equal the same commutator norm squared. Hence they agree. Use a third vector for parallel inputs. The noncommuting pair makes the common $k$ positive. Put $G=kh/4$. Formula (1) proves sufficiency of the plane condition for the stated metric and the converse is immediate. Uniqueness follows from the coefficient along $Y$ and polarization. If everything commutes the condition is vacuous and no such inference is possible.

**Triple form.** Polarization of (1) gives

$$
[[X,Y],Z]=4\big(G(Y,Z)X-G(X,Z)Y\big). \tag{2}
$$

Indeed subtract the right side of (2) from the left. The trilinear residual is antisymmetric in the first two inputs, and vanishes when the first and third agree. By polarization it is alternating. Its cyclic sum is zero by Jacobi and symmetry of $G$, so three times the residual is zero.

## 2. How the calibration can be read

For any independent $X,Y$ let $Y_\parallel=G(X,Y)X/G(X,X)$, $Y_\perp=Y-Y_\parallel$, and $\omega=2\sqrt{G(X,X)}$. Put $Y_t=e^{itX}Ye^{-itX}$. The even part of this motion satisfies

$$
\tfrac12(Y_t+Y_{-t})=Y_\parallel+\cos(\omega t)Y_\perp .
$$

Expand the exponential of the commutator, using (1) on $Y_\perp$. Equivalently **three forward times** obey

```math
Y_{2t}+Y_0=2c\,Y_t+2(1-c)Y_\parallel,\qquad c=\cos(\omega t). \tag{3}
```

For a candidate control plane this fixes the form of the response at every time. For a given pair, membership of $Y_{2t}+Y_0$ in the span of $X,Y_t$ at one continuously drawn generic time is almost surely equivalent to the double-commutator condition on that pair. Conjugate back by the middle step and use analyticity and the second derivative at zero. This is an exact-zero assertion, not a finite-noise acceptance test. To obtain a frequency from a cosine value one needs an anti-alias condition or additional times.

The plane condition itself is testable algebraically with finitely many pairs when the finite control space is known. The exterior product $X\wedge Y\wedge D_XY$ in the full real Hermitian space has degree at most three in $X$ and two in $Y$. Vanishing for all pairs follows from vanishing on a product grid of four distinct values per $X$ coordinate and three per $Y$ coordinate by interpolation. Dependent pairs have zero double bracket anyway. Alternatively a single generic pair can detect failure somewhere almost surely for a fixed device. Unlike the four-path test, this paragraph needs access to operators or equivalent calibrated responses, including sensitivity to components outside the proposed plane. A two-copy probability by itself does not supply that access.

## 3. What becomes of the energy levels?

For $G$-orthonormal $X,Y$, the anti-Hermitian generator $[X,Y]$ rotates the two directions under conjugation, by (2). In particular all unit directions are unitarily conjugate, including opposite signs. Their spectra are the same and symmetric.

There is a further restriction. Put $H=X$, $E=(Y+[X,Y]/2)/2$, and $F=E^\dagger$. Then

$$
[H,E]=2E,\quad [H,F]=-2F,\quad [E,F]=H .
$$

These follow directly from (1). Take a top eigenvector $v$ with eigenvalue $n$. Then $Ev=0$ and

$$
E F^j v=j(n-j+1)F^{j-1}v .
$$

This follows by commuting $E$ past one $F$ at a time. The norm squared at each step equals the preceding squared norm times the displayed coefficient. Since there are only finitely many eigenvalues, the first zero forces $n$ to be a nonnegative integer. Take orthogonal complements of the resulting reducing strings for $H,E,F$ and repeat. The spectrum of any nonzero direction $T$ is therefore a union, with multiplicities, of strings

```math
\sqrt{G(T,T)}\,(n,n-2,\ldots,-n).
```

**The two-level case is special.** If even one nonzero direction has precisely two distinct eigenvalues on the full carrier, every string must have $n=1$. Unit directions square to $I$. Homogeneity and polarization recover the Clifford relation $`\{X,Y\}=2G(X,Y)I`$. Conversely Clifford matrices obey (1) and in dimension at least two every nonzero direction has both signs by anticommutation with an invertible perpendicular direction. The two-level premise cannot be dropped. Higher strings and invisible singlets remain possible.

**A conditional dispersion law.** If the intercept $B$ also participates in this same response space, put $T(p)=B+C(p)$ with the spatial image of $C$ independent. Decompose $B=C(z)+B_\perp$ by the inferred $G$. Set $g(u,v)=G(C(u),C(v))$ and $\mu^2=G(B_\perp,B_\perp)$. Every string now uses the same factor

$$
\sqrt{g(p+z,p+z)+\mu^2}.
$$

This recovers square-root branches up to integer weights. It does not fix the physical interpretation of the labels or select masses. Requiring the intercept to participate is stronger than the spatial experiment. For a multiple-mass model it may be valid only block by block. A non-scalar uncoupled drift can also spoil the condition when included in $B$. No general permission to subtract that motion from observations is assumed.

## 4. What does or does not compose

For two independent carriers let $X=X_1\otimes I+I\otimes X_2$ and likewise for $Y$. Every mixed commutator vanishes. If both satisfy (1) in the same labels and time units with the same $G$, so does the sum. This remains true on any joint reducing subspace. In contrast, two spinor factors have three possible values $2,0,-2$ in a unit direction. The single-carrier square law fails on their full tensor product.

**The common calibration is also necessary** on the full tensor product if the collective response obeys the plane condition and both traceless component maps are injective on the same labels. Take the partial trace of the collective plane equation over either factor. Since commutators and individual directions are traceless, the same two coefficients must fit both components. For a noncommuting collective response, uniqueness forces the identical $G$ on both. An entirely scalar or noninjective component would require separate analysis.

A direct failure is obtained by multiplying all generators in the second spinor by two in the same clock units. The respective tables differ by four. With $X,Y$ the first two Pauli controls on each factor, the double response has coefficients four and sixteen relative to the two supplied $Y$ components. The collective response leaves the proposed plane. This is a way to test the shared calibration instead of inserting it at the end of the calculation.

## 5. Interactions are a separate question

An observable consequence of this distinction appears in two spinors. Write $S_i=\sigma_i\otimes I+I\otimes\sigma_i$ and $P$ for the exchange of their factors. Every $S_i$ commutes with $P$. An interaction proportional to $P$ with the same integrated coefficient on each path therefore disappears from all matched collective comparisons of equal total duration. It can act nontrivially on a product state even while the collective plane law passes.

For example the evolution $\exp(-itP)$ takes $|01\rangle$ to $\cos t|01\rangle-i\sin t|10\rangle$. At $t=\pi/4$ it makes an entangled state. A different operation, the comparison of the first spin to a local reference, distinguishes these amplitudes. This gives a concrete loss condition for inferring absence of interactions from success of a collective test.

**Research decision.** Keep a separate hypothesis about which physical operations obey (1). Require any proposed universal dynamics to account both for collective calibration and for the relative measurements that expose interactions. The plane condition is an added, restrictive hypothesis. The derivation explains what it buys and how it can fail. It is not implied by observer boundedness.
