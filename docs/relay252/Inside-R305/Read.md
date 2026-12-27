[Reading edition](../README.md) · [R305 overview](../R305.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R305/Read.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

# A counted qubit and a coherent block

Daniel John Murray · R305 · 27 December 2026 UTC · [Guide](README.md) · [Numerical replay](../../../papers/relay-2026-12-28/Inside-R305/frame.py) · [Results](../../../papers/relay-2026-12-28/Inside-R305/frame.txt)

Let $X$ be uniform on $K=2^n$ starts. Encode $x$ as column $x$ of a complex Haar unitary $U$. The reader knows $U$ before designing the measurement. Sending the whole state through $U^\dagger$ and reading its label would recover $n$ bits. Instead suppose the reader can access some packets only as classical counts. How much can any choice of final read recover?

A **guess** scores one if the label is correct. **Information** is the reduction in Shannon uncertainty in the label, including every reported count. All logarithms in the proofs are natural. For the measurement optimization viewpoint see [Dall'Arno, Buscemi and Ozawa](https://arxiv.org/abs/1402.0602).

## 1 · A constructive lower bound with exact finite means

Count $q$ qubits in a fixed basis, $0\le q\le n$. The resulting $m=2^q$ prefixes each leave dimension $d=K/m$. Let $V_j$ be the block of $d$ rows of $U$ selected by count $j$, and $P_j=V_j^\dagger V_j$. Conditional on $j$ use the rank-one effects $V_j|i\rangle\langle i|V_j^\dagger$. Since $V_jV_j^\dagger=I_d$ they sum to identity. This is the pretty good measurement (PGM) for this ensemble. The joint law is

```math
 \Pr(X=x,J=j,I=i)=|(P_j)_{ix}|^2/K.
```

Thus the posterior at $(j,i)$ is the squared normalized $`i`$th column of $P_j$. Its mass on label $i$ equals $`r=(P_j)_{ii}`$. For $`d<K`$ this diagonal entry is beta distributed with parameters $d,K-d$ by normalized independent complex Gaussian coordinates. Weighting by outcome probability $r/K$ changes the law to $\mathrm{Beta}(d+1,K-d)$. By invariance fixing $i$, the normalized remainder is an independent uniform point on the probability simplex of $K-1$ entries.

Write $H_t=\sum_{i=1}^t1/i$, $H_0=0$. For $Y\sim\mathrm{Beta}(a,b)$ the beta integral gives $\mathbb E Y^z=\Gamma(a+z)\Gamma(a+b)/(\Gamma(a)\Gamma(a+b+z))$. The derivative at one gives $\mathbb E Y\ln Y=a(H_a-H_{a+b})/(a+b)$ for positive integer parameters. Consequently the mean entropy of that simplex is $H_{K-1}-1$. Averaging $h(r)+(1-r)(H_{K-1}-1)$ for binary entropy $h$ gives

```math
 \mathbb E\,\Pr(I=X\mid U)=\frac{d+1}{K+1},
```

$$
 \mathbb E_U I_U(X;J,I)=\ln K-H_{K+1}+
 \frac{(d+1)H_{d+1}+(K-d)(H_{K-d}-H_{K-1}+1)}{K+1}.
$$

For $d=K$ these formulas give one and $\ln K$ directly. The prefix alone gives mean $\ln(K/d)+H_d-H_K$ by the same beta calculation applied to the count probabilities of each input. Subtract this to find the information supplied by the subsequent read. At $d=1$ the prefix contains everything this strategy learns.

At ten qubits one count alone supplies 0.000704 bits on average. The final result including it supplies **4.310611 bits**. The missing information from the original ten is far greater than the information recorded in that one bit. These are ensemble means for the specified measurement. [Compression](Notes.md) also studies what happens if the note is erased before the final read.

## 2 · How far a clever reader can improve

Let $\alpha=2^{-q}$ and $\mu=1-\gamma$ for Euler's constant $\gamma$. With probability tending to one as $n$ grows, the best total information and best guessing success are

$$
 \boxed{\ I_{\rm best}=\alpha\ln K-h(\alpha)+(1-\alpha)\mu+o(1),
 \qquad P_{\rm best}=\alpha+o(1).\ }
$$

This conclusion includes any fine measurement whose nonzero rank-one effects factor across groups of qubits, each of size at most $n-q$, for $`q<n`$. Different outcomes may use different partitions and the entire measurement can depend on $U$. It also includes coarse reports admitting such a refinement. At $q=n$ take single-qubit groups. No shared quantum memory or entangled measurement across the groups is assumed. For a memory sent between groups see [Memory](Memory.md).

**Proof.** Every rank-one effect along unit vector $w$ gives posterior $`|(U^\dagger w)_i|^2`$. Its weight in the average is its trace divided by $K$. Refinement can only help guessing and information. Pick a largest group of size $k$ and fix the unit directions on all others. The vectors obtained by varying that group lie in a fixed subspace of dimension $2^k$, rotated to a random one by $U^\dagger$.

For simultaneous bounds, the number of labelled partitions and choices of largest group is at most $n^{n+1}$. Each remaining group has dimension at most $\sqrt K$ because no two can have more than half of the qubits. A unit sphere in complex dimension $D$ has a radius-$`\eta`$ net of at most $(1+2/\eta)^{2D}$ points by volume. Use $\eta=(\log K)^{-4}/(2n)$, controlling the tensor product directions by telescoping and their projections by twice this error. Log cardinality is $O(n\sqrt K\log\log K+n\log n)=o(K/(\log K)^4)$. The simultaneous upper estimate in [Shape](Shape.md) now applies to the whole family.

Write $C_K(t)=t\ln K-h(t)+(1-t)\mu$. Each refined score is at most $C_K(2^k/K)+o(1)$ and each success at most $2^k/K+o(1)$. Convexity bounds the former by the larger endpoint at $1/K$ or $\alpha$, up to vanishing error. The minimum of $C_K$ on $[0,1]$ is $\mu-\ln(1+e^\mu/K)$, so the first endpoint cannot exceed the second by more than $O(1/K)$. For $q=n$ use $2/K$ in the upper estimate with the same limiting result. These upper bounds survive averaging over every fine outcome. The fixed count and PGM in §1 attain them by the matching column estimates of Shape on at most $K$ projections per $q$. The conclusions hold simultaneously over all $q$. Only an additive error is claimed, which can exceed the guessing probability at tiny ranks.

## 3 · A finite exception

There is no general finite optimality theorem for this PGM. Take $K=4,d=2$. On the first prefix choose

$$
 P=\mathrm{diag}(1,1,1,0)-vv^\dagger,\qquad
 v=(\sqrt a,\sqrt b,\sqrt c,0)^T,\quad (a,b,c)=(1/2,1/3,1/6).
$$

Choose orthonormal rows spanning this projection and complete them to a unitary. Rotate the first two outcome rows of the amplitude matrix $P$ by the real rotation with first row $(\cos t,\sin t)$ and second row $(-\sin t,\cos t)$. This preserves completeness. The conditional joint table is the entrywise squared modulus divided by $d$. Put $r=1-a,s=1-b$. Differentiating the conditional information and the success with the same indexed guesses gives

$$
 I'(0)=\frac{2\sqrt{ab}}d\left[(a-b)\ln\frac{rs}{ab}+c\ln\frac{as}{br}\right],
 \qquad P_{\rm right}'(0)=\frac{2\sqrt{ab}}d(a-b).
$$

Indeed the two joint row derivatives are opposite, with first row $2\sqrt{ab}(-r,-s,c,0)/d$ in the three active columns. Multiply by the logarithm of the ratio of the two normalized rows on these columns and sum. Zero entries fixed by the rotation have no contribution.

Both derivatives are positive. At $t=0.05$ radians conditional success improves from 0.694444 to 0.697390 and conditional information from 0.315581 to 0.321409 nats. Keep the other prefix unchanged. The overall gains are half as large, strictly positive on an open set of encodings by continuity. The [eight-site calculation](Ring.md) gives a larger physical-model example where optimizing one score can sacrifice the other.
