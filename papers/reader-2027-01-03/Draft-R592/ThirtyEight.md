# How many slice orientations determine the pressure identities?

**R592 · A smaller finite test for the implicit relation**

[Pressure theorem](Pressure.md) · [Lift argument](Relation.md) · [Earlier symbol checks](relation.py) · [Exact certificate](orientations.py) · [Replay](orientations.txt)

**Thirty-eight generic timelike normals suffice at each stage of the pressure theorem.** Keep its other conditions, including the ability to resolve the allowed stress ambiguity at every chosen normal. The saving comes from one fact about a metric disturbance. A perturbation proportional to the symmetric product of its wave covector with any other covector contributes zero to the curvature symbol. Thus the polynomial tests for different perturbations are linked.

The number 38 is sharp for the larger polynomial interpolation problem solved below. The physical identities form a more restricted class. No lower bound of 38 on physical experiments follows.

## 1. The polynomial space

Work in a fixed four-dimensional frame. Write a covector $\xi$ as a column and a symmetric covariant metric amplitude as $H$. A scalar test linear in $H$ has the form
$$
 f(\xi,H)=M^{ab}(\xi)H_{ab}.
$$
Let $\mathcal P$ consist of symmetric matrices $M$ with homogeneous quintic entries satisfying
$$
 M(\xi)\xi=0\quad\text{identically}.
$$
This is equivalent to $f(\xi,\xi\odot v)=0$ for all $v$, where $\odot$ is the symmetric product. The matrix uses upper indices. The contraction involves no additional choice of metric.

There are $10\binom83=560$ coefficients, and $M\xi$ has $4\binom93=336$ sextic coefficients. The latter constraints are independent. For any vector polynomial $F^a$ homogeneous of degree six put $q=\xi_a F^a$ and $\partial^a=\partial/\partial\xi_a$. An explicit preimage is
$$
 M^{ab}=\tfrac15(\partial^b F^a+\partial^a F^b)
             -\tfrac1{30}\partial^a\partial^b q .
$$
Indeed the first parenthesis contracted with $\xi_b$ gives $5F^a+\partial^a q$, while the Hessian gives $6\partial^a q$ by homogeneity. Hence $\dim\mathcal P=224$.

At a timelike normal, $\xi_0\ne0$. The six spatial entries $M^{ij}$ determine the three $M^{i0}$ and then $M^{00}$ from the constraint. Each orientation therefore yields at most six independent values. Even 37 evaluations leave at least $224-222=2$ undetermined coefficients in this space.

## 2. Exact upper bound on the required orientations

Take the 38 triples $p$ in [the certificate](orientations.py) and use $\xi=(16,p)$ in an orthonormal frame of signature $(+---)$. Their minimum squared norm is 64. In the 560 coefficient columns of the unconstrained $M$, stack the following integer rows.

1. Use the 336 coefficients of $M(\xi)\xi$.
2. For the first 37 normals evaluate all six spatial entries, adding 222 rows.
3. For the last normal evaluate $M^{11},M^{12}$, adding two rows.

With the ordering below the resulting square matrix has
$$
 \det\equiv384\pmod{1009}.
$$
Its integer determinant is therefore nonzero. This proves injectivity on $\mathcal P$ over the reals. No numerical rank tolerance is involved.

For reproduction, order columns by upper-triangular pair $(a,b)$ in lexicographic order, then by the lexicographic exponent quadruples $u$ with $|u|=5$. Order the first rows by component $a$, then sextic exponent $w$. Their entries are one at the columns for sorted $(a,b)$ and $u=w-e_b$ whenever $w_b>0$, and zero elsewhere. Evaluation rows are in the listed point order and lexicographic spatial pair order with monomial values $\xi^u$. The [script](orientations.py) performs row elimination with ordinary Python integers reduced modulo the prime. It accounts for the sign of sorting the pivot columns.

An independent check within the script forms 420 integer coefficient vectors from
$$
 \xi^u\big[(A\xi)(B\xi)^T+(B\xi)(A\xi)^T\big],\qquad |u|=3,
$$
using the 21 unordered pairs with repetition from six elementary skew matrices. Every product with the constraint rows is checked to be exactly zero over the integers. Their rank modulo 1009 is 224, confirming the full kernel dimension. With Python 3.11 run `python orientations.py` in the folder. Only the standard library is used. See the [transcript](orientations.txt).

The nonvanishing minor is a polynomial condition on the normals. After fixing their first component to 16 its nonzero set is open and dense, including in any prescribed open patch of future timelike directions. Normalization has no effect by homogeneity. A nonempty set of normals resolving the vertical space is likewise open and dense by nonvanishing of a minor. Thus resolving and interpolating directions can be chosen together whenever preparation is available on an open resolving patch. The explicit list witnesses interpolation alone. A given law may require moving individual normals to ensure resolution.

## 3. Substitution in the pressure theorem

At both stages of [Pressure](Pressure.md), choose 38 resolving normals such that evaluation on $\mathcal P$ is injective. Require the six independent spatial stress variations at each. The first stage retains its patch requirement for the constancy step, for which two nonparallel resolving patches suffice. At the second stage preserve the initial metric through second spatial derivatives, second fundamental form through first spatial derivatives, and energy and momentum densities at the event. Keep all the algebraic and repetition hypotheses. The second set of normals may depend on the trial.

There are two uses of polynomial interpolation. Both take advantage of
$$
 C(\xi,\xi\odot v)=0
$$
for the curvature symbol $C$, as is immediate from the antisymmetrizations in its two index pairs.

* For spanning curvature space, let a scalar functional $l$ kill $C(\xi,H)$ for all $H$ at every selected normal. Then $\xi_0^3 l(C(\xi,H))$ is a quintic test in $\mathcal P$. Its coefficient matrix vanishes at the chosen normals, hence identically. The factor $\xi_0^3$ can be cancelled as a polynomial. All simple bivector squares are then killed, hence $l=0$ by polarization.
* For the simultaneous lift, take any scalar component of

```math
 \xi_0^{\,2-d}(A_1\xi)\wedge\cdots\wedge(A_d\xi)
                 \wedge [J(C(\xi,H))\,\xi].
```

Here $d\le2$ is the vertical dimension already obtained by the curvature span, $A_i$ form a vertical basis, and $J$ is a linear tangent section. For $d=0$ retain just the last vector and the scalar factor. This is again a quintic test in $\mathcal P$. The actual transverse lifts force it to vanish for every $H$ at each selected normal. Interpolation and cancellation give the full wedge identity. The remaining [lift and derivative argument](Relation.md) is unchanged.

These are simultaneous tests over metric amplitudes. Thirty-eight normals would not determine an arbitrary scalar quintic independent of $H$. They also do not establish preparation freedom, finite-error bounds or the existence of the assumed physical stage.

