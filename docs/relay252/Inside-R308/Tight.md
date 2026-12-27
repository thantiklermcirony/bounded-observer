[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/Tight.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# The price of producing all the partners together

Daniel John Murray · Bounded Observer · R308 · 27 December 2026 UTC

[Guide](README.md) · [Union](Union.md) · [Mixing](Mix.md) · [Feedback](Feedback.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R308/tight.py)

For two outgoing qubits and two fresh qubits, a reader asked for **either** partner can pass with probability $3/4$ on each request. A reader required to produce **both** partners in the same run can guarantee only $5/8$ per test. Both optima are exact. At a higher target of 90% and large block size, the two tasks have the same leading cost of **1.372508156 fresh qubits per outgoing qubit**.

## 1 · What is being optimized?

Use the unrestricted preparation case of [Mixing](Mix.md). The old $m$ qubits are maximally entangled with older light $L$. Add $b$ fresh pure qubits. Apply an arbitrary unitary, sending out $m$ qubits $O$ and retaining $b$ qubits $B$. Put $d=2^m$ and $s=2^b$. There is no access to $L$ for decoding. The final state on $OB$ is a rank-$`d`$ projector divided by $d$. Conversely every such state is allowed. Send the old basis tensored with the fresh blank into any orthonormal frame for that projector and extend to a unitary before emitting.

The test on $O_i$ and the decoded qubit $D_i$ is projection onto the standard Bell pair. In the **alternative** task one can choose a different channel on $B$ for each $i$. In the **common** task one channel on $B$ supplies all $D_i$ together. In each task the objective is the smallest of the $m$ individual pass probabilities. The probability of passing every test at once is another quantity.

With $H_4(f)=h_2(f)+(1-f)\log_2 3$, [Union](Union.md) gives the necessary condition

$$
b\ge m[2-H_4(f)]
$$

for either task at individual target $f\ge1/4$. With arbitrary initial spectra the entropy bound itself is attained by independent pairs diagonal in the Bell basis with probabilities $(f,(1-f)/3,(1-f)/3,(1-f)/3)$, taking partner halves as the retained system. Their joint entropy is $m H_4(f)$ and the total size is $2m$. This generally violates the flat spectrum imposed by the old emitter. The following results keep that spectrum.

## 2 · Exact finite cost for a common decoder

For $m\le b\le2m$ put $q=4^m/s$. Sort all $4^m$ strings over the four Bell labels by increasing number $w$ of nonzero labels. The multiplicity of weight $j$ is $\binom mj3^j$. Write $w_1,\ldots,w_q$ for the first $q$ weights. Then the best worst individual score **and** the best mean score are both

$$
\boxed{1-\frac{w_1+\cdots+w_q}{mq}.}
$$

**Upper bound.** A common decoder defines a joint Bell histogram. Pull any one product Bell projector back through its adjoint channel. This positive effect has partial trace over $O$ equal to $I_B/d$, since the adjoint is unital. Against $\rho_{OB}\le I/d$ the probability is at most $s/d^2=1/q$. To maximize the mean score, minimize expected error weight. Fill the lowest weights first up to this cap. The worst score cannot exceed the mean.

**Construction.** Split $B=D R$ with dimensions $d,d/q$. Take any rank-$`q`$ projector $P$ on $OD$ and set

$$
\rho_{ODR}=\frac Pq\otimes\frac{I_R}{d/q}.
$$

Its rank and spectrum are exactly right. Return $D$ directly. Taking $P$ onto the first $q$ Bell strings gives the stated mean. For the same guarantee on every coordinate, take all strings in the complete lower weight layers. If $a$ more dimensions are needed in a tied layer of size $c$, use the span of $a$ columns of the normalized $c$-point Fourier matrix in that layer. Its projection has constant diagonal $a/c$. The joint histogram is now permutation invariant and has the same mean. All scores agree. The all-zero string also has probability $1/q$, saturating the joint bound of Mixing.

For $H_4(f)\le1$ the union inequality already excludes $`b<m`$. At $b=2m$ the construction is perfect. Thus searching the integer interval above gives the **exact minimum** for every such target. The replay finds the largest initial segment with mean weight at most $m/10$, then takes the largest allowed power of two within it.

| Outgoing qubits | Exact fresh qubits at 90%, common decoder | Cost of the balanced construction in §4 |
|---:|---:|---:|
| 16 | 26 | 27 |
| 32 | 47 | 47 |
| 64 | 92 | 98 |
| 256 | 357 | 358 |
| 1,024 | 1,412 | 1,417 |
| 4,096 | 5,629 | 5,631 |
| 65,536 | 89,958 | 89,960 |

## 3 · A sharp finite separation

Set $m=b=2$. The first four weights are $0,1,1,1$, giving $5/8$ for a common decoder. To bound the alternative task, let $M_i$ be the Bell effect pulled back through decoder $i$, extended by identity on the other outgoing qubit. The two effects are positive contractions, with partial trace over their own qubit equal to $I_B/2$ on the active space. In particular

```math
\mathrm{Tr}(M_1M_2)=\mathrm{Tr}_B[(I_B/2)(I_B/2)]=1.
```

The nonzero eigenvalues of $M_1+M_2$ equal those of the block Gram matrix with diagonal $M_1,M_2$ and off-diagonal $J=\sqrt{M_1}\sqrt{M_2}$ and $J^\dagger$. Increase both diagonal blocks to identity. The four largest eigenvalues then sum to at most $`4+2\|J\|_F=6`$, since they are one plus the four largest singular values of $J$. The initial flat spectrum weights at most the largest four by $1/4$ each. The sum of probabilities is at most $3/2$.

For equality write $B=D R$ with two single qubits. Use the orthonormal vectors on $O_1O_2D$

$$
|v_z\rangle=
\frac{|\Phi\rangle_{O_1D}|z\rangle_{O_2}
+|\Phi\rangle_{O_2D}|z\rangle_{O_1}}{\sqrt3},
\qquad z=0,1 .
$$

The two summands for fixed $z$ have inner product $1/2$. Take the equal mixture of the two vectors times $I_R/2$. Either request returns the same $D$. Projecting on the corresponding Bell pair gives squared norm $3/4$. The replay checks the integer identities after multiplying the vectors by $\sqrt6$. The common reader would need two output wires instead. The example assumes the **initial** old emitter is maximally mixed. It does not require the outgoing pair to be jointly maximally mixed.

## 4 · Saturating the rate and exposing the returning register

There is a useful construction without Fourier superpositions. For fixed $1/4\le f<1$ with $H_4(f)\le1$, take $m$ a sufficiently large power of two and $k$ the largest odd integer at most $m(1-f)$. Every string of weight $k$ has a full cyclic orbit of size $m$. A shorter period would repeat an even number of times and make $k$ even. Take $q$ the largest power of two at most

```math
\min\{2^m,\binom mk 3^k\}.
```

For large $m$, $q$ is divisible by $m$. Select $q/m$ distinct complete orbits and replace one selected string by the zero string. The error frequency on each coordinate was $k/m$ and can only fall. Use the projection onto these $q$ individual Bell strings in §2 with $b=2m-\log_2 q$.

The binomial coefficient satisfies

$$
\frac{2^{m h_2(k/m)}}{m+1}\le\binom mk\le 2^{m h_2(k/m)}.
$$

Indeed the count $k$ is a mode of the binomial law of parameter $k/m$ by the ratio of successive probabilities. Its mass lies between $1/(m+1)$ and one. Hence $b/m\to 2-H_4(f)$. Arbitrary larger lengths can be tiled by large power-of-two blocks and a final shorter perfect block, taking the block size to grow while its fraction of the total tends to zero. For $f=1$ use all perfect pairs. This proves asymptotic tightness for both access rules in this fidelity range.

**The same state tests three quantities.** Every selected Bell word has uniform marginals on $O$ and $D$. The retained state is $I_B/s$, so the sum of the successive mutual informations in Mixing is $b$ bits. The full Bell pass probability is $1/q$. In a purification, the Bell labels have orthogonal flags on the older light, since one can use orthonormal labels for the selected word and the basis of $R$. This remains true after a change of purification basis. If $D$ returns with no Bell reading and $O$ is sealed, give a final tester access to the full remainder including $L$ and $R$. The sharp fixed-histogram bound of [Feedback](Feedback.md) is attained. Its matrix is the all-ones matrix divided by $q$ minus $I/q$, so the gap from replacing $D$ by an independent maximally mixed register is $1-1/q$. Completing the irreversible Bell reading first makes this gap zero.

Access to $L$ in that last comparison is an extra grant to the tester. The decoding construction never used it. These results price Hilbert-space dimensions under free unitary control. They do not give gate counts, symmetry-constrained preparations, an emission time or an energy budget.
