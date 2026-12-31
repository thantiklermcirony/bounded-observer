# A finite exact certificate and what it says about time

[Exchange theorem](Main.md) · [Exact arithmetic](certificate.py) · [Transcript](certificate.txt)

The common exchange floor in the theorem is quantified over all finite histories. With finitely many generating operations there is a way to certify it from finitely many **exact** comparisons under the structural hypotheses. No advance bound on dimension is needed. The check can run forever when there is no such bound. The independence, positivity and composition rules are still assumed universally.

## 1. A finite certificate for exclusion

Start from the Gram form $`\langle a,b\rangle=F_1(a^*b)`$ on linear combinations of single-track words. Add letters on the left from a finite generating alphabet closed under adjoints. Use the empty word initially. Keep actual words as a basis by testing Gram ranks. Stop the first time all one-letter extensions lie in the current span. Denote the resulting list by $B_1,\ldots,B_h$.

This is a true span modulo zero length. Indeed a null vector $v$ is orthogonal to every vector by positivity. Therefore $`F_1(v^*x^*xv)=0`$ for any word $x$. Its left multiples are null too. A plateau thus controls all lengths. This proof uses no matrix model or norm bound on the steps.

For each size $n$, sum the nonnegative comparisons

```math
 A_n=\sum_{i_1,\ldots,i_n}
 F_n\big(D(B_{i_1},\ldots,B_{i_n})^*P_n D(B_{i_1},\ldots,B_{i_n})\big).
```

One may divide by $`(\sum_i F_1(B_i^*B_i))^n`$, which is positive. This gives the signed weight for an independently mixed preparation on every track. Stop at the first zero. If it is $A_{d+1}$, the last successful size is exactly $d$.

**Why this suffices.** Every basis product is killed by that projection in the comparison space. An arbitrary product word reduces to a linear combination of basis products and a finite sum of terms with one null factor. By disjoint factorization each such term has zero length as a multitrack vector. The signed projection cannot increase length. Hence every product history is killed. Any larger alternating projection factors through this one. Sections 4–8 of [the theorem](Main.md) now give the full density, the matrices and the universal floor. The argument up to this point did not posit a finite dimension.

**Why this terminates when bounded.** In a minimal realization the one-track vectors can be identified with $Q(a)\sqrt R$ under the Hilbert–Schmidt inner product. Thus $h\le d\mathrm{rank}(R)\le d^2$. The plateau is certified by word length at most $h$ on each side of a comparison. The first signed zero takes $d+1$ tracks. The number of individual basis products at size $n$ can be $h^n$, each with a signed sum over $n!$ permutations. These are bounds on measurement settings and widths, not on the repetitions needed to resolve near-zero quantities.

In [the exact examples](certificate.txt), a four-level truncated shift and its adjoint reach four dimensions. From a pure start the local ranks go $1,2,3,4,4$. From a mixed rank-two start they go $1,3,5,7,8,8$. In both cases the first zero of the mixed alternating comparison is at five tracks. Using the untouched source alone would have given one and two. With only identity available, the same mixed start instead gives local rank one and physical reachable dimension two. One-track rank, launch rank and reachable dimension are different numbers.

## 2. How wide a comparison suffices for the entire model?

Choose a successful product at size $d$. The conditioned port recovers the enlarged trace of any word using these $d$ tracks plus one fresh ordinary track per occurrence of the preparation symbol. Start at the identity in the enlarged matrix algebra. The space of words up to length $d^2-1$ spans it, since each strict increase adds at least one dimension and a plateau persists. Trace Gram entries of that basis and entries with one extra letter determine all left multiplications. They require words of length at most $2d^2-1$. Consequently **$d+2d^2-1$ tracks suffice** to specify every raw experiment by reconstruction, including the earlier certificate, with exact data. This bound is conservative. It counts simultaneous tracks, not hardware complexity.

There cannot be a fixed track count independent of dimension. With no nonidentity journeys take $D-1$ distinct positive spectral weights of sum one, $D\ge2$. Add a zero root and change just the constant coefficient of the monic root polynomial by a sufficiently small amount, choosing its sign to move zero right. Each simple root stays real and positive by isolating disjoint sign-changing intervals. The sum remains one. Through order $D-1$ every power sum agrees by Newton's identities. Hence every comparison up to that size agrees, but the rank is now $D$. The script gives rational brackets for $D=4$. In particular, if an upper bound $D$ is known, even deciding the rank can require $D$ simultaneous tracks.

## 3. When does a forward step have an inverse?

The reconstruction gives matrices for histories. It has not required a forward step $u$ to be lossless. After a plateau, check

```math
 F_1(B_i^*u^*uB_j)=F_1(B_i^*B_j)\quad\text{for all }i,j .
```

By the span property and stability under left multiplication this says that left action by $u$ is an isometry on the one-track comparison space. Its adjoint is the left action by $`u^*`$. Thus $`(Q(u)^*Q(u)-I)Q(a)\sqrt R=0`$ for every history $a$, since that word difference is null. The ranges span the entire minimal carrier space. Hence $`Q(u)^*Q(u)=I`$ and in finite dimension the reverse product is identity as well. One launch norm alone could miss even total loss on the next accessible state.

For a waiting family labelled by nonnegative real numbers, **add** the semigroup relation, identity at zero and the same lossless test for every wait. Here the basis must span the full vocabulary with waits included. Assume continuity at zero of the finite list $`F_1(B_i^*u_t B_i)`$. This makes $`\|(Q(u_t)-I)Q(B_i)\sqrt R\|_2`$ tend to zero by expanding the squared Hilbert–Schmidt norm. Their ranges span, so the matrices are continuous at zero. Commuting unitaries diagonalize together. Each continuous scalar phase on the half-line with the semigroup law extends by conjugation to negative time and has form $e^{-itE}$ for real $E$, by taking a continuous local argument and using additivity. Thus $Q(u_t)=e^{-itH}$ with $H$ Hermitian.

This is a conditional derivation of the form of closed motion. It explicitly assumes additive duration labels and continuity. Arbitrarily different spectra pass these requirements. Even two levels with generators $\mathrm{diag}(0,1)$ and $\mathrm{diag}(0,2)$ obey the same structural requirements at the same imposed time scale. They give different interference curves. The experiment can distinguish laws that the general principles still allow. The [pointer construction](Clock.md) uses ratios of internal rates and gives a readout without precise external timing. It does not select the universal generator or create its own launch.
