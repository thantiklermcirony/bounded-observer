# A finite group needs one exchange order to fit the first bags

**Daniel John Murray · Bounded Observer R548 · 1 January 2027 · Mathematical draft for review**

[Recovering the weights](Modes.md) · [Exact checks](occupations.py) · [Transcript](occupations.txt)

On a finite group, a shared random choice of trace model accounts for every real bag score satisfying the comparison and single-loop rules below. Each component is determined up to complex conjugation, independently of the others. When the identity scores $d\ge2$, **the order-$`d`$ comparison alone** gives a trace mixture fitting every bag of size at most $d$. This cutoff is sharp for fitting that whole table. Later comparisons check whether later bags agree with the unique continuation.

## 1. Precise assumptions

Let $G$ be a finite group with $`g^*=g^{-1}`$. For finite multisets of its elements let $S$ be real, with $S(\varnothing)=1$, $`S(\{1\})=d`$ an integer at least two, and

```math
S(\bar X)=S(X),\qquad
\tfrac12\big[S(X+\{g\})+S(X+\{g^*\})\big]=S(X)S(\{g\}).
\tag{1}
```

Here $\bar X$ inverts each entry. In particular an idle loop multiplies the score by $d$. In fact it is enough to assume whole reversal, this idle-loop rule, and the singleton equality in (1) only at $`X=\{g\}`$ for each $g$.

For the comparison at $k$ travellers use the [published cycle convention](https://github.com/thantiklermcirony/bounded-observer/blob/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107). A history consists of a permutation $\sigma$ and labels $a_u\in G$ for $`0\le u<k`$. Against $(\tau,b)$ put $g=\tau\sigma^{-1}$ and $`z_t=a_{\sigma^{-1}t}^*b_{\sigma^{-1}t}`$. In each cycle start at its largest label $v$ and multiply $z_v,z_{gv},\ldots,z_{g^{-1}v}$ in that order around the cycle once. Apply $S$ to the bag of resulting words. **Counts** requires the resulting table to have nonnegative quadratic value on every integer coefficient list of sum zero. Clearing denominators and approximating within the zero-sum hyperplane gives the same test for real coefficients.

**Theorem.** For any $K\ge d$, suppose the rules are given through size $K$, including (1) whenever the indicated bags fit. Counts through $K$ is equivalent to an extension through all sizes of the form

```math
S(X)=\sum_{\alpha}w_\alpha\mathrm{Re}\,\prod_{g\in X}\chi_\alpha(g),
\qquad w_\alpha>0,\qquad\sum_\alpha w_\alpha=1.
\tag{2}
```

Each $\chi_\alpha$ is the character of a $d$-dimensional unitary representation of $G$ and $`\mathrm{Re}\,\chi_\alpha(g)=S(\{g\})`$ for every $g$. Combine identical characters and identify each with its complex conjugate. Then the weights and the extension are unique. The theorem also holds with all orders given. For finite $K$, testing just order $K$ suffices because padding lower comparisons by fixed idle slots multiplies by a positive power of $d$.

For the easy implication, let $P_\sigma$ move tensor place $u$ to $\sigma u$. Assign a history the matrix $U_{\sigma,a}=(\bigotimes_u T(a_u))P_{\sigma^{-1}}$ for a representation $T$ with character $\chi$. The Hilbert–Schmidt pairing against $U_{\tau,b}$ is $\mathrm{Tr}((\bigotimes_t T(z_t))P_{g^{-1}})$. Expanding in a tensor basis contracts the indices forward along $g$, producing exactly the product of the traces of the cycle words. Taking real parts preserves positivity for real coefficients. The common real character values give (1) after averaging.

## 2. Reading a probability law from signed permutations

Write $A=\mathbb C[G]$ with its usual star. Use commuting formal variables $X_g$ and $X_a=\sum_g a_g X_g$ for $a=\sum_g a_g g\in A$. Define a complex linear functional $L$ on polynomials of degree at most $K$ by

```math
L(X_{g_1}\cdots X_{g_k})=S(\{g_1,\ldots,g_k\}).
```

Inside $L$ we can replace $X_1$ by $d$, by the idle-loop rule. A comparison is obtained by applying $L$ to the product of the formal variables of its cycle words.

Reversing a comparison stars every cycle word since the starting label stays the maximum. Whole reversal makes the table real symmetric. Thus Counts also holds on complex zero-sum vectors by taking their real and imaginary parts. We can put algebra elements in slots by expanding them into finite mixtures, conjugating left coefficients. The coefficient sum of a tuple is the product of the augmentations of its entries, where augmentation means evaluation in the trivial representation.

Use the finite group algebra decomposition $A=\bigoplus_j M_{h_j}(\mathbb C)$ with star the matrix adjoint, one block per irreducible representation of dimension $h_j$. In each block choose any orthonormal basis and let $p_i$ be all the resulting diagonal rank-one projections, indexing across blocks. Put $Y_i=X_{p_i}$. Thus $\sum_iY_i=X_1$. With $F_s(t)=t(t-1)\cdots(t-s+1)$ and $F_0=1$, define
$$
\pi_n=L\left(\prod_i\binom{Y_i}{n_i}\right),
\qquad n_i\in\mathbb Z_{\ge0},\quad \sum_i n_i=d.
\tag{3}
$$

These are probabilities. Use $n_i$ slots carrying $p_i$ and sum the histories with permutation signs within each group of identical labels. A repeat makes the coefficient sum vanish by sign cancellation. With no repeat, at least one slot lies outside the trivial block because $d\ge2$, so its augmentation is zero. The signed quadratic return is
$$
\left(\prod_i n_i!\right)L\left(\prod_i F_{n_i}(Y_i)\right)
=\left(\prod_i n_i!\right)^2\pi_n.
$$
Indeed every cycle in group $i$ gives $Y_i$. Summing with permutation signs gives $F_s$ by inserting the new label as a singleton or into any of $s-1$ existing places. Comparing two permutations contributes the group factorial. Thus order $d$ gives $\pi_n\ge0$. The multivariate binomial identity gives $\sum_n\pi_n=L\binom{X_1}{d}=1$.

The same identity gives all moments to degree $d$,
$$
L(P(Y))=\sum_n\pi_n P(n)\qquad(\deg P\le d).
\tag{4}
$$
To check it, take $P(n)=\prod_i\binom{n_i}{r_i}$ with $\sum_i r_i\le d$. In the sum use $\binom{Y_i}{n_i}\binom{n_i}{r_i}=\binom{Y_i}{r_i}\binom{Y_i-r_i}{n_i-r_i}$ for $n_i\ge r_i$. Summing the second factors leaves $\binom{X_1-\sum r_i}{d-\sum r_i}$, equal to one inside $L$. Such polynomials span the required space.

## 3. Why every direction in a block has the same count

Suppose some positive atom $n$ has $`n_a<n_b`$ within one block. Decrease one positive coordinate by one to get $v$ of total $d-1$ with $v_a+1\le v_b$. If $n_a>0$ decrease $a$. If $n_a=0$ and $n_b\ge2$ decrease $b$. Otherwise decrease another positive coordinate, which exists since $d\ge2$.

Keep $v_i$ slots for every $i\ne b$, signed independently within each group as before. For group $b$ use a list of finishing colours $c$ consisting of $a$ first and $v_b$ copies of $b$. Use permutation signs in that group too. All its slots are outside the trivial block, so their augmentations vanish. Fix a row index $r$ in the block. For permutation $\sigma$ put the matrix unit $E_{r,c_{\sigma u}}$ at initial place $u$ in that group.

In a comparison the factor at $t$ is $E_{c_t,c_{gt}}$. Multiplying round the cycle gives $p_{c_{\max C}}$. On the $v_b$ equal colours the signed sum is $F_{v_b}(Y_b)$. Inserting the smallest place, coloured $a$, either contributes its own $Y_a$ or joins one of $v_b$ places with a minus sign and leaves the maximum unchanged. This is the maximum-label calculation of [R411, sections 2–3](https://github.com/thantiklermcirony/bounded-observer/blob/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/relay-2026-12-30/Draft-R411/Weights.md), used here inside a moment functional.

After removing positive factorials, Counts and (4) give

```math
0\le\sum_{n'}\pi_{n'}(n'_a-v_b)\prod_i F_{v_i}(n'_i).
\tag{5}
```

Every nonzero term needs $n'\ge v$ coordinatewise. Only one unit remains, so $`n'_a\le v_a+1\le v_b`$. All terms are nonpositive and the term at $n$ is strictly negative. This contradiction proves that every occupied vector is constant on each block.

## 4. Recovering all the bags

Write the common value in block $j$ as $m_j$. Then $\sum_j h_jm_j=d$. The law of $m$ is independent of all basis choices. Indeed if $z_j$ is the block identity, then $X_{z_j}=\sum_{i\text{ in }j}Y_i$ has value $h_jm_j$ at every surviving atom. Formula (4) determines the law of these block totals by applying the same binomial indicators as in (3) to $X_{z_j}$. The totals have sum $d$ and the block identities do not vary.

For self-adjoint $a\in A$, choose a diagonalizing basis in each block. Formula (4) now gives
$$
L(X_a^k)=\mathbb E_m\left(\sum_j m_j\mathrm{Tr}(a_j)\right)^k
\qquad(0\le k\le d).
$$
Polarize by substituting real linear combinations of self-adjoint elements and comparing coefficients. Extend each argument complex linearly since they span $A$. Thus every bag through size $d$ is the expectation of the product of the characters $\chi_m=\sum_j m_j\chi_j$ of genuine representations.

The law on $m$ is unique by (3) since each character acts on $p_i$ by the corresponding multiplicity. Conjugating all characters produces the conjugate scores, equal to the given real scores. Hence conjugate characters have equal weights in this law. Combining each conjugate pair gives (2). Conversely, a real-part mixture splits canonically into equal weights on conjugates, with self-conjugate characters kept once. This proves uniqueness on the stated orbits.

Finally, for each $g$ put $U=(X_g+X_{g^{-1}})/2$. By reversal $L(U^2)=L(X_gU)$, so the singleton rule at $`X=\{g\}`$ gives $L(U^2)=L(U)^2$. In the recovered law $U$ takes the real value $`\mathrm{Re}\,\chi_m(g)`$. Zero variance gives the common singleton values in (2). If only whole reversal and the idle-loop rule accompany Counts, the same proof through section 5 gives the unique finite mixture with the common-singleton requirement omitted.

## 5. Why later comparisons fix later bags

Proceed inductively for $`d<k\le K`$. Sum the all-idle histories with signs over permutations of the first $d+1$ slots, keeping the remaining slots fixed. The sum of coefficients is zero. Its quadratic value is $(d+1)!F_{d+1}(d)d^{k-d-1}=0$, and its pairing against the idle identity is also zero. In a symmetric nonnegative form on the zero-sum space, a null vector is orthogonal to that entire space. Subtract the idle identity from any one history to conclude that the signed row pairs to zero against every history.

Pair against the identity permutation carrying an arbitrary tuple of $k$ group elements. The identity term gives the desired bag. Every other permutation has fewer cycles and gives a smaller bag. Thus the signed row determines the score by induction. The trace mixture already fits the earlier table and obeys the same relation, proving the extension assertion.

## 6. Why testing one order less can fail

Let $G=C_4$ with generator $a$ and $\chi(a)=i$. For $0\le n\le d$ take the trace model with $n$ copies of $\chi$ and $d-n$ copies of $\bar\chi$. Use **signed** weights
$$
\pi=-\epsilon(\delta_0+\delta_d)
+(1/2+\epsilon)(\delta_1+\delta_{d-1}),
\qquad\epsilon=1/(4d).
$$
Coincident atoms are added. The weights sum to one and the scores satisfy (1) because all models share their real singleton values and the weights are symmetric.

Delete one uniformly chosen coordinate out of the $d$ in each representation. The weights of the remaining number $j$ of $\chi$ coordinates are

```math
\nu_j=\frac{(d-j)\pi_j+(j+1)\pi_{j+1}}{d}\ge0,\qquad 0\le j<d .
```

Only the endpoints could receive a negative contribution, and the chosen $\epsilon$ keeps both nonnegative. For $s+t\le d-1$, counting ordered selections of $s$ distinct $\chi$ coordinates and $t$ distinct $\bar\chi$ coordinates before and after deletion gives
$$
\frac{d-s-t}{d}\sum_n\pi_n F_s(n)F_t(d-n)
=\sum_j\nu_j F_s(j)F_t(d-1-j)\ge0 .
$$

This proves all comparisons through order $d-1$. To see the link, expand the ordinary tensor Gram matrix by its input basis words. For a fixed word the history permutes its coordinates and multiplies the output by the product of the corresponding phases. The Gram entry for this input depends only on the equality partition of its coordinates and the character type of each cell. For a partition with $s$ cells of type $\chi$ and $t$ of type $\bar\chi$, its Gram matrix appears $F_s(n)F_t(d-n)$ times. The displayed inequality keeps every such coefficient nonnegative after mixing. Thus even unrestricted positivity holds at the lower orders.

At order $d$, take all $d$ slots in the rank-one projection of the $\chi$ block and use permutation signs. The quadratic return is $(d!)^2\pi_d<0$. No positive trace mixture can fit the full table through $d$. This sharpness statement concerns the order needed to **certify** a given table. [Recovering weights](Modes.md) from a table already known to come from a positive mixture is a different problem.

The argument is a finite written deduction. It uses exact scores and all lists at the stated order. The [calculation](occupations.py) checks examples of the sign formulas and deletion argument. It gives no finite-sample test for noisy scores.
