# How long can the carrier run without a reset?

**Daniel John Murray · Bounded Observer · R315 · Finite dynamics for review**

[Guide](README.md) · [Calculation](passive.py) · [Output](passive.txt)

The three-site clock of R314 can deliver a spin rotation with error below one part in ten million for any prescribed finite number of uses, with a single preparation. The price in the bound below is elapsed time quadratic in the number of uses. At fixed strength, interleaved operations can instead drive a finite clock into resonance. Even an exactly correct energy splitting does not prevent this.

## 1. What is available?

Use units $\hbar=1$. A finite carrier has a time-independent Hamiltonian $K$ with a unique normalized ground vector $d$ of energy zero and gap $g>0$. Let $C$ be an orthogonal projection on the carrier and $G$ a Hermitian spin involution. Keep the whole interaction

```math
 H=K\otimes I+\lambda C\otimes G,\qquad 0<\lambda<g .
```

The initial state is $d$ independent of the spin and any reference. Define

$$
 \mu=\langle d|C|d\rangle,\qquad
 \sigma^2=\mu(1-\mu),\qquad
 b=\frac{\lambda\sigma}{g-\lambda}.
$$

A use of target duration $\tau\ge0$ means waiting physical time $\tau/\lambda$ to approximate $\exp(-i\tau\mu G)$. A known offset of one can be added by the commuting term $\lambda I\otimes G$.

Take $m$ such intervals of fixed lengths with $\Theta=\sum_k\tau_k$. Arbitrary operations on the spin and external memories may intervene, including swaps to fresh spins. They have no access to the carrier and are counted as ideal operations between intervals. Use the same interventions in both comparisons. The ideal carrier always stays at $d$.

**No reset is required for these bounds.** In half diamond distance, including arbitrary spectator references,

```math
 \boxed{\begin{aligned}
 \text{joint error, retaining carrier}&\le 2m b+\Theta b^2,\\
 \text{error on outside records alone}&\le (4m^2+\Theta)b^2.
 \end{aligned}}
```

Both are capped at one. Uninterrupted use on a single spin takes $m=1$ regardless of total time. The joint bound also controls correlations with the returned carrier. No postselection or measurement of the ground state is needed.

This is a continuing interaction with calibrated hardware. The local settings are present throughout in $K$ and $C$. A different geometry may require changing both operators and the initial vector. The theorem assumes timing, strength control and a lower gap bound. It does not compress arbitrary settings into one finite state handed to an independent fixed processor.

## 2. The leading energy correction cancels

For spin sign $s=\pm1$ let $H_s=K+s\lambda C$ with lowest energy $e_s$. Write $Q=I-|d\rangle\langle d|$, $v=QCd$. Then $`\|v\|=\sigma`$. The trial state $d$ gives $e_s\le s\lambda\mu$. On the orthogonal complement $H_+$ is at least $g$ and $H_-$ at least $g-\lambda$. Thus in either sign the ground state is simple with nonzero overlap with $d$. Indeed two independent ground vectors would have a combination orthogonal to $d$.

Define $R_s$ as the inverse on that complement of $Q(H_s-e_s)Q$. Its norm is at most $1/(g-\lambda)$. Solving the two blocks of the eigenvector equation gives

$$
 d_s\propto d-s\lambda R_s v,\qquad
 e_s=s\lambda\mu-\lambda^2\langle v|R_s|v\rangle .
$$

Consequently $1-|\langle d|d_s\rangle|^2\le b^2$ for normalized $d_s$. Also $0\le\Delta=e_+-e_-\le2\lambda$ by comparing quadratic forms. The identity

$$
 R_+-R_-=R_+\big(\Delta Q-2\lambda QCQ\big)R_-
$$

has middle factor of norm at most $2\lambda$. Subtracting the energies now yields

$$
 \left|\frac{\Delta}{2\lambda}-\mu\right|\le b^2 .
$$

Bounding each energy shift separately would lose a power of strength. The common phase from $(e_++e_-)/2$ drops out of channels for the specified schedule. It could matter in an experiment with a coherent bypass.

## 3. Return, leakage and repeated access

In a sector, resolve $d$ into the ground vector and its orthogonal residual of norm at most $b$. Relative to $e^{-ite_s}d$ the evolved vector differs in norm by at most $2b$. Its amplitude along $d$ differs by at most $2b^2$, since only the squared spectral weight of the residual contributes there.

Let $P$ denote the carrier ground projection tensored with outside identities. For interval $k$ remove the common phase and write $U_k$ for the resulting joint unitary. The sector estimates and the splitting bound give

* a vector error on initial $P$ of at most $2b+\tau_k b^2$ against the ideal rotation,
* an error of its $P$ to $P$ block of at most $2b^2+\tau_k b^2$,
* both off-diagonal block norms at most $2b$, using the same estimate in reverse time.

Purify the outside operations, keeping discarded wires. These operations preserve the carrier splitting. Telescoping against ideal evolutions that stay in $P$ gives the joint bound. For unit vectors, half trace distance is at most their norm difference. Discarding wires cannot increase it.

For a sharper outside bound let $z_k$ be the norm of the leaked component after $k$ intervals and $a_k$ the norm difference of the retained component from the ideal vector. Initially both vanish. Applying the block bounds gives

$$
 z_k\le z_{k-1}+2b,\qquad
 a_k\le a_{k-1}+2b^2+\tau_k b^2+2b z_{k-1}.
$$

Hence $z_m\le2mb$ and $a_m\le(2m^2+\Theta)b^2$. Tracing out the carrier removes the cross terms between the two components. The leaked state contributes at most $z_m^2/2$ in half trace norm, and the retained outer product contributes at most $a_m$ by expanding its difference from the ideal outer product. This proves the second bound on all purified inputs.

## 4. Three sites with a certified waiting time

For the receiving rule of R314, Carrier, the three all-open probabilities are $(1/4,1/8,1/16)$ and the clock switches have on probabilities $(7/8,3/4,1/2)$. The normalized blank vector has site weights $(4,2,1)/7$. Thus $\mu=11/14$ and $\sigma^2=33/196$.

The carrier has three positions, one clock flag and three spatial flags. On each edge $i,j$ rotate the spatial flags using the other end's settings, swap positions if all are open, and undo the bank. Let $E_{ij}$ project onto the minus sector of this involution. The Hamiltonian is $K=Q_{\rm dirty}+E_{12}+E_{23}$ with unit penalty for any nonblank flag. The projection $C$ reads the on outcome of the local clock switch in the input frame.

Here is a gap certificate without floating point. Stack the two edge projections as a map $L$ into a direct sum. Its norm is at most $\sqrt2$. For a blank vector $x$, $`\|Lx\|^2=\|Bx\|^2`$ with one row per edge,

```math
 B_{ij}=(\sqrt{\tau_j}\langle i|-\sqrt{\tau_i}\langle j|)/\sqrt2,\qquad
 BB^\dagger=\begin{pmatrix}3/16&-1/16\\-1/16&3/32\end{pmatrix}.
```

Here $\tau_j$ denotes the local all-open probability. The two eigenvalues are $1/16,7/32$. The kernel of $B$ is spanned by $d$ on blank positions. For a vector $x+y$ orthogonal to $d$ with $x$ blank and $y$ dirty, put $`E=\|L(x+y)\|^2+\|y\|^2`$. Then

```math
 \|x\|/4\le\|Lx\|\le\|L(x+y)\|+\sqrt2\|y\|\le\sqrt{3E}.
```

Thus $`\|x+y\|^2\le49E`$ and $g\ge1/49$.

For $m$ unit target intervals choose $\lambda=1/(km)$. Total physical time is $km^2$ in inverse penalty units, excluding preparation and interventions. We have $mb\le49\sigma/(k-49)$. The [integer checks](passive.py) give sufficient budgets.

| $k$ | Outside error below | Joint error below |
|---|---|---|
| 160,000 | $7.91\times10^{-8}$ | $2.52\times10^{-4}$ |
| 500,000,000 | $8.09\times10^{-15}$ | $8.05\times10^{-8}$ |

These are conservative guarantees. The [finite replay](passive.txt) also diagonalizes both spin sectors for explicit sequences. The times assume exact controls and isolation.

## 5. How fixed-strength reuse can fail

Take a two-level carrier with $K=|1\rangle\langle1|$, $C=(I+X)/2$, $d=|0\rangle$ and Pauli matrices $X,Y,Z$. Take a spin with $G=Z$ on its own space. Now $\mu=1/2$ and the splitting $\Delta=\lambda$ is exact. Write $\Omega=\sqrt{1+\lambda^2}$, $\alpha=\arctan\lambda$. At physical time $t=(2l+1)\pi/\Omega$, the carrier evolution for spin sign $s$ is, up to a sign-independent phase,

$$
 e^{-is\lambda t/2}\big(Z\cos\alpha-sX\sin\alpha\big).
$$

Flip the spin after every such interval. In each pair the ideal phases cancel while the two carrier factors multiply to $\exp(-2is\alpha Y)$. After even $m$ intervals the conditional carrier is $\cos(m\alpha)|0\rangle+s\sin(m\alpha)|1\rangle$. For a balanced spin the joint half trace error is $|\sin(m\alpha)|$. The outside coherence multiplier is $\cos(2m\alpha)$, giving half diamond error $\sin^2(m\alpha)$.

In general a two-sign coherence multiplier $z$ relative to the ideal gives half diamond error $|1-z|/2$. Up to a spin phase correction on the output difference, the channel difference is $|1-z|$ times the off-diagonal projection $(X'-GX'G)/2$. Its norm including spectators is at most one by the triangle inequality and a balanced input attains one.

Choose even $m\ge4$ and $\alpha=\pi/(2m)$ to reach unit error. Even with fixed target duration $\tau=\pi^2/2$, take $2l+1=m+1$ and $\sin\alpha=\tau/[(m+1)\pi]$. Then $\lambda t=\tau$, the strength tends to zero and $m\alpha\to\pi/2$. This example realizes the linear joint and quadratic outside dependence on $m\lambda$ for small accumulated angles. It rules out a general promise of unlimited controlled reuse at fixed strength based only on the gap and clock splitting. It makes no prediction of resonance for the specific three-site settings.
