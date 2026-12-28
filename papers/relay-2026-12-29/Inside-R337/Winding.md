# How much winding memory would suffice?

**Daniel John Murray · Bounded Observer · R337 · Exact resource result in a specified access model**

[Guide](README.md) · [The hidden extension](Continuation.md) · [Enumeration](winding.py) · [Results](winding.txt)

There is a sharp difference between learning how fast a wave starts to travel and learning every coupling that made it. A boundary memory can be smaller for the first task.

Take an $n\times n$ periodic grid of cells. Impose a known bound $L$ on the absolute displacement in **each** of the two primitive cell coordinates. This box is a modelling choice. No physical angle or metric is inferred from the box. Let

$$
m=\lfloor 2L/n\rfloor+1.
$$

Consider translation-invariant finite-range Hermitian generators with unrestricted complex hopping between at least two internal channels. Assume $L\ge1$. Count how many distinct phase pairs are supplied, including the ordinary untwisted room. We assume the observer can recover each complete finite complex matrix, a very strong measurement capability.

| Goal, for every law in this class | Fewest phase pairs, including the ordinary room |
|---|---:|
| Identify slopes along one specified cell axis | $m$ |
| Identify the first derivatives in both axes, hence all directional slopes | $2m-1$ |
| Identify the entire generator on the cover | $m^2$ |

The second lower bound already holds for identifying all directional speeds alone. With $n=3$ and $L=4$, the three tasks require **3, 5 and 9** phase pairs. More clock time on one unchanged sample does not substitute for the missing information.

## 1. Give the boundary a physical memory

At each winding $w=(w_x,w_y)$ let the hopping term act also by $U^{w_x}V^{w_y}$ on a finite register. The unitaries $U,V$ commute, so the memory retains only net winding and reversal acts by the adjoint. This prescription is a physical assumption about access to the paths before they fold. The two unitaries have a common eigenbasis. On a joint eigenstate with eigenvalues $z,y$ the effect is the boundary twist $z^{w_x}y^{w_y}$. The register can stay in that state throughout. A single fixed passive memory of dimension $d$ thus gives at most $d$ different pairs. Even full tomography of the coupled generator accesses no more than their direct sum in this basis.

Conversely, diagonal unitaries realize any list of pairs. Include $(1,1)$ in that same memory for the dimension count. If a device can be retuned between experiments the count is one of distinct settings, not a lower bound on its simultaneous storage. For the two laws in [Continuation](Continuation.md), a single qubit with $U$ the bit flip and $V=I$ supplies the two needed sectors. Its symmetric state implements the ordinary boundary and its antisymmetric state implements the sign change. One untwisted sector alone cannot split this pair. This describes a controlled probe of the boundary, not an automatic consequence of having one bit.

## 2. How translations get added

Write $H(k)=\sum_r H_r e^{ik\cdot r}$ with $r\in[-L,L]^2\cap\mathbb Z^2$. A coefficient $H_r$ contributes to the block for the residue $b=r\bmod n$. For fixed representatives $b$, the measured sum for that residue is

$$
F_b(z,y)=\sum_{r=b+nw} H_r z^{w_x}y^{w_y}.
$$

It can be read by taking the launch cell at the origin, with consistent boundary signs. Other launch points give the same sums times known phases. In each coordinate the possible winding indices are consecutive integers, with at most $m$ values. At least one residue has exactly $m$ in each coordinate.

Taking the $`m`$th roots of unity on each axis gives $m^2$ data points. Fourier inversion recovers every coefficient because distinct candidate winding indices have distinct residues modulo $m$. For the first derivative in $k_x$ only the sums over $w_y$ are needed. Use the $m$ horizontal tests with $y=1$ and compute the first moments of the recovered coefficients in $r_x$. Similarly use $m$ vertical tests. The origin is shared. Two derivatives suffice by [compression onto the zero space](Continuation.md). These upper bounds apply to full matrices, including degenerate bands.

## 3. Why fewer cannot work

Take a residue with $m$ possibilities in both directions. Remove the minimum winding powers as a common Laurent monomial. A free off-diagonal hopping block in this residue now has an arbitrary polynomial $P(z,y)$ of degree at most $m-1$ in each variable. Put the adjoint in the reverse channel. Every polynomial zero at all sampled pairs gives an invisible change of the whole finite generator. With fewer than $m^2$ samples such a nonzero polynomial exists by dimension. Adjoint completion does not add constraints on a complex off-diagonal block.

For the first axis, given fewer than $m$ samples, take the product of $z-z_j$ over **distinct** horizontal values. This vanishes on all samples, with a simple zero at $z=1$. Its derivative there is nonzero.

For two axes take at most $2m-2$ distinct samples including the origin $(1,1)$, with $m\ge2$. Of the remaining at most $2m-3$ points let $a$ lie on $y=1$ and $b$ on $z=1$. Either $a\le m-2$ or $b\le m-2$.

Suppose $a\le m-2$. Begin $P$ with $z-1$, covering the origin and the $b$ other points on $z=1$. Cover each of the $a$ points on $y=1$ by a factor $z-z_j$. Every remaining point lies on neither axis and can be covered by either $z-z_j$ or $y-y_j$. There are enough unused slots, since $m-2-a$ horizontal and $m-1$ vertical factors remain for at most $2m-3-a-b$ points. Only the first factor vanishes at the origin. The derivative there in $z$ is nonzero and in $y$ zero. The other case exchanges axes.

Restoring the discarded monomial and the residue phase preserves this first-order obstruction. In the full symbol substitute $z=e^{ink_x},y=e^{ink_y}$ and multiply by $e^{ik\cdot b}$ and the monomial. The invisible change $Q(k)$ has a nonzero derivative along one axis and zero along the other.

This changes **speeds**, even if one asks that both rivals have a genuine cone at zero. Use a two-by-two Hermitian symbol with zero diagonal and upper entry

$$
F(k)=(e^{ik_x}-1)+i(e^{ik_y}-1).
$$

Its eigenvalues are $\pm|F(k)|$ and the positive slope along $\xi$ is $\sqrt{\xi_x^2+\xi_y^2}$. In the other law replace $F$ by $F+c Q$ with $c$ chosen so that the nonzero derivative of $cQ$ equals the derivative of $F$ on that axis. This doubles that axis speed and leaves the other alone. Both cones are nondegenerate. All sampled finite matrices are identical. The base example chooses specific equal axial coefficients for a counterexample. It assumes no preferred metric for the general theorem.

Even adaptive exact queries returning full matrices cannot beat these counts in the deterministic worst case. Run the protocol on the base law and construct the rival on its actual transcript. For complete recovery use the dimension argument on that transcript. The conclusion concerns guaranteed exact recovery, not probabilistic accuracy under random settings.

## 4. Limits of the count

These are phase counts under a support promise. The calculation grants complete phase-sensitive data at each setting, exact preparation and a fixed marking. It does not price tomography, reconstruct an arbitrary disordered environment or require that every possible observer use commuting net-winding memory. A memory that changes the law on different visits, or resolves the order of steps, implements a different experiment.

The [replay](winding.py) verifies exact Fourier label counts on finite boxes, exercises the lower-bound construction and demonstrates a two-channel pair with identical finite data and different slopes. The proof above covers arbitrary exact phase pairs.
