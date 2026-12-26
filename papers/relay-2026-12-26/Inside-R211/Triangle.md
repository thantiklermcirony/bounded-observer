# A geometry from three comparisons

**R211 · Analytical theorem 1 · Scalar translations · 26 December 2026**

A vacuum can give different weights to many masses. A test that looks for one exact mass can discard the very signal that carries an interaction. Here we keep all of it. The proposed quantity is a comparison of energy readings after different spectral weightings. The geometry is unknown when we make the comparisons.

## Statement

Let $V$ be a real space of translations of dimension $n=1+d$, $d\ge2$. Fix units in a basis. A covector $p$ assigns the number $p(x)$ to a translation $x$. This evaluation uses no identification of vectors with covectors. Let $\mu$ be a positive tempered measure on $`V^*`$, with spanning support and no atom at zero. For a Hermitian probe this is its connected vacuum two-point measure, with the mean removed. Assume a nonempty open patch $D$ of labels satisfying

```math
p(x)\ge c_x\|p\|,\qquad c_x>0,\qquad x\in D,\quad p\in\mathrm{supp}\,\mu .
```

Any auxiliary norm works. This is an open range of stable tilts. It is a physical hypothesis about the probe. The conclusion would be circular if we had prescribed the shape of its full stability region.

Define

```math
Z(x)=\int e^{-p(x)}\,d\mu(p),\qquad
b_x(y)=-D_y Z(x)=\int p(y)e^{-p(x)}\,d\mu(p).
```

All readings are finite and strictly positive for $x,y\in D$. Derivatives of every order exist, since a small neighborhood preserves half the exponential margin. The instrument may report $r_{xy}=a_x d_y b_x(y)$, with arbitrary fixed positive row and column gains. A row normalization such as division by $Z(x)$ is allowed.

**Test.** Take a basis $u_0=o,u_1,\ldots,u_d$ in $D$. For every $x$ in the patch and each basis label $y$, require

$$
r_{ox}r_{xy}r_{yo}=r_{oy}r_{yx}r_{xo}. \tag{1}
$$

Include the basis labels themselves as possible $x$. The $y=o$ check is automatic. Thus three functions on a patch suffice in four dimensions. Repeating the test on a finite list can falsify the identity. Exact recovery below uses an open set.

**Conclusion.** This is equivalent to the existence of a form $G$ of signature $(1,d)$ with $D$ future timelike, for which $\mu$ is invariant under the connected dual Lorentz group and supported in the closed future dual cone. The form is unique up to positive scale. Any nonnegative tempered mixture of invariant future mass shells, including a massless contribution, is allowed. No isolated particle, Gaussian field, propagation postulate or law for the mass weights is required at this step.

## Proof

Both sides of (1) contain the same gains. Set $h(x)=b_o(x)/b_x(o)$. After cancelling, $h(x)b_x(y)=h(y)b_y(x)$ for the specified pairs. On basis vectors put $G(u_i,u_j)=h(u_i)b_{u_i}(u_j)$ and extend bilinearly. The matrix is symmetric. For arbitrary $x\in D$, linearity in the second argument gives

$$
G(x,u_j)=G(u_j,x)=h(u_j)b_{u_j}(x)=h(x)b_x(u_j).
$$

Hence $G(x,-)=h(x)b_x$ on **all** vectors in the second slot. All triangles now balance. Any other positive symmetrizing weights agree up to one factor by evaluating against $o$. [Balance.lean](Balance.lean) checks the algebra of this step, including a spanning-set extension.

Pick $x\in D$. We have $G(x,x)>0$. For nonzero $v$ tangent to a level set of $Z$, so $b_x(v)=0$, differentiate $G(x,v)=h(x)b_x(v)$ along $v$ at $x$. The derivative of the gain drops out.

```math
G(v,v)=-h(x)\int p(v)^2e^{-p(x)}\,d\mu(p)<0. \tag{2}
```

The strict sign follows from the spanning support. This hyperplane is $G$-orthogonal to $x$. We get exactly one positive direction and $d$ negative ones. All labels are in the same component because $G(x,y)>0$ there. Equation (2) explains how a positive variance produces a negative spatial sign. No negative probability occurs.

For a $G$-skew map $A$, $D_{Ax}Z(x)=-G(x,Ax)/h(x)=0$. On a smaller open ball inside $D$, integrate for small $t$. Thus $Z(Lx)=Z(x)$ there for $L=\exp(tA)$. This identity determines the measure. Indeed the transforms of $\mu$ and of its pushforward by $p\mapsto p\circ L$ are holomorphic on a tube over a common ball. Equality on the real ball implies equality throughout the tube, by separate analytic continuation in coordinates and connectedness. On the imaginary translates of its center these are Fourier transforms of finite exponentially tilted measures. Fourier uniqueness and removal of the common tilt give equality. Small exponentials generate the connected group.

The orbit of a spacelike covector contains a covector negative on $o$, as does any nonzero past orbit. Invariance of the support excludes both. Lorentz orbits in the remaining support are the positive-energy mass shells. Equivalently in orthonormal coordinates the measure disintegrates as

```math
\int_{[0,\infty)} \rho(ds)\,\frac{d^d k}{2\sqrt{|k|^2+s}},
\qquad E=\sqrt{|k|^2+s}.
```

Here the display specifies integration of a test function evaluated at $(E,k)$. The normalization is absorbed into $\rho$. To see why there is only one weight per shell, first multiply by a positive integrable tilt, disintegrate the finite measure over $s$ and remove the tilt from each conditional. Invariance disintegrates against arbitrary functions of $s$ for each group element. Use a countable dense subgroup and a countable dense family of compact tests, then continuity on compact supports. The resulting locally finite conditional measures are invariant almost everywhere. Transitivity and uniqueness of invariant measure on each homogeneous shell give the formula. The null shell excludes the origin. See the [standard spectral representation](https://arxiv.org/pdf/1610.06090#page=6) for comparison.

Conversely an invariant future measure has $b_x$ fixed by rotations fixing the timelike label $x$, so it is a positive multiple of $G(x,-)$. The multiples cancel around a triangle. The closed convex conic hull of any nonzero future shell is the whole future dual cone, since large boosts approach every null direction after rescaling. This also forces every strictly stable label to be future timelike. Uniqueness now follows from uniqueness of the normalized weights. This proves both directions.

## How far this goes

A fixed finite measure cannot be the required nontrivial invariant spectrum. Any nonzero support away from the origin has a neighborhood with a null coordinate in a compact positive interval. Successive boosts give infinitely many disjoint copies of equal positive measure. A finite detector must undo its aperture, or use a justified limit. [Measurement](Measurement.md) handles this distinction.

Condition (1) is a physical bet. A formal Markov chain with these positive off-diagonal rates would satisfy detailed balance exactly when the triangles balance. An actual passive vacuum does not acquire that Markov chain for free. In fact requiring balance **at each frequency** would demand

$$
p(x_i)+\log p(x_i)-p(x_j)-\log p(x_j)
=\log h_i-\log h_j .
$$

On a null ray in an invariant null shell the left side varies with the ray scale unless the two evaluations coincide. The observed balance can be collective. Microscopic reversibility is no derivation of (1) without a model for the rates.

Earlier tests on minimum costs in R167 and on a quadratic null in R210 ask different questions. The present symmetry is a property of an entire scalar two-point measure. [Mixing probes](Mixtures.md) asks when different measures agree. [Wedge argument](Wedges.md) asks when the same symmetry governs arbitrarily long experiments.
