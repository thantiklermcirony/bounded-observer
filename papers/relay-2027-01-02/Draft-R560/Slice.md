# The exact sign change at 237

[Integer and rational certificate](axis.py) · [Output](axis.txt) · [Direct determinant comparisons](joint.py) · [Full phase calculation](Crossover.md)

**Scope.** The cost here is the whole-stack commuting pair expression with five doors, price 5 and rest $1/2$. Vary just one phase, $z=e^{it}$, and keep the other four at one. The normalized Fourier coefficients of this one-dimensional restriction are positive for $1\le n\le236$ and negative for **every** $n\ge237$ at eight layers.

A restriction sums information over transverse frequencies. A full four-angle coefficient integrates against all four angles. The two questions have different answers.

## Reduction

The spin block for the varying door is unitary and the other four sum to its negative. A constant rotation of one hand reduces both spin copies to the same scalar matrix. In the notation of the main paper use

```math
 B=\begin{pmatrix}11/2&-4-z\\-4-z^{-1}&11/2\end{pmatrix},\qquad
 C=\begin{pmatrix}0&z-1\\1-z^{-1}&0\end{pmatrix}.
```

Let $`W^{(1)}_L`$ be the resulting $4L$ matrix. On the circle, $C^\dagger=-C$, so both off-diagonal hand blocks use $C$. Continue these entries as Laurent polynomials. The gauge factor is $K=4|1-z|^2$. Define

```math
 P_L(z+z^{-1}-2)=2^{4L}\det W^{(1)}_L(z).
```

This is a polynomial of degree at most $L$. The coefficient of $z$ has rank one per layer, since the two hand rows from the first site to the second contain the block with rows $(-1,1)$ and $(1,-1)$. The reverse coefficient also has rank one per layer. Multilinearity of the determinant bounds both Laurent degrees by $L$. Interchanging sites and changing the sign of one hand implements $z\mapsto z^{-1}$, proving symmetry. At $z=1$ the decoupled blocks give $P_L(0)=21^{2L}$.

The certificate uses $L+1$ distinct values $z=1,\ldots,L+1$. It evaluates the determinant of $`2z W^{(1)}_L`$ by exact integer elimination, divides by $z^{4L}$, interpolates and checks one unused point. It finds $L$ disjoint sign-changing intervals for the roots in the coordinate $0<\rho<1$ given by $x=(1-\rho)^2/\rho$. Each interval has width $10^{-20}$. This monotone substitution and the degree bound account for **every** root at the heights tabulated. No reliance on numerical root finding is needed.

## Why the sign stays changed

Each factor $x_j-(z+z^{-1}-2)$ equals $|1-\rho_j z|^2/\rho_j$ on the circle. The two spin copies and the factor $-2$ in the effective cost give the matter term $-4\log P_L$ up to a constant. The coefficient at $n>0$ of $\log|1-\rho z|^2$ is $-\rho^n/n$, including the integrable limit $\rho=1$. Thus the restricted coefficient $v_L(n)$ obeys

```math
 n\,v_L(n)=-2+4\sum_{j=1}^L\rho_j^n.
```

The right side strictly decreases to $-2$. The program raises the root intervals to integer powers with outward rounding, then brackets the crossing.

| Layers | First negative harmonic |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 4 | 15 |
| 6 | 60 |
| 7 | 119 |
| 8 | 237 |
| 9 | 474 |
| 10 | 947 |
| 12 | 3,786 |
| 14 | 15,143 |
| 16 | 60,569 |

At eight layers, $236v_8(236)$ lies between $0.00343413$ and $0.00343414$. The next value $237v_8(237)$ lies between $-0.00242693$ and $-0.00242692$.

One can also take the joint limit on this line directly. Here $Q=4t^2$. The local estimate of the main paper reduces the relevant logs to $2\log t^2-4\log(t^2+(\lambda_L/2)^2)$ up to a constant. The same cutoff argument in one variable uses two integrations by parts. The transform of the latter logarithm at $n>0$ is $-e^{-\lambda_L n/2}/n$, by the heat integral. For $n/2^L$ bounded above and away from zero, $nv_L(n)=-2+4e^{-3n/(4\cdot2^L)}+o(1)$. The limiting change occurs at $(4/3)\log 2$ in units of $2^L$. The finite certificates stand independently of this limit.
