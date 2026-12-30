# When every invertible pair has a visible relative sign

**Daniel John Murray · Bounded Observer R428 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Signs](Signs.md) · [Exact calculation](girth.py) · [Output](girth.txt)

On a line of three spins the first five derivatives of every one-spin response miss the relative sign of the two interactions. At order six, a signal from the first spin to the third contains a matrix that changes sign. This matrix is invertible whenever both couplings are invertible. The result extends to every graph without triangles or four-cycles, including all forests.

## 1. Scope and conclusion

Use the closed qubit model of [Signs](Signs.md). All sites and signed axes are identified, the trace $\tau$ is normalized, time is calibrated and the generator is static,

```math
H=cI+\sum_i h_i\cdot\sigma_i+
\sum_{i<j}\sum_{a,b=1}^3 J^{ij}_{ab}\sigma_i^a\sigma_j^b,
\qquad J^{ji}=(J^{ij})^\top .
```

The graph consists of the nonzero pair matrices. All fields and pair matrices are real. Write $\mathcal L(X)=i[H,X]$ and

```math
M^{ij}_{ab}(t)=\tau(\sigma_j^b e^{itH}\sigma_i^a e^{-itH}),
\qquad D_k^{ij}=\frac{d^k}{dt^k}M^{ij}(0).
```

Rows are input axes at $i$ and columns are output axes at $j$. These are derivatives, with no division by $k!$. Write $D_k$ for the full table.

**Theorem.** Suppose the graph has girth at least five, meaning no cycle of length three or four. Assume every nonzero pair matrix is invertible. Then the derivatives through order six determine the generator among all such two-body qubit models on these sites up to the scalar and one common pair sign per interacting connected component. There is no further exceptional set for this graph class. Arbitrary one-site fields are allowed.

Indeed the first derivatives give the fields. For $i\ne j$ the second derivative is $8\mathrm{cof}(J^{ij})$, with signed minors in the original positions. Invertibility therefore gives each edge up to sign. The diagonal sum $`-\sum_a(D_2^{ii})_{aa}/8=|h_i|^2+\sum_{j\ne i}\|J^{ij}\|_F^2`$ excludes additional edges of a rival, as proved in [Signs, Section 2](Signs.md). The graph and its girth can thus be checked from the data under the model. The work here is to recover each adjacent pair of signs without any genericity clause.

## 2. Which terms can depend on signs?

Expand each derivative into sequences of individual Pauli commutators. The support of a Pauli string consists of its nonidentity sites. A nonzero bracket with a field preserves the support. A nonzero bracket with an edge term changes the support size by exactly one. It adds the missing endpoint if only one endpoint was present. If both were present, the Pauli axes agree at one and differ at the other, removing the site where they agree. This follows from anticommutation at exactly one endpoint.

A surviving sequence begins and ends with a singleton. The number of edge steps is even, and at order six or less there are at most three additions. Thus the **union** of the visited sites contains at most four vertices. The graph of used edges on these vertices is connected whenever an edge is used, since a new site can enter only through a present one. By the girth condition this graph is a tree, even if the full graph contains longer cycles.

Every used edge occurs at least twice. Deleting it in the used tree divides the sites into two sides. Before the first use only the input side can be occupied. That use leaves a nonidentity factor on both sides. Subsequent nonzero commutators internal to a side cannot turn its nonidentity string into a scalar, since a commutator has zero trace on that side. Returning to a singleton therefore requires another use across the cut.

A term changes under an individual sign reversal only if some edge has odd multiplicity. There must then be at least two such edges, and each occurs at least three times. Through order five **all** edge signs are invisible. At order six the only sign-sensitive terms consist of two adjacent edges, each used three times, with no field insertions.

This also specifies the complete sign dependence, including on-site responses. Fix representatives of the inferred edge matrices and denote the corresponding individual Hamiltonian terms by $H_e$. For adjacent edges form the table

$$
P_{ef}=\tfrac12\big[D_6(H_e+H_f)-D_6(H_e-H_f)\big]
$$

using just those terms on their three sites, embedded by zero on all other input or output indices. For actual signs $`s_e\in\{-1,1\}`$,

```math
D_6(s)=D_{\rm even}+\sum_{\{e,f\}\ {\rm adjacent}}s_e s_f P_{ef},
\qquad
D_{\rm even}=D_6(\mathbf{+})-\sum_{\{e,f\}\ {\rm adjacent}}P_{ef}.
```

Here $D_6(\mathbf{+})$ includes the measured fields. The difference defining $P_{ef}$ keeps exactly the terms with three uses of each edge by the count above.

Now take an oriented path $1,2,3$ of two edges. There is no direct link from 1 to 3 and no other two-edge path between them. Thus **only this pair** contributes to the sign-sensitive part of $D_6^{13}$. The next calculation shows why it cannot cancel internally for invertible couplings.

## 3. The endpoint coefficient

Put $J=J^{12}$ and $K=J^{23}$. Use the columns $u_i=Je_i$ and $v_i=K^\top e_i$, where $e_i$ are the three coordinate unit vectors. Define $`u_i^\#=u_{i+1}\times u_{i+2}`$ cyclically and likewise $`v_i^\#`$. Let $A(a),B(a),C(a)$ denote $a\cdot\sigma$ at sites 1, 2 and 3 respectively. Write the two interaction terms as

$$
E=\sum_i A(u_i) B(e_i),\qquad F=\sum_i B(e_i) C(v_i).
$$

Use $\mathcal E=i[E,\cdot]$ and $\mathcal F=i[F,\cdot]$. In this section only, $\mathcal L=\mathcal E+\mathcal F$. Skew-adjointness in the trace inner product gives

$$
a^\top D_6^{13} c=-\langle\mathcal L^3 A(a),\mathcal L^3 C(c)\rangle.
$$

Each nonzero three-step term ends on a pair of sites. The following are all possibilities. Operators compose from right to left. Each row pairs terms whose edge counts add to three of each kind. When multiple rows have the same counts, include their cross pairings too.

| Start at 1 | Possible supports | Start at 3 | Possible supports |
|---|---|---|---|
| $\mathcal E^3$ | 12 | $\mathcal F^3$ | 23 |
| $\mathcal F\mathcal E^2$ | 23 | $\mathcal E\mathcal F^2$ | 12 |
| $\mathcal E\mathcal F\mathcal E$ | 23, 13 | $\mathcal F\mathcal E\mathcal F$ | 12, 13 |
| $\mathcal F^2\mathcal E$ | 12, 13 | $\mathcal E^2\mathcal F$ | 23, 13 |

For example $\mathcal E^2 A(a)$ can leave a singleton on 1 or 2. A further $\mathcal F$ annihilates the first and produces support 23 from the second. In contrast $\mathcal F\mathcal E A(a)$ has support 123, and the final step removes one of its two active endpoints. Distinct supports are orthogonal. Only the common support 13 in the last two rows remains in the sign-sensitive inner product.

Write $\Pi$ for projection onto that support. Identify $A(x)C(y)$ there with $x\otimes y$, using the ordinary Euclidean inner product on the Pauli coefficients. By $i[\sigma(x),\sigma(y)]=-2\sigma(x\times y)$,

$$
\mathcal F\mathcal E A(a)
=4\sum_{i,j,k}\epsilon_{jik} A(u_i\times a) B(e_k) C(v_j).
$$

To remove site 2 the next edge must use its same axis $k$. Hence

```math
\begin{aligned}
\Pi\mathcal E\mathcal F\mathcal E A(a)
 &=-8\sum_{i,j,k}\epsilon_{jik}\big[u_k\times(u_i\times a)\big]\otimes v_j
 =8\sum_j (u_j^\#\times a)\otimes v_j,\\
\Pi\mathcal F^2\mathcal E A(a)
 &=-8\sum_{i,j,k}\epsilon_{jik}(u_i\times a)\otimes(v_k\times v_j)
 =-16\sum_i (u_i\times a)\otimes v_i^\#.
\end{aligned}
```

In the first line the part proportional to $a(u_k\cdot u_i)$ vanishes under the alternating sum, leaving $`a\times u_j^\#`$ inside the sum with coefficient $-8$. In the second line the two orders of the complementary axes give the same cross product with sign included. Reflecting the path gives

```math
\begin{aligned}
\Pi\mathcal F\mathcal E\mathcal F C(c)&=8\sum_i u_i\otimes(v_i^\#\times c),\\
\Pi\mathcal E^2\mathcal F C(c)&=-16\sum_i u_i^\#\otimes(v_i\times c).
\end{aligned}
```

The two surviving pairings contribute the same matrix with factors $-64$ and $-256$ respectively, after exchanging the summed indices in the second. Thus the odd endpoint coefficient is

```math
P_{ef}^{13}=-320\sum_{i,j}(u_j\times u_i^\#)(v_i\times v_j^\#)^\top.
```

## 4. Why the coefficient stays invertible

Set $G=J^\top J$, $R=KK^\top$ and

$$
S(G,R)=\mathrm{cof}(G+R)-\mathrm{cof}(G)-\mathrm{cof}(R).
$$

Then

```math
\boxed{\displaystyle P_{ef}^{13}=320\,J S(G,R) K.}
```

Indeed $`u_j\times u_i^\#=\sum_{a,b}\epsilon_{iab}u_a G_{bj}`$ and $`v_i\times v_j^\#=\sum_{d,k}\epsilon_{jdk}v_d R_{ki}`$ by the vector triple product. Using $\epsilon_{iab}=\epsilon_{abi}$ and $\epsilon_{jdk}=-\epsilon_{djk}$ leaves the coefficient

```math
S(G,R)_{ad}=\sum_{b,i,j,k}\epsilon_{abi}\epsilon_{djk}G_{bj}R_{ik}
```

between $J$ and $K$. This is precisely the mixed term in the signed-minor expansion. The polynomial identity includes singular matrices.

For invertible edges let $\alpha,\beta$ be the smallest singular values of $J,K$ respectively. For any unit vector $n$, $n^\top\mathrm{cof}(G)n$ is the determinant of the compression of $G$ to $n^\perp$, by taking $n$ as the last axis of an orthonormal frame. Diagonalize that two-dimensional compression with entries $g_1,g_2$ and write $r_{11},r_{22}$ for the diagonal entries of the compressed $R$ in the same frame. Expanding the three determinants gives

$$
n^\top S(G,R)n=g_1 r_{22}+g_2 r_{11}\ge2\alpha^2\beta^2.
$$

Therefore $S(G,R)$ is positive definite, and

$$
\sigma_{\min}(P_{ef}^{13})\ge640(\alpha\beta)^3 .
$$

The two candidate endpoint derivatives differ by $2P_{ef}^{13}$. The bound is attained for $J=K=I$, for which the two path-only derivatives are $-4480I$ and $-5760I$. The margin refers to sixth derivatives with the other coefficients known. It gives no fixed precision guarantee when the edges can approach singularity or the lower derivatives are estimated with error.

## 5. Read the signs without enumerating every assignment

Compute the sixth derivative once for the chosen representatives with all signs positive. For each oriented path of two edges, compare the measured endpoint block with that prediction. The difference is zero for equal relative signs and $-2P_{ef}^{13}$ for opposite signs. This identifies every adjacent sign product. Choose one edge per component as a reference and propagate these products along adjacent edges. Products inconsistent around a cycle reject the model. A component containing only one edge already has just its reference sign.

At any Taylor order, contributing terms use an even number of edge factors inside the input component. Thus a common reversal of all edges in that component leaves every derivative and, by analyticity, every lag unchanged. [Signs, Section 5](Signs.md) gives a joint readout that resolves this remaining ambiguity. If a component has at least two edges, the failure through order five above makes order six necessary for the stated single-site data in this graph class. Shorter cycles can change the counting argument. The generic theorem in [Signs](Signs.md) covers those graphs under its own qualifications.

The [integer replay](girth.py) computes six successive commutators directly. It compares the endpoint formula against 100 coupling pairs with fields, including singular examples. On a five-cycle it tests the complete sixth-order decomposition for all 32 edge-sign assignments, including the same-site blocks. The [output](girth.txt) is a check on synthetic instances. The proof covers continuous coefficients under the stated assumptions.
