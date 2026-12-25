[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Blind/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can a blind observer recover the charge split from allowed exchanges?

**Daniel John Murray · Bounded Observer R133 · Conditional results**

[Lean arithmetic](../../../../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R133/Blind/Blind-log.txt) · [Reproduction](../../../../papers/signal-2026-12-25/Inside-R133/Blind/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R133/Blind/check.txt)

One meter sees the same total charge on every launch. A different question can still have a useful answer. **Which arrangements can be exchanged while preserving the total?** With the right intermediate states, the answer can recover a numerical scale. Without them even every exact coincidence at every copy count can leave the direction of a cost change undecided.

## The experiment we grant

In the finite model of R132 let a target label $i$ have unknown charge $E_i$ and let its supply label have charge $B-E_i$. The matched arrangement has total $B$ on every label. These are exact levels. The arguments do not apply directly to expectation values on states with spread. Charges add across copies. All claims about extra conserved quantities assume jointly labelled additive charges, each paired with its own complement.

Grant the observer the ability to determine whether a specified permutation interchanging a matched product with a proposed product is allowed by conservation. Equivalently, in the complete idealization they know membership of a proposed product in the same joint charge sector. For diagonal charges a transposition commutes with every charge exactly when the two products have equal totals component by component. This also determines all allowed unitary mixing within that sector if conservation is the sole restriction. We use no duration, rate, phase accumulation or ordering of energies. An actual successful transition is evidence for an equality if no charge escaped elsewhere. A forbidden transition can be inferred from failure only given an independent guarantee of reachability and detection. Exact equality as a binary observation is a strong idealization.

With $k$ target–supply pairs the candidate product has total $kB+r\cdot E$, where $r_i$ counts target labels minus supply labels. The possible rows are precisely integer vectors with

$$
\sum_i r_i=0,\qquad m(r)=\sum_{r_i>0}r_i\le k.
$$

Use positive counts on the target, negative counts on the supply and pad with matched pairs. The observed positive rows annihilate **every** charge. If only each individually matched pair is ever accessible, all rows vanish. Repetition alone then buys nothing.

## How many pairs test a second copy?

For five consecutive exact levels $a,b,c,d,e$ under a label shift, a first unread record averages the two neighbouring charges and subtracts the centre. A second identical unread record changes the marginal cost by $R$ with

$$
4R=a-4b+6c-4d+e,\qquad \beta=(1,-4,6,-4,1).
$$

Testing equality of the two costs differs from checking the sign of $R$. The table gives the sharp maximum number of simultaneous pairs needed per comparison for a **universal equality certificate**, with auxiliaries available as specified. Each line describes positive relations whose elimination imposes exactly $4R=0$ on the original five labels. We require the certificate to work on a generic zero of this expression, without assuming extra coincidences between the original labels.

| Additional intermediate labels | Fewest pairs per comparison | Sufficient observations |
|---|---:|---|
| None | 8 | $a+6c+e=4b+4d$ |
| One | 4 | $2x=a+e$, then $x+3c=2b+2d$ |
| Two or more | 2 | $2x=a+e$, $2y=x+c$, then $y+c=b+d$ |

The intermediates are named states with matching supply complements. Their charges need never be read. A search can look for actual allowed exchanges. If the needed midpoint levels are missing, the smaller tests may be unavailable. With one scalar charge and a complete comparison, the final test is equivalent to $R=0$ once the earlier ones hold. With extra charges, success still forces equality for every charge, while failure need not implicate energy.

For the last line, the residual identity is

$$
4R=(a+e-2x)+2(x+c-2y)+4(y+c-b-d).
$$

Thus if each residual has magnitude at most $w$, then $|R|\le7w/4$. That tolerance needs its own physical justification. A pass/fail record alone supplies no numerical tolerance.

### Lower bounds

For no auxiliaries a generic point on $\beta\cdot E=0$ has only multiples of $\beta$ as integer relations with zero row sum. Choose the first four levels rationally independent and use the relation for the last. The entries can all lie strictly inside a bounded positive interval. Since $\beta$ is primitive, the least positive mass of a nonzero relation is eight. At fewer copies a small off-plane perturbation can have exactly the same answers. With any number of auxiliaries, a single pair tests only whether two labels have the same value. Equalities through intermediates can only identify labels. Five generic distinct values defeat such a test.

For one auxiliary, suppose that three pairs suffice. Orient two observed rows $r,s$ so their auxiliary coefficients satisfy $1\le A\le C\le3$. Elimination gives $C r-A s$. At least one such elimination must be nonzero. Otherwise every row involving the auxiliary is proportional to one row and imposes no restriction on the five values after eliminating the auxiliary. Rows without the auxiliary already have too little mass. Negative observations, being finitely many strict disequalities, cannot pin down a missing equality in an open neighbourhood. The auxiliary is taken in the interior of an allowed interval, as with the construction above.

At a generic zero the projected row must be a nonzero integer multiple of $\beta$. If $A=C$, subtract the rows directly. Their difference has mass at most $6-A<8$. For $A=1,C=2$, the projected positive mass is at most $2(3-1)+3=7$. For $C=3$ it is at most $3(3-A)+3A=9$, so only $\pm\beta$ is possible. The original five entries of $s$ must be $-p_i$ with $p_i\ge0$ and $\sum p_i=3$. Reduction modulo three now requires $A p_i\equiv\pm\beta_i$. For $A=1$ or $2$ the least nonnegative residues of $p$ are either $(1,2,0,2,1)$ or $(2,1,0,1,2)$. Both sum to six. This proves the lower bound even with access to every comparison at the indicated width.

### A fully numerical witness

Use five levels $(0,128,16384,2097152,8290816+u)$ with $`u\in\{-1,0,1\}`$. They have $4R=u$. For a zero-sum relation of mass at most eight, write its entries as $r_0,\ldots,r_4$. Its value expands as

$$
u r_4+128(r_1+4r_4)+128^2(r_2-6r_4)+128^3(r_3+4r_4).
$$

All displayed digits have magnitude less than 128. If the sum is zero, successive reduction and division by 128 force each digit to vanish. The relation is $r_4\beta$ and $u r_4=0$. All three models give identical answers through seven pairs. At eight, the exact equality is detected only for $u=0$. The example concerns this local stencil. The outer labels of a closed cycle need not obey the rule.

If the observer can compare **arbitrary** products even outside the initial shell, two width-$`k`$ rows can differ by a row of mass $2k$. Four pairs then suffice in the worst case. The product totals $a+3c+4(B-b)$ and $4d+3(B-c)+(B-e)$ differ by $4R$. The same witness rules out three. This stronger ability is separate from a fixed total budget.

## What even infinitely many coincidences leave hidden

Assume $d$ labels and complete exact access for arbitrarily many pairs. Form the rational vector space $V$ spanned by the observed zero-sum integer rows. With one scalar charge define

```math
s=\dim_{\mathbb Q}\mathrm{span}_{\mathbb Q}\{E_i-E_0\}.
```

Then $\dim_{\mathbb Q}V=d-1-s$. Indeed the map on rational zero-sum rows sending $r$ to $r\cdot E$ has precisely that image dimension. Its rational kernel is spanned by observed rows because denominators can be cleared and every finite mass is eventually tested. The real vectors satisfying all positive rows consequently form a space of dimension $1+s$ including constants.

* When $s=0$ all levels coincide.
* When $s=1$, any nonconstant scalar explanation is the same up to a common shift and a nonzero multiplier. Equality gives neither units nor orientation. Knowing which of two distinct levels is higher fixes the sign.
* When $s\ge2$, even requiring every observed negative answer to stay negative leaves inequivalent scalar models. Here a negative answer means inequality, without direction. In the space satisfying the positive rows, any further zero-sum integer row outside $V$ cuts out a proper hyperplane. Rational elimination ensures it is outside the real span as well. A countable union of these hyperplanes has measure zero in that space. Thus almost every choice there preserves all coincidences. There are inequivalent choices arbitrarily close to the original, including choices preserving all strict individual level orderings. Shift and shrink into the allowed interior if necessary.

The same rank calculation applies to vector charges with $s$ the rational dimension of the span of the difference vectors. Even the number of physical charges can be hidden. Each vector model on finitely many labels admits a scalar projection avoiding the countably many nonzero differences of product totals. Every coincidence is preserved. The dimension calculated from the rows does not tell the observer how many of the independent differences are distinct conservation laws.

**An explicit sign reversal.** Take $E=(0,1,4,9,16,25)$ and $J=(0,0,0,0,1,0)$. The scalar tables $E+\sqrt2J$ and $E-\sqrt2J$ have the same order, same end values and exactly the same coincidences for every copy count. A row annihilates either iff it annihilates both $E$ and $J$, by irrationality. Yet on the first five entries $4R$ is respectively $+\sqrt2$ and $-\sqrt2$. In the genuinely two-charge model with energy $E$ and hidden conserved label $J$, exactly the same observable permutations occur while the energy has $R=0$. Use the corresponding complementary supplies in each model. Thus missing an exchange cannot by itself falsify the energy law in the presence of unaccounted charges.

## How two pairs can recover a ruler

A successful search for the following pattern gives a certificate that bypasses the sign example on the sector it covers. Choose two named anchors $A,B'$ with distinct target values $l,h$. For each desired label $i_0$, find a chain of observed relations

```math
2E_{i_j}=E_{i_{j+1}}+E_{a_j},\qquad
a_j\in\{A,B'\},\qquad b_j=\mathbf1_{\{a_j=B'\}}.
```

One compares targets $(i_j,i_j)$ against supply labels $(i_{j+1},a_j)$ in the matched total shell. Both anchor choices may be tried. No ordering query or preloaded value for the successor is needed. This assumes that appropriate successors exist and can be found. A cyclic finite graph can encode an infinite chain by reusing its edges. The number of successful comparisons describes a certificate. Discovering the graph may take many more trials.

For any conserved component $X$ bounded along the chain, iterate its equalities to obtain

$$
X_{i_0}=X_A+(X_{B'}-X_A)\sum_{j=0}^{L-1}2^{-j-1}b_j
+2^{-L}(X_{i_L}-X_A).
$$

Hence a complete infinite chain fixes the normalized target value to the indicated binary fraction. **Every bounded hidden additive charge must be affine in that same fraction on covered labels.** A component equal at the two anchors is constant there. Even if two different chains are possible their sums agree, since the target anchors differ. A loop of length $p$ after $m$ initial steps has denominator dividing $2^m(2^p-1)$ by geometric summation. No continuum assumption is needed. An accessible interval of target levels would suffice in a scalar model with complete comparisons, since for normalized $x\in[0,1]$ one can choose $`b\in\{0,1\}`$ with $2x-b\in[0,1]$. Under hidden charges the actual joint exchanges must be checked.

If the per-step residual is at most $\delta$ and $|X_{i_L}-X_A|\le W$, the absolute error of truncation in charge units is bounded by

$$
w_L=\delta(1-2^{-L})+W2^{-L}.
$$

The bound follows by summing the residuals with the same geometric weights. The five-level estimate for $R$ has error at most $4w_L$ because the absolute coefficient sum of $\beta$ is 16. If the path ends at anchor $A$, the tail is zero. If $h-l$ is unknown, report the result in units of that oriented gap. To assert the physical direction of a nonzero change one still needs to know which anchor has higher target charge. A ratio such as $R/G$ for nonzero first cost $G$ cancels this ambiguity.

For example, supply all levels from 0 through 32 and their complements. Successors for $j$ can be found by testing for $2j=j'+32b$ with $0\le j'\le32$. Use $b=1$ at the tie $j=16$ so the paths in the example end at zero. Five successful comparisons per original label recover $(0,1,4,9,16+u)$ relative to the endpoints for $u=-1,0,1$. The normalized $4R$ is $u/32$. This cost is conditional on finding the intermediate levels. It exploits their existence instead of reading their numbers.

## How much range can a finite web certify?

Suppose the observed positive rows of mass at most $k$ on $d\ge2$ labels force every solution to be affine in one nonconstant scalar solution. The row rank is then $d-2$. Normalize the scalar levels to coprime integer differences by shifting and rescaling. This is possible since the rows have integer entries and the nullspace after pinning one level to zero has dimension one. The difference $D$ between the greatest and least normalized levels obeys the sharp bound

$$
D\le k^{d-2}.
$$

Choose $d-2$ independent rows and delete the column of the least level. A nonzero null vector is given by the signed maximal minors, by expansion along a repeated row. Divide by the common factor. Each original row is a sum of at most $k$ elementary differences of two unit vectors. Multilinearity expands each minor into at most $k^{d-2}$ determinants of restricted elementary differences. Each determinant has magnitude at most one. Expand along any row with at most one entry, recursively. If every row retains both entries the row sums vanish and the determinant vanishes. This proves the bound, including the empty determinant for two labels.

For $k\ge2$ take $E_0=0$ and $E_i=k^{i-1}$ for $1\le i\le d-1$. The relations $k E_i=(k-1)E_0+E_{i+1}$ for $1\le i\le d-2$ force the whole list once two values are chosen. This attains the bound. Even without tuning intermediate labels the integer width $D$ always suffices for exact recovery. Every level at offset $x$ from the minimum satisfies the observed relation $D E_i=(D-x)E_{\min}+x E_{\max}$. The endpoints need not be known in advance if all rows are collected. For three labels the bound is sharp. For odd $D\ge3$, both $(0,1,D)$ and $(0,2,D)$ have primitive nonzero coincidences of minimum mass $D$, so fewer than $D$ pairs cannot separate them. Indeed for $(0,t,D)$ the relation is a multiple of $(D-t,-D,t)$ when $t$ and $D$ are coprime.

### Stability of the recovered scale

Suppose $d\ge3$. For a graph attaining row rank $d-2$, choose anchors at the least and greatest levels of its primitive integer solution. For **any** true charge component $X$, fit an affine copy $Y$ of that solution agreeing with $X$ at both anchors. Assume the true residual on each of the selected independent rows has magnitude at most $\delta$. Then

```math
\max_i |X_i-Y_i|\le\frac{(d-2)k^{d-3}}{D}\,\delta.
```

Delete both anchor columns. The absolute determinant of the remaining square matrix is the maximal minor corresponding to the greatest level in the construction above, a positive integer multiple of $D$. Each cofactor has magnitude at most $k^{d-3}$ by the same expansion. The vector of internal deviations is the inverse matrix applied to the residuals. Summing the absolute contributions gives the bound. This controls proximity to a common affine scale even for a hidden conserved component, provided its own residuals meet that tolerance.

This range counts integer gaps that can be certified by a successful graph of exchanges. It gives no guarantee of finding a resonance, timing an operation or distinguishing an exact zero from an arbitrarily small detuning in a finite physical experiment.

## Reproduction and scope

Run **python -B check.py** with assertions enabled. The script enumerates 9,381 and 15,421 candidate rows at widths seven and eight, checks the one-auxiliary elimination by integer enumeration, the two explicit constructions and the three-coordinate sharpness examples. It tests a symbolic sign reversal through four pairs and follows ten binary comparisons from 3,320 starts with exact rational arithmetic. It also checks determinants, anchor selection and residual amplification for 1,380 independent row pairs on four labels with mass at most two.

Run **lean -j4 -DwarningAsError=true Blind.lean** with the supplied project environment. The 24 statements cover the shell and four-against-four identities, radix argument, size and residue obstructions, midpoint identities and error, the irrational split, width relation, residual bounds and propagation of bounded error. In particular the two residue lemmas cover the positive sign and residueFlip reduces the negative sign to those cases. The classification, graph constructions, rank argument and determinant bound are written proofs. Physical availability of the comparisons is open. No empirical results are claimed here.
