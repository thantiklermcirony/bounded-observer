[All studies](../../ORDER.md) · [Original source](../../collection/Matter/Selection.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A conditional selection theorem for chiral matter

**The Bounded Observer · Daniel John Murray · Research draft · 22 December 2026**  
[Overview](README.md) · [Measurements](Evidence.md) · [Coupling test](Forces.md) · [Reproduce](Checks.md)

**Question.** If a single physical reference picks a direction and all the charged particles can then acquire ordinary masses, what charged spectrum could have existed *before* this happened? The distinction between having a direction and having no access to one gives a concrete restriction on the particle list.

## 1. Inputs and conclusion

Let $V=\mathbb C^L$ be a space of internal calibration directions split into blocks of sizes $n_1,\ldots,n_b$, $b\ge2$, all $n_i\ge2$. Neither $L$ nor the sizes are specified. Assume the local gauge image before symmetry breaking is
$$
 G=S\big(U(n_1)\times\cdots\times U(n_b)\big).
$$
The determinant of the whole transformation is one. This is a family of allowed groups. It assumes a full relative phase torus, independent special unitary rotations inside the blocks and a particular charge lattice. It does not follow from having finite information. The determinant-one condition removes a common infinitesimal phase, and its global form is an extra choice.

Take finitely many left-handed Weyl fields in representations of this group in four spacetime dimensions. Include right-handed fields by conjugation. The diagonal subgroup has phases with product one. A weight $\lambda$ is an integer vector defined up to addition of the same integer to all entries. It describes the response $z^\lambda=\prod_i z_i^{\lambda_i}$. Write $m(\lambda)$ for its multiplicity and
$$
 d(\lambda)=m(\lambda)-m(-\lambda).
$$
This signed difference is the unpaired or **net chiral** part at that weight. Use four conditions.

1. **Permutation symmetry of the excess.** $d$ is unchanged by every permutation of the $L$ axes, including between blocks. Cross-block permutations need not be actual gauge transformations. Degenerate particle masses and a full gauged $SU(L)$ are unnecessary. This symmetry is a substantial additional premise.
2. **One repeated charge.** Some $|d(\lambda)|\ge3$. Only *one* such excess is required. This imports an empirical clue about repeated families. Counting three observed particles would not establish a net excess if unseen opposite partners exist.
3. **One direction and mass pairing.** A scalar in the defining representation of one block fixes a nonzero vector. The other symmetries are retained. Every nonzero weight on the remaining torus has a partner of opposite weight with equal multiplicity. A full-rank invariant bilinear mass on all residually charged elementary fields implies this necessary condition. We do not infer a mass from confinement, nor assume neutral fields are massive.
4. **Weak coupling at short distances.** Require a strictly positive one-loop asymptotic-freedom coefficient for each nonabelian block with all the counted fields active. Use ordinary four-dimensional gauge perturbation theory. This is a proposed ultraviolet condition, stronger than a measurement over a finite energy interval. There is no such requirement for the abelian factor.

**Conclusion.** $L=5$, the blocks are 3 and 2, and up to overall conjugation the net charged content is $g=3,4$ or $5$ copies of the restriction of
$$
 \Lambda^2 V\oplus\Lambda^4 V .
$$
There are fifteen internal Weyl components per copy. No binary occupation rule, exterior-power representation, optimal score, individual hypercharge, separate assumption of anomaly cancellation or list of quark multiplets entered these four conditions. An arbitrary representation of the specified gauge group is allowed at the start.

This is a statement of **net content**. Conjugate pairs, real representations, possible pseudoreal matter and singlets need independent checks. It does not guarantee that arbitrary such extras obey global anomaly, interaction or mass constraints. A gauge-neutral right-handed neutrino is neither required nor forbidden. The [empirical tests](Evidence.md) further restrict the ordinary sequential interpretations. The [coupling test](Forces.md) fails in its simplest form.

## 2. A field that picks a direction acts like a deletion

Choose the last axis for the fixed vector. The residual diagonal group has $z_L=1$ and $`\prod_{i<L}z_i=1`$. Restriction deletes the last exponent. For every nonconstant residual tuple $v$ we therefore need

```math
 \sum_{\lambda:\,[\lambda_1,\ldots,\lambda_{L-1}]=[v]}d(\lambda)=0. \tag{1}
```

The brackets denote classes modulo a common shift. A bilinear can pair only opposite weights, since on a pair its character is the product. A nondegenerate pairing requires equal dimensions. For zero weight the condition on the signed difference holds automatically.

This is the bridge to the earlier [five-label calculation](History.md). There, erasing any one bit was required to hide a reversal. Here one physical symmetry breaking gives (1), and the permutation premise transports it to all axes. The cancellation is for the signed character on a torus. It says less about neutral configurations than literal equality of bit strings.

**A useful independent form.** Define the signed Laurent polynomial $D(z)=\sum d(\lambda)z^\lambda$ on $\prod z_i=1$. If (1) holds on each axis, then

```math
 D(z)=\prod_i(1-z_i)\,P(z). \tag{2}
```

Eliminate $z_L$. Each $1-z_i$ is prime in the Laurent ring since setting $z_i=1$ leaves a Laurent ring on $L-2$ variables. For $i=L$ one can eliminate another variable instead. For $L\ge3$ these primes are not associates. Vanishing on each phase subtorus kills every restricted Fourier coefficient, so each prime divides $D$. The converse follows by substitution. Formula (2) also holds without permutation symmetry if all deletions are independently required. It makes the lack of low-order signed moments transparent. Local linear and cubic charge anomalies on the torus vanish for $L\ge4$, since the product starts at order at least $L$ at the identity. The leading order can be higher if $P(1)=0$.

## 3. Turn force running into an integer bound

Normalize a generator on two coordinates inside a smallest nonabelian block as $H=\mathrm{diag}(1,-1,0,\ldots)/2$, with trace of $H^2$ equal to $1/2$ in the defining representation. Put $k=\min_i n_i$. For a Weyl multiplet define its index by $`T=\mathrm{Tr}\,H^2`$. With complex scalars counted separately the sign condition is
$$
 2\sum_{\rm Weyl}T+\sum_{\rm complex\ scalars}T<11k.
$$
This is the usual one-loop formula in [Luo, Wang and Xiao, eq. 30](https://arxiv.org/pdf/hep-ph/0211440#page=3), with Weyl normalization and two real components per complex scalar. All terms on the left are nonnegative.

Normalize any weight by subtracting its smallest entry. Let $O$ be the distinct permutations of a normalized tuple. Its opposite orbit is obtained by replacing each entry $t$ by $r-t$, with $r$ the maximum. If the two orbits agree their signed excess vanishes. Otherwise count the pair once. A unit of absolute excess on it consumes at least
$$
 C(O)=\frac12\sum_{\lambda\in O}(\lambda_1-\lambda_2)^2
 =\frac{|O|}{L-1}\sum_i(\lambda_i-\bar\lambda)^2
$$
of the bound. The second identity averages over ordered distinct positions. Either sign costs the same. Extra particles only add cost. Thus

```math
 \sum_{\{O,-O\}} |d_O| C(O)<11k\le11\lfloor L/2\rfloor . \tag{3}
```

This uses cross-block symmetry only for the *net* multiplicities. The running of the actual fields need not be identical. Notice $C(O)\ge r^2$ by putting the two extremes in the first two positions in both orders.

## 4. Why wider integer charges disappear at $L\ge6$

Call an orbit binary when its normalized entries are all zero or one. A wide orbit has $r\ge2$. We first show that any wide orbit allowed **individually** by (3) either has one exceptional entry or has one value occurring $L-2$ times.

* For two distinct values with the rarer one occurring $j$ times, $C=r^2\binom{L-2}{j-1}$. A tie in their counts gives zero signed excess. For $j\ge3$ and $L\ge7$ the cost is at least $4\binom{L-2}{2}>11L/2$. At $L=6$ the only such case is a tie.
* For at least three values write $V_2=\sum_i(\lambda_i-\bar\lambda)^2$. The two extremes already give $V_2\ge r^2/2$. For $r=2$, let $p,q$ be the numbers of zeroes and twos. A nonzero excess requires $p\ne q$. With $s=p+q$ in $[3,L-1]$, $V_2=s-(p-q)^2/L\ge s-(s-2)^2/L\ge3-1/L$. The last inequality follows by checking both endpoints of the concave quadratic. The same lower bound holds for $r\ge3$.
* Unless the counts are $(L-2,1,1)$, the number of permutations with three or more values is at least $L(L-1)(L-2)/2$. Indeed the denominator in the multinomial count is maximized at $(L-3,2,1)$ when the largest part is at most $L-3$. Moving one entry from a smaller part to a larger one increases the factorial product until this extreme is reached, retaining at least three parts. The resulting cost is at least $(3L-1)(L-2)/2>11L/2$ for $L\ge6$.

Now delete one of the $L-2$ most frequent entries. The remaining tuple has the same width and a unique most frequent value with multiplicity $L-3\ge3$. Neither binary weights nor a tuple with just one exceptional entry can give this residual character. Any admissible preimage with nonzero signed excess must add back the most frequent value. This is unique even modulo common shifts. Opposite symmetry of the reduced multiset would imply that of its extension. Equation (1) therefore rules out this excess entirely. The remaining wide orbits, with just one exceptional entry, are eliminated by deleting a common entry in the same way. There is now only one possible preimage with nonzero excess.

**Multiplicity detail.** For a fixed ordered residual character there is exactly one extension for each admissible deleted value. There is no factor of $L-2$ for indistinguishable copies of the common entry. The character counts distinct weights, not labeled ways to remove equal coordinates.

## 5. Binary excess and the tail bound

Let $z_j$ be the signed excess of an individual binary word with $j$ ones. It is independent of the chosen positions. Opposite characters give $z_{L-j}=-z_j$. Equation (1) becomes
$$
 z_j+z_{j+1}=0\quad(1\le j\le L-2).
$$
Nonzero excess requires $L$ odd, and the interior entries alternate with common magnitude $g\ge3$. Choose the sign so even words have the positive excess. They are precisely the nontrivial weights of the even exterior powers. These characters determine the net class because every element of a compact connected group is conjugate into a maximal torus and irreducible characters are independent.

The cost per net family is $\sum_{j>0,\ j\ {\rm even}}\binom{L-2}{j-1}=2^{L-3}$. The component count is $2^{L-1}-1$. At $L=7$ the total cost is already at least 48 against a ceiling of 33. The cost doubles with every increment of $L$ while $11L/2$ grows linearly. All $L\ge6$ are therefore excluded. [Formal recurrence and counts](../../collection/Matter/Pairing.lean) · [Tail inequality](../../collection/Matter/Cut.lean)

## 6. The two small sizes without a binary assumption

At $L=4,5$ the strict ceiling is 22. The width is at most four. Sort each weight, subtract its minimum, drop self-opposite orbits and retain the lexicographically smaller of each opposite pair. The tables list every candidate with cost below 22. In the restriction column a sign denotes the chosen orientation of the smaller orbit. Distinct deleted values give the terms. Zero and self-opposite residual orbits cancel.

| Four axes | Cost | Restriction |
|---|---:|---|
| 0001 | 1 | 001 |
| 0002 | 4 | 002 |
| 0012 | 11 | 001 + 002 |
| 0003 | 9 | 003 |
| 0113 | 19 | −001 + 002 + 013 |
| 0004 | 16 | 004 |

The only nonzero solution up to sign in this relaxed integer problem is $(1,1,-1,0,0,0)$ of cost 16. There is no triple excess.

| Five axes | Cost | Restriction |
|---|---:|---|
| 00001 | 1 | 0001 |
| 00011 | 3 | 0001 |
| 00002 | 4 | 0002 |
| 00012 | 16 | 0001 + 0002 + 0012 |
| 00022 | 12 | 0002 |
| 00112 | 21 | 0012 |
| 00003 | 9 | 0003 |
| 00004 | 16 | 0004 |

The fourth and sixth coefficients have to cancel at 0012, which would cost at least 37 if either were nonzero. The last two vanish. This leaves $(a,-a,c,0,-c,0,0,0)$ with $4|a|+16|c|<22$. An excess of magnitude at least three forces $c=0$ and $3\le |a|\le5$. The nonzero signed part is the ordinary family or its conjugate. With every block of size at least two, only $3+2$ remains. [Exhaustive lists](../../collection/Matter/orbit.txt) · [Formal cuts](../../collection/Matter/Cut.lean)

## 7. What five gives

The connected image is $S(U(3)\times U(2))$. Normalizing the weak scalar charge to $1/2$ fixes the relative generator to $Y=\mathrm{diag}(-1/3,-1/3,-1/3,1/2,1/2)$ by the determinant condition. For $c$ occupied colour directions and $w$ weak ones, $6Y=-2c+3w$. Choose the scalar in the two-dimensional block so the colour block stays unbroken. The opposite choice requires different low-energy physics.

| $c,w$ | Representation under the two simple groups | $6Y$ | Components | Interpretation |
|---|---|---:|---:|---|
| 1,1 | $(3,2)$ | 1 | 6 | left quark doublet |
| 2,0 | $(\bar3,1)$ | −4 | 3 | conjugate up quark |
| 2,2 | $(\bar3,1)$ | 2 | 3 | conjugate down quark |
| 3,1 | $(1,2)$ | −3 | 2 | lepton doublet |
| 0,2 | $(1,1)$ | 6 | 1 | conjugate charged lepton |

The label count is per family. These are components before accounting for spin and antiparticles. The neutral singlet would be a sixteenth, invisible to the argument. The quadratic and fifth sums of $6Y$ are 120 and 4320, unchanged by adding a neutral state. Normalized trace moments *do* depend on the number of neutral states.

The map $(A,B,z)\mapsto(z^{-2}A,z^3 B)$ from $SU(3)\times SU(2)\times U(1)$ has kernel $(z^2 I_3,z^{-3}I_2,z)$ with $z^6=1$. Surjectivity follows by taking a sixth root of the weak determinant. The action on $`\Lambda^4 V\simeq V^*`$ is faithful. This identifies the image on local fields. The global spectrum of line operators is additional physics.

For this minimal charged spectrum the ordinary scalar doublet $H$ permits the invariants $Q u^c H$, $Q d^c H^\dagger$ and $L e^c H^\dagger$ with the appropriate antisymmetric doublet contraction or dual pairing. Full-rank matrices in family space give charged masses. Their entries and mixings are free. Colour cubic and mixed anomaly counts vanish and there are four weak doublets per family. A positive one-loop sign survives one scalar doublet at $g=3,4,5$ since $4g+1/2<22$. This supplies witnesses at the level claimed.

The construction uses known representation theory. It neither gauges the entire $SU(5)$ nor predicts proton decay or a new heavy particle. [Relation to prior work and counterexamples](History.md)
