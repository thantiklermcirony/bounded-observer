# How much of a reference frame must the apparatus keep?

**Daniel John Murray · Bounded Observer R541 · Local paper proof**

[Selection theorem](Motion.md) · [Frame tests](frames.py) · [Results](frames.txt) · [Compressed cycles](cycles.py)

The ring order in [Motion](Motion.md) treats the thirteen labels differently. Where did that order come from? We ask how many distinguishable classical frame settings are needed if relabeling the inputs must relabel the entire experiment. We also ask whether internal quantum states can reduce that cost.

## 1. Cost being counted

Let $S_{13}$ permute the labels, hence act on the $M$ lists. A classical frame $f$ selects a Hermitian generator $H_f$. Each list has a $d$-dimensional internal space on which relabeling acts trivially. Require covariance $H_{gf}=P_g H_f P_g^\dagger$ with $P_g$ the list permutation tensored with identity. Every frame must satisfy the stationary requirement (1) of [Motion](Motion.md). Count the frame settings in one orbit. There is no assumption that the frame is sampled uniformly, or even changed during the experiment. This counts distinguishable configurations in that architecture. It is not a lower bound on the memory of a hardwired device with physically distinguished labels.

Let $G$ be the stabilizer of $f$. Its order determines the orbit size $13!/|G|$. Conversely if $H$ commutes with $G$, the coset frame $gG$ can use $P_g H P_g^\dagger$. We therefore maximize $|G|$.

**Freeness.** Within each energy space, evaluation at any list is a scaled isometry by (1). In particular it is injective. An element of $G$ fixing one list leaves the value of each eigenvector there unchanged. It must fix that whole energy space, hence every vector. The action on $k$-subsets is faithful for $`0<k<13`$, so the permutation is the identity. Thus $G$ acts freely on lists and $|G|$ divides $M$.

## 2. A single state at each list

When $d=1$, the spectrum is simple. Every symmetry is diagonal in the energy basis, so $G$ is abelian. Here $1287=3^2\cdot11\cdot13$ and $715=5\cdot11\cdot13$. If two distinct primes in the relevant factorization divide $|G|$, commutativity gives an element of their product order. No permutation of thirteen letters has any of the resulting orders, as its disjoint cycles would require too many letters. Thus $|G|\le13$.

A cyclic relabeling of all thirteen letters acts freely. The [explicit construction](cycles.py) attains order 13 even on the minimum-edge ring. Store a segment of 99 omitted masks for eight inspections, or 55 for nine. Repeat the segment under successive cyclic shifts of the thirteen labels, by 11 or 3 respectively. All masks are visited once and consecutive lists differ by exchanging one label. Translation by a segment is a relabeling and preserves a constant directed hopping $iw$ with its adjoint in reverse. Since $M$ is odd, the full turn is $\pm i$. No tree of spatial positions is used. The ordering of the labels is a physical input.

In fact **every** minimum-edge solution from [Motion](Motion.md), at any internal dimension, still satisfies $|G|\le13$. Its symmetries induce automorphisms of a simple cycle. A reflection of an odd cycle fixes a vertex and is disallowed by freeness. The remaining rotations form a cyclic group. The scalar construction with spectator internal states attains the bound.

## 3. If more connections are allowed

For an unrestricted Hermitian generator, the optimum changes at a particular multiplicity.

| Lists | Internal dimension $d$ | Largest stabilizer | Smallest frame orbit |
|---|---:|---:|---:|
| Eight of thirteen | 1 or 2 | 13 | 479,001,600 |
| Eight of thirteen | at least 3 | 39 | 159,667,200 |
| Nine of thirteen | 1 through 4 | 13 | 479,001,600 |
| Nine of thirteen | at least 5 | 55 | 113,218,560 |

**Order bound.** For a group order dividing 1287 and divisible by 11, the number of Sylow 11-subgroups divides 117 and equals one modulo 11. Only one is possible. Its normalizer in $S_{13}$ has size $11\cdot10\cdot2$ from affine transformations on eleven letters and permutation of the other two. The group order then divides 11. Without 11, any factor 13 forces a unique Sylow 13-subgroup (the number divides nine), so the order divides both $13\cdot12$ and 117, hence 39. For a divisor of 715 with a factor 13, the number of Sylow 13-subgroups divides 55 and equals one modulo 13. Again it is one. The order divides both $13\cdot12$ and 715, hence 13. The other possibilities divide 55. Thus the only candidate exceeding 13 is respectively 39 or 55.

Write these exceptional orders as $pr$ with $(p,r)=(13,3)$ or $(11,5)$. The order-$`p`$ subgroup is normal. An order-$`r`$ element acts on it by a nontrivial automorphism since order $pr$ cannot occur for a permutation here. The action on lists is free, so the permutation operator of a generator of order $p$ has a primitive $`p`$th root among its eigenvalues. Some energy space contains a vector for this root since the Hamiltonian commutes with that operator. Applying the order-$`r`$ element generates $r$ different root eigenvalues in the same energy space. Its dimension is at least $r$. List evaluation is injective into dimension $d$, forcing $d\ge r$.

**Attainment.** Act on $p$ letters by $x\mapsto 3^t x+b$ modulo $p$, with $t$ modulo $r$ and $b$ modulo $p$. Fix the remaining letters. For eight inspections, a nontranslation has one fixed letter and four 3-cycles. No eight-set is invariant. For nine, it has three fixed letters and two 5-cycles, which cannot form an invariant nine-set. Nonidentity translations also fix no list. Thus the action is free.

Here is a construction showing why $r$ internal dimensions suffice. Label the list orbits by $i$ modulo $B=M/|G|$ and the lists in each orbit by $g\in G$ with the left action. For irreducible unitary representations $R$ of dimension $s$, use the $r$ scalar characters of the multiplier and one $r$-dimensional representation for each orbit of nonzero translation frequencies under multiplication by 3. Explicitly, on that frequency orbit the translations act by diagonal characters and the multiplier permutes their $r$ entries cyclically. Each such representation is irreducible because the translation characters are distinct and the permutation is transitive. Different orbits are inequivalent. The sum of the squared dimensions is $r+((p-1)/r)r^2=pr$.

For $d\ge r$ use $ds$ isometries $V_{uv}$ from dimension $s$ to $d$ defined by $e_j\mapsto e^{2\pi ivj/s}e_{j+u\bmod d}$, $`0\le u<d`$, $`0\le v<s`$. Their Hilbert–Schmidt inner products vanish for distinct pairs. Give a separate energy to each image of

$$
 \xi\longmapsto\frac1{\sqrt M}\sum_{g,i}e^{2\pi i t i/B}|g,i\rangle\otimes V_{uv}R(g^{-1})\xi
$$

for $`0\le t<B`$, all representations and all pairs. Every list evaluates to a scaled isometry. Left translation preserves each image. Orthogonality follows by summing the Fourier phases, then averaging $V^\dagger V'$ between the representations. The average intertwines them, hence vanishes for inequivalent irreducibles and is the scalar normalized trace for identical ones. The dimensions sum to $Bd\sum_R s^2=Md$. This proves attainment. The [replay](frames.py) checks the group actions exactly and tests the local bases numerically for $d=r,r+1$.

The extra states here accommodate a symmetry of a chosen inspection system. The appearances of 3 and 5 depend on thirteen positions, eight or nine inspections, trivial relabeling on the internal factor, and the requirement for every stationary state. No elementary particles or physical spatial dimensions have been selected.

For prior work on the combinatorics of symmetric cycles see [Gregor, Merino and Mütze](https://arxiv.org/abs/2205.08126). The two finite cycle certificates above are supplied directly. The group argument uses standard Sylow theorems and finite-dimensional representation theory.
