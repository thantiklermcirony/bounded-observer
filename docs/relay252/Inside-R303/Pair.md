[Reading edition](../README.md) · [R303 overview](../R303.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R303/Pair.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R303/index.html)

# No finite finish, arbitrarily reliable recovery

Daniel John Murray · R303 · 27 December 2026 UTC · [Integer replay](../../../papers/relay-2026-12-28/Inside-R303/pair.py) · [Output](../../../papers/relay-2026-12-28/Inside-R303/pair.txt) · [Device](Reader.md)

The eight-site body starts in one of 70 configurations with four occupied sites and releases a packet every 32 ticks. Keep the same law and cyclic port order as the 48-packet experiment. Let it run longer. Three results hold for this **specific** law.

| Question | Conclusion |
|---|---|
| Can a joint reader identify the start perfectly after any fixed, finite number of packets? | No. Every starting configuration still gives some probability to exactly the same empty light. |
| Can it recover the whole label to any prescribed accuracy? | Yes. A single measurement works for all 70. At 768 packets its error on **each** label is at most 0.000193536. Twelve persistent qubits suffice at that horizon. |
| If told the two possible starting configurations, can a reader with only classical memory between packets do it? | Yes, with arbitrary phase-sensitive measurements. At 768 packets its **average** error is at most 0.000024192 for any such pair. |

For the pair $0246,1357$ with equal probabilities, 192 packets already suffice for error below 1%. The lower bound on information at 48 is weaker than the parallel reader simulation. This proof does not bound the optimal reader from above at 48 by the performance of any one policy.

## 1 · Why a perfect answer never arrives

In the weight-four sector write $U$ for one beat before extraction, $P_j$ for projection to site $j$ empty and $S_j$ for its 35-dimensional range. A launch that has never emitted remains in the same weight sector. The first step is $P_0 U$, followed by $P_j U$ restricted to $S_{j-1}$, with indices cyclic modulo eight.

The integer checks below show that every configuration has first silence probability greater than $1/200$ and every one of the eight 35 by 35 restrictions has least singular value greater than $10^{-4}$. Therefore, for every configuration and every finite $t\ge1$ the probability of no emission exceeds

```math
 b_t=\frac1{200}\,(10^{-8})^{t-1}.
```

Tracing out the body makes the empty-light vector an orthogonal block of every output state. This follows because its residual body has weight four and every other history has a different residual weight. Even granting a correct answer everywhere else, a uniform 70-way decision errs with probability at least $69b_t/70$ on average. For two equally likely configurations the floor is $b_t/2$. These conservative positive bounds settle exactness only. The [direct 48-step calculation](Perfect.md) gives a much stronger obstruction there. The argument does not exclude an unbounded stopping time.

## 2 · A reader with two alternatives

Let $p,q$ be unnormalized prior-weighted branch probabilities. Process each packet immediately. Given the classical record so far, propagate the two possible pure body states using the known law. Keep them orthogonal conditional on every record of nonzero probability for both alternatives.

Here is how. After a beat, expand the two alternatives as $\sum_i |i\rangle u_i$ and $\sum_i |i\rangle v_i$ in the outgoing packet, $i=0,1$. The cross matrix with entries $\langle u_i,v_j\rangle$ has trace zero by orthogonality and the emission isometry. Select a two-vector basis with zero diagonal for this matrix, using its complex conjugate as the measurement basis if required by the bra convention. Indeed a traceless two by two matrix is a complex linear combination of Pauli matrices. Choose a real unit Bloch axis perpendicular to both the real and imaginary parts of the coefficient vector. Both eigenvectors of the corresponding Pauli observable give expectation zero. The conditional body alternatives are again orthogonal. If one vanishes the label is already decided. This is the two-state construction of [Walgate, Short, Hardy and Vedral](https://arxiv.org/abs/quant-ph/0007098) applied as packets arrive.

After the last measurement, guess by the larger prior-weighted likelihood. Let $a,b$ be the squared overlaps of the normalized residual alternatives with the unique vacuum. Bessel's inequality gives $a+b\le1$ on an ambiguous branch. Hence

$$
 \min(p,q)\le p(1-a)+q(1-b).
$$

Sum over records. Ignoring packet measurements leaves the unconditional body state unchanged since only the reader depends on outcomes. **The binary average error is no larger than the prior-averaged probability that the body remains occupied.** With equal priors and upper error $e\le1/2$, the transcript therefore carries at least $1-h_2(e)$ bits by the binary error bound. The policy requires exact classical tracking, ideal local bases and a phase standard. It can differ for every offered pair. It is not a simultaneous decoder for 70 unknown alternatives.

## 3 · All 70 alternatives at once

On the full weight-four input let $E_t$ be the effect for finding the body nonempty after $t$ beats. Suppose $0\le E_t\le e I$ with $e<1$. Project the joint isometry onto the vacuum of the body, leaving a map $A$ to the light. Its polar decomposition gives

$$
 A=W\sqrt{I-E_t},\qquad W^\dagger W=I .
$$

Measure the orthonormal light states $W|i\rangle$ and assign any extra outcomes arbitrarily. For input $i$ the success contribution from the empty body alone is at least

$$
 |\langle i|\sqrt{I-E_t}|i\rangle|^2\ge 1-e .
$$

The same protocol can decode a different known input basis with the same error guarantee. For uniform labels the classical information bound is $\log_2 70-h_2(e)-e\log_2 69$ for small $e$. A bound using only the diagonal of $E_t$ would not justify this spectral argument.

To implement the measurement in one pass, store just the support of the prefix as in [Perfect](Perfect.md). For a prefix of length $s$ the sectors with $j=0,1,2,3,4$ emissions have ranks at most $`\min\{\binom{s}j,70\binom7{4-j}\}`$. The first has rank at most one and the second at most $s$. At 768 packets the sum on every proper prefix is at most $1+767+70(21+7+1)=2798$, below $2^{12}$. For arbitrarily long streams replace 767 by $70\cdot35$ to get 4481, below $2^{13}$. Only coherent storage **between** packets is counted. The result assumes access to arbitrary suitable unitaries, with no gate, precision or programming budget.

## 4 · A contraction that can be repeated

For each initial weight $w=1,\ldots,4$, propagate the nonempty effect backwards with terminal condition $E_w=I$ and $E_0=0$. In a reverse step at port $j$, form a block matrix $C$ on weight $w$ before extraction. On configurations empty at $j$ copy the corresponding submatrix of $E_w$. On configurations occupied there, remove that bit and copy the resulting submatrix of $E_{w-1}$. Cross entries are zero because the emitted occupations are orthogonal. Replace $E_w$ by $U_w^\dagger C U_w$, in descending order of $w$. Starting at port seven and cycling backwards gives the exact forward experiment at multiples of eight.

The [certificate](../../../papers/relay-2026-12-28/Inside-R303/pair.txt) bounds the following probabilities at 192 packets. The first two rows use diagonal entries. The others use the Frobenius norm as an upper bound on operator norm.

| Inputs | Upper bound on nonempty probability |
|---|---:|
| Equal mixture of $0246$ and $1357$ | 0.010 |
| Any one of the 70 configurations | 0.014 |
| Any initial vector of weight four | 0.112 |
| Any state of weights zero through four | 0.120 times its initial nonempty probability |

The last line follows by applying the separate sector bounds, since total charge conservation makes the effect block diagonal and the vacuum stays empty. After each block of 192 packets the port schedule restarts. The bound applies to any reduced body state even when earlier light is correlated with it. Thus for $k\ge1$ blocks multiply each first-block bound by $0.12^{k-1}$. At $k=4$ this gives both numbers in the opening table. As $k$ grows the upper bounds tend to zero. The lower bound in section 1 stays positive at each finite $k$. Both statements hold together.

## 5 · Arithmetic audit

The [program](../../../papers/relay-2026-12-28/Inside-R303/pair.py) starts with the [certified beat approximation](Reader.md) from [reader.py](../../../papers/relay-2026-12-28/Inside-R303/reader.py), error below $2\cdot10^{-21}$, and floors its components to multiples of $1/S$ for $S=2^{50}$. Complex matrices have order at most 70. Each rounding costs less than $100/S$ in operator norm by the Frobenius bound. Rounded beats are within $101/S$ of the exact ones.

* For the first silence, squared projected column norms of the rounded beat exceed $1/100$. For each subsequent restriction $\widehat T$, a floating solve proposes a matrix $V$ rounded to multiples of $10^{-8}$. Arbitrary-precision integer products verify $`\|V\|_F<4000`$ and $`\|V\widehat T-I\|_F<0.1`$. Thus $`\|VT-I\|<0.1+4000(101/S)<1/2`$ for the exact restriction. Every unit input has output norm at least $1/8000$. This also checks the return from port seven to zero.
* For the effect computation let $m$ bound the maximum norm error over weight blocks. The block-copy map preserves this bound. With $b=101/S$, two products and their two roundings give new error at most $(1+b)^2m+2b+b^2+(2+b)100/S$. Inductively $m\le500t/S$ through $t=192$. A Frobenius upper bound on the stored matrix plus this **operator** allowance bounds the exact operator norm. The diagonal upper bounds use that same allowance.
* The two products use signed 64-bit limbs. Split each scaled real and imaginary component as $qH+L$ with $q=2^{25}$, $`0\le L<q`$. For operands $qA+B,qC+D$ compute $AC+\lfloor(AD+BC+\lfloor BD/q\rfloor)/q\rfloor$, with floors per component. This is exact flooring at the required scale. The code checks input magnitudes below $2S$ so high limbs have magnitude at most $2q$. Each real component of a complex product is bounded by $2\cdot70(2q)^2$. Even summing three such bounds stays below $2^{63}$. The norm squares and inverse checks use arbitrary-precision integers.
* In the log the numerators over $S$ are the bounds. Decimal displays are rounded. The binary information values illustrate the equal-prior two-alternative case. The first loose Frobenius bound above one gives no useful information at 48.

The arguments assume a closed finite unitary model, ideal collection, known dynamics and no additional unobserved channels. No gravitational field, thermal spectrum or physical evaporation law follows from the model. The [Lean file](../../../papers/relay-2026-12-28/Inside-R303/Record.lean) verifies several scalar inequalities used here. The channel arguments and matrix error estimates are on paper with an integer replay.
