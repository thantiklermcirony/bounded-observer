# Four directions suffice if the endpoint speeds are fixed across parallel lines

[Main study](README.md) · [Verification scope](Checks.md)

**R151 · Independent mathematical argument [D] · Three momentum dimensions**

A recoil experiment can constrain a whole energy graph if the same two endpoint slopes apply on every parallel momentum line. This assumption is essential to the proof below. The count is **four directions**, each with a continuum of comparisons. It is not a count of shots, pairs of observers or sampled momenta.

## 1. Statement

Let $E$ be a $C^3$ real function on a connected open subset of a three-dimensional affine momentum space, with positive definite Hessian $H$. Choose three independent vectors $n_1,n_2,n_3$ and a fourth $n_4=\sum_{i=1}^3 \lambda_i n_i$ with every $\lambda_i\ne0$. Write $D_i$ for differentiation in direction $n_i$. For each direction choose two constants $L_i,R_i$ with

```math
L_i<D_i E<R_i .
```

They may differ between directions. For each $i$ they are fixed over the chart, **including transverse changes of the base momentum**. Use the same scale of the parameter $t$ on every line $P+t n_i$. On each interval of such a line within the chart set

$$
X(t)=E(P+t n_i)-L_i t,\qquad Y(t)=E(P+t n_i)-R_i t,\qquad
S_{ab}=-\frac{Y(b)-Y(a)}{X(b)-X(a)} .
$$

Assume for every ordered quadruple $`a<b<c<d`$ on the interval that

$$
S_{ac} S_{bd}=S_{ad} S_{bc}.
$$

Then on the whole chart there exist an affine function $B$, a constant positive definite symmetric bilinear form $G$, a momentum $`P_*`$ in the ambient affine space and $m^2>0$ such that

```math
E(P)=B(P)+\sqrt{m^2+G(P-P_*,P-P_*)}.
```

In particular the originally supplied pairs must satisfy

$$
L_i=D_i B-\sqrt{G(n_i,n_i)},\qquad
R_i=D_i B+\sqrt{G(n_i,n_i)} .
$$

Conversely this graph obeys the stated comparisons with those endpoint choices. Three independent directions alone do not suffice. No inner product on momentum space or common clock rate is assumed. Positive Hessian, affine momentum, the shared endpoint data and the full set of line identities are substantial premises.

## 2. What one line fixes

The condition preserves the cross-ratio of four $X$ values on passing to their $Y$ values. Fix any three points. The fractional linear map matching them is unique. For each fourth point the cross-ratio is an injective fractional linear function of its coordinate with the other three held fixed, regardless of where it falls in the order. Thus the map matches the whole interval. Its derivative is negative and its second derivative with respect to $X$ is strictly positive,

$$
\frac{d^2Y}{dX^2}=\frac{(R_i-L_i)D_i^2E}{(D_i E-L_i)^3}>0 .
$$

Consequently $Y=A+b/(X-C)$ with $b>0$ and $X>C$. Write $\alpha_i=(L_i+R_i)/2$ and $\gamma_i=(R_i-L_i)/2$. Solving $(X-C)(Y-A)=b$ gives

$$
E(P+t n_i)=\alpha_i t+\frac{A+C}{2}
+\sqrt{b+\left(\gamma_i t+\frac{A-C}{2}\right)^2}.
$$

Write this as $B_i+\sqrt{Q_i}$. The affine part on an interval is unique. If two different affine parts worked, subtracting the squared expressions would make the square root of a quadratic of negative discriminant rational on an interval. That is impossible since an irreducible quadratic factor has even multiplicity in a square of a rational function. Thus these functions agree on overlaps, with

$$
D_i B_i=\alpha_i,\qquad D_i^2 Q_i=2\gamma_i^2 .
$$

The coefficients and $E$ are locally real analytic. Here is a direct justification. On a small product box in the first three directions let $Z(t)=E(P+t n_i)-\alpha_i t$. Write $Z=B_0+\sqrt{\gamma_i^2 t^2+c t+d}$. At three fixed distinct slices the equations

$$
Z(t)^2-\gamma_i^2 t^2=2Z(t)B_0+c t+(d-B_0^2)
$$

determine the three unknowns on the right by a linear system. Its matrix with rows $(2Z(t),t,1)$ is invertible by strict convexity. The slice functions are analytic by induction in the other coordinate directions, starting with the explicit one-dimensional formula. Solving the system and taking the positive square root gives joint analyticity. Once $E$ is analytic the same slice argument works in coordinates adapted to any tested direction. This also permits continuation of local identities on the connected chart.

## 3. A pair either separates or shares its affine slope

For two distinct tested directions put $H_{ij}=D_iD_j E$. We claim

* If $H_{ij}$ is not identically zero, $D_j B_i=\alpha_j$ everywhere.
* If $H_{ij}$ is identically zero, $D_j Q_i=0$ everywhere.

To prove this, hold the other coordinates fixed and let the coordinate along $i$ vary. Write $Q=Q_i$, $U=\sqrt Q$, $b=D_j B_i-\alpha_j$ and

$$
p=D_j Q/2,\qquad q=D_j^2 Q/2,\qquad r=D_j^3 Q/2.
$$

Here $b$ and its $j$ derivatives are constant along $i$, and $p,q,r$ are at most affine along $i$. This uses constancy of both endpoint slopes across parallel lines. Put $z=D_j E-\alpha_j$. The line formula along $j$ gives

$$
(\gamma_j^2-z^2)D_j^2z+3z(D_jz)^2=0.
$$

In the representation along $i$,

$$
z=b+p/U,\qquad
D_jz=D_jb+q/U-p^2/U^3,\qquad
D_j^2z=D_j^2b+r/U-3pq/U^3+3p^3/U^5 .
$$

Multiply the identity by $U^7$. Before reducing powers, the constant terms $-3p^5+3p^5$ cancel. The coefficient of $U$ is $-6bp^4+3bp^4=-3bp^4$. All other odd powers contain $U^3$ or higher. Reduce by $U^2=Q$. The resulting expression is a polynomial along $i$ plus $U$ times a polynomial. Both polynomials must vanish since $U$ is irrational over rational functions of that coordinate. Reducing the second polynomial modulo $Q$ gives $Q\mid bp^4$. As $Q$ is irreducible and $p$ has degree at most one, either $b=0$ or $p$ vanishes identically on the interval.

Where $H_{ij}\ne0$, the latter option is impossible because $z$ would be constant along $i$. Thus $b=0$ there, and analyticity gives the first claim. If $H_{ij}$ vanishes identically, then $p/U$ is constant along $i$. Irrationality forces that constant to vanish, giving the second claim.

## 4. Why a fourth direction joins all the pieces

Join two tested directions when their mixed Hessian entry is not identically zero. Suppose $i$ joins $j$ but does not join $k$. Then $D_j B_i=\alpha_j$ and $D_k Q_i=0$. Differentiating $E=B_i+\sqrt{Q_i}$ gives $H_{jk}=0$ identically. Thus every connected component is a clique.

At any one point different components span mutually orthogonal subspaces for the positive definite form $H$ at that point. Their sum is direct. But the four directions have a linear dependence using all four and no proper subset is dependent. Projecting that dependence into the component subspaces rules out multiple components.

It follows that every $B_i$ has derivative $\alpha_j$ in every tested direction $j$, including $i$. As three directions form a basis, these are affine functions with a common gradient. Their differences are constants. To see that the constants vanish, take $i\ne j$ and put $k=B_i-B_j$. Differentiating $Q_j=(\sqrt{Q_i}+k)^2$ three times along $j$ gives

$$
0=D_j^3 Q_i+2kD_j^3\sqrt{Q_i}.
$$

Along $i$ the first term is polynomial and the second is a rational function times $\sqrt{Q_i}$. If $k\ne0$ this forces $D_j^3\sqrt{Q_i}=0$ identically. That would make $D_j^3E=0$ identically, impossible for the nondegenerate line formula along $j$. Hence all $B_i$ coincide with one affine $B$.

## 5. Closing the square and checking sharpness

Put $Q=(E-B)^2$. In basis coordinates $x_1,x_2,x_3$, subtract $\sum_i\gamma_i^2 x_i^2$ for $i=1,2,3$. The remainder is affine separately in each coordinate, hence multilinear with possible lower terms by repeated interpolation on a box. The only term of degree above two is a multiple of $x_1 x_2 x_3$. Its second derivative along $n_4$ is

$$
2(\lambda_1\lambda_2 x_3+\lambda_1\lambda_3 x_2+\lambda_2\lambda_3 x_1).
$$

Since $D_4^2Q$ is constant, that cubic coefficient vanishes. The quadratic descriptions agree on overlaps and give one global polynomial.

Write $U=E-B>0$. At any point,

$$
G=\tfrac12 D^2Q=U H+dU\otimes dU .
$$

Thus $G$ is positive definite. Completing the square gives a minimum $m^2=U^2(1-dU^T G^{-1}dU)>0$ because $G-dU\otimes dU$ is positive definite. The location of the minimum need not be in the chart. Restricting the resulting square root to any tested line gives the claimed endpoints and the converse by the product formula of section 2.

For three independent directions alone, in their coordinates take

$$
E(x)=\sum_{i=1}^3 \left(\alpha_i x_i+\sqrt{1+\gamma_i^2 x_i^2}\right).
$$

The Hessian is positive definite and each direction obeys every line test. Its unique affine part along the first axis contains the two transverse square roots, so there is no common affine part. For directions spanning only a plane one can instead use $\sqrt{1+x_1^2+x_2^2}+x_3^2$ with the tested directions in that plane and their induced slopes. This proves sharpness of the direction count as a general guarantee in three dimensions. The argument neither replaces a continuum of tests by four finite measurements nor establishes that natural emitters supply these comparisons.

The three-axis example even admits one positive clock factor on the whole chart. Put $U_i=\sqrt{1+\gamma_i^2 x_i^2}$ and $r=1/(U_1U_2U_3)$. On axis $i$ write $v_a=D_iE(a)$ at event $a$ and likewise at $b$. Both the chord gain and

$$
\frac{R_i-v_a}{r(a)}\frac{r(b)}{v_b-L_i}
$$

equal $1/[(U_i(a)+\gamma_i x_i(a))(U_i(b)+\gamma_i x_i(b))]$. The two transverse factors cancel. Thus even this shared factor does not rescue the three-axis test.
