# Two networks with identical winding and opposite conclusions about the gap

**R257 · Exact finite constructions**

[Guide](README.md) · [General theorem](Web.md) · [What the observer can test](Listen.md) · [Ground-state counterexample](Neutral.md)

## 1 · A common graph

Three triangles share one hub. Only their internal links carry the control phases $\phi_j$. Each of the six outer sites has two orbitals. The hub contains the two observed orbitals $U$ and a second pair $V$. Use $I=I_2$, Pauli matrices $\sigma_j$ in $x,y,z$ order, $d=(2,5,8)$ and $g_j^2=(d_j^2-1)/32$. Put

```math
R_j=\begin{pmatrix}0&e^{i\phi_j}I\\ e^{-i\phi_j}I&0\end{pmatrix},
\quad D=\bigoplus_j(d_j I_4+R_j),\quad
M=\sum_j\sin(\phi_j)\sigma_j/16,\quad b=\sum_j d_j/16=15/16 .
```

Use two Hamiltonians, labelled $p=1$ for the pole and $p=0$ for the zero. Their hopping blocks and matrices are

$$
W_{pj}=g_j[I,\ i(1-2p)\sigma_j],\qquad W_p=[W_{p1},W_{p2},W_{p3}],
$$

```math
h_p=\begin{pmatrix}pI&I&0\\I&(b+p)I&W_p\\0&W_p^\dagger&D\end{pmatrix}.
```

The particle-number-conserving many-body versions use ordinary quadratic hopping. Only the probe $U$ is observed in this comparison. [Zero](Zero.md) treats a different situation where all canonical channels are included. All parameters are given in one common energy unit.

## 2 · The exact ambiguity

Since $R_j^2=I$ and $W_{pj}R_jW_{pj}^\dagger=2g_j^2(1-2p)\sin(\phi_j)\sigma_j$, eliminating the outer sites at energy zero gives

```math
K_1=\begin{pmatrix}I&I\\I&I-M\end{pmatrix},\qquad
K_0=\begin{pmatrix}0&I\\I&M\end{pmatrix}.
```

For $M\ne0$, write $G_p$ for the $U,U$ block of $-h_p^{-1}$. Direct inversion gives

$$
G_1=M^{-1}-I,\qquad G_0=M .
$$

The eigenvalues of $M$ are $\pm r$ with $`r=\|\sin\phi\|_2/16<0.11`$. For either sign $x$ of $r$, $x(1/x-1)=1-x>0$. The positive-eigenvalue projectors of the two measured responses **agree at every regular twist**, including their eigenvectors. The magnitudes differ. The common projector is $(I+M/r)/2$.

On the eight corners $`\phi_j\in\{0,\pi\}`$, $G_0$ vanishes and $h_1$ has a two-dimensional kernel. The row $U$ of a kernel vector is $-v$ for its $V$ component $v$, and the outer components are $-D^{-1}W_1^\dagger v$. At a corner the squared norm is

```math
\left(2+\sum_j\frac{d_j^2+1}{16(d_j^2-1)}\right)\|v\|^2 .
```

Thus the matrix residue at zero energy on $U$ is $w I$ with $w=0.447155373\ldots$, the reciprocal of the bracket. The response measures a genuine pole in one system.

For the other system $K_0^{-1}$ has blocks $(-M,I;I,0)$ and norm at most $`1+\|M\|`$. At all twists

```math
\|W_pD^{-1}\|^2\le\sum_j\frac{d_j+1}{16(d_j-1)}<0.61^2 .
```

Block elimination is a triangular congruence with inverse norm at most $1+0.61$. Since $D\ge I$, we obtain $`\|h_0^{-1}\|\le(1.61)^2(1.11)<3`$. **Every level stays more than $1/3$ away from zero**, uniformly over the torus. No charged zero-energy mode is present.

## 3 · The same measured index comes from different spaces

Use the outward convention of [Web](Web.md). The positive line of $M$ at a small sphere around corner $`\phi^*`$ has charge $`q=\prod_j\cos\phi^*_j`$. Indeed $`\mathrm{tr}(P\,dP\wedge dP)/(2\pi i)`$ for $P=(I+\mathbf n\cdot\sigma)/2$ is the oriented sphere area form divided by $4\pi$, and the normalized sine map has this local degree.

| System | Negative full bundle | Negative complement | Positive measured bundle |
|---|---:|---:|---:|
| Pole | $q$ | 0 | $q$ |
| Zero | 0 | $-q$ | $q$ |

For the pole, completing the square in $K_1$ leaves the block $-M$. Its complement after removing $U$ is positive after elimination of $D$. For the zero, the full bundle extends across the ball while the complement reduces to $M$. This proves the table independently of the orientation sums in [the numerical check](charge.txt).

The examples do not rely on an extra disconnected subsystem. For generic settings, no eigenvector of either graph vanishes entirely at $U$. If it did, the first row would force $V$ to vanish. An outer eigenvector would belong to one eigenspace of one triangle because the six values $d_j\pm1$ are distinct. Its map to $V$ has rank two for $|\sin\phi_j|<1$, by multiplying $W_{pj}(I\pm R_j)W_{pj}^\dagger$. This contradicts vanishing of the middle row. The exceptional twists matter if one wants a global reconstruction.

## 4 · A single channel can lose all orientation information

Reverse only the sign multiplying $\sigma_y$ in $W_{p2}$, keeping the same control angles and graph. The response then has the opposite charge on every corner. Yet the **entire diagonal resolvent on each observed orbital** is unchanged. Eliminate the outer sites at nonreal spectral parameter $z$. Each triangle contributes a scalar matrix and a multiple of $`\sin\phi_j\,\sigma_j`$, with the second coefficient reversed only for $j=2$. The $V$ block is therefore transposed, since precisely $\sigma_y$ is antisymmetric. Eliminating $V$ and inverting at $U$ commute with transpose, since the remaining onsite and linking blocks are scalar. Thus the entire $U$ resolvent is transposed. Its diagonal entries, all their moments and all scalar return amplitudes agree.

Two channels with their relative complex phase can recover the missing orientation. Two separate diagonal measurements still cannot. Orientation in this test is defined relative to fixed flux directions and ordered channel conventions. It does not establish the spatial chirality of a fundamental particle.

[Matrix code](graph.py) · [Direct Schur tests](graph.txt) · [Orientation and scalar tests](charge.py)
