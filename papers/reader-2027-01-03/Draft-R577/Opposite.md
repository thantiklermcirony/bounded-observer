# Can the same order measurement select a microscopic law?

**R577 · Two uses of one signed observation**  
[Dimension bound](Sign.md) · [Companion waves](Partner.md) · [Finite replacement](FilterPath.lean) · [Direct matrix test](leak.py) · [Output](leak.txt)

The sign that limits extra directions in the first study can also be used to identify a hidden evolution in a particular three-direction model. There are two distinct ways to do this. The first searches for a wave with the opposite sign at any location in the frequency map. The second tests a known candidate location and **does not require isolating a spectral subspace of the unknown law**.

## 1. One saturated triple replaces a whole matched wave

Use the eight-mark family $V_D(k)=U(k)C_D$ defined in [Partner](Partner.md), with the conserved qubit suppressed. At the origin assume no extra zero modes, equivalently $-1$ is absent from $D$. At any twist let $P$ project onto the states with step eigenvalue one. Set

$$
 L_j=-i(\partial_j V_D)V_D^\dagger,\qquad T_j=PL_jP .
$$

Suppose a unit vector $g$ in the contact has

```math
 b=\mathrm{Im}\,\langle T_z g,T_x T_y g\rangle=-1.
```

**Then $D=I$.** Neither the full ordinary frequency list nor the location, multiplicity or speed metric of this second wave needs to be supplied.

Each $L_j$ is an involution independent of $D$. Equality in the norm bound forces both $L_zg$ and $L_yg$ to belong to the contact, so the projections all drop from the inner product. For the uncompressed generators,

$$
 (L_zL_xL_y-L_yL_xL_z)/(2i)=\cos(2y)I .
$$

This follows by taking the scalar triple product of the two Pauli frames in section 4 of [Partner](Partner.md). Thus $y=\pi/2$ modulo $\pi$. There is no origin copy here. The contact has dimension at most two by the elimination in section 2 of that paper. In its aligned coordinates the full generators are copies of $X,Y,-Z$ on spin. If $g$ has Schmidt rank two between branch and aligned spin, then $g,L_yg,L_zg$ are linearly independent. Indeed a linear combination of $I,Y,Z$ killing both independent spin components must be zero. Thus $g$ is a product. Its three vectors span a whole aligned spin plane because $Y,Z$ have no common eigenline. The contact is exactly that plane. Its cone has the full matched metric and opposite sign. The explicit three linear equations in [Partner](Partner.md) then leave only $D=\pm I$. The origin assumption excludes $-I$. For a passive entangled record, trace it out. Saturation of the convex average forces saturation for each pure component of positive weight.

The [sharp alternative threshold](Threshold.md) is $b<-13/16$ under exact matching of the entire ordinary frequency list. [An approximate alternative](Approx.md) uses only one nearby frequency. These tests require a genuine zero-phase contact. In particular they cannot be applied blindly to a packet containing unresolved nearby waves.

## 2. A finite three-call experiment without a spectral filter

Now impose a known preparation and projector **independent** of $D$. Drop the frequency and origin-multiplicity assumptions. Work at zero ring momentum, with the plus/minus branch coordinates and the reference twist $Q=(\pi/2,\pi/2,0)$. The reference step and an isometry are

```math
 U(Q)=\begin{pmatrix}0&iZ\\-iZ&0\end{pmatrix},\qquad
 J f=2^{-1/2}\binom{iZf}{f},\qquad P_0=JJ^\dagger.
```

Here $P_0$ is specified by the reference walk. It need not describe any eigenstate of the actual walk. The observer must be able to prepare this subspace, test membership and control the signed sum of the eight marked paths. It can begin with **any** normalized spin $f$ there. No spin state or common spatial orientation of that input is required. The Pauli frame of the gates must still be calibrated.

Apply the three steps at $Q+(\pi/2)e_y$, $Q+(\pi/2)e_x$, $Q+(\pi/2)e_z$ in that order, testing $P_0$ after each. Count the event of passing every test, with probability $S$. Include every failure. For a mark $(a,b,c)$ the three multipliers are $-ia,-ib,-iabc$. Each global factor can be discarded separately in this sequential experiment. The remaining signs are available by exchanging a singlet on the negative marks as in [Internal](Internal.md). The test requires access to all the specified marks, including their product.

At $Q$ direct multiplication gives $L_xJ=JY,L_yJ=JX,L_zJ=JZ$. Since all frequencies of each coordinate are $\pm1$, shifting by a quarter turn is exactly taking that derivative. Using $J^\dagger U(Q)=J^\dagger$ gives the three successful maps on spin,

$$
 J^\dagger V_D(Q+\tfrac\pi2 e_j)J=i R_j H,\qquad
 (R_y,R_x,R_z)=(X,Y,Z),\quad H=(I+D)/2 .
$$

Put $E=H-I$. Unitarity gives $H^\dagger H+E^\dagger E=I$. In terms of the R576 two-tick return $p=\mathrm{tr}(E^\dagger E)/2$ we obtain the uniform bound

$$
 \boxed{\quad p/3\le 1-S\le 6p.\quad}
$$

In particular **$S=1$ for even a single spin input forces $D=I$**, without a discrete spectral promise. A finite string of observed successes cannot establish $S=1$ exactly.

### Proof

Let $w_0=f$ and $w_j=iR_j H w_{j-1}$ in chronological order. Write $u_j$ for the ideal sequence with $D=I$. The three inputs to the ideal steps are $f,iXf,iZf$. Put $`\ell_j=\|Ew_{j-1}\|^2`$. Then $1-S=\sum\ell_j$, and each term is at most $\mathrm{tr}(E^\dagger E)=2p$. For the reverse direction the differences of successive ideal and actual vectors telescope. Since $E$ is a contraction,

```math
 \|Eu_{j-1}\|\le \sum_{k=1}^j\sqrt{\ell_k},\qquad
 \sum_{j=1}^3\|Eu_{j-1}\|^2\le6(1-S).
```

The four projectors obtained by applying $I,X,Y,Z$ to $f$ sum to $2I$ by entrywise addition. Omitting the $Y$ term leaves at least $I$. Consequently the left sum is at least $\mathrm{tr}(E^\dagger E)=2p$. This proves the bound. Mixed inputs and an untouched entangled record follow by linearity. [Lean](FilterPath.lean) checks the norm transfer and three-step estimate given exact contraction loss and norm-preserving intervening maps. The spin frame and gate identities are written calculations checked on matrices.

Two projected calls in a single predetermined sequence of this form are insufficient for a guarantee over every input and delay. Take an eigenvector of the first ideal spin rotation and choose a nonidentity $D$ fixing that line. The first two calls pass with certainty. This limitation concerns these fixed rotations, a single preparation and the specified success event.

## 3. What an observer could reject

For the nine exact candidates denote the two eigenvalues of $D$ in the $X$ basis by $d_\pm$. The first ideal rotation preserves the spin line, the second interchanges it, the last leaves the norm unchanged. Hence on an initial line $s$ the score is $|(1+d_s)/2|^4 |(1+d_{-s})/2|^2$. For arbitrary spin it is a mixture of those two scores.

| Phases different from one | Probability of passing every gate |
|---:|---:|
| 0 | 1 |
| 1 | Between 1/16 and 1/4 |
| 2 | 1/64 |

For four independent runs all passing, the worst-case probability under the other eight alternatives is at most $1/256$. In a general continuous family, if the true failure probability is bounded above by $e$, then $p\le3e$ and $`\|D-I\|\le2\sqrt{6e}`$. A choice of $N$ independent trials with zero failures gives the one-sided upper confidence bound $1-\alpha^{1/N}$ for failure at level $1-\alpha$. This presumes a stationary independent experiment. The three-call protocol uses a different initial graph subspace from the [five-call perfect test](Five.md) and cannot in general make a certain binary decision in one trial. The experiments have different access and error criteria.

The gain from the finite test is a way to reject a proposed rule before claiming a spectral measurement. Its limits are equally important. Constructing the reference projector, controlling coherent marks and preparing the uniform ring state are physical inputs. Relaxing homogeneity or record conservation changes the class of alternatives. Nothing here fixes physical masses, establishes these microscopic paths in nature or identifies the pulse space with the spatial universe.
