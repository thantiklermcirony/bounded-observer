[Reading edition](../README.md) · [R304 overview](../R304.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R304/Inputs.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R304/index.html)

# The source and its numerical certificates

Daniel John Murray · R304 · 27 December 2026 UTC · [Guide](README.md) · [Exact transfer](Echo.md) · [Threshold replay](../../../papers/relay-2026-12-28/Inside-R304/threshold.py)

## A fixed ring

Sites $0,\ldots,7$ have binary occupations, with no exchange signs. On each weight, use the following Hermitian matrices.

* $H$ connects configurations related by moving a particle to a vacant neighbor one or two steps away around the ring, with amplitudes $1$ and $3/5$ respectively. The diagonal sums $4/5$ times the fractional parts of the square roots of $2,3,5,7,11,13,17,19$ over the occupied sites, in site order.
* $K$ is diagonal with $13/10$ for every occupied adjacent pair, counted once.

One beat uses $U=(e^{-iH}e^{-iK})^{32}$ and then the swap between site $(b-1)\bmod8$ and the next slot for beat $b$ starting at one. A fresh empty slot therefore extracts the occupation coherently and leaves an empty site. This is the 32-tick law of the parallel *Count the telling* calculation and R303. Its graph, couplings, clock choices and quantum mechanics are assumptions. There is no claim that the later eight-tick variant has the same threshold.

## The earlier one-way result used here

The first empty output has positive probability on every starting configuration. One can check it directly from the first restricted beat. Subsequent weight-four restrictions between successive empty-site spaces have strictly positive least singular value by the check below. Thus every finite prefix of empty packets has positive probability on every basis start. On tracing out the body the entire empty string is a common diagonal block, because only it can leave four particles behind. Perfect discrimination of all configurations from the outgoing light alone is impossible at any fixed finite deadline.

For [scheduled collection](Absorb.md) and [phase errors](Drift.md) the [survival replay](../../../papers/relay-2026-12-28/Inside-R304/survival.py) also recomputes the relevant 192-beat bounds from R303. The [log](../../../papers/relay-2026-12-28/Inside-R304/survival.txt) gives integer upper numerators over $2^{50}$. The first two bounds are the mean for starts 0246 and 1357 and the worst basis start. The last uses the Frobenius norm for all possible initial vectors. At 192 the all-vector weight-four bound is below 0.112 and all nonzero weights through four have bound below 0.12. Each new block of 192 starts with the original port order, vacuum stays empty and the nonempty effect is diagonal in total weight. Consequently the probability of a nonempty body is at most $0.112(0.12)^{k-1}$ at $192k$ beats.

For a known pair of orthogonal starts, select the next packet basis to retain orthogonality of the conditional body vectors. Their two by two cross matrix is traceless, so a Bloch axis perpendicular to the real and imaginary parts of its Pauli coefficient vector gives a zero diagonal. Use the conjugate basis if required by the bra convention. The two normalized body alternatives have squared overlaps with vacuum adding to at most one. Thus at any leaf with prior-weighted probabilities $p,q$ the error $\min(p,q)$ is at most the weighted nonempty mass there. Summation gives the unconditional nonempty bound since the body receives no feedback. Using the worst basis-start upper bound 0.014 gives error at most $0.014(0.12)^3$ at 768 for any pair of configurations. This adapts [Walgate et al.](https://arxiv.org/abs/quant-ph/0007098).

The R303 reader simulates a packet measurement with row $\langle f_y|$ by mapping counter and packet $|k,b\rangle$ to $`\langle f_y|b\rangle\,|k+b\rangle`$ for outcome $y$. Completeness holds within each joint charge sector. As at most four particles arrive, five coherent levels suffice. Tracing the counter at the end preserves all interference between histories of equal total weight. The input light already lacks cross terms between unequal weights. This is the ideal baseline in Drift.

## Directed error estimates

The [integer implementation](../../../papers/relay-2026-12-28/Inside-R304/threshold.py) uses the R303 beat and limb arithmetic. The scale for the generator and exponential is $Q=10^{30}$. Floor the fields with integer square roots and rational arithmetic. For weights through four this perturbs $H$ by at most $8/Q$ in operator norm. The rounded generators have row sums of absolute values at most 16 as checked. Evaluate each exponential at a $1/32$ step by Taylor terms through degree 24. The omitted tail is at most $e^{1/2}2^{-25}/25!<1/Q$. Each real and imaginary flooring costs less than $140/Q$ in operator norm by the Frobenius bound for matrices of order at most 70. The term errors grow by a factor at most $1/2$ plus one flooring. Summing gives exponential error below $7000/Q$, including the generator error by the unitary integral difference formula. Squaring amplifies error $e<1$ to at most $3e+140/Q$. Five squarings, multiplication of the two unitary approximants and five further squarings cost less than $2\cdot10^9/Q$ per beat.

For the backward computations floor beat components onto scale $S=2^{50}$. The error is at most $101/S$ including the beat. The no-emission tests use this same scale. The first projected column norms squared exceed $1/100$ before the allowance, so the true probabilities exceed $1/200$. For each restriction $\widehat T$, a floating inverse proposes an integer-grid matrix $V$ with scale $10^8$. Integer products certify $`\|V\|_F<4000`$ and $`\|V\widehat T-I\|_F<0.1`$. For the exact $T$ this implies $`\|VT-I\|<1/2`$ and least singular value greater than $1/8000$. We use the weaker bound $1/10000$.

## Empty-body probabilities

Initialize the final nonempty effect on each weight $w>0$ to identity and on vacuum to zero. Back up one beat at a time, starting at the last port. Before the swap, on states empty at that port copy the corresponding submatrix of the effect at $w$. On states occupied at the port, remove the bit and copy the corresponding submatrix at $w-1$. The two alternatives have orthogonal outgoing slots. Cross entries are zero. Apply $U_w^\dagger$ on the left and $U_w$ on the right. For the 15 and 16 tests, stop **after** the first beat and restrict to the subspace with first site empty at weights four and three. Each is a full 35-dimensional input space since the first unitary is onto. For the survival replay back up through the first port too.

The copy operation does not increase the maximum operator error across sectors. With $d=101/S$, a bound $m$ on that error updates to at most $(1+d)^2m+2d+d^2+(2+d)100/S$. Thus it stays below $500t/S$ through $t=192$, by induction from zero. Integer products split each real and imaginary component as $qA+B$ with $q=2^{25}$ and $`0\le B<q`$. Multiply two such matrices after scaling by $S$ via $AC+\lfloor(AD+BC+\lfloor BD/q\rfloor)/q\rfloor$. This is exact componentwise flooring. Stored entries have magnitudes below $2S$ as checked, so each real or imaginary limb product is bounded by $2\cdot70(2q)^2$. Sums of three such terms fit signed 64-bit integers. The inverse, norm and Gram tests use arbitrary-precision integers.

## Why the last digit of the threshold is checked

For each of the four nonempty effects $E$, denote its grid approximation by $\widehat E$. Its norm error is below $8000/S$. The [test](../../../papers/relay-2026-12-28/Inside-R304/threshold.py) encloses the largest eigenvalue between two successive millionths.

* For the lower endpoint, propose a complex vector on a grid of step $10^{-10}$. Its real Rayleigh quotient for $\widehat E$ minus $8000/S$ must exceed the endpoint. This is checked by integer products.
* For the upper endpoint $u$, propose a Cholesky factor $V$ on the same grid for the Hermitian part of $(u-10^{-8})I-\widehat E$. The integer test uses the entire stored matrix, including its skew part, and verifies that $`\|(u-10^{-8})I-\widehat E-VV^\dagger\|_F<10^{-8}-8000/S`$. Hence $uI-E$ is strictly positive.

Subtract these bounds from one for the [reported empty-body intervals](../../../papers/relay-2026-12-28/Inside-R304/threshold.txt). No eigenvalue or factor from the floating solver is accepted on its own.
