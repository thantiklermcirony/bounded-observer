# A finite classical controller can hide a change of rank

**Bounded Observer · R374 supplement · Written proof for independent review**

Two pieces of a response can be jointly distributed in different ways while every available particle count gives the same distribution of the total response. Even the number of independent directions in the two pieces together can change. A finite list of ordinary random numbers suffices.

* For **every $n\ge5$** there are finite laws with the same data at all $n-1$ nontrivial counts and joint second moments of ranks **three and four**.
* For **five sites**, a regular hexagon gives ranks **two and four** with six and twelve atoms.
* A small known controller limits the ambiguity. If each law has at most $n-1$ atoms, the joint second moment is unique. If either has at most $n-2$ atoms, the whole law is unique.

The first construction can require many classical states. No claim is made that its size is optimal. The rank is a property of the **coefficients**, distinct from the number of classical states needed to reproduce a distribution.

## 1. The data

Write $m=n-1$. A device samples real vectors $(U,V)$ on a finite probability space. At particle count $k$ the experiment has access only to

```math
Y_t=U+tV,\qquad t=k-1\in\{0,\ldots,m-1\}.
```

The law of the device is independent of the count. All operations and records conditional on a sampled value depend on that value through $Y_t$ alone. The value may persist through a whole experiment at one count. There is no hidden sample retained when moving between counts. Under these assumptions equality of the separate laws implies equality of all such histories, including choices of later actions based on earlier outcomes. An experiment comparing two counts on the **same draw** has more information. Two different slopes on a common draw recover $U,V$ by subtraction.

We use two coordinates per vector, ordered $(U_1,U_2,V_1,V_2)$. More coordinates can be added by embedding. For example on $n$ hard-core sites embed $(x,z)$ as $(x,z,0,\ldots,0,-x-z)$. Denote the embedded vectors by $u,v$. They each sum to zero, so the coefficient vectors are already centred across sites. For binary occupations $n_i$ with $\sum_i n_i=k$,

```math
\sum_i u_i n_i+\sum_{i<j}(v_i+v_j)n_i n_j
=\sum_i \big[u_i+(k-1)v_i\big]n_i .
```

This realization allows every pair. It makes no sparsity claim. The embedding preserves the ranks below by injectivity. All controller entries can be diagonal in the same classical basis. Rational weights with a common denominator can be implemented by repeating atoms under a uniform draw.

Our moment is $M=\mathbb E[(U,V)(U,V)^T]$ without subtracting the mean. The examples also have zero probability mean. The rank of $M$ equals the dimension of the real linear span of its positive-mass atoms since a null vector has zero mean squared inner product with those atoms.

At three or more slopes the data determine $\mathbb E[UU^T]$, $\mathbb E[VV^T]$ and $\mathbb E[UV^T+VU^T]$ by quadratic interpolation. They leave room for the difference

```math
M_{\rm right}-M_{\rm left}
=
\begin{pmatrix}0&K\\-K&0\end{pmatrix},
\qquad K^T=-K.
```

In two coordinates $K$ has just one free entry. The issue is whether positivity and knowledge of the **entire** projected laws can remove that entry.

## 2. A twelve-state example at five sites

Identify two real coordinates with a complex number. Let $Z$ be uniform on the six roots of unity. For a sign $s=\pm1$ take

$$
U_s=(1-s i\sqrt3)Z,\qquad V_s=\frac{2s i}{\sqrt3}Z.
$$

The projected multiplier is $1+s i(2t-3)/\sqrt3$. At $t=0,1,2,3$ the arguments for the plus sign are $-60^\circ,-30^\circ,30^\circ,60^\circ$. Changing the sign rotates the hexagon through a multiple of $60^\circ$ and preserves its scale. The two projected laws agree exactly.

Take the left law to be the plus sign and the right law to be an equal mixture of the two signs. Both can use twelve equiprobable classical states. Each sign spans a real plane. These planes meet only at zero because $U_s+3V_s/2=Z$ determines $Z$, and for fixed $Z$ the velocities have opposite signs. Thus the ranks are two and four. The check uses integer coordinates after applying the same invertible map $`w\mapsto(6\mathrm{Re}\,w,6\mathrm{Im}\,w/\sqrt3)`$ to both vectors.

## 3. All finite numbers of counts

Use the hyperplane $`H=\{U_1+V_2=0\}`$. Its integer points have coordinates

$$
(x,z,w)\longmapsto(x,z,w,-x),\qquad
P_t(x,z,w)=(x+tw,z-tx).
$$

Let $a$ be a positive integer such that $2a$ is divisible by $1,\ldots,m-1$. Define a positive measure $Q$ of mass two, one unit on each of $\pm(a,0,0,a)$ outside $H$. We construct a **signed** integer measure $F$ of finite support in $H$ whose projections equal those of $Q$. Its positive and negative parts then give ordinary positive laws.

### 3.1. Integer interpolation

Represent a finite signed measure on $\mathbb Z^d$ by a Laurent polynomial, using a monomial $X^v$ for the point $v$ and its signed mass as coefficient. Multiplication by a monomial translates a measure. A linear map on the integer lattice sends the exponents to their images and combines equal terms. This operation commutes with multiplying polynomials.

The kernel of $P_s$ contains the lattice direction

$$
h_s=(-s,-s^2,1).
$$

The desired projected polynomial at $t$ is

$$
G_t=X^{(a,ta)}+X^{(-a,-ta)}.
$$

One lift of it into $H$ has exponent pair $\pm A_t$ with $A_t=(a,2ta,0)$. Start at $F=0$. Suppose $P_s F=G_s$ for every earlier $`s<t`$, writing $P_s$ also for the operation on polynomials. Form the residual $R=G_t-P_tF$.

For each earlier $s$, the binomial

$$
B_s=X^{P_t h_s}-1=X^{(t-s,s(t-s))}-1
$$

divides $R$ over the integers. To see this, $F$ minus the lift at $s$ has zero projection under $P_s$. Its coefficients sum to zero on each fibre of $P_s$. Those fibres are integer lines parallel to $h_s$, so the difference is divisible by $X^{h_s}-1$ by telescoping along each line. On projection under $P_t$ this gives divisibility by $B_s$. Also

```math
P_t(A_t+A_s)=(2a,2as)=\frac{2a}{t-s}\,P_t h_s.
```

Thus the positive exponent from the lift at $t$ agrees with the negative exponent from the lift at $s$ modulo $B_s$, and conversely. This proves the individual divisibilities.

They imply divisibility by the **product**. Here is a direct justification that also covers nonprimitive exponent vectors. In the quotient by $B_s$, take the basis $(1,s),(0,1)$ of the two-dimensional integer lattice. The first monomial variable $X_1$ obeys $X_1^{t-s}=1$. The second, $X_2$, is free. For $r\ne s$, $B_r$ becomes

$$
X_1^{t-r}X_2^{(r-s)(t-r)}-1.
$$

Multiplication by this element is injective in that quotient. Its highest $X_2$ coefficient is a unit and the two powers of $X_2$ are distinct. The highest nonzero coefficient of any finite Laurent polynomial therefore survives multiplication. Consequently dividing out one $B_r$ leaves divisibility by every remaining $B_s$. Iterate. This argument requires no assumption that the binomials generate the unit ideal.

Lift $`R/\prod_{s<t} B_s`$ into the three-dimensional lattice term by term by $(p,q)\mapsto(p,q+tp,0)$. Call the lift $L_t$. Replace

```math
F\ \longleftarrow\ F+L_t\prod_{s<t}(X^{h_s}-1).
```

The correction vanishes at every earlier projection and adds exactly $R$ at $t$. Empty products are one. After the last step the required finite signed measure exists.

### 3.2. Positive laws and ranks

Replace $F$ by the sum of itself and its reflection through the origin, replacing $Q$ by $2Q$. Separate the positive and negative coefficients as $F=F_+-F_-$. Then

$$
\text{left measure}=F_+,\qquad
\text{right measure}=F_-+2Q
$$

have the same projections and the same positive mass. They are symmetric under reflection. To guarantee the ranks without relying on any feature of the interpolation, add the same unit masses at the three coordinate basis vectors of $H$ and their negatives to both measures. Normalize by the common total mass. The left support spans exactly $H$, and the right contains a spanning set of $H$ and a point outside it. Their ranks are three and four.

The common added masses are optional whenever both spans are already large enough. The [integer checks](classical.py) leave them out and verify the ranks directly for $n=5,6,7,8$. They also check that the next untested slope distinguishes each of those examples. The construction works for any **finite rational** list of slopes after clearing denominators and translating the parameter by an invertible linear change of $(U,V)$. It does not claim a single fixed pair of finite laws works for infinitely many slopes.

## 4. Why small controllers have less room to hide

Cancel the mass common to the two laws, atom by atom. Call the surviving trajectories $L_i(t)$ on the left and $R_j(t)$ on the right. Any surviving pair can meet at most once since their difference is affine and is not identically zero. A surviving trajectory needs an opposite partner at every tested slope. Thus if either original support has fewer than $m$ atoms, both residual lists are empty.

**At most $m$ atoms on each side still force the same second moment.** We prove this for the consecutive slopes of Section 1, with $m\ge4$. Suppose the moments differ. By the skew form in Section 1, retaining a pair of coordinates with nonzero skew difference preserves that difference. Project to these two coordinates and cancel equal mass again. There must be exactly $m$ trajectories on each side. Each meets every opposite trajectory exactly once at the specified slopes, in a different order along different lines. No two same-side trajectories can coincide at a tested slope. Otherwise some opposite trajectory would meet two of them at the same time, leaving too few partners for its other times.

Represent each trajectory as a line in the three coordinates $(t,Y_1,Y_2)$. Include points at infinity by using homogeneous coordinates $(1,t,Y_1,Y_2)$, so each projective line is a two-dimensional linear subspace of $\mathbb R^4$.

If two left lines intersect, even at infinity, they lie in a common plane. Each right line meets them at two distinct points and therefore lies in that plane. All left lines then lie there too. Its equation implies a nonzero linear functional $q$ for which $q\cdot U$ and $q\cdot V$ each take fixed values across all surviving trajectories. The first moments agree by interpolation, so the difference of the mixed moment matrices has a nontrivial null direction. This contradicts a nonzero two-dimensional skew matrix. The same argument applies on the right. Thus the lines on either side are pairwise disjoint in projective space.

Take two left lines as complementary two-dimensional subspaces $A,B$. The third left line is the graph of an isomorphism $A\to B$ since it is disjoint from each. Use this isomorphism to identify both summands with $A$. Each right line meets all three left lines, so it is the span of $(x_j,0)$ and $(0,x_j)$ for some nonzero $x_j\in A$. The directions of the $x_j$ are distinct. Every further left line is a graph whose matrix preserves all these directions, since it meets every right line. A real two-by-two matrix with three distinct eigenlines is scalar. Thus every left line is of the form $(x,\lambda x)$, with the second summand allowed as $\lambda=\infty$.

Project onto the first two homogeneous coordinates, the constant and time coordinates. This map has the form $(x,y)\mapsto Px+Qy$ in the chosen summands. Its restriction to each trajectory line is invertible because the line is parametrized by time. Relative to the first left line, the tested times are therefore permuted by the $m$ distinct real projective transformations represented by

$$
I+\lambda QP^{-1},\qquad QP^{-1}\quad(\lambda=\infty).
$$

Distinctness follows because any fixed right line meets them at different tested times. These transformations lie in one projective pencil containing the identity.

For completeness a real invertible two-by-two matrix acts on the circle of real directions by preserving or reversing cyclic order. Its action on the finite cyclically ordered set of $m$ times must be a shift or a reflection. A reflection squares to the identity on the set and hence on the projective line, since three fixed directions force a scalar matrix. A nonscalar matrix whose square is scalar has trace zero by its characteristic equation. At most one member of this pencil has trace zero since the identity has nonzero trace. Thus at least $m-1$ distinct shifts preserve the time set.

The shifts preserving the set by projective maps form a subgroup of the cyclic group of order $m$. A proper subgroup has at most $m/2$ elements, so every shift would occur. But shifting the consecutive quadruple $(m-4,m-3,m-2,m-1)$ by one gives $(m-3,m-2,m-1,0)$. Their cross ratios

$$
\frac{(a-c)(b-d)}{(a-d)(b-c)}
\quad\text{are respectively}\quad
\frac43,\qquad \frac{2(m-2)}{m-3}.
$$

They differ for every $m\ge4$. A fractional linear transformation preserves this ratio by cancellation of the four denominators. This contradiction proves equality of the second moments. The proof uses the numerical time set and gives no analogous assertion for every arbitrary choice of $m$ different slopes.

## 5. Scope and reproduction

The ambiguity is present with classical randomness and commuting coefficients. Unequal ranks therefore cannot by themselves diagnose noncommuting dynamics. The examples address a particular limit on access to a joint law. Additional measurements of the controller, shared samples across counts or a specified restriction on pair terms can change what can be inferred.

Run `python -B classical.py` with assertions enabled. The script uses integer weights and rational elimination, with no external packages. It compares complete projected histograms, checks centring, ranks and the skew difference, and tests the site realization in small instances. [Reference output](classical.txt). The general existence and support arguments are written proofs. No experimental data are used.
