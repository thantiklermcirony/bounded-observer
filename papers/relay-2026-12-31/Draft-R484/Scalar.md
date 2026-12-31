# Measuring the multiplication law when motions commute up to phase

**Daniel John Murray · Bounded Observer · R484 · 31 December 2026 · Written proofs and finite checks**

[Main paper](Main.md) · [Memory criterion](../Draft-R481/Capacity.md) · [Swap measurement](../Draft-R483/Calibration.md) · [Calculation](scalar.py) · [Results](scalar.txt)

Two devices can agree on every squared trace overlap and still differ on whether they can protect a qubit. Here we give an exact reconstruction for one class of reversible motions. The simplest case needs just one additional average to determine the memory size. The extension allows unequal frequencies of the internal sectors, even an infinite set of different motions on a finite carrier.

## 1. Which assumptions can the reader check?

Take a fixed finite list of reversible steps on a $D$-level carrier, $D\ge2$. Their matrices come from the [exchange representation](../Draft-R481/Six.md). The reader can implement chosen words, including the empty one, in parallel on separate carriers. Repeated letters implement the same operation up to scalar phase. The reader has maximally mixed starts, permutations, projective swap parity measurements with the Lüders update, extra local mixed carriers and classical records. We consider exact probabilities. A fluctuating ensemble of different operations can invalidate these tests.

For words $u,v$ write
$$
 p(u,v)=|\mathrm{Tr}(U_u^\dagger U_v)|^2/D^2 .
$$
This is the expected product of a swap sign before and after the two words. Equality $p=1$ is precisely equality up to scalar phase by equality in the matrix Cauchy–Schwarz inequality. Call such an equivalence class a ray. Test $p(ij,ji)=1$ for each pair of generator labels. Passing these tests makes all word rays commute under composition. It leaves the matrices free to commute up to phases. Failure takes the device outside this section's class.

**Orthogonal case.** Start at the identity and append each generator to every new ray found. Keep one representative per ray. A comparison strictly between zero and one rules out pairwise orthogonal distinct rays. Otherwise at most $D^2$ distinct rays are possible by orthogonality in the matrix space. Closure of this finite list certifies the condition for all words by induction. A finite monoid of invertible rays is a group, since positive powers give inverses. Thus no group size or commutativity assumption is hidden in the input. Denote the resulting finite abelian group by $G$, its size by $a$, and use additive notation.

**General case.** For the extension in Sections 5 and 6 we require only projective commutation. Take $G=\mathbb Z^k$ for $k$ generators, with a fixed ordered product for each exponent vector. Negative exponents can be admitted mathematically. Every finite comparison below can use forward operations. For radical labels in the comparison, add one common vector in $D\mathbb Z^k$ large enough to make every coordinate nonnegative, including the translated origin. This vector is itself radical by the determinant argument below. Each word acquires one common unitary factor and an individual phase. The factor cancels out of the trace overlaps, the phases cancel in each closed product and the pair magnitudes stay fixed. Commutator phases are unchanged as well. This argument only shifts the labels being compared. It does not implement a general inverse gate. We no longer assume that different labels have different rays.

## 2. The missing phase can be inferred up to one common conjugation

Define the phase $\beta$ by
$$
 U_gU_h=\beta(g,h)U_hU_g.
$$
It is independent of all choices of scalar phase. Moving a product past another operator shows that $\beta$ is multiplicative in each argument. It is one on the diagonal, $\beta(h,g)=\overline{\beta(g,h)}$, and $\beta(g,h)^D=1$ by taking determinants. Such a function is called an alternating bicharacter. Put

```math
 R_0=\{g:\ \beta(g,h)=1\ \text{for every }h\}.
```

We call this subgroup the radical. Its members have lifts commuting exactly with every motion. Conjugating $U_g$ by another motion and taking the trace shows that $`\mathrm{Tr}\,U_g=0`$ outside $R_0$.

**How to read $`\mathrm{Re}\,\beta`$.** For paths $I,U_g,U_h$ the [R483 four-sign experiment](../Draft-R483/Calibration.md) has expectation

```math
 \frac{T+K}{2D^3},\qquad
 K=\mathrm{Re}\,\mathrm{Tr}(U_g U_h^\dagger U_g^\dagger U_h)
   =D\mathrm{Re}\,\beta(g,h).
```

Here $T$ is the real part of the product of the three cyclic pair traces. If either $p(0,g)$ or $p(0,h)$ is zero then $T=0$. Otherwise both labels are in the radical and $\beta=1$ is already known. Thus the procedure works even in the nonorthogonal case. The tests use two successive adjacent swap signs at each end. They do not read an absolute phase on any one path.

**Why there is just one orientation choice.** If two bicharacters have equal real parts, fix $g$ and consider their two characters of $h$. At each $h$ the values agree or are inverse. Each equality condition defines a subgroup, and two proper subgroups cannot cover a group. Indeed the sum of a member exclusive to each belongs to neither. Thus an entire row agrees or an entire row is inverted. Now apply the same argument to the subgroups of $g$ on which the whole rows agree or are inverse. The tables agree everywhere up to simultaneous complex conjugation.

**Short tests suffice.** The real parts on generators and sums of at most two generators in each argument suffice, even when $G$ is infinite. If all generator entries are real, they already determine the table. Otherwise choose a nonreal pivot $\beta(i,j)$ and choose one of its two orientations. Knowing a nonreal unit $z$, the pair $`\mathrm{Re}\,w,\mathrm{Re}(zw)`$ determines $w$ by solving for its imaginary part. Apply this first with the pivot in row $i$, then with its inverse in row $j$. This determines column $j$ too. To read row $h$, use its entry in column $j$ if nonreal. Otherwise row $h+i$ has a nonreal entry there. Read that row and divide by row $i$. This uses $O(k^2)$ settings, counting exact means, with no guarantee of stable inversion near a real pivot.

## 3. Orthogonal rays determine a sharp memory trade

Write $r=|R_0|$. For the unknown-history task of [R481](../Draft-R481/Capacity.md), with one unreported word, all outputs and unrestricted encoders and decoders, the algebra and its representation satisfy
$$
 \mathcal A\simeq\bigoplus_{j=1}^{r} M_n(\mathbb C),\qquad
 n=\sqrt{a/r},\qquad m=\frac{D}{rn}=\frac{D}{\sqrt{ar}}.
$$
Each block acts as $M_n\otimes I_m$. In particular $n,m$ must be integers. A single quantum memory has maximum dimension $m$. There are at most $r\lfloor m/d\rfloor$ different classical labels each carrying an arbitrary state of dimension $d$, and that bound is attainable. These are available sizes given the encoding and decoding access. The swap reader alone need not implement those encoders.

**Proof.** The $a$ chosen matrices form an orthogonal basis of their span. The span is a unital star algebra by closure up to phases. Conjugating a basis matrix by another multiplies it by a character. Consequently the center is spanned by the $r$ radical lifts. These commuting lifts can be rephased to give an ordinary representation of $R_0$. Choose a cyclic decomposition, choose one lift of each generator and take a scalar root to make its required power the identity. Use the ordered products as the new lifts. Their character projections
$$
       P_\chi=\frac1r\sum_{z\in R_0}\overline{\chi(z)}U_z
$$
each have trace $D/r$ since every nonidentity lift is traceless. They are $r$ nonzero mutually orthogonal projections summing to identity, hence minimal central projections. In each sector one matrix $P_\chi U_g$ per coset of $R_0$ spans. Their expansions have disjoint supports in the original orthogonal basis and are nonzero. Thus each simple algebra has dimension $a/r=n^2$, acting on a space of dimension $D/r=nm$. The stated capacities follow by the R481 packing criterion.

**Only one extra number for the capacity.** Take $g,h$ independently uniform on the finite ray list. Averaging a nontrivial character gives zero and a trivial one gives one, so

```math
 \mu=\mathbb E_{g,h}\mathrm{Re}\,\beta(g,h)
     =r/a=1/n^2 .
```

Draw two labels, report one if either is the identity, and otherwise report $2D^2$ times the four-sign product. This is an unbiased score for $\mu$. Its magnitude can be as large as $2D^2$. Even when the pair table alone leaves a choice, $\mu$ gives $n$ and $m=D/(a\sqrt\mu)$. For a pure classical memory of size $c=rm$ the exact trade is

```math
                         c\,m=D^2/a.
```

Changing the composition law can redistribute these two capacities while preserving every pair reading.

| Four-level generators | Rays $a$ | Radical $r$ | Mean $\mu$ | Quantum dimension $m$ | Pure classical labels $c$ |
|---|---:|---:|---:|---:|---:|
| $Z\otimes I,\ I\otimes Z$ | 4 | 4 | 1 | 1 | 4 |
| $Z\otimes I,\ X\otimes I$ | 4 | 1 | $1/4$ | 2 | 2 |

Here $X,Z$ are the Pauli matrices. In the second row the second qubit is untouched, even though the pair data coincide with those in the first row. Applying the **same** hidden word on $b$ carriers raises the commutation phases to their $`b`$th powers. Different rays stay orthogonal. Use $D^b$ in place of $D$ and the radical of $\beta^b$ in the formula. For the second row the capacity is $2\cdot4^{b-1}$ for odd $b$ and $4^{b-1}$ for even $b$. Independent arbitrary words on the $b$ carriers instead give $2^b$ by the direct product of the ray groups.

## 4. What this classifies, and what it leaves free

For the labelled orthogonal case the reconstructed ray multiplication table, $D$ and $`\mathrm{Re}\,\beta`$ determine the implementation up to a common unitary basis change, path phases and a possible simultaneous complex conjugation. To see this, first orient the two tables alike. Choose a cyclic decomposition of $G$, normalize each generator lift's power to identity and define lifts in that fixed order. Products of such lifts are reduced by interchanging generators using $\beta$ and removing whole powers. The two implementations therefore have identical multiplication and adjoint tables in the chosen bases. The resulting algebra isomorphism preserves trace. A trace-preserving isomorphism of finite matrix star algebras in these representations is spatial. Match the minimal central blocks, match orthonormal bases on the range of the first diagonal matrix unit of each, then use the other matrix units to transport those bases. Equal traces ensure the basis sizes match.

Conversely these three ambiguities preserve all transcript probabilities with our real controls. Common basis changes commute with the controls, path phases cancel in conjugations, and simultaneous entrywise conjugation leaves every real probability unchanged. This statement excludes coherent superpositions of differently phased word choices and independent calibrated complex operations. The algebra construction also works in reverse. Given a finite abelian group and an alternating bicharacter, take the formal basis indexed by group elements with the ordered multiplication just described. The crossing factors are multiplicative in each exponent modulo its order, so multiplication is associative. Left multiplication acts by unitary monomial matrices on this basis and has zero trace away from identity. The preceding proof gives $r$ equal simple blocks of size $n$. Taking $m$ copies of each simple representation scales the regular trace by $m/n$ and realizes every allowed $D=rn m$ with orthogonal rays.

## 5. Unequal sector weights and infinite sets of motions

Use $G=\mathbb Z^k$ and its radical from Section 2. Since $D G\subseteq R_0$, the index $[G:R_0]$ is finite. The radical has a basis $b_1,\ldots,b_k$ of integer vectors. Pick lifts of its basis and extend to a homomorphism $U_z$ on $R_0$ by commuting products. They differ from any other ordered representatives only by phases. Simultaneously diagonalize the basis lifts. Write $\chi_1,\ldots,\chi_s$ for their distinct joint characters. On each joint eigenspace, the coset representatives of $G/R_0$ span the image algebra. They are nonzero and mutually orthogonal there, since conjugating a nonradical lift within that eigenspace still forces its trace to vanish. The center in this space is scalar by the same character argument as above. The distinct eigenspaces are separated by central projections obtained by polynomial interpolation of the commuting basis lifts. Hence all sectors again have common block size

```math
             n=\sqrt{[G:R_0]},\qquad
             M=D/n=\sum_{j=1}^s m_j,\qquad
             \tau(z)=\mathrm{Tr}\,U_z=n\sum_j m_j\chi_j(z).
```

The $m_j$ need no longer agree. The index can be computed from the oriented phase table on the finite quotient $G/DG$. The orientation choice is irrelevant to the radical. The lattice generators and a lift for each can be fixed before the next measurements.

For instance the order-three diagonal generators with eigenvalue multiplicities $(0,3,3)$ and $(4,1,1)$ at $1,\omega,\omega^2$, $\omega=\exp(2\pi i/3)$, have $D=6$. Each has trivial $\beta$ and trace magnitude three at both nonidentity powers. All squared pair readings agree. Yet the largest protected dimensions are three and four. Their three-path $T$ values on $I,U,U^2$ are $-27$ and $27$, respectively. Thus a new test is needed beyond the commutator alone.

### A finite filter built from pair readings

For each radical basis vector $b_i$ measure
$$
                f_i(l)=|\tau(l b_i)|^2=D^2p(0,l b_i).
$$
This is a sum of powers of distinct unit-modulus frequencies with positive weights. The frequencies are exactly the distinct ratios $\chi_j(b_i)/\chi_t(b_i)$. They need not be roots of unity. Their count $h_i$ is at most $M(M-1)+1$. Form the matrix $`(f_i(v-u))_{0\le u,v\le h}`$, using $f_i(-x)=f_i(x)$, and increase $h$ until it is singular. This is the Gram matrix of the monomials $1,X,\ldots,X^h$ on these frequencies with the stated positive weights. A polynomial of degree less than $h_i$ cannot vanish on the whole set. Thus the first singularity occurs at $h=h_i$, and the null vector with top coefficient one gives precisely the monic polynomial $P_i$ with those frequencies as simple roots. Only $0\le l\le h_i$ is required. The polynomial has real coefficients since the frequency set is conjugation invariant.

The frequency one occurs and each root occurs once in $P_i$. Divide by $X-1$ and normalize the quotient to be one at $X=1$. Use the coefficients as signed weights on powers $0$ through $h_i-1$. Their product across axes gives weights $w(z)$ on the corresponding box of radical labels. By construction
$$
             \sum_z w(z)\chi_j(z)\overline{\chi_t(z)}=\delta_{jt}.
$$
No assumption of uniformly sampling a continuous group is needed.

### Reading the moments

For $1\le l\le M$ use closed products
$$
 C_l(z_1,\ldots,z_l)=\prod_{j=1}^l\mathrm{Tr}(U_{z_j}^\dagger U_{z_{j-1}}),
 \qquad z_0=z_l .
$$
Their phases are invariant under arbitrary scalar choices for the individual lifts. Expand the traces and sum with the filter independently at each position. Only equal character labels survive around the entire cycle. Therefore

```math
      n^{-l}\sum_{z_1,\ldots,z_l}\left(\prod_j w(z_j)\right)
                  \mathrm{Re}\,C_l(z_1,\ldots,z_l)
             =\sum_j m_j^l .
```

Newton's identities recover the multiset of the $m_j$ padded by zeros to size $M$. In particular all R481 capacities follow. At most $M+1$ active word slots per product suffice, with extra local ancillas for synthesis. This is a finite exact procedure. The number of settings, word lengths and magnitudes of coefficients can be large. Near coincidences of frequencies can be arbitrarily hard to distinguish with finite precision.

To obtain $`\mathrm{Re}\,C_l`$, make $l$ odd by repeating one slot label if needed, which multiplies the product by $D$. The case $l=1$ is known. With $V=\bigotimes_j U_{z_j}$ let $P$ shift slots one place to the right and $H_l=(P+P^\dagger)/2$. The [real swap synthesis](../Draft-R483/Bundle.md) prepares and measures $H_l$ in the signed sense, restoring all known scale factors in the weights. Then

```math
 \mathrm{Tr}(P V P^\dagger V^\dagger)=C_l,\qquad
 \mathrm{Tr}(P V P V^\dagger)=D,\qquad
 2\mathrm{Tr}(H_l V H_l V^\dagger)=D+\mathrm{Re}\,C_l.
```

The first equality closes each slot separately. For the second, in the joint eigenbasis only basis strings fixed by the double shift contribute. Odd length forces these to be constant strings, on which all phases cancel. The other two terms in the expansion are complex conjugates.

## 6. Identifying the motions beyond their memory sizes

There is a more demanding uniqueness statement if arbitrary finite parallel word tests are available. It applies also to the nonorthogonal case and compares fixed labelled devices. For the odd cycles above let $L_l=(P-P^\dagger)/(2i)$. Then $`\mathrm{Tr}(L_l V H_l V^\dagger)=\mathrm{Im}\,C_l/2`$. While $L_l$ alone is imaginary, $L_l\otimes L_{l'}$ is real symmetric and available by [the same synthesis](../Draft-R483/Bundle.md). Paired with $H_l\otimes H_{l'}$ at input, it gives the product of the two imaginary parts divided by four. Thus all imaginary parts are determined up to one overall sign, including zeros.

If the commutation table has a nonreal entry, take the right cycle on $I,U_g,U_h$ at that entry. Here $\mathrm{Tr}(P V P^\dagger V^\dagger)=0$ and $\mathrm{Tr}(P V P V^\dagger)=D\beta(g,h)$ by multiplying around the double shift. Its $L_3,H_3$ reading is $`D\mathrm{Im}\,\beta(g,h)/2`$. Pairing with a radical cycle ties their two orientation choices together. If the table is real, simultaneous conjugation already preserves it. In either case a single simultaneous conjugation, if necessary, makes both the phase table and all radical cyclic products match.

Choose ordered lifts for $G=\mathbb Z^k$ in both models. Their multiplication phases agree by the aligned commutation table. On the radical choose the homomorphic lifts of Section 5 using the same basis and convention in both. The changes of phase needed from the ordered lifts are identical in the two models. Let $\tau,\tau'$ be the two radical traces. On their common nonzero support define $h(z)=\tau'(z)/\tau(z)$, of modulus one by the pair data. For any sum of support labels equal to zero, the product of their $h$ values is one, since successive partial sums realize exactly such a closed cycle. Support is closed under sign reversal and $h(-z)=\overline{h(z)}$. Hence $h$ defines a character on the subgroup generated by the support. It extends to $\mathbb Z^k$. Adjoin one generator at a time, taking an arbitrary value if there is no positive multiple already in the subgroup, or an appropriate unit root at the first such multiple. Every other relation then agrees by division with remainder.

Rephase one ordered family by the inverse of this character. Traces agree everywhere since nonradical traces are zero. The multiplication and adjoint phases still agree. All word Gram entries now match, so mapping one ordered family to the other preserves the matrix inner product and descends to a linear isometry of their spans even with linear dependencies. It preserves multiplication, adjoint and trace. Section 4's matrix-unit argument gives a common unitary conjugation. The converse again follows from the real controls.

### A finite version of the uniqueness test

In fact it suffices to take the radical cycles on the **same finite box** used in Section 5, through length $2M^2-1$, including the paired imaginary tests and the nonreal pivot test when required. For $M=1$ the normalized radical Gram products are all one, so no imaginary tests are needed there.

First, agreement on the box after one common orientation implies agreement for all integer labels at each tested length. In the character expansion of a closed product, each coordinate of each label occurs only through ratios of two character values on that basis generator. The sets of such ratios agree between candidates because the pair sequences give the same polynomials $P_i$. One simultaneous conjugation preserves these sets. Interpolation on the consecutive powers $0,\ldots,h_i-1$ determines the entire sequence in that coordinate by the invertible Vandermonde matrix. Apply this independently in each coordinate, including for negative exponents since every frequency is nonzero.

Second, view each $U_z/\sqrt D$ as a unit vector in the matrix trace inner product. All these vectors for radical labels lie in a space of dimension at most $M$ by the joint eigenspace decomposition. Pad each model's vector space to dimension $M$, and let $A_z$ and $B_z$ be the rank-one projections onto the corresponding vectors in the two models. The trace of a product of these projections is the normalized cyclic product in one of the two directions. The matrices $A_z\oplus B_z$ generate an algebra of dimension at most $2M^2$. The span of products of length at most $j$, beginning with identity, stabilizes by $j=2M^2-1$. Equality at successive lengths makes the span invariant under adjoining any further letter. The difference of the two block traces vanishes on the spanning products, including the empty word by padding. It therefore vanishes at all lengths. This proves that the finite tests imply every cyclic equality used in the preceding argument. It is a bound on comparison lengths, not an efficiency estimate. Two tested cycles may need parallel implementation, with an extra duplicate slot for each even length.

## Context and checks

The algebra of projective phases is classical. See [Elduque and Rodrigo-Escudero on twisted group algebras](https://arxiv.org/pdf/1801.07002#page=4). Cyclic products as invariants of rays are studied by [Chien and Waldron](https://arxiv.org/abs/1312.5393). Their vector-space equivalence question differs from recovering multiplication of physical motions. The arguments here specify the measurements and the memory task. They assume neither a spatial metric nor any empirical claim about which generators nature selects.

[The script](scalar.py) checks orientation recovery for 7,470 tables over seven finite label sets, computes block-size histograms for two, evaluates the oriented cycle traces in small dimensions and reconstructs multiplicities using exact rational arithmetic including an example with an infinite-order phase. [Saved results](scalar.txt) are finite model checks. The general proofs above are written arguments.
