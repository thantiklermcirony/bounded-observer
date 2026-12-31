# Reading the orientation of hidden clock relations

**R479 derivation · [R478 apparatus and angles](../Draft-R478/Clock.md) · [Earlier reconstruction](../Draft-R478/Inverse.md) · [Check](orient.py) · [Transcript](orient.txt)**

The three labelled banks $T,U,T+U$ and $T,T+U,U$ have the same nonnegative replication requirement $(1,1,1)$. The first arrangement makes bank three the sum. The second makes bank two the sum. The original even sign reader cannot distinguish these arrangements at any order without delays. A phase choice in the launch resolves this ambiguity with exactly three signs.

## 1. The exact cost of a distinction

Keep the positive calibration source, zero elapsed-time offsets, nonzero nonnegative integer rows $r_j$ and independent hidden counters $T$ from R478. Bank $j$ has elapsed count $r_j\cdot T$ on all its replicas within each trial. Take the limit of independent uniform consecutive windows of increasing length. All costs below count replicas in one experiment, without counting repetitions to estimate its limiting law.

For two arrays on the same labelled banks let $K,K'$ be their integer relation kernels. Define

$$
 D=\min_{d\in K\triangle K'}\sum_j |d_j|,
$$

with $D=\infty$ for equal kernels. **The least number of replicas that can distinguish the limiting laws is exactly $D$.** The impossibility below this threshold holds even for the full reduced display channel, joint preparations with passive references, either fixed source and known delays. For attainability use a positive source, ordinary first-sign readings and independent preparations without any delays. Two phase choices suffice. Section 5 reduces this to one fixed preparation per labelled bank.

Thus the limiting data with at most $N$ replicas are equivalent to the set of signed relations with $\ell^1$ norm at most $N$. The full data determine the integer kernel. A choice of hidden coordinates, the number of redundant counters and the absolute rate scale remain invisible.

**Lower bound.** Every term of the full reduced channel selects a vector $k$ on each replica, either zero or of $\ell^1$ norm two in the ten R477 angles. Let $s_j$ be the sum in bank $j$. By [R477](../Draft-R477/Angles.md) time averaging retains the term exactly when each column of the matrix with rows $s_j$ is in $K$. Equivalently

```math
 (s_j\cdot x/2)_j\in K\quad\text{for every }x\in\{-1,1\}^{10}.
```

Indeed sign vectors span, and each single-replica contribution to this projected vector is $0$ or $\pm1$. Thus every projected relation has norm at most the number of replicas. Below $D$ the two arrays retain exactly the same terms. Known delays multiply each term by the same phase for both arrays. The proof applies before any preparation or measurement contraction.

**Selecting a witness.** If $D$ is finite choose $d$ attaining it, breaking ties by maximizing $`\|d\|_2^2`$. Exchange the arrays if needed so $d\in K\setminus K'$. Set $n_j=|d_j|$. No nonzero common relation $c$ can have $|c_j|\le n_j$ for all $j$. Otherwise $d+c$ and $d-c$ both belong to $K\setminus K'$, and their $\ell^1$ norms sum to $2D$. Both attain the minimum. The average of their squared Euclidean norms is $`\|d\|_2^2+\|c\|_2^2`$, contradicting tie-breaking.

Consequently every nonzero relation of either kernel in this box has absolute entries exactly $n_j$. In each kernel such a relation is unique up to overall sign, since half the difference of two inequivalent choices would be a smaller integer relation there. At least one $n_j$ is odd, since otherwise $d/2$ is a smaller relation. This establishes the hypotheses of the sign experiment below for both arrays. The Euclidean norm here is only an ordering of finite integer lists.

## 2. Two launch phases

Use Section 3 of [the clock calculation](../Draft-R478/Clock.md), writing $H$ for the complex overlap before taking the real part. The display-$`a`$ and spin launch is

$$
 (|X_a=-1\rangle u+\zeta |X_a=+1\rangle w)/\sqrt2 .
$$

Reading $Z_a$ gives mean $\mathrm{Re}(\zeta H)$. Use $\zeta=1,-i$ for $`F=\mathrm{Re}\,H`$ and $`G=\mathrm{Im}\,H`$. In the five participating angles every frequency vector is a signed central coordinate plus one signed leaf coordinate. Write $k=-\epsilon e_{\sqrt6}+\eta e_\lambda$ and $z_k=\exp(i k\cdot\theta)$. The R478 real overlap coefficients before symmetrizing give

$$
 H(t)=\sum_k(a_k+b_k)z_k^t,\quad
 F(t)=\sum_k a_k z_k^t,\quad G(t)=\sum_k(-i)b_k z_k^t,
$$

$$
 a_k=-\frac{\delta\beta}{2\lambda}
 \left(\frac14+\frac{\epsilon\eta(5/2-h-g-hg)}{16pq}\right),\qquad
 b_k=-\frac{\delta\beta}{2\lambda}
 \left(\frac{\epsilon(h-1)}{8p}+\frac{\eta(g-1)}{8q}\right).
$$

Here $\delta=+1$ for $\lambda=\pm\sqrt{2/3}$ and $-1$ for $\lambda=\pm\sqrt{58/3}$, $\beta=\sqrt{5/54}$, $h=\sqrt6/8$, $g=\lambda/8$, $p=\sqrt{1-(1+h)^2/4}$, $q=\sqrt{1-(1+g)^2/4}$. All coefficients $a,b$ are real, $a_{-k}=a_k$ and $b_{-k}=-b_k$. Multiplying the right branch by $\zeta$ also works in the randomized product preparation of R478, halving each sign mean.

## 3. Alignment and orientation

Use $n_j$ replicas at bank $j$, with some $n_j$ odd. For now assume there is either no nonzero relation in the box $|c_j|\le n_j$, or exactly a pair $\pm d$ with $|d_j|=n_j$. Put $n=\sum n_j\ge2$. Multiply all recorded signs.

For a surviving term every frequency column summed within banks is a relation in the box. The central column is nonzero because each replica contributes $\pm1$ there and one bank has odd size. In the same bank at least one leaf column is nonzero, since each replica contributes exactly one signed leaf. Thus with no relation the moment vanishes. With a relation, each nonzero column is $\pm d$. The central column and one leaf column each saturate the count in every bank. There is no room for another leaf or any cancellation. The 16 surviving terms are precisely those using $k$ in every replica with $d_j>0$ and $-k$ in every replica with $d_j<0$.

Hence with all phases set to read $F$, the limiting product mean is

$$
 A_n=\sum_k a_k^n .
$$

Changing one replica in each of two different active banks $i,j$ to read $G$ gives

$$
 -\mathrm{sgn}(d_i d_j) B_n,\qquad B_n=\sum_k b_k^2 a_k^{n-2}.
$$

Both $A_n$ and $B_n$ are strictly positive for every $n\ge2$ by Section 4. This proves the upper bound. If only one array has a relation, the all-$`F`$ result separates them. Otherwise their signs differ up to global reversal, and some pair gives opposite $G$ results. For a single array compare each active bank to one anchor to orient the entire relation. Using only one $G$ always gives zero by simultaneous reversal of every frequency.

**Constructive reconstruction.** Enumerate nonnegative replica lists with at least one odd entry by increasing total count. Retain a list if its all-$`F`$ moment is nonzero and no earlier retained list is coordinatewise at most that list. The retained lists are exactly the coordinatewise minimal absolute nonzero relations. A nonzero moment forces a relation in the box by the central column. Conversely each minimal absolute relation has an odd entry and is unique there up to sign by the halving arguments, so its moment is positive. Use the paired $G$ readings to recover its signs.

Take the rational span of the recovered vectors, then intersect with the integer lattice. This saturation is essential to the inference. The minimal lists include all primitive relations of minimal support, since on such a support the rational kernel has dimension one by elimination. These vectors span the rational kernel. Subtract multiples of a relation of minimal support within a proposed dependence to eliminate one coordinate at a time.

If entries are bounded by a known integer $H_0$, each primitive minimal-support dependence on $s$ banks comes from the signed maximal minors of an $s$ by $s-1$ independent column selection after dividing by their gcd. Its entries are at most $`(s-1)!\,H_0^{s-1}`$. This gives a finite search bound for $J$ banks of $`J!\,H_0^{J-1}`$ replicas. Without a bound or rank information, no fixed finite order certifies completeness in general. For example, compare two independent counters with rates $1,M$ on a single counter. The first disagreement is at $M+1$.

## 4. Why neither moment can vanish

The [outward integer calculation](orient.py) certifies the following bounds. The script also propagates the actual walk in the active spin and flip sectors, then independently sums compatible frequency tuples in small examples.

| Number of modes | $10^4 a_k$ | $10^4$ times the magnitude of $b_k$ |
| ---: | --- | --- |
| 2 | above 866 | above 500 |
| 2 | between −846 and −800 | below 465 |
| 12 | magnitude below 172 | below 109 |

Even powers are immediate. For odd $n\ge3$ use

$$
 866^3>846^3+6\cdot172^3,\qquad
 500^2\cdot866>465^2\cdot846+6\cdot109^2\cdot172 .
$$

Increasing the exponent of $a_k$ by $n-3$ improves both comparisons after dividing by the leading power. In fact for all $n\ge3$,

$$
 A_n> \frac{26870944}{10^{12}}(0.0866)^{n-3},\qquad
 B_n> \frac{42624916}{10^{12}}(0.0866)^{n-3}.
$$

For the opening triples the all-$`F`$ mean is about $0.00008773049$ for both. Changing banks one and two to $G$ gives $-0.00006816124$ for the first triple and $+0.00006816124$ for the second. For $F$ alone, reversing one row has no effect because $F$ is even. Reversing bank one in the relation $(1,1,-1)$ gives $(-1,1,-1)$, equivalent up to sign to $(1,-1,1)$. The two orientations therefore give identical all-$`F`$ data at every replication order, by flipping the corresponding Fourier indices in each surviving term.

## 5. A single fixed preparation on each bank

Number the banks $j=1,\ldots,J$. Fix $`0<t<1`$ and use $\zeta_j=(1-it^j)/\sqrt{1+t^{2j}}$ on every replica of bank $j$. The first sign mean is $(F+t^jG)/\sqrt{1+t^{2j}}$. Clear the known normalization from the product mean. The result is a polynomial in $t$ with algebraic coefficients.

For the witness list of Section 1, if only one array has a relation, the difference polynomial has nonzero constant term $A_n$. Otherwise let $P$ and $Q$ be the nonempty groups of active banks where the two sign patterns agree and disagree. A term with an odd total number of $G$ readings vanishes by reversal. An even term can differ only if an odd number of $G$ readings comes from each group, since each $G$ contributes its bank sign. Thus the lowest differing degree is exactly $i+j$ where $i=\min P$ and $j=\min Q$. Only one $G$ from each of these banks contributes at that degree. The magnitude of the difference coefficient is $2n_i n_j B_n>0$.

Any single transcendental $t$ in the interval therefore works simultaneously for all finite pairs of arrays. For example take $\sum_{m\ge1}10^{-m!}$. Its truncations with denominator $q=10^{m!}$ have error less than $2q^{-(m+1)}$. A nonzero integer polynomial of fixed degree $l$ at those truncations has magnitude at least $q^{-l}$ apart from its finitely many exact roots. A bounded derivative on the interval rules out a root at the limit. This proves transcendence, and a root of a nonzero polynomial with algebraic coefficients would be algebraic by transitivity.

**A finite cap permits algebraic settings.** Fix $N\ge2$ and write

$$
 L_N=0.000026870944(0.0866)^{\max(0,N-3)} .
$$

This is a lower bound for both $A_n,B_n$ for $2\le n\le N$, including the directly enclosed $n=2$ case. Take any positive dyadic $`t<L_N/2^{N+2}`$. For witness degree $m$ the leading coefficient has magnitude at least $L_N$. Higher terms in the difference polynomial have total magnitude at most $2^{N+1} t^{m+1}$ for this $t$, since there are at most $2^N$ choices of $F,G$ and each moment difference has magnitude at most two. Thus every disagreement up to order $N$ survives with the same bank settings. The cleared difference exceeds $L_N t^m/2$ in magnitude, and restoring normalization costs at most a factor $2^{N/2}$.

These are ideal limiting distinctions. They remove the need to impose or read elapsed-time offsets. The banks remain labelled, the source is controlled and the launch phases are calibrated. A very small signal or an exact real setting is a serious experimental cost. The two simple phase choices of Section 2 avoid this last precision requirement.
