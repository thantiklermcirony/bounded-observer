# How much of an interaction can the errors hide?

**Daniel John Murray · Bounded Observer R431 · 30 December 2026 · Written proof for review**

[Guide](README.md) · [Direction test](Directions.md) · [Numerical checks](stability.py) · [Transcript](stability.txt)

For a fixed network in the direction test, errors of order $\epsilon$ in the supplied derivatives allow at most order $\epsilon$ error in each proposed visible pair matrix. The rest of the active generator can have error of order $\sqrt\epsilon$. A four-site path attains the square root even in a later one-site observation.

The constants below are explicit and independent of the unobserved dimension. They can grow rapidly with the elimination order. The exponent stays the same through every step. A useful special case avoids propagation altogether.

## 1. What is bounded

Use the static Hamiltonians, calibrated Pauli axes and faithful normalized trace of the [direction test](Directions.md). Operator coefficients have norm $`\|A\|_2^2=\tau(A^\dagger A)`$. Real coupling matrices use Frobenius norm $`\|\cdot\|_F`$ or operator norm $`\|\cdot\|_{\rm op}`$. All the error inputs below are upper bounds on discrepancies **from the target**, including uncertainty in the readings.

Let $\hat h_i$ be the actual visible one-site fields and subtract them from the actual generator to obtain $V$. Start with nonnegative bounds

```math
 \|\hat h_i-h_i\|\le r_i,\qquad
 G_i(V)\preceq\sum_{j\sim i}J^{ij}(J^{ij})^\top + b_i I,
 \qquad \|C_e-\mathrm{cof}\,J_e\|_F\le\omega_e .
```

Here $G_i$ is the Gram matrix of the three coefficient rows at $i$, and $C_e$ is the cross-site second derivative divided by eight. Only target edges need a cross bound. For an edge $e=ij$ oriented out of the next vertex $i$, set

```math
 J=J_e,\quad m_e=J^\top x,\quad n_e=J^\top z,\quad
 y_e=m_e/\|m_e\|,\qquad
 a_e\ \ge\ \|m_e\|\left|x^\top M_{ij}y_e-\|m_e\|\right|.
```

Use the unit directions $x,z$ from that step. The primary case has $m_e\perp n_e$ for every such edge. $M_{ij}$ is the actual visible pair, multiplying identity on all other factors. Only the displayed projection is required.

These inputs can be obtained directly from derivative error bounds. A within-site first derivative difference has operator norm $`2\|\hat h_i-h_i\|`$. If the raw diagonal second derivative block differs by at most $d_i$ in operator norm, one can take

```math
 b_i=3d_i/8+(2\|h_i\|+r_i)r_i.
```

Indeed the inverse map on a raw block $D$ is $D/4-\mathrm{tr}(D)I/8$. If the symmetric block difference has eigenvalues $\lambda_1,\lambda_2,\lambda_3$, its image has eigenvalues $(\lambda_i-\lambda_j-\lambda_k)/8$ for distinct $i,j,k$. Subtracting the actual field outer product costs at most the second term. A joint derivative discrepancy of at most $q_e$ gives $`a_e=\|m_e\|q_e/2`$.

## 2. Account for the residual at a vertex

In the calculation, subtract only the **actual visible pair terms** assigned to earlier steps. Their coefficients need never be known exactly to run the bounds. Keep all other terms, including those touching earlier vertices. No remaining edge loses a cross-site contribution since a removed pair cannot contain both of its endpoints. At a later site each removed incident pair subtracts its own Gram matrix by trace orthogonality. We update $b_i$ below so the budget inequality continues to hold with the remaining neighbours.

Fix the current vertex $i$, abbreviate $b=b_i$ and sum over its remaining edges. From the current array of coefficients at $i$ subtract the proposed incident terms on those edges. Call the resulting three-row array $D$, its squared norm $T^2$ and the lengths of the rows in directions $x,z$ respectively $X,Z$. Write $D_{e,\nu}$ for the $3\times3$ slices of this residual with the other endpoint of $e$ also active, using an orthonormal Hermitian basis on the rest with identity first. Thus $D_{e,0}=M_{ij}-J_e$. For each edge separately these slices are a projection of $D$. Slices from different edges may overlap.

Expanding the budget for every unit $p$ gives

```math
 \|D^\top p\|^2+2\sum_e (J_e^\top p)\cdot (D_{e,0}^\top p)\le b .
 \tag{1}
```

Here $D^\top p$ denotes the whole coefficient row. At $p=x$ the signed measurements give

```math
 X\le X_*=\sqrt{b+2\sum_e a_e}.
```

For one edge suppress the index and put $d_{p,\nu}=D_{e,\nu}^\top p$. The measured cross product differs from $m\times n$ by at most $\omega_e$, so

```math
 \left\|m\times d_{z,0}+d_{x,0}\times n+
         \sum_\nu d_{x,\nu}\times d_{z,\nu}\right\|\le\omega_e .
```

The sum is bounded by $XZ$ using Cauchy–Schwarz separately for this edge. Take the dot product with $m\times n$. Orthogonality converts the two linear terms into $`\|m\|^2 n\cdot d_{z,0}+\|n\|^2m\cdot d_{x,0}`$. Hence for $`\rho_e=\|n\|/\|m\|`$,
$$
 |n\cdot d_{z,0}|\le \rho_e(\omega_e+XZ)+\rho_e^2a_e.
$$
The factor $XZ$ matters. It lets the same unknown $Z$ appear on both sides of the quadratic bound.

Define $R(u,v)=v+\sqrt{v^2+u}$, the nonnegative upper root for $w^2\le u+2vw$ with $u,v\ge0$. Apply (1) with $p=z$ to obtain

```math
 Z\le Z_*=
 R\left(b+2\sum_e(\rho_e\omega_e+\rho_e^2a_e),\
               X_*\sum_e\rho_e\right).
```

This also covers the two-reading extension in [Section 5](Directions.md#5-a-bound-for-any-graph). For any edge with a second signed reading giving $`|n\cdot d_{z,0}|\le a'_e`$, replace its contribution in the first sum by $`a'_e`$ and omit it from the second sum.

Let $U$ be the norm of $D$ projected onto the row plane spanned by $x,z$. The lower eigenvalue of $xx^\top+zz^\top$ on this plane gives

```math
 U\le U_*=\sqrt{(X_*^2+Z_*^2)/(1-|x\cdot z|)}.
```

The directions are independent. For an orthogonal image pair one even has $`1-|x\cdot z|\ge(\sigma_{\min}(J)/\|J\|_{\rm op})^2`$ by applying $J^\top$ to $x\pm z$.

## 3. The third row costs no further square root

Choose orthonormal row coordinates with the first two axes in the plane. For a slice with rows $p,q,r$ the squared Frobenius norm of its cofactor is the sum of the three squared cross-product lengths. This is at most

```math
 (\|p\|^2+\|q\|^2)(\|p\|^2+\|q\|^2+\|r\|^2).
```

Cauchy–Schwarz over the slices of any one edge therefore gives

```math
 \left\|\sum_\nu\mathrm{cof}(D_{e,\nu})\right\|_F\le UT .
```

All terms quadratic in the residual contain at least one controlled row.

Expanding the measured cofactor at the proposed invertible $J$ gives exactly

```math
 C_e-\mathrm{cof}\,J=
 (\mathrm{cof}\,J)\,\mathcal L(J^{-1}D_{e,0})
     +\sum_\nu \mathrm{cof}(D_{e,\nu}),
 \qquad \mathcal L(B)=\mathrm{tr}(B)I-B^\top .
```

This follows from multiplicativity of cofactors and the degree-two expansion at identity. The inverse $\mathcal L^{-1}(A)=\mathrm{tr}(A)I/2-A^\top$ has Frobenius operator norm one, by splitting off the scalar direction. Set

```math
 c_e=\|J_e\|_{\rm op}\|(\mathrm{cof}\,J_e)^{-1}\|_{\rm op},
 \qquad k_e=\|J_e\|_F c_e .
```

It follows that $`\|D_{e,0}\|_F\le c_e(\omega_e+U_* T)`$. Summing (1) over an orthonormal frame bounds $T^2$ by $`3b+2\sum_e\|J_e\|_F\|D_{e,0}\|_F`$. Thus the entire step can be evaluated from the input errors,

```math
 T\le T_i^*=R\left(3b+2\sum_e k_e\omega_e,\ U_*\sum_e k_e\right),
 \qquad
 \|M_{ij}-J_e\|_F\le E_e^*=c_e(\omega_e+U_* T_i^*).
```

At a vertex with no remaining edges use $`T_i^*=\sqrt{3b}`$.

For each remaining neighbour $j$ update

```math
 b_j\ \longleftarrow\ b_j+2\|J_e\|_{\rm op}E_e^* .
```

Indeed $J_e^\top J_e-M_{ij}^\top M_{ij}$ is bounded above by that increment times identity. The quadratic term in the difference is negative semidefinite. This proves the induction for the budget with the visible term removed.

## 4. Combined guarantee and conditioning

Take $L$ to be the spectator-only part of $H$, including the scalar. Every other residual coefficient after field subtraction is counted at least at the first step meeting its active support. Multiple counting gives an upper bound. Therefore

```math
 \|H-H_0\otimes I-I\otimes L\|_2
 \le B=\sqrt{\sum_i r_i^2+\sum_i (T_i^*)^2}.
```

For a fixed proposed graph, order, matrices and directions, input bounds $r_i,b_i,a_e,\omega_e=O(\epsilon)$ give $`X_*,Z_*,U_*,T_i^*=O(\sqrt\epsilon)`$ and $`E_e^*=O(\epsilon)`$ at every step. The increments of the later budgets are linear in $\epsilon$. The argument uses no upper bound on the number of hidden levels.

For any two active contractions $A,B'$ the error of $\tau(B'e^{itH}Ae^{-itH})$ relative to the target is at most $\min(2,2|t|B)$. Duhamel's identity first bounds the normalized Hilbert–Schmidt distance of the two propagators by $|t|B$. Insert this difference on either side of $A$ and use trace Cauchy–Schwarz. The spectator-only part cancels in the reference response. This estimate concerns normalized trace records. A rare hidden state can have a much larger discrepancy.

**When all edges share suitable axes.** Suppose unit $x_i$ at every site obey
$$
 J^{ij}x_j=s_e x_i,\qquad (J^{ij})^\top x_i=s_e x_j,\qquad s_e\ne0 .
$$
The same signed projection works from both ends. At each site take two orthonormal directions perpendicular to $x_i$. Both have orthogonal images to that of $x_i$ on every incident edge. Apply Section 2 twice with the original budgets and **all** incident edges. The full local residual is bounded by

```math
 (T_i^*)^2=X_*^2+Z_{1,*}^2+Z_{2,*}^2 .
```

No elimination is needed. The bound on $B$ still holds. A visible edge bound follows from Section 3 with $`U_* T_i^*`$ replaced by $`(T_i^*)^2`$. This applies to isotropic couplings on any graph, with a common axis.

The [numerical illustration](stability.txt) also shows the cost of the general sweep. On the five-vertex complete graph with nonorthogonal directions the conservative bound exceeds the true synthetic error by over eight orders of magnitude. It checks the exponent and the inequalities. Such a large bound gives no useful prediction at the illustrated precision.

## 5. A path reaches the square root

Use four qubits, no fields, and
$$
 H_0=\sum_{i=1}^3(X_iX_{i+1}+Y_iY_{i+1}+Z_iZ_{i+1}),
 \qquad K=X_1Z_2Z_3X_4,\qquad H_\eta=H_0+\eta K.
$$
All singleton and pair first derivatives in the test are unchanged. In the second derivatives the four-body term has zero mixed contribution with any two-body term by Pauli orthogonality. Its pair slices have rank one. The only changes are $-4\eta^2$ on the singleton diagonal entries for axes anticommuting with $K$. Thus the two signs of $\eta$ give identical test data, and the normalized error of the generator is exactly $|\eta|$.

This ambiguity affects a later singleton record as well. Put $Q=Z_1$, $A(P)=i[H_0,P]$ and $D(P)=i[K,P]$. The fourth time derivative at zero of the self-return equals $`\|(A+\eta D)^2Q\|_2^2`$. Its linear coefficient in $\eta$ is
$$
 2\langle A^2 Q,(AD+DA)Q\rangle=32 .
$$
Indeed $A^2Q$ has no site four factor and its $Y_1 Z_2 Y_3$ coefficient is $4$, from the first $XX$ and second $YY$ terms. Every term of $DAQ$ has a site four factor. Since $DQ=2Y_1Z_2Z_3X_4$, the only term in $ADQ$ without a site four factor is $4Y_1Z_2Y_3$, from the last $XX$ term. Self-returns are even in time. Analyticity now makes the derivative of the record with respect to $\eta$ at zero equal to $32t^4/24+O(t^6)$. At each sufficiently small fixed positive time the two signs disagree by order $|\eta|$.

## 6. From sampled records to derivative errors

A derivative bound is a separate experimental input. For instance suppose there is a trusted upper bound $\Lambda$ on the spectral diameter of the **actual** generator, including the spectator. In its energy basis the commutator has Hilbert–Schmidt operator norm at most $\Lambda$, so any of these records satisfies $|f^{(k)}(t)|\le\Lambda^k$. If $f(0)$ is known exactly and each positive-time reading has absolute error at most $\delta$, forward differences at step $h>0$ have errors at most
$$
 \frac{\delta}{h}+\frac{\Lambda^2 h}{2}
 \quad\text{for }\frac{f(h)-f(0)}h,\qquad
 \frac{3\delta}{h^2}+\Lambda^3 h
 \quad\text{for }\frac{f(2h)-2f(h)+f(0)}{h^2}.
$$
The second difference averages $f''(u+v)$ over the square $[0,h]^2$. Add these margins to discrepancies from target derivatives and convert entrywise bounds to matrix bounds before using Section 1. Statistical confidence, timing and preparation errors must be covered by the supplied margins. No such spectral bound follows from the direction test alone.

The calculations are synthetic. The proof concerns the stated finite model and measurement contract. No experimental validation or priority claim is made.
