[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/Crowd.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# Two at a time can agree exactly while a crowd disagrees

Daniel John Murray · Bounded Observer · R308 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R308/crowd.py) · [Results](../../../papers/relay-2026-12-28/Inside-R308/crowd.txt)

How far apart can two descriptions look when different people meet **different** partners of the light? Here are three answers for the sixteen-qubit comparison in the parallel reader study.

* Even with **exact** agreement for every pair of partners, local yes-or-no readings and ten parity checks can exhibit a probability gap of $1023/1024$. This is sharp for the separate measurements defined below.
* In the three specified mixing circuits, the mean gap for the worst pair is about 0.035. With unrestricted joint access, **any eight** partners together with the two fallen labels force a gap of at least 0.9375. For the three replayed states **no seven** reach 0.9.
* With seven independent copies of the same preparation, a crowd with all sixteen labels can demonstrate a gap above 0.916 without knowing the mixing gates. Each person handles at most three local qubits at once.

These tests have different costs. A gap is a difference of probabilities. If the two hypotheses have equal priors, a gap of 0.9 gives 95% correct discrimination.

## 1 · The comparison

A twelve-qubit body releases one qubit at a time. Two additional qubits enter after emissions two and four, each initially Bell paired with a keeper outside. No emitted qubit is used again in preparing the state. At the end the body is empty. The fourteen light qubits and both keepers are in a pure state $\psi$.

Let $K$ denote the two keeper indices, representing the two fallen labels in the comparison. For a set $S$ of distinct light indices put $d=4\cdot2^{|S|}$. The reader study's distance is

```math
\Delta(S)=\frac12\left\|\rho_{KS}-I_d/d\right\|_1,
\qquad \rho_{KS}=\mathrm{Tr}_{\bar S}|\psi\rangle\langle\psi|.
```

This is the maximum probability gap of a binary effect, attained by the positive spectral subspace of the difference. Once both falls and all emissions in $S$ have happened, later unitaries on the unobserved remainder cannot change this marginal.

The physical reading of these labels requires care. At the end write $U_{\ell f}$ for the isometry from the four possible joint fall inputs $f$ to light strings $\ell$. Then $\psi_{f\ell}=U_{\ell f}/2$. The alternative interior description uses the row $V_{f\ell}=2^7U_{\ell f}$ mapping the interior labels to the empty body. On a maximally entangled test of the labels with their external copies, an interior projection $P$ followed by this map has squared weight

$$
2^{-16}\mathrm{Tr}(P V^\dagger V P)
=\mathrm{Tr}(P\overline{|\psi\rangle\langle\psi|}).
$$

The unmodified interior test gives $`2^{-16}\mathrm{Tr}\,P`$. Complex conjugation only conjugates the required measurement basis. Thus the distance compares well-defined projection weights here. It does not supply a physical way to reach the labels, transport the keeper systems, or perform arbitrary interventions through a nonisometric map. A general instrument can disturb subsequent weights. The following bounds on POVMs concern ordinary discrimination of the specified marginal states.

## 2 · A sharp limit for individual readings

Assume $\rho_{Kij}=I_{16}/16$ for every distinct pair $i,j$ of lights. Allow any measurement whose effects are sums of positive products across the fourteen individual light sites and the four-dimensional keeper block. This includes local measurements coordinated by classical messages, without shared entangled apparatus.

For a rank-one product outcome choose each sign observable $Z_i$ with the desired local vector as its $+1$ eigenstate and let $\Pi$ project onto the desired keeper vector. Write $W=\sum_i Z_i$. Every eigenvalue of $W$ is even, hence $W(W+2)\ge0$. It equals 224 on the all-plus vector. The probability of that outcome is at most

$$
\frac{\langle\Pi W(W+2)\rangle}{224}
=\frac{14/4}{224}=\frac1{64}.
$$

The constant term uses the keeper probability $1/4$. The linear and pair terms vanish by the assumed marginals. Spectrally decompose each positive product and sum. Every separable effect $E$ satisfies $\Pr_\psi(E)\le\mathrm{Tr}(E)/64$, at most 1024 times its uniform probability. The overlap of the two outcome distributions is at least $1/1024$, proving the stated gap bound. In fact for any outcome of probability $p$ under $\psi$ the lesser probability is at least $p/1024$.

If the keepers are unavailable, a rank-one product projection on all light leaves a single unnormalized pure vector on $K$. Choose $\Pi$ along that vector in the proof. The same $1/64$ probability ceiling applies. The uniform probability is now $2^{-14}$, so the maximum gap is at most $255/256$. This strengthening uses purity of the whole.

A stability version holds when $K$ is exactly uniform and each pair distance is at most $\epsilon$. Combine the linear terms with the pair terms as

```math
W(W+2)=14I+2\sum_{i<j}
\left[Z_i Z_j+(Z_i+Z_j)/13\right].
```

Each bracket multiplied by $\Pi$ has spectral range of length $2+2/13$. Its mean can move by at most that length times $\epsilon$. The product probability ceiling becomes $1/64+7\epsilon/4$. This bound allows substantial collective disagreement even at zero error.

## 3 · A crowd attains both bounds with linear checks

Use binary arithmetic. Put equal positive amplitude $1/8$ on the 64 words indexed by two keeper bits $u,v$ and four free bits $z$. Index light sites by the nonzero four-bit vectors $x$ except $1111$. Their bits are

$$
y_x=z\cdot x+u x_1x_2+v x_3x_4\pmod 2 .
$$

For fixed $u,v$, any two distinct $x$ are linearly independent, giving two fair independent bits. Off-diagonal entries vanish after tracing out the other lights. Indeed any nonzero difference word has at least three nonzero light bits. To check this, a nonzero linear function has weight eight on the full cube. A nonzero quadratic part leaves a variable pair with the product term. On each of the four slices fixing the other two variables, the parity of its four values is odd. Hence its weight is at least four. Deleting $0000$ and $1111$ removes at most one nonzero value.

Measure each site in the displayed basis. The four unit-vector sites give $z$ directly. With $u,v$ known, check the other ten equations. Without the keepers, first recover $u,v$ from sites $1100,0011$ and check the other eight. The prepared state always passes. Uniform data pass with probabilities $2^{-10}$ and $2^{-8}$ respectively. The two upper bounds are attained. In the indicated order the verifier needs six remembered bits and a failure flag, plus the known order. The people must communicate their readings.

**It fits the fall times.** Send the four unit-vector sites first as halves of Bell pairs made within the original body. Keep the first arrival untouched until the second enters. At that instant the ten remaining body qubits hold $z,u,v$ coherently and four blanks. The remaining ten light bits are an injective linear function of those six bits. To see injectivity, vanishing cross-pair outputs $13,14,23,24$ make all four $z_i$ equal. The within-pair outputs then give $u=v=0$, and a triple output forces $z=0$. Extend the six independent columns to an invertible ten-bit map. Row elimination implements it by controlled flips and swaps. Emit the resulting sites. This example uses the same sizes and arrivals with deliberately different mixing gates.

## 4 · What happens in the three mixing circuits?

With $k$ lights and both labels available, the complement has dimension $r=2^{14-k}$. Projection onto the marginal support gives the universal lower bound

$$
\Delta(S)\ge 1-r/d=1-2^{12-2k}.
$$

At $k=8$ this is $15/16$, for every choice of lights. The support test may require a calibrated joint operation.

For an upper test let $`P=\mathrm{Tr}\,\rho_{KS}^2`$ and let $q$ be the rank fraction of the maximizing projection. Writing $\Delta=\Delta(S)$, Cauchy–Schwarz gives $dP\ge(q+\Delta)^2/q$ for $q>0$. Since $q\le1-\Delta$, when $\Delta\ge1/2$ the right side is at least $1/(1-\Delta)$. This tests all effects using one purity.

The replay uses seeds 1, 2 and 3 of the twelve-site example. Choose ordered distinct active sites uniformly and apply two-qubit unitaries obtained by complex Gaussian QR with the triangular diagonal phases removed. Start with eight such gates per active site. Remove a uniformly chosen active site per emission, mix with four gates per remaining site, append each scheduled arrival and mix with six gates per active site on its entry. Omit mixing on fewer than two sites. This uses 558 mixing gates per circuit. The exact sampling order is in [crowd.py](../../../papers/relay-2026-12-28/Inside-R308/crowd.py).

For each realized final vector the replay visits all 3,432 choices of seven lights, computing purity on the complementary seven light qubits. For each of the three rounded states it checks $512P<5.115$. This gives $\Delta<0.805$ even with the small vector rounding allowance below. Smaller selections obey the same ceiling by discarding sites. The threshold of eight for a gap of 0.9 is for a **fixed selection** and unrestricted joint read. It does not bound adaptive searches through a larger set of sites.

| Seed | Largest two-light gap | All-site computational read | Best one parity with at least three lights |
|---:|---:|---:|---:|
| 1 | 0.03046 | 0.36862 | 0.00868 |
| 2 | 0.03639 | 0.36599 | 0.00846 |
| 3 | 0.03680 | 0.36671 | 0.00901 |

These three columns are numerical. The middle column uses the optimal classical decision on all sixteen computational outcomes, accepting strings whose prepared probability exceeds $2^{-16}$. Its generic table has 65,536 entries. The right column uses one bit of running parity with a chosen mask. Its gap is half the absolute sign expectation. The replay checks all masks in that basis by a Walsh transform. Other local bases, adaptive measurements and other classical decisions are outside that optimization. At the opposite extreme, access to all wires and the known inverse preparation permits projection onto the initial state, with gap $1-2^{-16}$.

**Numerical scope.** The sampled vectors depend on the random generator and numerical QR. For the seven-light check round their real and imaginary components to integers in units $2^{-24}$ and normalize. The vector change, including normalization of the computed unit vector, is below $0.00003$ by Euclidean norm, also bounding any gap change. On the integer vector let $z$ be its squared norm, checked below $2^{49}$. The complement Gram matrix $G$ uses integer-valued binary64 products. Absolute dot sums stay below $z$ by Cauchy–Schwarz. The replay rounds each real and imaginary magnitude upward in units $2^{24}$, sums squares and scales back for a purity upper bound after division by $z^2$. The sum of squared rounded magnitudes is at most $2z^2/2^{48}+2\cdot2\cdot128^2<2^{53}$. This uses exact integer ranges with ordinary binary64 dot products. It checks the replayed arrays, without certifying random gate generation across libraries or estimating the frequency of the result over circuits.

## 5 · No calibration if the whole preparation repeats

Take independent copies of the same final pure state, compared to independent uniform states in dimension $D=2^{16}$. Give each person only the copies of their own site. For a group of $m$ copies, each person measures the eigenphase of the local cyclic permutation. Add the phase indices modulo $m$ and accept sum zero. Permuting entire copies is the product of these local permutations. Identical pure copies always pass. For prime $m$ the uniform pass probability is

$$
\frac{1+(m-1)D^{1-m}}m.
$$

Indeed the projection onto eigenvalue one averages the powers of the permutation. Each nonidentity power fixes $D$ basis strings. Run disjoint groups of sizes $2,2,3$ and require all three passes. The gap is **0.916664** to six decimals. No local station needs more than three simultaneous qubits, and the messages are classical.

Seven copies are minimal for this threshold **within the tests using global phases of commuting copy permutations**. An abelian group of permutations embeds in the product of its restrictions to its orbits. On each orbit the faithful transitive abelian restriction has size the orbit length, since a permutation fixing one point fixes every point. For at most six copies the maximum product of orbit lengths is nine. Uniform data pass the common invariant projection with probability at least the reciprocal of the group order, from the identity term alone. The pure hypothesis is concentrated on the invariant phases. Thus the phase outcomes cannot give gap 0.9. No lower bound for arbitrary local protocols follows.

The copy test presupposes repeatable preparations and access to the same sites across runs. A single history gives no such resource. In that setting the linear example already shows why agreement on every pair cannot settle the crowd's question.
