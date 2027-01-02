# The six-step action and a known cubic invariant

**R561 · Source and algebra check · 2 January 2027**

The underlying contraction has direct precedents. Carteret writes the Kempe invariant as the third moment after partial transpose and gives permutation circuits for measuring such moments. [Equation 7](https://arxiv.org/pdf/quant-ph/0309216#page=2). Bhosale, Tomsovic and Lakshminarayan give the six-factor contraction for a purification of arbitrary finite dimensions. [Equations 21–25](https://arxiv.org/pdf/1202.2982#page=13). The loop interpretation also has precedent. [Williamson et al.](https://arxiv.org/pdf/1102.4222#page=8) associate the Kempe invariant with a closed path, and [Bhosale, Shuddhodan and Lakshminarayan](https://arxiv.org/pdf/1301.4082#page=4) use realigned, partially transposed two-body reductions as links. Those links differ from the five unitary doors here.

## Specializing the contraction

Use vectorization with first index the output. Write an arbitrary finite bipartite state as $`\rho=\sum_i |X_i\rangle\!\rangle\langle\!\langle X_i|`$, with subnormalized vectors, and put $p_3=\mathrm{tr}[(\rho^{T_B})^3]$. Substituting $`\psi_{abi}=(X_i)_{ab}`$ in the six-factor contraction gives

$$
 p_3=\sum_{ijk}\mathrm{tr}(X_iX_j^\dagger X_k X_i^\dagger X_j X_k^\dagger).
$$

For $D$ equally likely unitary doors of size $q$, $X_i=U_i/\sqrt{Dq}$. A repeated index contributes $q$ before normalization. Each unordered distinct triple contributes six times the real loop trace, by cyclicity and reversal. With $`S=\sum_{i<j<k}(q-\mathrm{Re}\,\mathrm{tr}\, U_iU_j^\dagger U_k U_i^\dagger U_j U_k^\dagger)`$ this gives

$$
 q^{-2}-p_3=\frac{6S}{D^3q^3}.
$$

## A useful extension of the calculation

For arbitrary rectangular $X_i$, the two marginals are $\rho_A=\sum_i X_i X_i^\dagger$ and $\rho_B^T=\sum_i X_i^\dagger X_i$. Hence $`\sum_{ijk}\|X_iX_j^\dagger X_k\|_F^2=\mathrm{tr}[\rho(\rho_A\otimes\rho_B)]`$. Expanding squares gives the following hand deduction.

```math
 \mathrm{tr}[\rho(\rho_A\otimes\rho_B)]-p_3
 =\frac12\sum_{ijk}\|X_iX_j^\dagger X_k-X_kX_j^\dagger X_i\|_F^2 .
```

Equality characterizes states supported on paired basis vectors $e_a\otimes f_a$ in some local bases, also called maximally correlated states. For the established simultaneous Schmidt decomposition problem see [Hiroshima and Hayashi](https://arxiv.org/abs/quant-ph/0405107).

**Proof.** Equality makes the outside factors exchangeable in every triple. Thus the left products $X_iX_j^\dagger$ commute pairwise by first exchanging $i,k$ in $X_iX_j^\dagger X_kX_l^\dagger$, then exchanging $j,l$ in the last three factors using the adjoint relation. They are closed under adjoint, so take a common eigenbasis $e_a$. The vectors $v_{ia}=X_i^\dagger e_a$ are orthogonal across distinct $a$. For fixed $a$, the adjoint triple identity gives

```math
 \|v_{ia}\|^2 v_{ka}=\langle v_{ka},v_{ia}\rangle v_{ia}
```

with the inner product linear in the **first** argument. Thus all nonzero vectors at one $a$ lie on one line. Their conjugate directions supply the paired $f_a$ after vectorization. Conversely simultaneous rectangular diagonal form gives the triple identities directly. The two scalar quantities can each be sampled on three copies. The marginal term uses the swap of $A_1,A_2$ and the swap of $B_1,B_3$, while $p_3$ uses opposite three-cycles on the two sides. The first term equals $q^{-2}$ for every bistochastic Choi state of size $q$, including channels without a unitary-mixture presentation.

## Terminology matters

A ternary ring of operators (TRO) requires $XY^\dagger Z$ to belong to the space. Exchange symmetry alone gives no such closure. For example the diagonal span of $I$ and $V=\mathrm{diag}(1,i,-1)$ has exchange symmetry but omits $VI^\dagger V=V^2$. Conversely the full matrix space is closed and fails exchange symmetry for size at least two. A simultaneously diagonal span lies **inside** a commutative TRO. [Gao, Junge and LaRacuente, sections 2.1–2.2](https://arxiv.org/pdf/1609.08594#page=4) use a channel's Stinespring image in their definition of TRO channels. The vectorized Kraus span here is the range of the Choi state, a different space in general.

I found no direct statement of the normalized door-action identity or the general squared-defect criterion in these sources. Both follow by short calculations from the established contraction. No priority claim follows from this search.
