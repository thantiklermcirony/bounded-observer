# How many pairs of contacts determine a cone?

**Daniel John Murray · The Bounded Observer · R225 · Analytical draft for review**

[Guide](README.md) · [Wedge argument](Wedge.md) · [Checks](star.py)

In four translation dimensions **two disjoint pairs suffice**. The separate matrix rank check in R211 Contacts can be removed for the cone conclusion. More generally, in $n\ge3$ dimensions the optimal number of tested pairs for the proper spectral cone described below is

$$
 \boxed{\lfloor n/2\rfloor.}
$$

For even $n$ use a basis arranged in disjoint pairs. For odd $n$ leave one coordinate untested. In that case a discrete reflection supplied by the response, in addition to the continuous changes of frame, is important. Two or more untested dimensions leave a genuine ambiguity.

Another design uses one fixed reference and $n-1$ partners. Those comparisons can all preserve the same null ray. They need not generate the full Lorentz group to determine its cone.

## 1 · What is being determined?

Write $V$ for an $n$-dimensional real displacement space. A closed cone is called proper here if convex, pointed and full dimensional. Its dual consists of the functionals nonnegative on it. Start with a tempered response $F$ whose Fourier support is in $K_0\cup(-K_0)$ for a proper spectral cone $`K_0\subset V^*`$. The response may be complex. Fold the support into $K_0$, taking $p$ for a support point in $K_0$ and $-p$ for one in $-K_0$. Write

```math
 S=\{\text{folded support points}\},\qquad
 K=\overline{\mathrm{cone}_{\rm convex} S},\qquad P=K^\vee .
```

Assume $S$ spans $`V^*`$. Thus $K$ and $P$ are proper. A collection of responses with common tests can use the union of the folded supports. Here $K_0$ denotes the given enclosure and $K$ the generated cone, reversing the labels used in [Shape](Shape.md). We seek **the actual spectral cone $K$ and its dual $P$**. A looser enclosing $K_0$ need not be determined by a finite list.

Take independent vectors $u_1,\ldots,u_m$ in $P$, $2\le m\le n$, and real covectors $\ell_i$ with

$$
 a_{ii}=0,\qquad a_{ij}=\ell_i(u_j)>0\quad(i\ne j).
$$

For each tested pair require $F$ to vanish distributionally on the entire region

$$
 \ell_i(x)\ell_j(x)<0. \tag{1}
$$

One test means both open wedges including **all** transverse translates. These are not point samples.

Indeed the two coefficients on $u_i,u_j$ in the decomposition along $\ker\ell_i\cap\ker\ell_j$ are $\ell_j(x)/a_{ji}$ and $\ell_i(x)/a_{ij}$. Thus (1) has the required product sign, and every point of $K$ is nonnegative on these two rays. By the [wedge argument](Wedge.md), for each tested pair the maps

$$
 B_{ij}(t)x=x+(e^t-1)u_i\frac{\ell_j(x)}{a_{ji}}
                  +(e^{-t}-1)u_j\frac{\ell_i(x)}{a_{ij}}
 \tag{2}
$$

preserve $P$ in both directions. Indeed the transposed maps preserve Fourier support and preserve the two signs separately by continuity along their invertible flow. The two spectral cones meet only at zero. For the one missing dimension we also use

$$
 R_{ij}=B_{ij}(i\pi),\qquad -R_{ij}^T K=K . \tag{3}
$$

The real involution $R_{ij}$ reverses the tested plane and fixes $\ker\ell_i\cap\ker\ell_j$. The minus in (3) comes from folding. For the two frequency signs the wedge lemma gives $`R_{ij}^T\mathrm{supp}\,\widehat F_-=\mathrm{supp}\,\widehat F_+`$ away from zero. This sign-sensitive statement matters for frequencies annihilating both rays.

One can take preservation in (2) directly as hypothesis when $m=n$. For $m=n-1$ only the final extension below needs (3), and there one tested reflection suffices.

## 2 · The contact ratios

For $x\in P$ divide (2) by $e^t$ and send $t$ to positive infinity. The limiting multiple of $u_i$ lies in $P$. By pointedness its coefficient is nonnegative. Reversing the limit yields the other inequality. Thus both $\ell_i$ and $\ell_j$ are nonnegative on $P$ for every covered pair.

For a tested edge $(i,j)$ and any other covered vertex $k$, the function $\ell_k(B_{ij}(t)u_k)$ is nonnegative and vanishes at zero. Its derivative gives

$$
 a_{ki}a_{jk}a_{ij}=a_{kj}a_{ik}a_{ji}. \tag{4}
$$

Suppose the edges from one centre, numbered $1$, to every other vertex have been tested or that their maps (2) have been derived. These are the edges of a star. The triangles containing vertex 1 give positive weights

$$
 h_1=1,\qquad h_i=a_{1i}/a_{i1},\qquad
 h_i a_{ij}=h_j a_{ji}.
$$

For $m=2$ the last identity follows directly. On $`U=\mathrm{span}\{u_i\}`$ assign a covector on **the full space** to each vector by linear extension of $u_i^\flat=h_i\ell_i$. The pairing $G(v,w)=v^\flat(w)$ on $U$ is symmetric. No nondegeneracy assumption has been made. Define matrices on $V$ by

$$
 A_{v,w}=v w^\flat-w v^\flat,\quad v,w\in U.
$$

Then $`B'_{ij}(0)=A_{u_i,u_j}/G(u_i,u_j)`$, and $B_{ij}(t)$ is its exponential at time $t$ by the two complementary ray projections in (2). Each $A$ preserves the form on $U$ infinitesimally. Direct expansion gives, on $V$,

$$
 [A_{v,w},A_{r,s}]=A_{A_{v,w}r,s}+A_{r,A_{v,w}s}. \tag{5}
$$

Only symmetry on $U$ is needed. The matrices whose real exponentials preserve $P$ form a real Lie algebra. For sums use the limit of $(\exp(tX/j)\exp(tY/j))^j$. For brackets use the group commutator at parameter $\sqrt{|t|/j}$ repeated $j$ times, exchanging $X,Y$ for negative $t$. Taylor expansion gives one step $I+t[X,Y]/j+O(j^{-3/2})$ after choosing the sign. Closure and the inverse limits give preservation in both directions.

## 3 · A star determines the active geometry

Put $e=u_1$ and $f=u_2/G(e,u_2)$, so $G(e,f)=1$, $G(e,e)=G(f,f)=0$. Let

```math
 N=\{z\in U:G(e,z)=G(f,z)=0\},\qquad
 U=\mathrm{span}(e,f)\oplus N.
```

The star supplies the exponentials of $A_{e,z}$ for every $z\in U$ by linear span. For $z\in N$,

$$
 \exp(t A_{e,z}) f=f-tz-\tfrac12 t^2G(z,z)e\ \in P. \tag{6}
$$

For $z\ne0$ the case $G(z,z)=0$ puts both signs of $z$ in $P$ by scaling and passing to limits. The case $G(z,z)>0$ puts $-e$ there. Both contradict pointedness. Thus $G$ is negative definite on $N$, hence nondegenerate of signature $(1,m-1)$ on $U$.

Write $C$ for its closed future cone in $U$ with future $e+f$. Every future null ray other than $e$ is a positive multiple of (6) at $t=1$ for a suitable $z$. Indeed an element $\alpha e+\beta f+w$ has squared form $2\alpha\beta+G(w,w)$, and one may normalize $\beta=1$ on those rays. Their convex conic hull together with $e$ is $C$, as seen on a time-one ball. Conversely $f^\flat,e^\flat$ are nonnegative on $P$. The transformations in (6) preserve $G$ on $U$, so nonnegativity transports to the pairings with every future null vector. On $U$ these inequalities define precisely $C$ by the ordinary dual ball inequality. Therefore $P\cap U=C$.

When $m=n$ this is the full result. The form $G$ is determined up to positive scale by the contact table, since the ratios fix all $h_i$ and the rays form a basis.

The star group acts transitively on each future timelike sheet of $G$. The flow of $A_{e,f}$ rescales $e,f$ inversely. Match the desired positive coefficient of $f$ first, then use (6) to set the $N$ component from zero at fixed $f$ coefficient. The $e$ coefficient is forced by the squared form. Every map in this group preserves the ray of $e$. For $m\ge3$ this is a proper subgroup of the connected Lorentz group.

## 4 · Two disjoint pairs generate missing comparisons

Take any two disjoint tested pairs among independent contacts. For these four vectors every triple contains an edge. Therefore (4) supplies a symmetric pairing on their span by section 2. Use the covectors on all of $V$ exactly as there, even if more contacts are present. The next calculation works before any signature or rank check.

Normalize the first pair as $e,f$ and write the second pair as

$$
 g=a e+b f+z,\qquad h=c e+d f+w,\qquad z,w\in N .
$$

All four coefficients are positive by cross-contact readings. Independence makes $z,w$ independent. Put $X=A_{e,f}$, $Y=A_{g,h}$. Then

$$
 Y=A_{e,r}+A_{f,s}+(ad-bc)X+A_{z,w},
 \quad r=a w-c z,\quad s=b w-d z .
$$

Under the commutator with $X$ these four terms have eigenvalues $+1,-1,0,0$ by (5). Thus the generated algebra contains $A_{e,r}$, by taking half the sum of the first and second commutators, and $A_{z,w}$, by subtracting the second commutator and $(ad-bc)X$ from $Y$.

In particular $r\ne0$, and (6) applied just to $r$ gives $G(r,r)<0$. Now (5) produces

$$
 [A_{z,w},A_{e,r}]=A_{e,r'},\qquad r'=A_{z,w}r .
$$

The vector $r'$ is $G$-orthogonal to $r$ and nonzero. Otherwise $G(z,r)=G(w,r)=0$ by independence, contradicting $G(r,r)<0$. Thus $r,r'$ span the plane of $z,w$. This gives $A_{e,z},A_{e,w}$ and then $A_{e,g},A_{e,h}$. After division by the corresponding pairings these are **the actual missing generators in (2) on the full space**. Any overall scale chosen for this particular four-vector calculation cancels. The proof does not divide by $ad-bc$, which can vanish.

For even $m$ a matching of $m/2$ disjoint pairs now supplies a star. Keep the first pair and compare it with every remaining pair in turn. The additional comparisons are generated cone symmetries, without requiring commutator measurements in any new wedge. The contact ratios can then be recomputed globally using (4) with a single centre. Moreover choosing each matched endpoint in turn as the first ray gives every pair generator. For a basis of all $V$ these therefore span the full Lorentz Lie algebra once the signature has been obtained, by bilinearity and the identification of skew operators with alternating two-forms. In four dimensions this removes the extra Lie algebra rank hypothesis for the cone in the two-pair argument of R211 Contacts. It does not, by itself, extend cone symmetry to higher correlations.

## 5 · One untested dimension

Let $m=n-1$. Suppose a star is available by measurement or generation, and that (3) holds for its first actual tested pair. Nondegeneracy of the pairing on $U$ gives

$$
 V=U\oplus Z,\qquad Z=\bigcap_i\ker\ell_i,\qquad \dim Z=1.
$$

Every star transformation fixes $Z$ pointwise. Write a frequency as $(y,s)$ by using $G$ to represent its restriction to $U$ by $y\in U$, and a fixed coordinate $s$ on the dual of $Z$. Every point of $K$ has $y\in C$ since it is nonnegative on $P\cap U=C$. The dual action of each star map is its inverse on $y$ and fixes $s$. By (3) we also have the symmetry

$$
 (y,s)\longmapsto(-R_{12}y,-s).
$$

On $U$ the map $-R_{12}$ preserves $G$, fixes $e,f$ and negates $N$. Thus it preserves the future and fixes $o=(e+f)/\sqrt2$.

There can be no nonzero point $(0,s)$ of $K$, since the symmetry would give both signs. For $G(y,y)>0$ the star sends $y$ to $`\sqrt{G(y,y)}\,o`$. Hence membership is determined by the set

```math
 I=\{s:(o,s)\in K\}.
```

It is a closed symmetric interval. It is bounded because an unbounded sequence would yield a nonzero pure transverse point by scaling and closing. The interval has positive length because $K$ has interior, so some point with $s\ne0$ projects to a timelike $y$. Write $I=[-c,c]$ with $`0<c<\infty`$. Every future null point $(y,0)$ belongs by closure. At a null $y$ no other $s$ is possible. Indeed add $(\epsilon o,0)$ and use the interior inequality before letting $\epsilon$ decrease to zero. We have proved

```math
 K=\{(y,s): y\in C,\quad G(y,y)\ge s^2/c^2\}.
```

This is a Lorentz cone and so is its dual. The transverse scale $c$ is **not calibrated** by these contacts. This argument identifies the cone type. Measuring its remaining scale requires information off $U$. For example ordinary free responses with arbitrary rescalings of the last spatial coordinate all obey the same tests.

The reflection has actual content. For the continuous star alone, replace $[-c,c]$ by any interval $[-c_-,c_+]$ with distinct positive $c_\pm$. The resulting closed cone is the epigraph in Lorentz coordinates of the convex function $\sqrt{|p|^2+\max(s/c_+,-s/c_-)^2}$. Convexity follows by the triangle inequality and monotonicity in the nonnegative arguments. The star preserves it, but its boundary near $s=0$ and $p\ne0$ has unequal second derivatives from the two sides. No linear image of a Lorentz cone has that defect. This is a counterexample to using just the continuous symmetries. It is excluded by the full response hypothesis.

## 6 · Why the count is optimal

For even $n$ take $m=n$ independent contacts arranged in a matching. For odd $n$ take $m=n-1$ in the same design and apply section 5. When $m=2$ the one pair itself supplies the star. These designs are feasible in Lorentz geometry. For example the $m$ rays through the vertices of a regular simplex at time one in $m-1$ spatial coordinates form a basis of the active subspace. The tangent covectors have positive cross readings.

Fewer than $\lfloor n/2\rfloor$ pairs leave at least two untested dimensions, since each edge uses at most two rays. We next show why such a collection cannot in general distinguish a Lorentz cone from another proper cone, even with **positive measures**. Consider any such list compatible with an ordinary Lorentz cone as its actual $P$. For a nonempty list the span $U$ of the covered rays contains a timelike vector by summing the first pair. By positivity from section 2 each tested covector must be the unique supporting null covector of its ray up to positive scale. Thus all tested covectors vanish on $U^\perp$ for that Lorentz form. Use Lorentz coordinates $(t,x,z)$ with active subspace $(t,x)$ and at least two unused coordinates $z$. The argument for an empty list is immediate by the same example with any such splitting.

In frequency coordinates $(E,p,w)$ consider the two future cones

```math
 K_j=\{E\ge\sqrt{|p|^2+w^T M_j w}\},\qquad
 M_1=\mathrm{diag}(1,4,1,\ldots),\quad
 M_2=\mathrm{diag}(4,1,1,\ldots).
```

For each use Lebesgue spectral measure restricted to $K_j$ and take its Fourier response minus its reversal. Add these two responses. The actual folded spectral cone is the closed convex conic hull of both $K_j$ because the two measures have the same sign and disjoint past from future away from zero. Its dual is the intersection

```math
 P=\bigcap_{j=1,2}\{t\ge\sqrt{|x|^2+z^TM_j^{-1}z}\}.
```

The future sheet has a corner where $z_1=z_2\ne0$, so $P$ is not a Lorentz cone. All covered contacts still belong to $P$ with their original supporting covectors.

To verify the silence condition directly, first change the transverse units for each measure to ordinary Lorentz coordinates. On future timelike arguments $a$, its Laplace transform is a constant times $(a_0^2-|\mathbf a|^2)^{-n/2}$. Use a determinant-one boost to rest, then scale in the integral. The same formula holds for $a=(\epsilon-it,-i\mathbf x)$, $\epsilon>0$, by holomorphic uniqueness on the tube with future timelike real part. Indeed the quadratic there avoids the nonpositive real axis, as seen by boosting the real part to rest. As $\epsilon\downarrow0$ this gives equal smooth values at opposite spacelike points and distributional Fourier limits everywhere by testing against Schwartz functions. A displacement satisfying (1) has spacelike active part, since both tested forms have the same weak sign on the active future or its reverse. It stays spacelike for both transverse rescalings. Thus both responses and their sum pass every test.

This also proves a failure for any number of tests confined to a common Lorentz subspace of codimension at least two. The lower bound concerns tests of the prescribed contact-pair kind. It places no restriction on experiments measuring more than these conditions.

## 7 · What could be invisible?

**Spanning.** Without a pointed $P$ even a full star can fail. Take a single ray of frequencies $\lambda\ell_1$, $\lambda\ge0$, with measure $`\lambda\,d\lambda`$, and subtract the reversed transform. The result is a nonzero constant multiple of $\delta'(\ell_1(x))$ by the Fourier transform of the linear function on the full real line. Every wedge of the star avoids its support. The dual $P$ is just a half-space. In particular the number of contact vectors alone is insufficient.

**Actual versus allowed cone.** If only finitely many wedges are measured, an independently postulated enclosure need not be sharp. Keep the Lorentz spectral response just used with a single ordinary cone. Intersect its dual $P$ with one extra closed half-space through zero cutting off an untested portion of the future null boundary while retaining the finite list and a timelike neighbourhood. On the time-one ball this simply removes a small cap missing the listed points. The smaller cone has a flat face. Its dual $K_0$ still contains the whole spectrum. The tested wedge records have not changed. Under a full support premise for *all* spacelike displacements, this operation requires a new check outside the original wedges.

**Connection to a full support theorem.** Suppose instead that $F$ has support in $D\cup(-D)$ for a proper cone $D$, with $K_0=D^\vee$ and the spectral spanning premise. Every support covector of $D$ gives a half-space nonnegative on $D$, so all its contact pairs with positive cross readings obey (1). One can select a basis of exposed rays of $D$ with supporting covectors vanishing only on their respective rays in $D$. To see it, take the compact base cut by a strictly positive functional at value one. On it maximize squared distance to the affine span of the previously selected points plus a small positive multiple of a squared coordinate norm. When the previous span is proper this chooses a point outside it for sufficiently small multiplier. For the first point just maximize the squared norm. Strict convexity makes the tangent linear functional at the maximizer uniquely maximized there. Subtract this functional from its maximum times the base functional to get the exposing covector.

The star for that basis gives a Lorentz $P$ containing $D$. At any nonzero $x\in\partial D$ take a supporting covector $\ell$ annihilating $x$. Some basis ray $u_i$ has $\ell(u_i)>0$, and $\ell_i(x)>0$ by exposure. Use the wedge for $(x,u_i)$ to conclude $\ell\ge0$ on $P$ by section 2. Thus every boundary point of $D$ is on the boundary of $P$. If the inclusion were strict, a segment from an interior point of $D$ to an interior point of $P$ outside $D$ would contradict this. This last identification uses the additional wedges. No hypothesis of transitivity of observers was used.

The [finite calculation](star.py) checks the generation, the case $ad-bc=0$, timelike transport, the reflection and the missing-coordinate counterexample. These checks concern the cone algebra. The analytic support premise and its physical realization require separate evidence.
