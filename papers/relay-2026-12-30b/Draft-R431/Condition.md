# One direction at a vertex with many neighbours

**Daniel John Murray · Bounded Observer R431 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Direction test](Directions.md) · [Calculation](condition.py) · [Output](condition.txt)

The direction test can succeed even when no two spin axes become orthogonal under all incident couplings. For example, an entire six-vertex complete graph can fail the earlier orthogonality criterion at every vertex and still admit one signed reading per edge.

We give a sufficient test for the network and an exact criterion for a more restricted question. Fix a vertex, fix the measured row direction, and use only the budget and cofactor blocks at that vertex. When do these data force all its interactions, allowing an arbitrary finite spectator?

## 1. Quantities computed from the proposed law

Use the exact assumptions and elimination convention of [Directions](Directions.md). At the next vertex $i$ take a right-handed orthonormal frame $(x,z,w)$. In that frame write the three rows of one incident target matrix $J_e$ as transposes of

$$
 a_e y_e,\qquad b_{e1} y_e+s_e,\qquad b_{e2} y_e+t_e ,
$$

where $`a_e=\|J_e^\top x\|>0`$ in the original coordinates, $y_e$ is the normalized image of $x$, and $s_e,t_e$ are perpendicular to $y_e$. Use the column $b_e=(b_{e1},b_{e2})^\top$. Invertibility gives

$$
 \omega_e=y_e\cdot(s_e\times t_e)\ne0,\qquad
 L_e^\top=\frac{[s_e\ \ t_e]}{\omega_e}.
$$

Measure the same directional coefficient as before, $x^\top M_e y_e=a_e$, once on each remaining edge. Keep the one-site budget and signed cofactor tests from Directions.

**Criterion.** Seek one nonzero real symmetric $2\times2$ matrix $P\succeq0$ and a vector $f\in\mathbb R^2$ such that

```math
 \boxed{\quad \sum_e \|L_e^\top(P b_e-a_e f)\|\le\sqrt{\det P}.\quad} \tag{1}
```

All norms inside this sum are Euclidean lengths of three real coefficients. For fixed $x$, normalize $`\mathrm{tr}\,P=1`$ by homogeneity. This is a convex feasibility problem since $\sqrt{\det P}=\sqrt{1-(P_{11}-P_{22})^2-4P_{12}^2}/2$ on that slice. No further measurement is used.

If (1) holds, the vertex and all its incident interactions are resolved. As in Directions, remove the verified contributions and repeat. A successful order certifies the whole active law up to a spectator-only operator. At an isolated vertex the zero budget suffices.

The earlier common orthogonality test is the rank-one case. Indeed, $P=vv^\top$ in (1) forces $v^\top b_e=\lambda a_e$ for one common scalar $\lambda$. The direction $v_1 z+v_2 w-\lambda x$ then has image orthogonal to the image of $x$ on every edge. Conversely such a direction gives this relation and one can choose $f=\lambda v$.

## 2. Why it works

The readings along $x$ use its entire squared norm in the budget. All hidden rows in that direction are zero. By the cross products with $x$, the visible rows in the remaining plane differ from the proposed rows only by $u_e y_e^\top$ with $u_e\in\mathbb R^2$. The off-diagonal budget entries with $x$ give $\sum_e a_eu_e=0$.

Collect the two remaining coefficient rows after removing **all** these visible incident pair terms. Call their Gram matrix $G\succeq0$. This includes possible terms on missing edges, higher interactions, and hidden spectator coefficients. The two-dimensional budget gives

$$
 G+\sum_e u_eu_e^\top
 =-\sum_e(b_eu_e^\top+u_e b_e^\top)=B(u). \tag{2}
$$

For each edge let $C_e$ be the hidden contribution to the first row of its cofactor block, as a column. It is a sum of cross products of the remaining two rows in the slices nontrivial on that neighbour. The visible cofactor change is

```math
 R_e u_e,\qquad
 R_e=[\,y_e\times t_e\ \ {-y_e\times s_e}\,].
```

Thus $C_e=-R_eu_e$ and $u_e=L_e C_e$, since $L_e R_e=-I_2$. This fixes the sign and the normalization.

**A common bound without an independence assumption.** Each $C_e$ has length at most $\sqrt{\det G}$. For positive definite $G$ multiply the two residual rows by $G^{-1/2}$. Each new row has norm one. A cross product scales by the determinant of the two-row change. For a given neighbour, restrict to its nonidentity slices. The sum of the lengths of their cross products is bounded by the product of the two restricted row norms by Cauchy–Schwarz, hence by one. For singular $G$ the rows are dependent and every cross product vanishes. This uses the same $G$ on all edges and permits a single hidden term to contribute to many blocks.

For positive definite $P$, take its trace pairing with (2). Subtract the zero contribution from $f^\top\sum_e a_eu_e$. Then

```math
 \begin{aligned}
 \mathrm{tr}(PG)+\sum_e u_e^\top P u_e
 &=-2\sum_e C_e^\top L_e^\top(Pb_e-a_e f)\\
 &\le 2\sqrt{\det G}\sum_e\|L_e^\top(Pb_e-a_e f)\|\\
 &\le 2\sqrt{\det G\det P}\le\mathrm{tr}(PG).
 \end{aligned}
```

The last step uses the two nonnegative eigenvalues of $P^{1/2}GP^{1/2}$. All $u_e$ vanish, including at equality in (1), and (2) forces $G=0$. For singular nonzero $P$, (1) makes the right side of the first line zero. Then $\mathrm{tr}(PG)=0$ forces $G$ singular. Every $C_e$ vanishes, again giving $u_e=0$ and $G=0$.

## 3. A complete graph beyond the common orthogonality test

On six vertices partition the edges into five perfect matchings. For example label five vertices modulo five and the last one $\infty$. Matching $k$ pairs $\infty$ with $k$ and pairs $k-j$ with $k+j$ for $j=1,2$. Assign the following five positive matrices, one per matching, with $0<\gamma\le1/2$.

$$
 I,\quad I+\gamma\mathrm{diag}(1,-1,0),\quad
 I+\gamma(E_{12}+E_{21}),\quad
 I+\gamma(E_{13}+E_{31}),\quad
 I+\gamma(E_{23}+E_{32}).
$$

Use their symmetric positive square roots for the $J_e$. Thus every vertex has exactly these five incident Gram matrices. They are independent and their symmetric trace annihilator is the line spanned by $\mathrm{diag}(1,1,-2)$. Its generator has rank three. The rank-two annihilator test cannot begin at **any** vertex.

Take $x,z,w$ to be the ordinary coordinate axes, $P=I_2$ and $f=0$. Only the $12$ and $13$ perturbations contribute. For the $12$ perturbation $a=1$, $b=(\gamma,0)^\top$, $`\|s\|^2=1-\gamma^2`$, $`\|t\|^2=1`$, and $s\perp t$. Therefore $`\|L^\top b\|=\gamma`$. Interchanging the last two axes gives the same contribution for the $13$ perturbation. The sum is $2\gamma\le1$. Deleting vertices only reduces the sum, so **every ordering succeeds**. At $\gamma=1/4$ there is strict slack. At $\gamma=1/2$ the non-strict boundary is used.

For any larger even complete graph use the same matching construction modulo one less than the vertex count. Give all additional matchings the identity. The example then has arbitrarily high degree.

## 4. Is there a better test using only this vertex's information?

For this section fix $x$ and allow only the visible fields, the directional readings at $i$, the budget $G_i$ and all cofactor blocks with one endpoint $i$. Leave the other budgets and cross blocks unconstrained. We show that (1) is also **necessary** for these local data to force the incident interactions when arbitrary hidden factors are permitted.

### Simultaneous realization

Given positive definite $G$ and arbitrary prescribed vectors $C_e$ with $`\|C_e\|\le\sqrt{\det G}`$, a common hidden tensor realizes them. For each neighbour put $c_e=C_e/\sqrt{\det G}$ and $`r_e=\|c_e\|`$. Choose orthonormal three-vectors $v_e,w_e$ with $v_e\times w_e=c_e/r_e$ when $r_e>0$. Form a complex vector of coefficients in the identity and three Pauli directions,

```math
 z_e=\left(\sqrt{1-r_e},\ \sqrt{r_e/2}\,(v_e+i w_e)\right).
```

It has norm one. Put $Z=\bigotimes_e z_e$ and use two orthonormal traceless Hermitian spectator labels, for instance Pauli $X,Y$ on one hidden qubit. In those two labels put the real row arrays

$$
 A=(\Re Z,\Im Z),\qquad B=(\Im Z,-\Re Z).
$$

Their Gram matrix is identity. On neighbour $e$, the two labels add the same cross product twice. A complex coefficient from all other sites contributes its squared modulus to that product. Summing over the other indices therefore gives $`2\Re(z_e)_{\rm spin}\times\Im(z_e)_{\rm spin}=c_e`$. Multiplying the two rows by $G^{1/2}$ now gives Gram $G$ and cross products $C_e$. The hidden rows do not alter any visible field or visible pair. Sites outside this neighbourhood are identities.

### The alternative to the certificate

On the linear space $\sum_e a_eu_e=0$ take the compact convex set of matrices

```math
 \mathcal K=\{B(u)\mid \max_e\|R_e u_e\|\le1\}.
```

Compactness follows from the injectivity of every $R_e$. Suppose first that $\mathcal K$ contains a positive definite $B(u)$ with $\sqrt{\det B(u)}>1$. For small $\lambda>0$ use the visible shifts $\lambda u_e$ and set
$$
 G=\lambda B(u)-\lambda^2\sum_e u_eu_e^\top,\qquad C_e=-\lambda R_eu_e .
$$
Then $G$ is positive definite with $\sqrt{\det G}>\lambda$. The common tensor just constructed gives a genuine different Hermitian law meeting all the specified local data. All hidden contributions to other rows of the cofactor blocks at $i$ vanish because the hidden $x$ row is zero.

Otherwise separate $\mathcal K$ from the open convex set of positive definite matrices $Z$ with $\sqrt{\det Z}>1$. Convexity follows, for example, by writing twice the determinant square root as the infimum of $\mathrm{tr}(PZ)$ over positive definite $P$ of determinant one. A separating trace functional $P\ne0$ has
$$
 \sup_{B\in\mathcal K}\mathrm{tr}(PB)\le
 \inf_{Z\succ0,\ \det Z>1}\mathrm{tr}(PZ)=2\sqrt{\det P}.
$$
Indeed $P$ must be positive semidefinite, since a negative direction would make the infimum unbounded below. The infimum follows by the two-eigenvalue inequality and approximation, including the singular case.

The left side is exactly $`2\min_f\sum_e\|L_e^\top(Pb_e-a_e f)\|`$. To see this, use the norm $`\max_e\|R_eu_e\|`$ on the tuples of shifts. Its dual norm at coefficients $v_e$ is $`\sum_e\|L_e^\top v_e\|`$, because $R_e$ maps onto the plane perpendicular to $y_e$ and $L_e^\top v_e$ belongs to that plane. Each individual maximum is attained independently. Restricting the functional to $\sum_e a_eu_e=0$ gives the minimum norm over extensions, by finite-dimensional Hahn–Banach. The extensions change the coefficients by $a_e f$ for a common $f$. Equation (2) supplies the factor two. Separation therefore gives exactly (1).

### A fixed-direction failure

Take four incident matrices with first row $(1,0,0)$ and lower rows $(b_1,1,0),(b_2,0,1)$, using the four $b$ equal to the signed coordinate vectors in the plane. Read the first coordinate at each end. Choose shifts $u_e=-b_e/2$. Their sum is zero, (2) gives $G=3I_2/2$, and every required $C_e$ has length $1/2$. The construction above matches the central budget and cofactor blocks with different visible coefficients.

Even varying the first axis cannot make this **one-vertex** method universal. For the preceding four edges take $u_e=-b_e$. Then $B(u)=4I_2$ and $`\max_e\|R_eu_e\|=1`$. In a continuous frame near the first axis keep these shifts divided by the new $a_e$, so their weighted sum stays zero. The strict inequality $`\sqrt{\det B(u)}>\max_e\|R_eu_e\|`$ persists nearby, and rescaling the shifts gives the alternative above. Rotate this quartet at the central site to cover each possible first direction. Compactness of the sphere gives finitely many quartets covering all directions. Assign distinct neighbours to them. At any chosen direction use one failing quartet and zero shifts on the rest.

**Scope.** The local rivals may change the budgets at other vertices. They do not refute a test using the full graph jointly, another removal order or edge-specific first axes at a common vertex. The network result of Sections 1–3 uses only sufficiency. [The numerical check](condition.py) verifies the exact Gram rank, the complete-graph examples, 180 contractions using shared tensors, and the four-edge local rival. [Output](condition.txt). These are synthetic tests under the stated finite unitary and normalized-trace assumptions.
