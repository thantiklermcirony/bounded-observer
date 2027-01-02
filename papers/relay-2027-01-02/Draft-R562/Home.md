# How to test the whole network from home

**R562 · First returns and a local measurement · Written argument**  
[Path conditions](Route.md) · [Capacity theorem](Spectral.md) · [Simulation](excursions.py) · [Output](excursions.txt)

A reader can test whether the network supports a common full alphabet without knowing the network, carrying a global compass or maintaining a coherent reference back home. It does need to recognize a return, compare several labeled systems at the same site, retain a small classical result and ensure independent journeys. **Three systems that always travel together can falsely signal perfect preservation.**

## 1. Sample an excursion

Use any finite connected undirected network with unitary links and inverse transport on a reverse link. Walk until the first strictly positive return to the starting site $r$. Every edge has positive transition probability in both directions and the path distribution is independent of the state. Assume a stationary transition rule. The return has finite mean because a uniformly positive chance of reaching $r$ within a fixed finite number of steps exists from every site. No upper bound on the realized length is assumed.

Let $K$ be the mean channel of these first returns. At each trial with probability one half simply do nothing, and with probability one half take such an excursion. Denote this channel by $L=(I+K)/2$. The identity is included explicitly to rule out a change of frame common to all sampled paths.

**Whole-network criterion.** The three-copy defect $\Delta(L)$ of [R561](../Draft-R561/Records.md) vanishes if and only if one full alphabet of $q$ messages works on every route with the receiver told only the endpoint. To see this, a perfect code on $L$ has orthogonal pure output lines, which the identity branch forces to agree with its input lines. Positivity forces each first-return unitary to preserve those same lines. Every rooted closed walk splits at its visits to $r$ into first returns. Thus every closed walk fixes the lines. Transport them to any site by any path. Reversal proves independence of the choice. Conversely such an alphabet survives $L$. This argument requires no equal probabilities and no metric. Its conclusion is existence. Finding the encoding and teaching each site its decoding basis are separate tasks.

For precision about chronology, timing information changes the criterion. A [parity bit](Route.md) can strictly increase the available alphabet. The test here deliberately discards the times.

## 2. A measurement with no stored quantum reference

For any channel $F$ on dimension $q$, let $B$ be the reference partial transpose of its normalized Choi state. Take $k$ individually addressable systems initially maximally mixed and let $C$ cyclically permute them. Measure the eigenvalue of $C$ at departure. Apply $F$ independently to each system and measure the same permutation again on arrival. If $s,t$ are the two complex unit eigenvalues, then

$$
 \mathbb E[st]=q^{-k}\mathrm{tr}\left[C F^{\otimes k}(C)\right]
 =\mathrm{tr}(B^k).
$$

Multiply the readings, including their signs or phases. Taking a conjugate instead changes the quantity. For spectral projectors $\Pi_s$ the joint probability is $q^{-k}\mathrm{tr}[\Pi_t F^{\otimes k}(\Pi_s)]$ by the maximally mixed preparation. That proves the first equality. For the second, the partial-transpose entries are $`q B_{ab,cd}=F(|d\rangle\langle b|)_{ac}`$. Thus expanding the trace of the power gives the sum of products

```math
 q^{-k}\sum_{\mathbf a,\mathbf b}\prod_{j=1}^k
 F(|b_{j+1}\rangle\langle b_j|)_{a_j a_{j+1}}
```

with cyclic indices. These are precisely the matrix entries selected by the two shifts in the first expression. The underlying permutation invariant has [older antecedents](../Draft-R561/prior/TriplePrior.md). For a related use of internal symmetries in the absence of a shared frame see [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0302111). No priority is claimed.

At $k=3$ the departure outcome can be stored as a trit. For $F=L$, unitality gives $\Delta=q-q^3\mathbb E\mathrm{Re}(st)$. The real score is 1 or $-1/2$. This gives a bounded estimator with no coherent stationary reference. It still requires coherent permutation measurements, storage of earlier arrivals until all three are present, classical records and independent repetitions. For example, the standard deviation of the mean defect from $M$ independent trials is bounded by $3q^3/(4\sqrt M)$. A noisy finite experiment can reject a proposed expectation with a specified error budget. It cannot demonstrate exact equality to the maximum.

**Failure control.** Applying one of identity and the three Pauli actions uniformly at random maps any qubit to the maximally mixed state. Independent draws give the true third moment $1/16$. If the three systems always see the same random action, that collective action commutes with the permutation, so the readout instead gives $1/4$, exactly the perfect-alphabet value. Every single-system marginal is unchanged. Randomizing launch times is insufficient if the environment has long memory. The product-channel assumption itself needs a check.

## 3. What geometry the reader can infer

Assume detailed balance on reverse edges with stationary probabilities $\pi$. Reversing a first return preserves its probability and takes the adjoint action. Thus $K$ is self-adjoint and $0\le L\le I$ as an operator on matrices. Use the field transport $T$ of the [spectral calculation](Spectral.md), allowing nonlazy steps here. In the splitting into $r$ and its complement $O$,

$$
 K=T_{rr}+T_{rO}(I-T_{OO})^{-1}T_{Or}.
$$

Indeed the series counts excursions with zero, one or more intermediate steps off the root. Its convergence follows by comparison to the scalar walk killed on reaching $r$. With the stationary inner product the same formula is the Schur complement in the following variational equality,

$$
 \min_{f(r)=X}\langle f,(I-T)f\rangle_\pi
 =\pi_r\langle X,(I-K)X\rangle_F .
$$

The minimizer is $f_O=(I-T_{OO})^{-1}T_{Or}X$. Thus the cost of extending a single matrix across the graph with as little edge disagreement as possible is measured at one point, up to the stationary factor. One can recover that factor from the mean excursion duration. Indeed the expected visits to each site from departure up to but excluding the next return form a stationary row vector by the one-step balance equation. Its entry at $r$ is one, hence it equals $\pi/\pi_r$ and has total $1/\pi_r$. The minimizing field need not consist of pure letters away from the root.

Repeated powers $L^m$ converge to the orthogonal projection onto matrices fixed by every rooted transport. This follows by equality in the norm of a convex average of isometries, or by summing squared displacements. Consequently the [odd-moment formula](Spectral.md) also gives the maximum surviving classical alphabet from **first returns alone** in the limit, with $F=L^m$. No spanning tree is needed by the instrument. The time to reach that limit is not fixed by the mean duration.

## 4. A two-site obstruction

Take two sites. At either site cross by identity with probability $a$ and otherwise stay. A stay at home does nothing. A stay at the other site applies a fresh uniform Pauli action. Write $\mathcal E$ for complete qubit depolarization. For $`0<a<1`$ the mean excursion always takes two steps, while

$$
 K=(1-a+a^2)I+a(1-a)\mathcal E,\qquad
 L=(1-b)I+b\mathcal E,\qquad b=a(1-a)/2.
$$

The probability of a remote stay is $a(1-a)$. A single one suffices to depolarize. For all these graphs only one message survives all unknown paths. Nevertheless $\Delta(L)=(9/2)b^2-3b^3$ becomes arbitrarily small, while the optimal two-letter success after $m$ lazy excursions is $(1+(1-b)^m)/2$. At $a=0.0001$ the success after 100 lazy excursions in series exceeds 0.9975. The defect is about $1.12\times10^{-8}$.

Even the mean travel time can match a perfect network. Replace remote Pauli actions by identities. Couple every path and every random choice in the two models. For $N$ independent uses of the lazy excursion channel, arbitrary adaptive observations can differ in total variation by at most $1-(1-b)^N\le Nb$ since the trials coincide unless some remote stay occurs. This rules out a uniform finite trial budget for the exact property over this class. The network can be locally inexpensive to explore on average yet hide the only events that erase the record.
