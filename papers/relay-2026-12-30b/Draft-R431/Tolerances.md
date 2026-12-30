# When two exact answers are a poor test

**Daniel John Murray · Bounded Observer R431 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Invertible case](Stability.md) · [Check](tolerances.py) · [Output](tolerances.txt)

There is a symmetric two-reading test on any graph with arbitrary nonzero coupling ranks. It is exact, yet on three qubits a missed interaction can scale as the **fourth root** of the measurement error. Selecting directions for a different purpose can reduce that risk substantially.

## 1. Read each link from both ends

Take the same assumptions, field errors $r_i$, upper budget errors $b_i$ and cofactor errors $\omega_e$ as [Stability](Stability.md). Write $J=J^{ij}$, $M=M_{ij}$, $\Delta=M-J$ for edge $e=ij$. Choose a unit vector $x_i$ for each vertex with $x_i^\top J^{ij}x_j\ne0$ for all edges. These finitely many nonzero polynomials are simultaneously nonzero on an open dense set before normalization.

For each **oriented** edge set $`a_{ij}=\|J^\top x_i\|`$, $y_{ij}=J^\top x_i/a_{ij}$, and measure a signed coefficient with
$$
 |x_i^\top M y_{ij}-a_{ij}|\le\delta_{ij}.
$$
At the other end use transposed matrices. This prescription differs from [Universal](Universal.md). We use both orientations at once, with no elimination.

Let $D_i$ be the difference in all three rows of actual and proposed interaction coefficients at $i$ after subtracting each generator's own visible fields. It includes all rows involving unobserved systems. With orthonormal trace coordinates,

```math
 \|D_i^\top x_i\|^2\le X_i^2=b_i+2\sum_{j\sim i}a_{ij}\delta_{ij}.
```

Expand the squared difference. The target row is the orthogonal sum of directions tested at that vertex. Its inner product with the actual row is bounded below by $\sum_j a_{ij}(a_{ij}-\delta_{ij})$. This proves the inequality.

## 2. A uniform bound over finite spectators

Use $a=a_{ij}$, $y=y_{ij}$, $F=I-yy^\top$ and

```math
 T_i=\sqrt{\sum_{j\sim i}\|J^{ij}\|_F^2+3b_i}.
```

For any unit vector $w$, compare the pair cross products for $x_i,w$ in [Directions](Directions.md). Replace the actual first row in every slice by the target first row. The total change has norm at most $X_i T_i$ by Cauchy–Schwarz, since the actual second row has norm at most $T_i$. Only the visible slice now contributes. Hence

```math
 a\|y\times\Delta^\top w\|\le\omega_e+X_i T_i,\qquad
 \|\Delta F\|_F\le L_e=\sqrt2(\omega_e+X_i T_i)/a .
```

The last step uses rank at most two for $\Delta F$. The opposite endpoint row gives $`\|\Delta x_j\|\le X_j`$. Splitting $x_j$ into its parallel and perpendicular parts yields

```math
 \|\Delta y\|\le (X_j+L_e)/|y^\top x_j|,\qquad
 \|\Delta\|_F\le E_e=\sqrt{L_e^2+(X_j+L_e)^2/|y^\top x_j|^2}.
```

One can take the better of the bounds from the two orientations.

Let $D$ denote the difference from the target with the purely spectator part projected away, including visible field errors. In normalized Hilbert–Schmidt norm,

```math
 \|D\|_2^2 \le \sum_i r_i^2+\sum_i\|D_i\|_F^2
 \le \sum_i(r_i^2+3b_i)+4\sum_{e}\|J_e\|_F E_e .
```

Every remaining interaction occurs at least once in the sum of local row errors. Expanding each squared difference, every target pair contributes $-2\langle J,\Delta\rangle_F$ at each endpoint, giving the last inequality. Therefore zero discrepancies imply exact agreement on the active system. With fixed target, fixed axes and errors of order $\epsilon$, every visible pair error is $O(\sqrt\epsilon)$ and the total active error is $O(\epsilon^{1/4})$. Constants can be poor when the selected projections approach zero.

## 3. A sharp three-qubit example

On a triangle numbered cyclically, take $x_i=(1,0,0)$ and
$$
 H_\lambda=A\sum_{i=1}^3 (X_i+rY_i)(X_{i+1}-rY_{i+1})+\lambda Y_1Y_2Y_3,
 \quad r=\sqrt{1-\lambda^2/4},\quad A=\sqrt{2/(1+r^2)}
$$
for $|\lambda|<2$. Compare to $H_0$. At each vertex the two incident pair rows have opposite off-diagonal Gram entries. The three-body term is trace orthogonal to those rows. Thus every budget is exactly $\mathrm{diag}(4,4r^2+\lambda^2,0)=\mathrm{diag}(4,4,0)$. Every pair slice in the Pauli basis has rank at most one, so its cofactor vanishes. The singleton tables agree through second order.

Both orientations of every tested slope, in coefficient units, give
$$
 s=\frac{1+r}{\sqrt{1+r^2}},\qquad 2-s^2=\frac{(1-r)^2}{1+r^2}.
$$
As $1-r=\lambda^2/[4(1+r)]$, the only recorded discrepancy $\sqrt2-s$ is of order $\lambda^4$. The visible pair error is of order $\lambda^2$, and the three-body coefficient has magnitude $|\lambda|$. Both exponents are sharp, with no spectator. Moreover $H_\lambda$ and $H_{-\lambda}$ have identical tested numbers. Their later motion can differ. With input $Z_1$ and output $X_1$, the coefficient of $\lambda$ in the third time derivative at zero is $32$, checked by [expanding the three commutators](tolerances.py). The response is analytic near zero, so for some fixed small times the signed difference has order $|\lambda|$.

## 4. A different choice that avoids the fourth root

For every edge, take the singular value expansion $J_e=\sum_k s_{ek}u_{ek}v_{ek}^\top$ over its positive singular values. Test $u_{ek}^\top M_e v_{ek}$ with absolute discrepancy $\eta_{ek}$ from $s_{ek}$. This is a direct implementation of the weighted comparison in [R427](../Draft-R427/Drift.md). The same budget expansion now gives

```math
 \|D\|_2^2\le \sum_i (r_i^2+3b_i)+4\sum_{e,k}s_{ek}\eta_{ek}.
```

Indeed $\langle J_e,\Delta_e\rangle_F\ge-\sum_k s_{ek}\eta_{ek}$. No cofactor reading, determinant or iterative subtraction is required. At most three directions per link give square-root control on every graph. For the triangle above, a **single** singular-direction reading per link suffices. Thus two generic exact readings can be less useful under noise than one measurement selected for the question at hand.

These bounds apply to the specified derivative and calibration errors. They do not bound a worst-case pure-state experiment from a normalized trace without further information. A trace response of contractions at time $t$ changes by at most $`2|t|\,\|D\|_2`$ by Duhamel's formula. This gives a physical use for a small bound if the preparation, generator and clock assumptions can be justified.
