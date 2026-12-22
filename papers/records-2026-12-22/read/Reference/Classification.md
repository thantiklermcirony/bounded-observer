[All studies](../../ORDER.md) · [Original source](../../collection/Reference/Classification.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a single matter channel resolve the centre of the gauge group?

**The Bounded Observer · Daniel John Murray · Research draft · 22 December 2026**  
[Overview](README.md) · [Physical record](Record.md) · [Experimental comparison](Data.md) · [Checks](Checks.md)

## 1. The inverse problem

A charged particle taken round a loop can register a relative transport. A central holonomy, one that commutes with all group elements, acts by just a phase on an irreducible multiplet. Which particle lists allow a single repeated kind of charge to see every nontrivial central holonomy relative to the identity, while leaving room for ordinary charged masses? We mean a response in principle. No finite experiment resolves arbitrarily close phases with certainty.

We start **inside** four-dimensional quantum gauge theory. Use finitely many left-handed Weyl fields, conjugating right-handed ones. Let $V$ be a sum of $b\ge2$ complex blocks, with $n_a\ge2$ and $\sum n_a=L$. Assume the actual group acting on matter is
$$
G=S\left(\prod_{a=1}^b U(n_a)\right).
$$
This fixes the global quotient and the allowed phase lattice. A different quotient can change the answer. The axes are internal, unrelated to spatial dimensions.

The diagonal phases obey $\prod z_i=1$. Write $d(\lambda)=m(\lambda)-m(-\lambda)$ for the signed excess at an integer weight $\lambda$ modulo a common integer shift. Let $D=\sum_\lambda d(\lambda)z^\lambda$. Use the following three requirements.

1. **One repeated channel resolves the centre.** There is a weight with $|d|\ge3$ whose restriction to $Z(G)$ has trivial kernel. Characters at a weight and its opposite have the same kernel. The centre acts by a common phase within an irreducible representation. We count net weight multiplicity, which need not by itself count distinct multiplets. The lower bound is an empirical clue. Single-channel access is a proposed physical restriction. Multiple species could jointly resolve a centre none can resolve alone.
2. **Every block passes a hypothetical mass test.** For a vector fixed in any one block, the remaining torus sees a partner of opposite weight for every nonzero charged weight, with matching multiplicities. This is necessary for ordinary full-rank invariant bilinears on that charged sector. Within a block the choices are equivalent. Across blocks they are separate tests. Only the weak choice corresponds to the usual Higgs vacuum. See §6.
3. **Every nonabelian force has the one-loop asymptotic-freedom sign** with the counted matter active. For the generator $\mathrm{diag}(1,-1)/2$ on a pair in a block of size $k$, put $`T=\mathrm{Tr}\,H^2`$ for that generator $H$. We require $2\sum_{\rm Weyl}T+\sum_{\rm complex\ scalars}T<11k$. See [Luo, Wang and Xiao, Eq. 30](https://arxiv.org/pdf/hep-ph/0211440#page=3) and the [previous normalization](../Matter/Selection.md). No analogous condition is imposed on the abelian coupling. This ultraviolet assumption is stronger than finite-energy data.

**Classification.** Up to overall conjugation the blocks must have sizes $3+2$. Put $\Delta=\prod_i(1-z_i)$ and $t=\det V_{\rm weak}$. Every possible signed character has one of the forms
$$
D=\Delta P(t),\quad
P=3,\quad 4,\quad 5,\quad\text{or}\quad 3\pm(t^n+t^{-n}),\quad n\ge1.
$$
The first three give copies of the fifteen-component Standard Model pattern. The rest add two shifted coloured doublets and their associated charges. The list is exact at the level of the stated requirements. Neutral singlets, conjugate pairs, and finer dynamical and global anomaly questions need additional checks. The [collider comparison](Data.md) gives an extra conditional selection among the entries. The [previous argument](../Matter/Selection.md) assumed interchange of all axes. We have changed two premises, so this is an alternative derivation with a different domain.

## 2. Why only five internal axes survive

Write $S_a$ for the sum of exponents of the repeated weight in block $a$. A central element is a tuple of scalars $u_a I_{n_a}$ with $\prod u_a^{n_a}=1$. Two torus characters with rows $(n_a)$ and $(S_a)$ must have trivial joint kernel. Three or more blocks leave a nonzero continuous kernel. With two blocks the absolute determinant is the covering degree, hence
$$
|n_1 S_2-n_2 S_1|=1 .
$$
This follows directly by lifting phases to $\mathbb R^2/\mathbb Z^2$ and taking the lattice index. In particular the sizes are coprime. The repeated weight must vary in each block, since constancy in one would make its size divide the determinant.

Fix two axes in a block. Normalize that pair of integer exponents to $(r,0)$ and call the remaining $L-2$ entries $y$. Write $A_r(y)=d(r,0,y)$. Fixing a vector on any remaining axis sets its phase to one. Since the zero residual character cancels automatically by antisymmetry, requirement 2 says **every coordinate line of $A_r$ sums to zero**.

For a chosen point $a$ split the support according to which coordinates differ from $a$. The signed sum on the cell with difference set $S$ is $(-1)^{|S|}A_r(a)$. Indeed changing one equality into an inequality negates the sum by the zero-line property. Thus

```math
\|A_r\|_1\ge 2^{L-2}|A_r(a)|.
```

The Weyl index cost in this block obeys

```math
11k>C_k=2\sum_{\rm Weyl}T\ \ge\
\tfrac14\sum_{\lambda}|d(\lambda)|(\lambda_i-\lambda_j)^2
=\tfrac12\sum_{r>0} r^2\|A_r\|_1 .
```

Here opposite signs contribute equally to the absolute sum. A single physical excess contributes twice to that sum through the two opposite labels. In a smallest block take a pair where the repeated weight differs. Its cost is at least $3\cdot2^{L-3}$. This exceeds $11L/2$ from $L=7$ onward. [Lean checks for the line bound and the cutoff](../../collection/Reference/Lines.lean)

Four axes split only as $2+2$. Six axes in two blocks split as $2+4$ or $3+3$. None are coprime. That leaves **five, split three and two**. A normalized generator internal to a block is different from a spatial axis. No Euclidean geometry has been used to count them.

## 3. Why only determinant shifts survive

At five axes the cost of a nonzero positive slice is at least $4r^2$. A tripled difference of magnitude two would cost 48, above either ceiling. The repeated weight therefore has width one inside each block. Permutations *inside* a block put a tripled difference of one on any chosen pair. That costs at least 12. Even one extra difference of two would take the weak cost to 28, above 22. A difference of three alone is too expensive in either block.

The colour ceiling 33 might still admit difference two. Normalize the weak pair to $(s,0)$ and let
$$
f_s(j,k)=d(j+2,j,k,s,0),\qquad s=1,0,-1 .
$$
This is just a reindexing of one colour slice. Weak exchange, inversion with the two within-block exchanges, and deletion of the first weak axis yield respectively
$$
f_{-1}(j,k)=f_1(j+1,k+1),\quad
f_1(j,k)=-f_1(-1-j,1-k),\quad
f_0=-f_1-f_{-1}.
$$
If the slice is nonzero, $f_1$ is nonzero. Its nonempty rows in $j$ occur in pairs since $j=-1-j$ has no integer solution. Summing over $k$ gives zero in each row. Every nonempty row therefore costs at least two in absolute sum. Both $f_1$ and $f_{-1}$ cost at least four. The leftmost and rightmost rows of their combined support belong to only one of the two translates, so $f_0$ costs at least four as well. Now $`\|A_2\|_1\ge12`$. The colour cost is at least $12+2\cdot12=36>33$. This disposes of the last wide slice.

All five restrictions vanish. In the integral Laurent ring with $\prod z_i=1$, the factors $1-z_i$ are distinct primes up to units. Setting any $z_i=1$ leaves a Laurent ring. Thus $D=\Delta P$ by [the factor argument](../Matter/Selection.md). Maximum exponent differences add in a product, since leading homogeneous pieces multiply in an integral domain. In each block $\Delta$ already has maximum difference one. Applying this to either order of each pair forces every term of $P$ to be constant *within* blocks. Modulo the overall shift this leaves only $t$. Inversion sends both $D$ and $\Delta$ to their negatives, so $P=\sum p_j t^j$ with $p_{-j}=p_j\in\mathbb Z$ and finite support.

## 4. What remains of the particle list

Use the central circle $(z^{-2}I_3,z^3 I_2)$, $t=z^6$, so the integer charge is $q=6Y$. The two exponent patterns nonconstant in both blocks are the quark doublet and its conjugate, including the possible shifts. Their central charges are $6j\pm1$. Faithfulness places the triple at $j=0$. Choose the overall sign so $p_0=g\ge3$.

To see all the coefficients, let $x,y$ denote the colour triplet and antitriplet characters, and $w$ the weak doublet character on the simple factors. Expansion gives
$$
D=(z^{-3}-z^3+zx-z^{-1}y)(w-z^3-z^{-3})P(z^6).
$$
At each listed charge the signed coefficient counts the irrep minus its conjugate. The conjugate of the first two rows is implicit. The last two rows contain both signs as $j$ varies.

| Representation | $q$ | Coefficient |
|---|---|---|
| $(3,2)$ | $6j+1$ | $p_j$ |
| $(3,1)$ | $6j-2$ | $-(p_j+p_{j-1})$ |
| $(1,2)$ | $6j-3$ | $p_j-p_{j-1}$ |
| $(1,1)$ | $6j$ | $p_{j-1}-p_{j+1}$ |

Write $A=\sum |p_j|$ and let $C,W$ be minimum doubled colour and weak indices. Sum absolute irrep multiplicities once per conjugate pair. Additional fields can only increase the costs.
$$
W=3A+\tfrac12\sum_j|p_j-p_{j-1}|,\qquad
C=2A+\sum_j|p_j+p_{j-1}|.
$$
The variation term in $W$ costs at least $g$ because the sequence goes from zero through $g$ to zero. Hence $22>W\ge4g+6\sum_{j>0}|p_j|$. This proves the list in §1. The ordinary family has $`(3,2)_1,(\bar3,1)_{-4},(\bar3,1)_2,(1,2)_{-3},(1,1)_6`$, with integer subscripts $6Y$. The dimensions sum to 15. It includes a left-handed neutrino. A neutral singlet is invisible to this calculation.

**Existence at the stated level.** For a constant take $g$ copies of the even exterior algebra of $V$, omitting the neutral endpoint if desired. For a shifted pair add the two even exterior algebras twisted by $t^{\pm n}$ for the plus sign, or the two odd ones for the minus sign. Each complete copy costs four per block. Even five leave room for a complex defining scalar in each block. Some conjugate pairs can cancel from the net counts. On restriction $V=1\oplus U$, either exterior parity becomes $\Lambda^\bullet U$. Since $\det U=1$ its dual is equivalent, and opposite twists pair. This verifies the required restriction. Local linear and cubic anomaly sums cancel because $\Delta$ vanishes to fifth order at the identity. Each complete copy has four weak doublets.

## 5. A second measurement in principle

The trace $H=\sum_{\rm Weyl}q^2$ counts every internal component once. It is the curvature at zero of the unnormalized phase response $\sum_{\rm Weyl}(1-\cos(q\theta))$. It also contributes $H/54$ to the one-loop coefficient for ordinary hypercharge $Y$. The abelian normalization is fixed above.

| Signed spectrum | Minimum $C$ | Minimum $W$ | Minimum $H$ |
|---|---:|---:|---:|
| $g=3,4,5$ | $4g$ | $4g$ | $120g$ |
| $3-(t+t^{-1})$ | 16 | 20 | 1560 |
| $3+(t+t^{-1})$ | 20 | 18 | 1644 |
| $3\pm(t^n+t^{-n}),\ n\ge2$ | 20 | 20 | at least 1740 |

For $n=1$ the row sums give $42|p_0|+1242|p_1|+60|p_0+p_1|+18|p_0-p_1|$. For $n\ge2$ the two outer doublets alone cost at least $6(13^2+11^2)$. The thresholds $H<1560$ for removing shifts and $H<480$ for three copies are sharp as algebraic bounds on the net spectrum. [Formal arithmetic](../../collection/Reference/Trace.lean) · [Independent direct counts](../../collection/Reference/weights.txt)

No measurement of $H$ over all energies is being assumed. Heavy thresholds outside an experiment can hide contributions. The [Higgs and Z comparison](Data.md) uses different inputs.

## 6. The two largest physical assumptions

**A common record.** A single central character can resolve the whole centre exactly when it generates its character lattice. The [record model](Record.md) makes one transition using the same charge. A finite battery does not give an observer access to all fluxes. Even the central charges 2 and −3 together generate the integers while neither does separately. Requiring a single channel has content beyond the existence of observation.

To see what breaks, set $V=A\oplus B$ with equal blocks of size $k=2$ or $3$ and $t=\det B$. Take
$$
a\big[t\Lambda^{\rm even}V\oplus t^{-1}\Lambda^{\rm odd}V\big],
\qquad (k,a)=(2,3)\ \text{or}\ (3,2).
$$
The signed difference is $a(t-t^{-1})\Delta$ since $L$ is even. All restrictions pair. Costs per block are 12 and 32 respectively. The first model has a mixed triple. The second has a fourfold weight constant on each block and no mixed triple. Neither centre can be resolved by one character. [Checks](../../collection/Reference/weights.py)

**The other direction of breaking.** With $`\chi\in\Lambda^2 V,\ \psi\in V^*`$ and a hypothetical defining vector $v$, the ordinary family gives

```math
\Lambda^2 U\oplus(v\wedge U)\oplus U^*\oplus 1,\qquad U=v^\perp.
```

The wedge pairing on the six is symmetric and nondegenerate, and the two fours pair. Fourteen components acquire a mass in this example, with one neutral mode left over. The contractions $\epsilon\chi\chi v$ and $\chi\psi v^\dagger$ work in either direction. The coloured choice leaves a different group and a different neutral state. It is a hypothetical test, with no evidence here for a physical coloured condensate. In an actual model the coloured couplings to both quark pairs and quark-lepton pairs can mediate proton decay. See [Döršner et al., Eqs. 12–16](https://arxiv.org/pdf/2404.09021#page=2).

Removing the second test while retaining the first is a real loophole. Take four ordinary families with four neutral singlets and shift $Y$ by $3(B-L)$ in just one family. The three ordinary copies then supply the triple. The fourth obeys the weak mass test and ordinary anomaly checks, with $q=(7,-10,-4,-21,24,18)$ in the order $Q,u^c,d^c,L,e^c,N^c$. Both indices are 16. The mixed charges fail the mirrored-shift requirement. [Earlier construction](../Matter/History.md)

The result identifies a restriction on possible charged spectra within a known gauge framework. It does not derive that framework, the existence of matter, or the central and mass tests from finite observation.
