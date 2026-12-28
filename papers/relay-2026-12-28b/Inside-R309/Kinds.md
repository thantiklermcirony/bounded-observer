# Must every kind that goes in come out?

Daniel John Murray · Bounded Observer · R309 · 27 December 2026 UTC · [Guide](README.md) · [Exact examples](kinds.py) · [Results](kinds.txt)

**Yes under the exact forgetting premise, provided the output channels exist.** That premise compares the distribution of resolved outputs across input sectors prepared uniformly, including the blank. Requiring the same answer on every coherent input would force each $U^\dagger P_i U$ to be scalar, impossible for a nontrivial projector. Absorbing nearly all incoming light and forgetting which kind arrived are weaker conditions. A finite energy-conserving device can satisfy both while never emitting one of the kinds into a fresh empty port. Reusing the very same closed degrees of freedom gives a different answer, with a finite bound on the first return.

## 1 · The exact forward constraint

Fix one complete finite shell of conserved quantities. Let $P_0$ be the sector with no radiation and $P_i$ the sectors with the various nonempty radiation configurations. Use matched input and output sectors here. Their ranks $h,d_i$ include the compatible body states, and $R=\sum_{i>0}d_i$. The whole contact is unitary $U$. For uniform preparations in the indicated initial sector define

```math
 T_{ij}=\|P_i U P_j\|_F^2,\qquad
 A_i=T_{0i}/d_i,\qquad E_i=T_{i0}/h\quad(i>0).
```

Here absorption means ending with no radiation. Losing intensity in a particular incoming beam can also be caused by conversion. Emission here starts with no incident radiation. These are probabilities of one specified contact.

Row and column sums of $T$ equal the sector ranks. Thus

$$
 \sum_i d_i A_i=h\sum_i E_i=:F,\qquad
 d_iA_i-hE_i=\sum_{j>0,\ j\ne i}(T_{ij}-T_{ji}),
$$

where the first sums run over occupied sectors. The first equality is inclusive. The second shows that **balance of the conversion traffic at kind $i$ is necessary and sufficient** for its forward equality. For a binary shell the sum is empty, as in R297 Balance. More generally, a kind with no conversion to or from any other occupied kind satisfies the equality regardless of mixing.

**All possible profiles.** Without further restrictions on the shell unitary, the complete conditions on just these two lists of averages are

$$
 0\le A_i\le1,\qquad 0\le h E_i\le d_i,\qquad
 \sum_i d_i A_i=h\sum_i E_i=F\le h .
$$

Necessity follows from the row and column sums. For sufficiency, the two vectors of length $R$ obtained by repeating $A_i$ and $hE_i/d_i$ respectively $d_i$ times both have entries in $[0,1]$ and sum $F$. Each can be a diagonal of a matrix with the same eigenvalues consisting of $\lfloor F\rfloor$ ones, the fractional remainder if nonzero, then zeros. This special case of the [Schur–Horn theorem](https://doi.org/10.2307/2372705) has a short construction. Replace two fractional entries of sum $s$ by $\min(1,s)$ and $\max(0,s-1)$ until only one fractional entry remains at most. Reverse each step by a two-coordinate rotation. At least one of the two current entries equals 0 or 1, so its off-diagonal row vanishes for a positive contraction. The rotation can therefore split the pair to the desired diagonal.

Pair the nonzero eigenvalues $\lambda$ with distinct empty-sector basis vectors. Rotate each such pair of empty and occupied directions by an angle with $\sin^2\theta=\lambda$, leaving all surplus directions fixed. The squared transition strengths are now $\lambda$ in either direction. Independent basis changes on the occupied **input** and **output** of this contact produce the two constructed diagonals. This proves sufficiency for the sector averages. For fixed hardware the two sets of coherent directions are constrained, and symmetry may forbid those basis changes.

The physical distinction has direct precedents. [Miller, Zhu and Fan](https://doi.org/10.1073/pnas.1701606114) distinguish total balance, matched singular modes and reversed beams under reciprocity for linear thermal emitters. [Guo and Fan](https://doi.org/10.1103/PhysRevLett.130.146202) treat unitary control of optical absorption and emission through majorization. Here the quantities are transition probabilities for a finite joint body and radiation shell.

## 2 · How much wrong-way traffic can hide a kind?

Write $L=R-F=\sum_i d_i(1-A_i)$. This is the occupied-to-occupied traffic, including reflection. For any set $J$ of kinds with total rank $d_J$,

$$
 h\sum_{i\in J} E_i\ \ge\ \max(0,d_J-L).
$$

At most $L$ of their output rows in trace weight can be supplied by occupied inputs. The bound is sharp for fixed absorption averages by placing as much emission as possible outside $J$ and applying §1.

Perfect absorption of **all** occupied inputs forces every available kind to be emitted at $E_i=d_i/h$, and requires $h\ge R$. For $m$ equal-rank kinds with a common absorption probability $A$, even one completely dark kind requires $A\le1-1/m$. Thus the amount by which absorption misses perfection must be compared with the fraction of channels claimed absent. For a dark set comprising almost all the ranks, the mean absorption must be correspondingly small.

**Exact forgetting.** Put $p(i|j)=T_{ij}/\mathrm{rank}(P_j)$. If this equals $c_i$ independently of $j$, the row sum gives $c_i=d_i/(h+R)$ for $i>0$. That is the precise force of the earlier forgetting lemma. It can be achieved by a Fourier matrix on the complete shell. The weaker inequality $|p(i|j)-E_i|\le\delta$ for all occupied $j$ gives

$$
 \left|E_i-\frac{d_i}{h+R}\right|\le \frac{R}{h+R}\delta .
$$

A test limited to selected frequencies or to the total amount of light does not establish this hypothesis. Even a small uniform absolute error can conceal a rare kind.

## 3 · An exactly reversible absorber with one dark output

Take $m\ge2$ equal-energy one-packet labels. The body has $m$ lower states and $h=m^2(m-1)$ upper states separated by the packet energy. The active shell consists of a blank with an upper state or one packet with a lower state. Let $g=m(m-1)$. The following is a permutation of its $m^3$ basis states. Indices start at one, except the blank label $0$.

1. Map $(i,1)$ to $(1,i)$ for $1\le i\le m$.
2. Map $(i,j)$ to $(0,(j-2)m+i)$ for $2\le j\le m$ and every occupied label $i$.
3. Send the first $g$ blank states bijectively to every lower state paired with labels $2,\ldots,m$. Fix the remaining blank states.

The three image sets are disjoint and exhaustive. Extend by identity on all other energy shells. A fixed time-independent generator exists by taking a Hermitian logarithm within each shell. It commutes with the bare total energy. This construction makes no locality or time-reversal assumption.

With the lower body uniformly mixed, the outgoing light is blank with probability $1-1/m$ and otherwise has label 1. This holds for **every** incident one-packet quantum state, including coherent superpositions. For fixed lower index the body stores the input in orthogonal states while the output radiation label is constant. With the upper body uniformly mixed and a blank input, the probability of a blank is again $1-1/m$, but the other probability $1/m$ is divided equally over labels $2,\ldots,m$. Thus

$$
 A_i=1-1/m,\qquad E_1=0,\qquad E_{i>1}=1/[m(m-1)].
$$

Even the yes or no question of whether light emerged forgets the entire input label including blank. The resolved output does distinguish a blank input from an occupied one. This saturates both the darkness threshold of §2 and its error bound at kind 1 with $\delta=1/m$.

If one **redistributes uniformly within the observed sector** between two contacts, the resulting classical transition matrix forgets all input labels exactly in two steps. This follows because after the first step the blank probability is common and every occupied column of the second step is identical. The redistribution is an extra operation.

For any run of contacts with **fresh blank packets**, label 1 is absent for every body state, even with arbitrary energy-preserving mixing inside the body between contacts. It can still emerge by conversion on an occupied input. A finite train can use a finite register of initially blank packets shifted one position per contact. This statement lasts until a packet is reused. An unlimited supply of new blanks would be an additional resource.

## 4 · How long can a closed system hide a return?

Keep the same radiation degrees of freedom inside a closed device. Now $U^k$ acts repeatedly on the same whole shell with no replacements or intermediate interventions. For a matched nonempty sector $P_i$ define $r=\mathrm{rank}(P_0 U P_i)>0$. Then some positive integer $k$ satisfies

$$
 \boxed{P_i U^k P_0\ne0,\qquad k\le1+\left\lfloor\frac{R-d_i}{r}\right\rfloor.}
$$

**Proof.** Let $V_j$ span the successive images of $`\mathrm{ran}\,P_0`$ under $I,U,\ldots,U^j$. If the first $s$ times are dark, every $V_j$ through $s$ is orthogonal to $`\mathrm{ran}\,P_i`$. For $1\le j\le s$, $UV_{j-1}$ is therefore orthogonal to $`U\,\mathrm{ran}\,P_i`$. Yet the projection of the latter space onto $V_j$ has dimension at least $r$ because $V_j$ contains $`\mathrm{ran}\,P_0`$. Those projected directions lie in $V_j$ orthogonal to $UV_{j-1}$. Hence $\dim V_j\ge\dim V_{j-1}+r$. Summing gives $h+sr\le h+R-d_i$.

The bound is sharp. Take $r$ separate cycles, each sending a state of kind $i$ to a blank, through $s$ other occupied states and back to $i$. The first return from blank is at $s+1$. The [integer replay](kinds.py) checks these cycles, all six-dimensional permutations for five choices of ranks, and the dark absorber above.

In continuous time a fixed finite Hamiltonian gives an even sharper distinction. The block $P_i e^{-itH}P_0$ is analytic in time. If the absorption block is nonzero at $t_0$, the emission block is nonzero at $-t_0$ by adjunction. It cannot vanish on any open positive interval. This gives no lower probability at a specified time. A return to the original sector may also be a recirculating incoming wave. Calling it outgoing radiation requires a separate identification of the measured channels.

## 5 · What must be checked at a falling edge?

For a genuinely reversed experiment, $d_i A_i(U)=h E_i(U^\dagger)$ always, as in [microcanonical reversal, equation 18](https://arxiv.org/pdf/1305.2259#page=5). If an antiunitary time reversal sends $U$ to $U^\dagger$, fixes the blank sector and sends $P_i$ to the matched outgoing sector $P_{\bar i}$, then $d_i A_i(U)=h E_{\bar i}(U)$. The required partner is the reversed channel. One must specify which background flows, external fields and angular labels also reverse. A symmetry that isolates a single radiation class from all other occupied classes likewise suffices by §1. Conservation of total angular momentum can still permit exchange between the body and the wave.

The falling-grain comparison searches local roots of a dispersion relation at a chosen frequency and separates them by the sign of radial group velocity. That supplies a kinematic range. It does not measure the transition $T_{0i}$, or prove that all roots form independent incoming channels of a single scattering experiment. Counting angular labels alone also omits the compatible body ranks.

If the incoming and outgoing channel lists differ, a square unitary requires equal **total** dimensions once all body and other sectors are included. With equal blank ranks the total occupied ranks must match. The forgetting proof then fixes probabilities by the **output** ranks. It cannot create an absent output label. A genuine deficit of output dimension would disprove the proposed closed channel list. A mismatch of angular names alone does not do so.

The decisive comparison is therefore a complete channel count in one conserved sector, plus either a measured absorption profile, a reciprocity proof, or a resolved forgetting test including the blank. None of these steps supplies a thermal population of the returning modes, a particular area coefficient or a required mass for safe passage.
