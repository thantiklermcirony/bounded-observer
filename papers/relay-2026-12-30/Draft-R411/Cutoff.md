# Exactly how many travellers suffice?

**Daniel John Murray · Bounded Observer R411 · 30 December 2026 · Mathematical draft for review**

[Fixed-order classification](Weights.md) · The original exchange convention is in `InsideKernel/Law.lean` of the 17 December One Law release.

Knowing the total count changes the question. If staying put counts as exactly 100, testing through 51 travellers is sufficient and sometimes necessary. If it counts as 100.01, the first contradiction can wait until 102. The difference comes from pairing every fractional count with its complement. There is also a scalar alternative that needs only the two-traveller structure and one condition on phase returns.

This note uses the R411 two-traveller decomposition. All conclusions concern the mathematical Law on a single involutive monoid. The tests quantify over mixtures. Bounding traveller number alone gives no limit on path length, mixture size or experimental cost.

## 1. Sharp cutoff at fixed total

Write $d=W(1)$ and $L_k$ for the published positivity test at exactly $k$ travellers, with arbitrary finite lists and complex coefficients. Assume $d$ is finite and nonnegative real. These restrictions already follow from $L_1$ for a complex-valued account. For $d>0$, $L_K$ implies $L_k$ for $`1\le k<K`$ by padding every journey with the same fixed idle travellers. The quadratic form is multiplied by $d^{K-k}$. For $d=0$, $L_1$ and Cauchy–Schwarz give $W=0$.

**Theorem.** The smallest positive universal order $K$ for which $L_1,\ldots,L_K$ imply the full Law at fixed $d$ is

```math
 K(d)=
 \begin{cases}
  1 & d=0,\\
  \lceil N/2\rceil+1 & d=N\in\mathbb Z_{>0},\\
  \lfloor d\rfloor+2 & d\notin\mathbb Z .
 \end{cases} \tag{1}
```

In the last case the tests expose inconsistency. In the positive integer case a smaller test family suffices. Ask $L_2$ and thereafter just ask for the signed count of identical yes answers to be nonnegative at each order through $K$.

**Proof.** Under $L_2$ and $d>0$ the decomposition gives the finite image algebra
$$
 A=\bigoplus_j M_{n_j}(\mathbb C),\qquad
 W(x)=\sum_j\mathrm{Tr}(\rho_j x_j),\qquad \rho_j\ge I .
$$
Here $A$ is the image of the complex linear span of the paths. Thus any projection $p$ of $A$ is obtainable as a finite mixture. This includes projections that have no single path representative. Inserting such a mixture in each slot is justified by expanding tensor products of finite sums. The test only depends on the image. Equivalently one may use a self-adjoint lift $a$ with $`W((a^2-a)^*(a^2-a))=0`$, since the displayed account is faithful on $A$.

With all travellers answering $p$ and the coefficients equal to permutation signs, the quadratic form divided by $k!$ is
$$
 F_k(t)=\prod_{i=0}^{k-1}(t-i),\qquad t=W(p).
$$
Indeed each cycle contributes $t$, and the signed sum over permutations has the recursion $F_{k+1}=(t-k)F_k$ by inserting the new label. Pairing the two permutations in the quadratic form supplies the factor $k!$. This is the scalar calculation behind the earlier theorem `Law.share_whole`. A fractional $t$ first has negative $F_k$ at $k=\lfloor t\rfloor+2$. For noninteger $d$ take $p=1$.

Now let $d=N$ be integral. If $t$ is fractional, so is $N-t=W(1-p)$. The smaller share $u$ satisfies
$$
 u\le N/2,\qquad u<\lceil N/2\rceil .
$$
Thus the first negative test on the smaller side has order at most $\lceil N/2\rceil+1$. All projection shares must therefore be integers. In one block the values of rank-one projections fill the interval between the extreme eigenvalues of $\rho_j$, by rotating a unit vector between extreme eigenvectors. A whole interval of integers is a point. Hence $\rho_j=m_jI$ with $m_j$ a positive integer. Taking $m_j$ copies of block $j$ gives the trace representation and the full Law. This argument derives cyclicity without assuming it. $\square$

**Sharpness.** A scalar block of weight $t$ passes every test through $k$ if $t\ge k-1$. For a direct proof, the only permutation kernel to check is $t^{c(\tau\sigma^{-1})}$, where $c$ counts cycles. For integer $t$ count colourings of $k$ positions fixed by $\tau\sigma^{-1}$. Group them by their equality partition $P$. For each partition the coefficient is $F_{|P|}(t)$ and the indicator is the Gram matrix for the list of inverse images under $\sigma$ of its individually labelled cells. The equality holds for real $t$ by polynomial continuation. Every coefficient is nonnegative for $t\ge k-1$. A scalar journey contributes its product of entries as a column multiplier. The corresponding assertion for a sum of scalar blocks also follows from [the fixed-order result](Weights.md).

* For fractional $d$, take a single scalar block of weight $d$. It survives through $\lfloor d\rfloor+1$.
* For odd $N$, the two weights $N/2,N/2$ on $\mathbb C\oplus\mathbb C$ survive through $\lceil N/2\rceil$.
* For even $N\ge2$, take $N/2-1/2,N/2+1/2$ on the same algebra. Both survive through $N/2$.

The two-block examples can use the two characters of a single involution. At order one their positivity is immediate, including $N=1,2$. Each example fails the next order. For every $N\ge3$ one can even hide a failure of cyclicity up to the same sharp cutoff. Take $\rho=\mathrm{diag}(N/2-1/4,N/2+1/4)$ on $M_2$. Its least eigenvalue exceeds $\lceil N/2\rceil-1$, so [the fixed-order result](Weights.md) gives positivity through $\lceil N/2\rceil$. The smaller eigenvalue fails the next signed test.

If only $0\le d\le D$ is known for some $D>0$, the sharp uniform cutoff is $\lceil D\rceil+1$. A fractional $d$ just below $D$ gives the lower bound.

## 2. A scalar alternative to higher exchanges

Keep $L_2$ with $d>0$. For any self-adjoint mixture $h$, define
$$
 C(h)=\sum_{q\ge0}\frac{i^q}{q!}W(h^q)=W(e^{ih}).
$$
The series converges by the finite decomposition. Consider one feedback requirement

```math
 \boxed{\quad \mathrm{Re}\, C(h)=d\ \Longrightarrow\ e^{iW(h)}=1 .\quad} \tag{2}
```

The first number accumulates phases before weighing them. The second accumulates the weighted generator before taking its phase. Only exact returns need agree.

**Theorem.** Given $L_2$ and $d>0$, (2) is equivalent to the full Law. Equivalently one may impose the continuous comparison

```math
 |e^{iW(h)}-1|^2\le 2d\,[d-\mathrm{Re}\, C(h)] \tag{3}
```

for every self-adjoint mixture. The coefficient $2d$ is sharp for every positive integral $d$.

**Proof.** In a full trace representation let $\theta_1,\ldots,\theta_d$ be the real eigenvalues of $h$ with multiplicity. Telescoping the product of the $e^{i\theta_a}$ and applying Cauchy–Schwarz gives

```math
 \left|\prod_a e^{i\theta_a}-1\right|^2
 \le d\sum_a |e^{i\theta_a}-1|^2=2d[d-\mathrm{Re}\,C(h)].
```

Taking $h=tI$ as $t\to0$ proves sharpness. Equation (3) gives (2). For the converse insert $h=2\pi p$ for every projection of the image. Then $C(h)=d$, so $W(p)$ is an integer. Section 1 completes the proof. $\square$

Actually only the scalar test $e^{2\pi iW(p)}=1$ on all repeatable yes answers is needed. It can be stated using the lift criterion in section 1, without an infinite series. Testing the original monoid's idempotents alone would miss the two fractional characters of an involution whenever their sum is an integer. The extra condition has mathematical content. The two-traveller test by itself does not force it.

## 3. Robustness once the two-traveller representation is exact

These bounds apply to an exact finite image account with $\rho_j\ge I$. Only the stated scalar tests are relaxed. Use the dual of the operator norm on $A$, so a functional with Hermitian density matrices has norm equal to the sum of their trace norms. Write $\mathrm{dist}(t,\mathbb Z)$ for distance to the nearest integer.

**Rounding lemma.** Suppose every projection obeys $\mathrm{dist}(W(p),\mathbb Z)\le r<1/3$. There is a full Law $T$ on the same image with $T(1)$ equal to the nearest integer to $d$ and

```math
 \|W-T\|\le 2r-|d-T(1)|,\qquad
 |W(xy)-W(yx)|\le 2\|W-T\|\quad(\|x\|,\|y\|\le1). \tag{4}
```

In every block the eigenvalue spread of $\rho_j$ is at most $2r$.

**Proof.** Rounding projection shares to the nearest integer is additive on orthogonal pairs. The discrepancy is an integer of modulus at most $3r<1$. On rank-one projections within a block the rounded value is a constant $m_j\ge1$ by connectedness. Hence rounding on all projections agrees with $`T=\sum_j m_j\mathrm{Tr}_j`$. The eigenvalues of $\rho_j$ lie within $r$ of $m_j$. Collect the positive and negative spectral projections of the density of $W-T$ over all blocks. Each has total absolute residual at most $r$. The difference of these two nonnegative masses equals $d-T(1)$, giving (4). The commutator estimate follows by subtracting the trace and using $`\|xy-yx\|\le2`$. $\square$

**Finite signed counts.** Let $N\ge1$ be an integer and $\beta=|d-N|$. For all projections and $2\le k\le K(N)$ assume
$$
 \frac{F_k(W(p))}{(k-2)!}\ge-\varepsilon .
$$
This normalization is the signed quadratic form divided by $k!(k-2)!$. Take $0\le\varepsilon<3/8$ and define $a\in[0,1/2)$ by $a-a^3=\varepsilon$. Then $a\le4\varepsilon/3$. If $a+\beta<1/3$, the rounding lemma applies with $r=a+\beta$. In particular

```math
 T(1)=N,\qquad \|W-T\|\le2a+\beta . \tag{5}
```

Thus a bound on the negative signed counts controls both fractional ranks and failure of cyclicity with constants independent of the number of blocks.

To prove this, choose the smaller share $u=\min(W(p),d-W(p))$. If $u\ge K(N)-1=\lceil N/2\rceil$, then $N$ is even and both shares lie between $N/2$ and $N/2+\beta$. Otherwise, for fractional $u=m+f$ the exact two-traveller structure gives $m\ge1$. At order $m+2\le K(N)$ the deficit is
$$
 -\frac{F_{m+2}(u)}{m!}
 =f(1-f)\prod_{\ell=1}^m(1+f/\ell)
 \ge b(1-b^2),\qquad b=\min(f,1-f).
$$
The right side increases on $[0,1/2]$. Thus the smaller share is within $a$ of an integer. The other is within $a+\beta$ by subtraction. An integer smaller share gives the same conclusion directly.

For $N=4$, the two scalar weights $1+a,3-a$ give equality in (5) for $0\le a<1/3$ and $\beta=0$. Indeed $K=3$, and only the first weight has a negative count at order three. Its deficit is exactly $a-a^3$. The closest integer weights are $1,3$.

**Finite scalar returns.** For each projection test the first $L\ge1$ repeated turns. If
$$
 |e^{2\pi i\ell W(p)}-1|\le\delta<\sqrt3\qquad(1\le\ell\le L),
$$
then (4) holds with $r=\arcsin(\delta/2)/(\pi L)$. Put $\eta=Lr<1/3$. The first turn bounds the distance $b$ to an integer by $\eta$. If $Lb>\eta$, the first multiple crossing $\eta$ lies in $(\eta,2\eta]\subset(\eta,1-\eta)$, violating the test. Hence $b\le r$.

The constant is attained by $\rho=\mathrm{diag}(2+r,2-r)$ on $M_2$. Every rank-one share lies in $[2-r,2+r]$, and the extreme share at turn $L$ attains $\delta$. Here $`\|W-T\|=2r`$ and $|W([X,Y])|=4r$ for the Pauli matrices. A uniform error strictly below $\sqrt3$ at **all** turns therefore forces exact closure. At equality the scalar account of weight $4/3$ passes every turn. Two scalar weights $4/3,5/3$ give the same obstruction even when the total is known to be integral.

The tests separate exact mathematics from observational access. They assume control of all projections of the finite image, including sums across blocks. A finite sample of a few questions need not control the others. The bounds give no stability theorem for an approximately positive two-traveller kernel on an unknown monoid.
