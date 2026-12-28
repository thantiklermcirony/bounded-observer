[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/Wilson.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# What equal local weights actually protect

**R361 · Wilson matter on a finite network · A universal bound and a seven-site counterexample**

[Two sources](Response.md) · [Earlier operators](../../../papers/relay-2026-12-29/Inside-R360/Matter.md) · [Small certificate](../../../papers/relay-2026-12-29/Draft-R361/join.py) · [Output](../../../papers/relay-2026-12-29/Draft-R361/join.txt) · [Wider checks](../../../papers/relay-2026-12-29/Draft-R361/wilson.py) · [Output](../../../papers/relay-2026-12-29/Draft-R361/wilson.txt)

When each tetrahedron contributes equally at each of its vertices, a certain local average is constant. Does this force the magnitude of the ground energy of a spin field to change by less than one percent per neighbour? **No.** A closed seven-site example gives between 4.7 and 4.8 percent. A weaker statement holds for every triangulation in this class and explains one source of stability.

## 1. The operator being tested

Take a finite simplicial triangulation of a closed three-manifold with spherical vertex links. Denote vertex degree by $d_i$, incident tetrahedron count by $c_i=2d_i-4$, and tetrahedra meeting the edge $ij$ by $q_{ij}$. These identities follow by counting faces and edges of the triangulated link sphere. Each tetrahedron at $i$ contributes to three incident edges. Hence

$$P_{ij}=q_{ij}/(3c_i),\qquad A_{ij}=\sqrt{P_{ij}P_{ji}},\qquad \sum_j P_{ij}=1.$$

The real symmetric $A$ is similar to the stochastic matrix $P$ and has norm one. Let $X,Y,Z$ be the Pauli matrices. At each site use two two-level systems. Choose a unit direction $n_{ij}$ and a spin transport $U_{ij}$ from $i$ to $j$ for each oriented edge representative. With positive Wilson weight $w$ choose units so that

$$
H_{ii}=w Z\otimes I,\qquad
H_{ij}=A_{ij}\big[-wZ\otimes U_{ij}^\dagger
-iX\otimes(n_{ij}\cdot\sigma)U_{ij}^\dagger\big],\qquad
H_{ji}=H_{ij}^\dagger .
$$

This is a specified spin and weighting convention. Multiplying the whole matrix by a common positive scale does not affect relative slopes. The positive magnitude at $i$ is $`m_i=\tfrac14\mathrm{tr}(|H|_{ii})`$. The signed contribution is $-m_i$. The additional spin directions and transports are input.

## 2. What holds without choosing the frames

Let $`\eta_i=(P^2)_{ii}`$. Then

$$
w\le m_i\le \sqrt{w^2+(1+w^2)\eta_i},\qquad
\eta_i\le\max_{j\sim i}\frac{d_j-1}{6(d_j-2)}\le\tfrac14 .
$$

For the lower bound use $|H|\ge\pm H$ on each of the two $Z$ sectors. For the upper bound apply scalar Cauchy–Schwarz to the normalized spectral measure at $i$. The trace of the mixed term in $H_{ij}H_{ji}$ vanishes by $\mathrm{tr}(ZX)=0$. Thus the local second moment is **exactly** $w^2+(1+w^2)\eta_i$. Finally the edge link is a cycle on at most $d_j-1$ neighbours of $j$, and $d_j\ge4$. Average $P_{ji}$ with weights $P_{ij}$.

The leading on-site strength is constant. The probability that a two-step walk comes back is already a correction. It need not be fixed by the local degree.

Write $\bar d,\sigma_d$ for the mean and population standard deviation over vertices, and $u=\sqrt{1+(1+w^{-2})\max_i\eta_i}$. If $\sigma_d>0$, the least-squares slope $b$ of $m_i$ against $d_i$ obeys

```math
\frac{|b|}{\bar m}\le\frac{u-1}{2\sqrt u\,\sigma_d}.
```

Indeed $(m_i-w)(uw-m_i)\ge0$ gives $\mathrm{Var}(m)\le(uw-\bar m)(\bar m-w)$. Divide by $\bar m^2$, maximize over the interval and apply Cauchy–Schwarz to the covariance. For subtraction proportional to tetrahedron count, the signed slope becomes $\bar m/(\bar d-2)-b$. Whenever the displayed upper bound is below $1/(\bar d-2)$ the sign of this contribution is positive for **every** choice of the edge frames. This is sufficient and does not fix the sign of the total of several fields.

For tighter estimates set $h=2w+1$. The norm of each off-diagonal block is at most $(w+1)A_{ij}$, so $`\|H\|\le h`$. A polynomial in closed walks of length at most $2r$ approximates $|H|$ with operator error at most $2h/[\pi(2r+1)]$. Use

$$
h\left[\frac2\pi I+\frac4\pi\sum_{k=1}^r\frac{(-1)^{k+1}}{4k^2-1}T_{2k}(H/h)\right].
$$

The coefficients follow by integrating $|\cos t|\cos(2kt)$ on $[0,\pi]$. The absolute tail telescopes and $`\|T_k(H/h)\|\le1`$. The error in the fitted slope is at most the same error divided by $\sigma_d$. [Numerical examples](../../../papers/relay-2026-12-29/Draft-R361/wilson.py) use independent unitary edge transports to test the inequalities.

## 3. A counterexample with compatible spin directions

Use the join of a three-cycle and a four-cycle as in [Response](Response.md). There are twelve tetrahedra. Each vertex on the first cycle has degree six and each on the second degree five. Set $w=1/2$. In each vertex link put the two neighbours on its own cycle at the poles, with the successor at the north pole. Put the other cycle on a regular equator. For a cycle of length $l$ use azimuth $2\pi j/l$ at index $j$, starting at zero. The links are bipyramids with nondegenerate triangular faces.

For a forward same-cycle edge set $n=+\hat z$ and $U=I$, changing the lift to $-I$ on the wrap. For an edge from index $i$ of the first cycle to index $j$ of the second take $n$ to be the equatorial unit vector at azimuth $2\pi j/4$. Put $D_l(k)=\mathrm{diag}(e^{-i\pi k/l},e^{i\pi k/l})$ and

```math
U_{ij}=D_3(i)\,[-i(Y+Z)/\sqrt2]\,D_4(j)^\dagger .
```

In local radial, tangential and polar axes this rotation sends the radial axis to minus the opposite radial axis, the tangent to the pole and the pole to the tangent. It therefore aligns the projected ring directions. Around a triangle with a same-cycle edge of length-index $l$, half the lift trace is $\cos(\pi/l)>0$, including the seam. The same-cycle entry of $A$ is $1/6$ and the cross entry is $\sqrt3/9$. This fixes all 28 rows.

The [integer certificate](../../../papers/relay-2026-12-29/Draft-R361/join.py) gives class means within $0.0001$ of $0.708749$ and $0.676055$, with the precise enclosures below. The two degrees differ by one, so the relative slope is

$$
\frac{7(m_6-m_5)}{3m_6+4m_5}\ \in (0.047,0.048).
$$

The counterexample is about universality. It does not invalidate a low empirical slope in a restricted ensemble of large periodic networks.

## 4. Error accounting

The script constructs a Hermitian matrix $H_0$ on a grid of spacing $\epsilon=10^{-16}$. Each initial phase, matrix entry of the middle lift or scalar weight has error below $2\epsilon$ by integer square roots. A rounded complex multiplication adds less than $2\epsilon$ and division by two less than $2\epsilon$. Each two-by-two product used here has at most one nonzero term per entry, since the rotations are diagonal or the direction matrix is off-diagonal with a single phase per row. For factors of exact modulus at most one with errors $a,b$ the product error is at most $a+b+ab+2\epsilon$. Each entry uses fewer than sixteen leaf factors and fewer than sixteen such operations, including repeated leaves. Even $10^{-12}$ per complex entry is conservative. Thus $`\|H_0-H\|_F\le28\cdot10^{-12}`$.

A numerical eigensolver only proposes a factor $B$. Round it to grid integers and form $C=BB^\dagger$ exactly. The script checks $`\|C^2-H_0^2\|_F<10^{-10}`$ by integer arithmetic. Since $`\|H\|\le2`$, this gives $`\|C^2-H^2\|_F<3\cdot10^{-10}`$. For positive matrices $C,F$ in dimension 28,

```math
\|C-F\|_F^2\le\sqrt{28}\,\|C^2-F^2\|_F.
```

Expand in the two eigenbases with weights given by squared overlaps, use $(c-f)^2\le|c^2-f^2|$ for nonnegative scalars, and apply Cauchy–Schwarz. Hence every class mean differs from the one for $C$ by less than $10^{-4}$ using $F=|H|$. The computed means for $C$ lie in $(0.708748,0.708749)$ and $(0.676055,0.676056)$. The last two integer comparisons enlarge each interval by $0.0001$ before bounding the ratio.
