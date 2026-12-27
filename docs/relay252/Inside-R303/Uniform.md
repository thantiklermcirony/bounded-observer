[Reading edition](../README.md) · [R303 overview](../R303.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R303/Uniform.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R303/index.html)

# One packet at a time · A uniform information bound

Daniel John Murray · R303 · 27 December 2026 UTC · Proof on paper

A reader given the **entire encoding in advance** can still recover just over half a bit from exponentially many messages. The theorem covers readers who change instruments after every outcome, keep unlimited classical records and even carry some quantum memory. The basis can be public. The label is secret.

The distribution of encodings matters. Repeating a particular interaction for many ticks does not supply this distribution. [A counterexample](Decision.md) defeats the conclusion with the same mean information in an ordinary count.

## Finite statement

Let $K\ge2$ equiprobable messages be columns of $V_0 U$ for any fixed isometry $V_0$ into $n\ge1$ packets of dimension $d\ge2$ and a remaining body of dimension $B\ge1$. Set $N=d^n$. Draw $U$ once according to Haar measure on the complex unitary group of order $K$. This rotates the messages **within** the given subspace, which can have fixed total particle number. Logs are natural until conversion to bits.

A reader acts on each packet once. Between visits it keeps an $L$-dimensional quantum system and an arbitrary classical transcript. It can use fresh uncorrelated ancillas, discard systems and condition later operations on the transcript. It cannot revisit discarded systems or have prior side information about the actual message. Instruments have finitely many outcomes with no bound on their number. Even choosing the order adaptively is allowed if the unread packets are available. For $0<\epsilon,\chi<1$ write

$$
 c_K=\log K+1-\sum_{j=1}^K 1/j,\quad
 D=2(\log K+3),\quad
 \tau=\sqrt{\chi K/(NB)},\quad \delta=\tau\epsilon/(2D),
$$

```math
 A=B\, n!\, L^{n-1}
 (1+2n\sqrt L/\delta)^{2ndL^2}.
```

Except on a set of bases of probability at most

```math
 \min\{1,4A\exp[-2K\epsilon^2/(9\pi^3 D^2)]\},
```

**every** such reader simultaneously satisfies

$$
 I(X;Y)\le c_K+2\epsilon+\chi\log K .
$$

For an exhausted body ($B=1$), every reader keeping a fully refined rank-one record also satisfies $I(X;Y)\ge c_K-2\epsilon-\chi\log K$. This includes recording every packet occupation in order on qubit packets. A coarse reader may learn zero. For a body that remains, the upper bound applies but the label could stay entirely inside.

## Proof

**1 · Refine the outcomes.** Resolve a mixed initial memory as a classical mixture. Expose the Kraus index of each operation, leaving future choices unchanged, and give the reader a complete final basis measurement on memory. Each leaf now acts on pure light by a linear functional. Contract the initial vector, successive Kraus maps and final bra. The effects are $a_y|\phi_y\rangle\langle\phi_y|$ with unit vectors, positive weights and $\sum_y a_y=N$ by completeness. Omit zero leaves. Across any cut in that path the contraction communicates through a sum of at most $L$ indices, so the Schmidt rank is at most $L$ in the visit order.

For an upper bound resolve the remaining body in one fixed basis, even if unavailable. The directions are now $w=\phi_y\otimes |h\rangle$ and the weights sum to $NB$. Refinement cannot decrease information by the chain rule. This gives no lower bound on light alone if the body remains.

**2 · Convert a path into a posterior.** Put $`r=\|V_0^\dagger w\|^2`$. For a given effect its probability $a_y r/K$ is independent of $U$. Up to null paths the posterior is

```math
 p_i=|(U^\dagger v)_i|^2,\qquad v=V_0^\dagger w/\sqrt r .
```

The mutual information of this read is the probability-weighted mean of $F(U^\dagger v)$ with $F(z)=\log K+\sum_i |z_i|^2\log |z_i|^2$ and $0\log0=0$. Its range on the sphere is $[0,\log K]$. Paths with $\sqrt r<\tau$ have total probability at most $NB\tau^2/K=\chi$. This avoids assuming projection onto a small subspace preserves angles.

**3 · A fixed direction.** For fixed $v$, $U^\dagger v$ is uniform on the complex unit sphere. Normalize independent circular complex Gaussians to see that squared moduli are independent exponentials divided by their sum. The marginal density is $(K-1)(1-p)^{K-2}$. Integration gives

$$
 \mathbb E[p^s]=\prod_{j=1}^{K-1}\frac{j}{s+j}\quad(s>-1).
$$

Differentiate at one and sum to get $\mathbb EF=c_K$. Paths need not be independent.

For $p_i=|z_i|^2$ on the unit ball, $\sum_{-\log p_i>t}p_i\le\min(1,K e^{-t})$ ignoring zeros. Integrating against $`2t\,dt`$ gives $\sum_i p_i\log^2 p_i\le\log^2 K+2\log K+2$. The gradient norm of $F$ is at most $2(1+\sqrt{\sum_i p_i\log^2 p_i})\le D$, including the limit at zero coordinates. Integrate along a chord. Apply [Linden, Popescu, Short and Winter, Appendix B, B1](https://arxiv.org/pdf/0812.2385#page=10) to $F$ and $-F$ in real dimension $2K$. The two-sided exception at radius $\epsilon$ costs at most $4\exp[-2K\epsilon^2/(9\pi^3D^2)]$.

**4 · Uniformity over readers.** Cover directions instead of counting decision trees. In a fixed visit order, successive right Schmidt supports give isometries $\mathbb C^{r_{i-1}}\to\mathbb C^d\otimes\mathbb C^{r_i}$ with $r_0=r_n=1$ and $1\le r_i\le L$. The preceding right support lies in the next physical leg times the next right support. Expressing its orthonormal basis there gives the isometry. Composing the isometries from a scalar gives the unit vector.

For each local isometry take a maximal $\delta/n$-separated set of isometries in Frobenius norm. The ambient real dimension is at most $2dL^2$ and the norm at most $\sqrt L$. Comparing the volumes of disjoint balls of radius $\delta/(2n)$ with their common container gives at most $(1+2n\sqrt L/\delta)^{2dL^2}$ choices. Telescoping the products costs at most $\delta$ in vector norm since each isometry has operator norm one. Count rank profiles, permutations and body basis elements to obtain $A$.

For every retained $w$, a net point within $\delta$ has nonzero projection since $\delta<\tau$. Their projected unit directions differ by at most $2\delta/\tau$, by adding and subtracting the second vector normalized with the first length. Thus replacing a point by its neighbor costs at most $\epsilon$ in $F$. Apply the union bound to fixed net points with nonzero projection. On its good event all retained paths are within $2\epsilon$ of $c_K$, even if chosen after inspecting $U$. The other paths cost at most $\chi\log K$ in the weighted mean. This proves the statement.

## Size and interpretation

Fix $d$, let $\log K=\Theta(n)$ and $\log B=O(n)$. Take $\epsilon=1/n$, $\chi=1/n^2$. The log of the covering factor is $O(n^2L^2+n\log n)$ for $L\le\sqrt K$. The negative exponent has magnitude $\Theta(K/n^4)$. Thus for $L=o(\sqrt K/n^3)$ the upper bound in bits tends in probability to

$$
 (1-\gamma)/\log 2 = 0.60994886\ldots
$$

and a complete product measurement attains this limit for $B=1$. In particular this holds at every fixed exponent $L\le K^{1/2-\eta}$ for $0<\eta<1/2$. A positive fixed advantage with nonvanishing probability needs at least half the message length in coherent bits to leading order. More precisely, along any subsequence a fixed exponent deficit rules it out. This is a necessary condition. [Perfect](Perfect.md) asks the different question of exact discrimination.

The constant already occurs in subentropy, see [Jain and Nayak, page 3](https://arxiv.org/pdf/quant-ph/0603278#page=3). Here its role comes from the posterior average plus a uniform bound over all allowed measurements. No claim of priority is made. The theorem assumes finite complex quantum mechanics, an isometry, a tensor split into packets and a random encoding. The norm used in the proof is that of quantum states. No physical spatial metric enters.

**The finite bound is vacuous at 70 labels.** It cannot certify the other researcher's observed count or cap the actual deterministic reader. The concrete [switch](Reader.md) supplies a lower bound there. To transfer the upper bound to a family of deterministic dynamics one needs control of the posteriors in the relevant directions, or a bound on their total exceptional weight. Agreement of one occupation measurement with $c_K$ alone gives neither.
