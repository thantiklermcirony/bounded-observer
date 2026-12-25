# When a small change in direction selects three conserved readings

**R167 · A finite test of equilibrium response, rank and internal geometry**

[Overview](README.md) · [Conserved space](Access.md) · [Geometric interpretation](Gravity.md) · [Scalar proof](Edge.lean) · [Replay](edge.py) · [Results](edge.txt)

Prepare two strong preferences in almost the same direction. They agree on the main question and lean in opposite directions on a second question. How far apart can the answers to the second question be?

For the **full additive conserved space** of the finite experiment there is a gap between two possible answers. On one side, strong directional preferences respond smoothly. When there are at least two independent conserved readings, this side has **exactly three**. On the other side some small angular change has a much larger effect. Commuting quantities can tie for first place while disagreeing sharply on something else.

The three directions form the spin rotation algebra. Their expectation values fill a ball. We give the test, the argument selecting three and a concrete failure of the same inference for an incomplete collection of questions. None of these implications identifies spin with the dimensions of physical space.

## 1. State the experiment before choosing a geometry

Let $D$ be the finite accessible Hilbert dimension. Let $\mathfrak g$ be the traceless Hermitian one-part sums commuting with every allowed collision. The essential property is closure under

```math
[A,B]_*=-i(AB-BA).
```

Indeed terms on different parts commute, and anything commuting with two matrices commutes with their bracket. The proof works for any real space of traceless Hermitian matrices with this closure. The observation model must justify using that space. [Access](Access.md) discusses how missing channels can change it.

The reference state is the uniform mixture and $\tau(X)=\mathrm{Tr}(X)/D$. Define $`\rho(H)=e^H/\mathrm{Tr}\,e^H`$ and $`m_H(B)=\mathrm{Tr}\,\rho(H)B`$. Here $H$ is a dimensionless log preference, with the sign chosen for preference toward larger eigenvalues. Since $H$ is additive and conserved, $\rho(H)$ is a stationary product of the [rebuilding experiment](Equilibrium.md). The freedom to prepare or select a whole family of these products is extra. The dynamics preserves their distinct conserved means and cannot select them all from one fixed input.

At the uniform state, differentiating the numerator and denominator gives

```math
\left.\frac{d}{ds}m_{sA}(B)\right|_{s=0}=\tau(AB).
```

This positive definite form on $\mathfrak g$ is also the variance form in [the comparison experiment](Twin.md) with uniform inputs. It defines unit directions and orthogonality throughout this paper. There is no assumption of spatial axes or of a dimension for $\mathfrak g$. The form is invariant under simultaneous unitary conjugation.

Consider any orthonormal pair $A,B$ and read

$$
J_{b,t}(A,B)=m_{bA+tB}(B)-m_{bA-tB}(B).
$$

Use natural logs and fix finite settings

$$
R=\sqrt{D-1},\qquad t=2D\log D,\qquad b=2tDR.
\tag{1}
$$

The angle between the two preferences is $2\arctan(t/b)$. Any unit direction $C$ has $`\|C\|_{\rm op}\le R`$. To see this, if one eigenvalue is $x$ then the others sum to $-x$, and their squares sum to at least $x^2/(D-1)$. The full sum of squares is $D$.

**Dichotomy.** Suppose $\dim\mathfrak g\ge2$. Exactly one alternative holds.

* **Stable response.** Every orthonormal pair has $J_{b,t}\le1/D$. The algebra is three-dimensional with brackets of a common positive multiple of the spin algebra in an oriented orthonormal basis.
* **Split response.** Some orthonormal pair has $J_{b,t}\ge3/D$. The algebra contains two independent commuting directions.

The zero space and one line admit no such test. The theorem uses all directions, with a finite covering version in Section 5. Restricted sampling can miss the split.

## 2. Why a commuting pair causes a large split

Orthogonalize the commuting directions in the inferred metric. The two matrices have a common eigenbasis. The list of $D$ joint eigenvalue pairs in the plane has mean zero and covariance the identity. Its convex hull is a full-dimensional polygon. Every projection onto a unit line has variance one, hence range at least two. Indeed its variance is at most its mean squared displacement from the midpoint, bounded by one quarter of the squared range. For a stronger classical bound see [Bhatia and Davis](https://www.tandfonline.com/doi/abs/10.1080/00029890.2000.12005203).

The polygon has diameter at least two and perimeter at least twice its diameter, by following both boundary paths between a furthest pair. Thus one edge has length $w\ge4/D$. Rotate the two questions within their plane so that $A$ points along the outward normal to this edge and $B$ along the edge. Both endpoints have the largest $A$ value $h$. Their $B$ values differ by $w$. There can be many others near the edge.

For any Hermitian $H$, $`\mathrm{Tr}\,\rho(H)H=\log\mathrm{Tr}\,e^H-S(\rho(H))\ge\lambda_{\max}(H)-\log D`$. Compare the two tilted preparations with the appropriate endpoints. In each case the expected $A$ is at most $h$. The two inequalities therefore give

$$
J_{b,t}(A,B)\ge w-2\log D/t\ge3/D.
$$

This lower bound holds for every $b\ge0$. No lower bound on a spectral gap is needed. The construction uses two commuting questions inside the algebra, even when the rest of it does not commute.

## 3. Why the other possibility has exactly three directions

Suppose no independent pair commutes. The centralizer of each nonzero $A$ in $\mathfrak g$ is its own line. The map $`\mathrm{ad}_A(B)=[A,B]_*`$ is skew for the trace form by cyclicity. For a unit $A$ take a real invariant plane of smallest positive rotation frequency $\omega$ and an orthonormal pair $B,C$ on it. Thus

```math
[A,B]_*=\omega C,\qquad [A,C]_*=-\omega B.
```

Jacobi gives $`[A,[B,C]_*]_*=0`$. The trace pairing with $A$ now gives $`[B,C]_*=\omega A`$. This constructs a three-dimensional subalgebra. Its orthogonal complement is invariant under all three adjoint maps by skew symmetry.

Here is a short proof that the complement vanishes. On its complexification write $a,b',c$ for the three adjoint maps. Form

$$
H=2ia/\omega,\qquad E=(b'+ic)/\omega,\qquad F=-(b'-ic)/\omega .
$$

Then $H$ is Hermitian, $F=E^\dagger$, and the ordinary operator commutators satisfy $[H,E]=2E$, $[H,F]=-2F$, $[E,F]=H$. In a nonzero complement choose a top eigenvector $v$ of $H$ with eigenvalue $\lambda$. We have $Ev=0$ and by induction

$$
EF^jv=j(\lambda-j+1)F^{j-1}v\qquad (j\ge1).
$$

Each surviving vector has eigenvalue $\lambda-2j$. Let $m$ be the last surviving index, finite by dimension. Applying the identity at $m+1$ gives $\lambda=m$. Even $m$ supplies eigenvalue zero, contrary to the one-dimensional centralizer. Odd $m$ supplies eigenvalue one, hence a rotation frequency $\omega/2$ for $a$, contrary to minimality. This proves the dimension assertion. It is the familiar compact rank-one classification in this setting. Compare [Conrad and Landesman on compact rank one](https://math.stanford.edu/~conrad/210CPage/handouts/lie_groups_notes.pdf#page=248).

The exponentials of the adjoint maps act as all rotations on the three directions and arise by unitary conjugation on the original matrices. For unit $U$, the expectation vector at $sU$ is invariant under rotations fixing $U$. It therefore equals $f(s)U$, independently of direction, with $0\le f(s)\le R$ for $s\ge0$. The lower bound follows from the derivative being a variance along the ray and $f(0)=0$. Thus

$$
J_{b,t}(A,B)=\frac{2t}{\sqrt{b^2+t^2}}f(\sqrt{b^2+t^2})
\le2tR/b=1/D.
$$

This proves the dichotomy. A three-dimensional vector space of commuting conserved quantities is on the split side. Dimension counting alone would miss the difference.

## 4. The cone that follows, and where the inference stops

In the stable case let $q$ be the largest eigenvalue of any unit direction. Rotations give the same spectrum for every unit direction, including its opposite. The expectation vectors of all density matrices form a compact convex set with support $q$ in every direction. It is the ball of radius $q$, since it lies inside that ball and each maximizing state supplies its point of contact. The Gibbs family alone approaches every contact as $s$ increases and fills the interior by continuity. Equivalently,

$$
uI+A\ \text{is positive semidefinite}
\quad\Longleftrightarrow\quad u\ge q\sqrt{\tau(A^2)} .
$$

This is a Lorentz cone on one scalar and three internal directions. Its unit section is an ellipsoid in arbitrary linear coordinates. Consequently the full set of costs $\ell_{u,A}(\rho)=u+\mathrm{Tr}(\rho A)$ on all test states has the reciprocal triangle ratios and hyperbolic distance of [Gravity, Section 3](Gravity.md). This route supplies its ellipsoid through independently testable equilibrium response. A continuum of possible preparations and tests is important even in finite dimension.

There are **two missing physical identifications**. The expectation of a log operator need not be a log ratio of two fixed outcome probabilities, especially for incompatible axes. And a cone of allowed readings need not be a front for physical signals. If ordinary spatial translations are represented by three independent mutually commuting generators, they cannot be these three conserved directions. Their brackets here are nonzero. A claim equating them directly fails the algebraic test. [First arrivals](Route.md) constructs three distinct graphs with exactly the same spin response. An operational bridge would have to link different spaces, for instance through propagation measured separately.

### Counting the parts changes the fluctuation test

Write the additive direction $A=\sum_j A_j$ with each term traceless and let $d_j$ be each local spectral diameter. On a product state, including the uniform state,

$$
\frac{4\mathrm{Var}(A)}{\mathrm{diam}(A)^2}
\le\frac{\sum_j d_j^2}{(\sum_j d_j)^2}
\le\max_j \frac{d_j}{\sum_i d_i}
$$

when $A\ne0$. The local variances add by independence. The diameters add because the local extrema can be attained simultaneously. Apply the interval variance bound of Section 2 on each part. Exact saturation at one is impossible when two local terms are nonscalar. Even a strict lower bound above one half in every direction of a multidimensional linear space forces the same one site to dominate throughout. The unique majority site depends continuously as a discrete label on the connected unit sphere.

For $n$ identical spins one half with the same field and uniform input, the ratio is exactly $1/n$. The stable response criterion still holds for the collective rotation algebra. It recovers the number of **directions** without deciding the number of carriers. A spin-one representation passes it too. In particular, inferring an elementary two-level particle from three stable readings would go beyond the proof.

## 5. A finite covering test

The orthonormal pairs form a compact set. To turn the strict gap into a test over finitely many settings, use a net in which both members of any pair are within normalized Frobenius distance $\sqrt{\tau((A-A')^2)}\le\delta$ and likewise for $B$. Here the displayed normalized quadratic norm is intended, distinct from the sum of singular values. Then

$$
|J_{b,t}(A,B)-J_{b,t}(A',B')|
\le [2R+4R^2(b+t)]\delta .
$$

Indeed the change of the measured $B$ alone contributes at most $R\delta$ per reading. In a preference perturbation $L$, differentiating the normalized exponential gives an integral of $\mathrm{Tr}(\rho^u L\rho^{1-u}B)$ from zero to one minus the product of the means. Each integrand is bounded by $`\|L\|_{\rm op}\|B\|_{\rm op}`$. For example diagonalize $\rho$, apply Cauchy–Schwarz with weights $p_i^u p_j^{1-u}$ and bound each weight by $u p_i+(1-u)p_j$. The row and column sums of squared matrix entries are bounded by the squared operator norm. Thus the derivative is at most twice that product in absolute value. Integrate along the perturbation with $`\|L\|_{\rm op}\le R(b+t)\delta`$.

If the covering error plus a simultaneous bound on all score errors is at most $1/(2D)$, the measured maximum is below $2/D$ in the stable case and above $2/D$ in the split case. The bound presupposes an independently justified complete space, its dimension and the ability to prepare the indicated strengths. The net can be extremely expensive. A few successful settings are insufficient.

## 6. Failure controls and reproducibility

The [matrix replay](edge.py) checks the following examples.

* Two qubits with the swap collision conserve precisely the common additive Pauli directions after removal of scalars. The test reads 0.20359464 against an upper bound of 0.25. Each collective direction has a middle level.
* Four simultaneous eigenvalue pairs at the corners of a square give a score of 2 to eight decimal places. The lower bound is 0.75. The replay also checks 200 other diagonal planes with dimensions from 3 through 12.
* Three spin-one directions give 0.28669109 against an upper bound of one third.
* The four directions $X\otimes I,Y\otimes I,Z\otimes X,Z\otimes Y$ anticommute in pairs and square to the identity. Every unit combination has the same two eigenvalues. The response is radial and the score is small. But the bracket of the first two is $2Z\otimes I$, outside the list. A truncated list can pass with four directions. For instance an idle collision conserves every member while also conserving the missing bracket.

[Edge.lean](Edge.lean) checks the scalar lower and upper bounds given the endpoint and radial assumptions, the gap constants and the threshold comparisons. The matrix, classification and finite covering arguments are written proofs. [Results](edge.txt) are synthetic, with no claim that the laboratory operations are available for all systems.

Temperature here is a convenient parameter for biasing states. Continuity of the inverse map from mean values to maximum-entropy states is a separate question, discussed by [Weis](https://arxiv.org/abs/1202.3116). The test here goes forward from two finite log preferences to their expectations.
