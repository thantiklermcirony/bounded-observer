# Exactly how many tilts are needed?

**R578 · Universal cost of a scalar determinant test**  
[Numerical controls](few.py) · [Output](few.txt)

Let $B$ be traceless Hermitian of size $n$, and $M$ be a nonzero Hermitian matrix of the same size. Put $Y=I-sB$ and on its positive interval let

$$
 R(s)=\det(Y)^{2/n}\frac{\mathrm{tr}(Y^{-1} M Y^{-1} M)}
                                 {\mathrm{tr}(M^2)}.
$$

Suppose $B$ has at most $k$ distinct eigenvalues. There is a sharp threshold for exact tests of $R=1$.

* **Sufficiency.** Count a zero of $R-1$ to multiplicity $m$ when its value and first $m-1$ derivatives vanish there. A total count of $2k-1$ forces $B^2=qI$ and $BM+MB=0$. Conversely those identities give $R=1$ throughout the interval.
* **Cost.** The value $R(0)=1$ comes free. Thus $2k-2$ distinct nonzero settings suffice, as do derivatives of orders 1 through $2k-2$ at zero. Any mixture of complete derivative lists at several tilts with the same total count works.
* **Necessity.** For $k\ge2$, any prescribed design of total count $2k-2$ **including** the free value has a false positive, even with exactly $k$ eigenvalues of any prescribed positive multiplicities and positive definite $M$. The design must be fixed before seeing the matrices. This also covers a deterministic adaptive algorithm whose choices use only those responses, by following its all-equal branch. Observing the spectrum itself, requesting isolated higher derivatives without their lower orders, or restricting the structure of $M$ changes the problem.

These are exact-data statements. With arbitrarily small nonzero $B$, no fixed tolerance on a bounded tilt interval can guarantee the algebraic identities by this counting argument alone.

## 1. Opposite settings fail already at size three

Take

$$
 B=\mathrm{diag}(-1,0,1),\qquad
 M=\mathrm{diag}(\sqrt{t/2},\sqrt{1-t},\sqrt{t/2}).
$$

Then $R(s)=(1-s^2)^{2/3}(1-t+t(1+s^2)/(1-s^2)^2)$. Set $t=9((4/3)^{2/3}-1)/11$. The two tests at $s=\pm1/2$ give exactly one, yet $R(1/4)\simeq0.99249766$. Alternatively $t=2/9$ makes the first three derivatives vanish at zero. With four eigenvalues, take $\pm1,\pm\sqrt u$ and weights $t/2$ on each outer eigenvalue and $(1-t)/2$ on each inner eigenvalue, where

$$
 u=(43-24\sqrt3)/11,\qquad t=(1-5u)/(6(1-u)).
$$

Comparing the two diagonal resolvent expressions matches every coefficient through degree five. The difference at degree six is about $0.142535$.

## 2. A degree count and the missing extrema

Use $k$ for the actual distinct count in this proof. If $k=1$, tracelessness gives $B=0$. Otherwise let $b_i,P_i,m_i$ be the distinct eigenvalues, orthogonal projections and multiplicities. The numbers

```math
 w_{ij}=\frac{\|P_i M P_j\|_{\rm HS}^2}{\mathrm{tr}(M^2)}
```

are nonnegative and sum to one. In homogeneous coordinates $[x:y]$ with $s=y/x$, put

$$
 \ell_i=x-b_i y,\qquad P=\prod_i\ell_i,\qquad
 N=\sum_{ij}w_{ij}\frac P{\ell_i}\frac P{\ell_j},\qquad
 \alpha_i=2-2m_i/n.
$$

The degree of $N$ is $2k-2=\sum\alpha_i$ and $N(1,0)=1$. The real projective line is a circle. The $k$ distinct zeros of the linear factors split it into $k$ open arcs. On the arc containing $[1:0]$ the ratio

$$
 F=N\big/\prod_i|\ell_i|^{\alpha_i}
$$

is $R$. This arc is precisely the positive interval since a nonzero traceless $B$ has eigenvalues of both signs. The ratio on the other arcs is just a mathematical continuation convenient for counting critical points.

Up to nonvanishing factors on each arc the differential of $F$ has numerator

```math
 P\,dN-N\sum_i\alpha_i(P/\ell_i)\,d\ell_i .
```

Its two coefficients are homogeneous of degree $3k-3$. Their contraction with $(x,y)$ vanishes by Euler's identity. Since $x,y$ are relatively prime, this form equals $`H(x,y)(x\,dy-y\,dx)`$ for a binary form $H$ of degree $3k-4$. In a local affine coordinate on any open arc, the zeros of this form count the derivative zeros with multiplicity.

Suppose first $w_{ii}>0$ for every $i$. At the pole $\ell_i=0$, only $w_{ii}(P/\ell_i)^2$ survives in $N$, so $F$ diverges to positive infinity from either side. Each of the $k-1$ exterior arcs therefore has an interior minimum. Consequently at most $2k-3$ derivative zeros, counted with multiplicity, can lie in the positive interval.

When some diagonal weights vanish, replace $N$ by $N+\epsilon\sum_i(P/\ell_i)^2$ and let $\epsilon$ decrease to zero. The derivative forms converge coefficientwise. Unless $H$ vanishes identically, at least $k-1$ zeros counted with multiplicity remain outside the open positive interval. To see this directly, choose one real unit-normalized linear factor at the selected minimum in each exterior arc. Along a subsequence all factors converge, with roots allowed to reach endpoints. Their product has nonzero limit and still divides $H$. Indeed the quotient coefficients are bounded since otherwise normalizing the quotients and taking a further subsequence would give a product of two nonzero polynomials equal to zero. This handles collisions and a possible point at infinity.

Rolle's theorem, including multiplicities, now excludes $2k-1$ zeros of $R-1$ unless the derivative form vanishes identically. In that case $R=1$ by the free value. Raising the identity to power $n$ gives

$$
 N^n=\prod_i\ell_i^{2(n-m_i)} .
$$

Hence $n$ divides $2m_i$. Since $`0<m_i<n`$, each multiplicity must be $n/2$ and hence $k=2$. The eigenvalues are opposite by tracelessness. Vanishing at both poles forces $w_{11}=w_{22}=0$, exactly the anticommutation condition for these two blocks. Conversely the two equally sized opposite blocks and an off-diagonal $M$ give the identity directly.

## 3. Why even cleverly placed settings cannot save the last test

The construction combines a finite Dirichlet average with a quadrature rule whose nodes are chosen self-consistently. For background see [James on Dirichlet means](https://arxiv.org/abs/math/0505606) and [Dette and Schorning on principal representations](https://arxiv.org/abs/1306.4872). The ingredients needed here are given explicitly.

Fix $2k-2$ tests counting multiplicities, including the value at zero. Write $d=2k-2$. On the compact convex simplex of ordered nodes

$$
 -1=x_1\le x_2\le\cdots\le x_{k-1}\le x_k=1
$$

fix multiplicities $m_i$ and set $\bar x=\sum_i m_i x_i/n$. Take $\rho>0$ small enough that $2\rho |s|<1$ for every specified tilt. Put $b_i=\rho(x_i-\bar x)$. Use the function $f_s(z)=(1-s\rho(z-\bar x))^{-2}$ together with its prescribed tilt derivatives as functions of $z\in[-1,1]$. One function is constant one.

Let $(W_1,\ldots,W_k)$ have Dirichlet parameters $\theta_i=2m_i/n$, of sum two. The law $\mu$ of $Z=\sum_i W_i x_i$ has full support on $[-1,1]$ even with repeated interior nodes. Its integrals depend continuously on the node vector. The key identity is

```math
 \int f_s(z)\,d\mu(z)=\prod_i(1-sb_i)^{-2m_i/n}.
```

Indeed, independent gamma variables of shapes $\theta_i$ and rate one factor into their sum, of shape two, and independent normalized proportions of the Dirichlet law, by changing variables to the sum and proportions in the joint density. Evaluate the exponential moment of $s$ times their $b_i$-weighted sum, first independently and then conditional on the proportions. The equality holds on a neighbourhood of the specified tilts, hence also for the listed derivatives.

**Quadrature lemma.** There is a unique positive probability rule matching all $d$ integrals with nodes at both endpoints and $k-2$ distinct interior points. Its ordered nodes vary continuously with the original node vector.

To verify the lemma, list the constant first, group each tilt's consecutive derivatives in increasing order, and append one extra distinct allowed tilt. Each initial list of length $j$ is a Chebyshev system counting repeated zeros. For distinct tilts the Wronskian of the first $j$ functions in $z$ equals

```math
 \Big(\prod_{h=0}^{j-1}(h+1)!\Big)
 \Big(\prod_i(1-s_i b(z))^{-2}\Big)
 \prod_{i<l}\left(\frac{\rho s_l}{1-s_l b(z)}-\frac{\rho s_i}{1-s_i b(z)}\right),
 \qquad b(z)=\rho(z-\bar x).
```

It never vanishes for distinct settings. For repeated tilts divide by the within-group Vandermonde factors in the settings and take divided-difference limits. Each difference in the display is $\rho(s_l-s_i)$ divided by the two denominators, so the limit is nonzero. The resulting derivative columns differ only by nonzero factorials. To recall the implication, divide a linear combination by the nonzero first function and differentiate. The shorter list of differentiated ratios has nonzero initial Wronskians by the product rule, each equal to the corresponding old Wronskian divided by the first function raised to the old list length. Induction and Rolle give at most $j-1$ zeros for any nonzero combination, counted with multiplicity.

Consider the convex hull of the joint values of these $d+1$ functions, dropping the constant coordinate. Full support puts the integral vector in its interior, since equality at a supporting hyperplane would force a nontrivial combination to vanish identically. The same holds after dropping the appended coordinate. The maximum and minimum of the appended coordinate with the first $d$ integrals fixed are thus different. Compactness gives both extrema, each supported where an affine supporting function vanishes. This function is nonnegative, belongs to the extended list and is nontrivial. Its zeros give a cost at most $d$ if each included endpoint costs one and each interior node two.

Any such representing rule must cost at least $d$. Otherwise with cost $`e<d`$, impose a zero at each included endpoint and a double zero at each interior node on the first $e+1$ functions. A nonzero combination exists and by the zero count it has no other zeros and one sign on the interior away from those nodes. Its positive integral after fixing the sign contradicts exactness. Thus each extremal rule costs exactly $d$ and has either $k-1$ interior nodes alone or both endpoints and $k-2$ interior nodes. Two rules of the same type have a union of at most $d$ nodes, so interpolation by the first $d$ functions forces the measures to coincide. The two extrema must therefore supply one of each type. Finally a subsequential limit of endpoint rules still matches the limiting integrals. No node can collapse or lose positive mass, since that would lower the cost. Uniqueness proves continuity.

Apply Brouwer's fixed point theorem to the map taking the initial node vector to the nodes of this endpoint rule. At a fixed point the nodes are distinct. Let $p_i>0$ be the rule's weights. Use $B$ with the chosen $b_i$ and multiplicities, and diagonal $M$ whose entries on block $i$ equal $\sqrt{p_i/m_i}$. Then the numerator after dropping the determinant and normalizing by $`\mathrm{tr}\,M^2`$ is $\sum_i p_i f_s(x_i)$. The quadrature rule matches the inverse determinant factor, including every requested derivative, so $R-1$ has all the prescribed zeros. But $M$ is positive invertible and commutes with nonzero $B$. The desired anticommutation fails.

This proves sharpness for every count and every fixed placement under the stated conventions. Smaller designs can be padded. If zero trace of $M$ is also required and every multiplicity is even, alternate the signs within each block without changing its squared weights. The same construction then works with indefinite traceless $M$.

The [checks](few.txt) exercise the examples and the exterior-root count. Polynomial identities and the fixed-point argument are written proofs, not formal certificates or physical measurements.
