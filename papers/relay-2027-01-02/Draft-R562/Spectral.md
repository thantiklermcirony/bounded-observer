# How many letters survive a forgotten journey?

**R562 · Written proof for review**  
[Finite bounds](Bounds.md) · [Matrix checks](spectral.py) · [Transcript](spectral.txt)

Knowing every eigenvalue of the transport operator can still leave the memory capacity undetermined. Even adding the six-step cost from the single-crossing experiment does not always settle it. The operator algebra carried by the persistent modes matters.

## 1. The experiment

Use a finite connected graph, possibly with parallel edges. An edge from $x$ to $y$ carries a unitary in dimension $q\ge2$ $U_{yx}$, reversed by its adjoint. The carrier moves according to a memoryless reversible walk, with each edge of positive probability, stationary law $\pi$, detailed balance separately on reversed edges and identity holding of probability at least one half at each vertex. The hold removes parity oscillations. No metric, coordinates or uniform degree are required.

A sender knows the starting site sampled from $\pi$ independently of an equiprobable letter $`a\in\{1,\ldots,q\}`$. The receiver knows only the ending site and the time $n$. The sender may choose any state $F_a(x)$ and the receiver any measurement with effects $N_a(y)$. There is no shared entanglement, feedback, side information or intermediate control. Both know the model.

On matrix fields use the $\pi$ weighted Frobenius inner product. For tuples of letters also average over $a$. Write

```math
 (TF)(y)=\sum_{x\to y}p_{yx}\, U_{yx}F(x)U_{yx}^\dagger ,
```

including the hold, with $p_{yx}$ denoting the probability to go **from $y$ to $x$** along the reverse edge. Reversibility makes this the conditional forward update at stationarity. The success is $\langle N,T^nF\rangle$. The operator $T$ is self-adjoint with $0\le T\le I$, since $2T-I$ is also a reversible average of isometries and hence a contraction by Jensen. The connection Laplacian is $I-T$.

## 2. Exact limiting capacity and a finite bound

Choose a root and transport along a spanning tree to identify the local frames. Closed walks at the root act by unitaries called holonomies. Split the carrier into inequivalent irreducible representations of the closure of this unitary group,

$$
 \mathbb C^q=\bigoplus_\alpha\mathbb C^{d_\alpha}\otimes\mathbb C^{m_\alpha},
 \qquad U(h)=\bigoplus_\alpha U_\alpha(h)\otimes I_{m_\alpha}.
$$

Here $d_\alpha$ is the dimension of an irreducible action and $m_\alpha$ counts its copies. Define $M=\sum_\alpha m_\alpha$, $c=M/q$. Let $r$ be the greatest eigenvalue of $T$ on the orthogonal complement of its fixed space, or zero if empty. The positive gap is $1-r$. The best success at each $n\ge1$ satisfies

```math
 \boxed{ c\le S_n^*\le c+(1-c)r^n . }
```

Thus the best limiting success is $M/q$. Exactly $M$ messages can have perfect survival indefinitely. A **full** alphabet survives if and only if all root holonomies commute as matrices. Commutation only up to phase does not suffice.

**Proof.** The energy $\langle F,(I-T)F\rangle$ is half the average squared discrepancy after an edge. Hence the fixed fields agree after every edge. In tree frames they are constant and commute with all holonomies. Their algebra is $\bigoplus_\alpha I_{d_\alpha}\otimes M_{m_\alpha}$ by irreducibility. Write $P$ for the orthogonal projection onto these fields. It averages in tree frames and then replaces each diagonal block by $I_{d_\alpha}/d_\alpha$ tensored with its partial trace over the first factor, discarding off-block entries. This is the Frobenius projection onto the displayed algebra.

In the limit the carrier therefore transmits states on the direct sum of the multiplicity spaces. Their total dimension is $M$. To see the upper bound directly, pull the receiver's averaged effects back through the replacement of the first factor by $I_{d_\alpha}/d_\alpha$. This gives effects on that direct sum summing to $I_M$. Each message state is bounded by $I_M$, so the sum of the correct probabilities is at most $M$. In particular $\langle N,PF\rangle\le c$. A letter specified by a block and a multiplicity index survives every path. Taking all $q$ tensor product basis projectors for both preparation and measurement gives limiting average $c$, since each letter in block $\alpha$ contributes $1/d_\alpha$. Positivity of $T^n-P$ gives success at least $c$ for every time with this same code.

Both tuples $F,N$ have norm at most one by purity and $N_a^2\le N_a$. Write $`u=\|PF\|`$, $`v=\|PN\|`$. The success is bounded above by

$$
 \min(c,uv)+r^n\sqrt{(1-u^2)(1-v^2)}\le
 \min(c,uv)+r^n(1-uv)\le c+(1-c)r^n .
$$

This also covers codes optimized separately at each time. The result for $M$ perfect messages follows by repeating the dimension argument for any alphabet size. Full retention means $d_\alpha=1$ throughout, equivalent to simultaneous diagonalization. A change of local frames conjugates the root group and the transport operator, leaving all these quantities unchanged.

## 3. A measurement that separates the possibilities

In tree frames let $J$ embed a single matrix as a constant field. The effective channel $\Psi_n=J^\dagger T^nJ$ averages the output over final sites. This requires calibrated input and output frames. Let $B_n$ be the reference partial transpose of its **normalized** Choi state. At infinity the channel is the replacement map in the proof, and in compatible bases

```math
 B_\infty=\bigoplus_\alpha
 \frac{I_{d_\alpha^2}\otimes \mathrm{Swap}_{m_\alpha}}{q d_\alpha}
```

with zero on unmatched sectors. This follows by applying the replacement to matrix units. The swap has trace $m_\alpha$. Consequently

$$
 c=q\mathrm{tr}(B_\infty|B_\infty|),\qquad
 q^{2k+1}\mathrm{tr}(B_\infty^{2k+1})=\sum_\alpha m_\alpha/d_\alpha^{2k-1}.
$$

The first expression is a signed sum of squared eigenvalues. At finite time its error as an estimate of $c$ is at most $2qr^n$. Indeed the induced Frobenius operator error of $\Psi_n$ is at most $r^n$. Its matrix Frobenius error is at most $qr^n$, and Choi reshuffling, normalization and partial transpose give $`\|B_n-B_\infty\|_F\le r^n`$. For Hermitian $A,B$, $`\||A|-|B|\|_F\le\|A-B\|_F`$ by expanding in their two eigenbases and using the scalar inequality. Apply Cauchy–Schwarz twice, using $`\|B_n\|_F\le1`$.

At the limit one can avoid full spectral reconstruction. Interpolate $\sqrt{z}$ on $z=(qd)^{-2}$ for $d=1,\ldots,q$ with a polynomial of degree at most $q-1$. Multiplying its value at $B_\infty^2$ by $B_\infty$ also handles zero eigenvalues. Thus odd moments through order $2q-1$ are sufficient. Each is the expectation of the Hermitian part of opposite cyclic shifts on independent Choi copies by index contraction. This is an exact limit identity. The interpolation can be ill-conditioned and the finite-time bound above applies to the signed spectral formula, not its polynomial approximation.

## 4. Two failures of spectral inference

Use two sites, a hold of probability $1/2$ and equally probable doors conditional on moving. Write $X$ for the mean matrix of unitary conjugation. The transfer is the block matrix with diagonal $I/2$ and off-diagonal $X/2,X^\dagger/2$. In our examples $X$ is an orthogonal projection of rank $D=\sum m_\alpha^2$. Thus the full transfer spectrum is 1 and 0 each $D$ times and $1/2$ another $2(q^2-D)$ times.

**Four letters.** Take the four powers of $\mathrm{diag}(1,i,-1,-i)$, or take $`\{I,\sigma_x,\sigma_z,\sigma_x\sigma_z\}\otimes I_2`$. The first average dephases in a basis, the second erases one qubit. Both have $D=4$. Yet the first retains all letters while the second has exact success $1/2+2^{-n-1}$. The upper bound is attained by the product basis since the constant field evolves by $(I+X)/2$. The second pair of Pauli holonomies commute only up to sign.

There is also a simple graph version. Subdivide all $b$ parallel edges, putting identity transport on the first half and the original unitary on the second. Use the half-lazy simple random walk. In stationary orthonormal coordinates the off-diagonal block $A$ of the nonlazy bipartite transfer has columns of blocks $`[I,\mathrm{Ad}_{U_i}]^T/\sqrt{2b}`$. Its $AA^\dagger$ is the original two-site lazy transfer. Thus the subdivided spectra also coincide by singular values. The root group is unchanged, so the distinct limiting capacities persist.

**Fifteen letters.** Compare block types $(d,m)$ given by

- $(1,1),(1,2),(6,1),(6,1)$
- six copies of $(2,1)$ with distinct labels, plus $(3,1)$.

Both have $D=7$ and scaled third moment $q^3\mathrm{tr}(B_\infty^3)=10/3$. The averaged door channel is the replacement itself, so the one-crossing cubic and ring cost also agree. But $M$ is **five versus seven**, and the scaled fifth moments are respectively $325/108$ and $85/108$. To realize both cases give each block a distinct label $`j\in\{0,\ldots,6\}`$. Use 252 equal doors indexed by $t=0,\ldots,6$ and $a,b=0,\ldots,5$. On block $j$ apply $e^{2\pi i jt/7}$ times a cyclic shift by $a$ and a clock phase to power $b$ on the $d$ factor, leaving the $m$ factor unchanged. Averaging kills cross-block entries by the labels, and averaging the clock and shift gives complete replacement since every $d$ divides six. The identity door ensures the door average and loop group have the stated fixed algebra.

The [check](spectral.py) constructs both sets of doors, verifies the averages against explicit conditional expectations and compares the full two-site spectra. These are mathematical examples. The walk law, carrier dimension and access to calibrated frames remain physical assumptions.

