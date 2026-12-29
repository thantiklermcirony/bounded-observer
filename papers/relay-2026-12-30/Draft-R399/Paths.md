# How many steps lie behind a silent endpoint?

**Daniel John Murray · Bounded Observer R399 · 30 December 2026 · Written proof**

[Common timing](Common.md) · [Numerical checks](paths.py) · [Log](paths.txt) · [Overview](README.md)

A pulse can fail to arrive because two routes cancel. It can also enter a station in a state that cannot leave by the next link. The second obstruction occurs even on a line with only one route.

**A single binary question, chosen randomly once per trial and repeated without keeping the answers, can expose both kinds of hidden path.** The question must be able to act inside intermediate stations. Each trial records only whether the pulse arrived. We prove exactly how many interruptions may be needed and give a finite precision test with explicit extra assumptions.

## 1. Which distance?

Let $H$ be a fixed finite Hermitian matrix, $U(t)=e^{-itH}$ and $\hbar=1$. Nonzero mutually orthogonal projectors $P_i$ sum to identity. Their ranks are $r_i$. Put $H_{ji}=P_j H P_i$ and join distinct labels $i,j$ when $H_{ji}\ne0$. Write $d=d(a,b)$ for shortest distance between two distinct labels, with infinity for disconnected pairs. This is a graph of **possible changes of label**. Its vertices need no coordinates.

Prepare $P_a/r_a$ and ask at the end whether the system lies in $P_b$. The free arrival probability is $`\|P_bU(t)P_a\|_{\rm HS}^2/r_a`$. Its order at zero is twice the first $j$ with $P_bH^jP_a\ne0$, or infinite for identically zero arrival. This $j$ can exceed $d$. If **every** station is available as a launch and a detector, the quadratic coefficient for each ordered pair already gives the directed weight

```math
 w_{ji}=\|H_{ji}\|_{\rm HS}^2/r_i,\qquad i\ne j .
```

One can then find shortest paths by ordinary graph search. Here we require only the specified launch and final detector, plus the interior control below. The added operations diagnose the graph. They change the motion, so the free arrival and clearance experiments of [Common](Common.md) must still be performed separately.

## 2. One choice per trial

Use $N\ge1$ equal periods of free motion, each of duration $t$. Between successive periods measure the **same** Hermitian involution $V$ by its two spectral projections $(I\pm V)/2$ and discard the result. Choose
$$
 V=\bigoplus_i \sigma_i W_i
$$
where the $\sigma_i$ are independent fair signs. Independently at each station of rank $r$, choose $p,q$ uniformly from $0,\ldots,r-1$ and use a fixed basis to set

```math
 W_{pq}|j\rangle
   =\exp\!\big(2\pi i p(j-q/2)/r\big)\, |q-j\bmod r\rangle .
```

This unitary permutation with phases squares to the identity, also for even $r$. Conjugating a matrix unit by $W_{pq}$ and averaging over $p$ kills every off-diagonal unit. Averaging over $q$ spreads each surviving diagonal unit uniformly. Thus
$$
 \mathbb E(W_i X W_i)=\mathrm{Tr}(X) I_{r_i}/r_i
 \quad\text{on block }i .
$$
Neither the signs nor the internal operations are redrawn within a trial. Each read preserves the probability of every individual label at that instant. Implementing this binary projective instrument can still require access across the full system. One output bit is no measure of that control cost.

## 3. Distance theorem

Let $p_{b|a}^{(N)}(t)$ be the final probability averaged over the choice and the unread outcomes. Define

```math
 S_{ba}=\sum_{\text{shortest paths }a=i_0,\ldots,i_d=b}
                 \prod_{\ell=1}^d w_{i_\ell i_{\ell-1}},\qquad
 F_{N,d}=2^{1-N}\!
 \sum_{\substack{k_1+\cdots+k_d=N\\k_\ell\ge1}}
                 \prod_{\ell=1}^d k_\ell^2 .
```

For $1\le d\le N$,

```math
 \boxed{p_{b|a}^{(N)}(t)=c_{ba}t^{2d}+O(t^{2d+1}),\qquad
 c_{ba}\ge F_{N,d}\,S_{ba}>0.} \tag{1}
```

If $d>N$, all coefficients through degree $2N$ vanish. Disconnected pairs give identically zero probability. With $s$ labels, $N=s-1$ covers every finite distance.

**Proof.** The unread Lüders operation is $X\mapsto(X+VXV)/2$. For fixed $V$, expand the probability as an equal mixture of $2^{N-1}$ branches. At each interruption a branch either applies $V$ or does nothing. Its probability is the squared Hilbert–Schmidt norm of the amplitude from $a$ to $b$, divided by $r_a$. Because $V$ preserves blocks, each Taylor term of order $j$ takes at most $j$ graph steps. In particular no branch contributes to the degree $2d$ probability except through its squared degree $d$ amplitude. Contributions at this order are nonnegative.

Keep only branches applying $V$ exactly $d-1$ times. Their successive uninterrupted periods have lengths $k_1t,\ldots,k_dt$ as in $F_{N,d}$. Fix a shortest path. In the degree $d$ amplitude isolate the coefficient of the product $\sigma_{i_1}\cdots\sigma_{i_{d-1}}$ by multiplying by that product and averaging over all signs. Each of these $d-1$ distinct interior stations must have been visited at an insertion, exactly once. Their order is forced, since the station at position $\ell$ on any shortest path has distance $\ell$ from $a$. Hence every period must contribute exactly one $H$. The coefficient is
$$
 (-i)^d\Big(\prod_\ell k_\ell\Big)
 H_{b i_{d-1}}\prod_{\ell=d-1}^{1}
 \left(W_{i_\ell} H_{i_\ell i_{\ell-1}}\right),
$$
where the matrix product runs in decreasing order from left to right and is empty for $d=1$. Different shortest paths have different interior sets by the same distance argument. Products of independent signs indexed by different sets are orthogonal in the mean. Consequently the mean squared amplitude is at least the sum of squared norms of the displayed coefficients.

Average next over the $W_i$. Starting from $P_a/r_a$, each edge multiplies the incoming uniform state's trace by its $w_{ji}$. At each interior label the independent conjugation restores uniformity with that new trace. This uses a different block at each visit, which is why repeating one fixed question suffices. Finally sum over the retained branches with their weights $2^{1-N}$. This proves (1).

**Comparing time units.** Taking adjoints reverses each branch and replaces $t$ by $-t$. The reversed branch occurs with the same weight, hence
$$
 r_a p_{b|a}^{(N)}(t)=r_b p_{a|b}^{(N)}(-t).
$$
If station $x$ reports a segment as $\theta_x=u_xt$ with $u_x>0$, let $C_{ba}$ be the leading coefficient measured in station $a$'s units, and conversely for $C_{ab}$. For the same protocol in both directions,
$$
 \frac{u_b}{u_a}=\left(\frac{r_a C_{ba}}{r_b C_{ab}}\right)^{1/(2d)}.
$$
This needs a known rank ratio, or its measurement from frequencies in a globally tracial preparation. The first nonzero term is even, although higher odd terms can survive.

## 4. What cannot be removed?

**Interference.** Give a diamond $`a\!-\!x\!-\!b`$, $`a\!-\!y\!-\!b`$ unit hopping on each edge except $`y\!-\!b`$ with hopping $-1$. All ranks are one and the diagonal vanishes. Then $H^2=2I$ and free arrival is always zero. For $N=2$ the nontrivial branch has amplitude $-(\sigma_x-\sigma_y)\sin^2(\sqrt2t)/2$. The averaged arrival is $\sin^4(\sqrt2t)/4$. Its fourth-order coefficient is one.

**Internal states and the sharp interruption count.** Make a line of $d$ links from $d$ disjoint two-state systems. Each link couples its two states with strength one and no other term. Each interior label groups the right state of one link with the left state of the next. Endpoint ranks are one. A free period can cross at most one link, however long it lasts. Even arbitrary instantaneous operations with block-diagonal Kraus operators between periods need at least $d-1$ interruptions for nonzero endpoint arrival. Measuring only the original labels leaves the disjoint systems intact forever.

For $N=d$ the only successful branch uses every insertion, crosses one link in each period and switches between the two states at every interior label. Each switch succeeds with mean squared amplitude $1/2$. Thus
$$
 p_{b|a}^{(d)}(t)=4^{1-d}\sin^{2d}(t),\qquad
 F_{d,d}S_{ba}=4^{1-d}.
$$
Both the interruption count and the coefficient bound at $N=d$ are attained. This lower bound on interruptions concerns **making arrival visible** for this fixed pair. Other launch or detection privileges can change the inference problem.

**Inaccessible interior.** Take the four-site unit chain and conjugate its Hamiltonian by a Hadamard matrix on the two middle sites only. Keep the original rank-one station projectors fixed. Distance drops from three to two. All free endpoint amplitudes are identical for every duration. More generally any preparation invariant under this conjugation, endpoint instruments commuting with the conjugation as channels for each outcome, and invariant final effects give identical records by cancelling successive conjugations. This holds also for adaptive choices. For a longer chain a Fourier basis change on all interior sites again makes both endpoints adjacent to every middle label. The discrepancy can be arbitrarily large. The repeated question breaks this ambiguity because it has access to the specified interior labels.

## 5. A finite precision version

Assume known bounds $`\|H-\lambda I\|\le B`$ in operator norm and $w_{ji}\ge w>0$ for every directed edge. The scalar shift has no influence on probabilities. Let

```math
 s_k=\sqrt{F_{N,k}w^k}\,t^k,\qquad
 \frac{(NBt)^{k+1}}{(k+1)!}\le s_k/4
 \quad(1\le k\le N).
```

Choose one sufficiently small positive $t$ meeting these inequalities. Estimate the square root of arrival probability to absolute error at most $\epsilon=\min_k s_k/8$. Report the **first** $k$ where the estimate exceeds $s_k/2$, or distance greater than $N$ if none does.

To verify this, stack all branch amplitudes, including the question choices, with square roots of their probability weights and divide by $\sqrt{r_a}$. The norm of this vector is $\sqrt{p_{b|a}^{(N)}(t)}$. After centering $H$, the order $j$ derivative of the stacked vector has norm at most $(NB)^j$ by the multinomial product rule, unitarity and $`\|P_a\|_{\rm HS}=\sqrt{r_a}`$. The displayed inequality bounds the Taylor remainder in that vector after order $k$. For $d>k$ its norm is at most $s_k/4$. At $d=k$, (1) and the reverse triangle inequality give at least $3s_k/4$. The test follows without a claim about $k>d$.

For $M$ independent trials with sample frequency $\hat p$, the mean squared error of $\sqrt{\hat p}$ is at most $1/M$. Indeed for $p>0$ it is bounded by $\mathbb E[(\hat p-p)^2]/p=(1-p)/M$, and for $p=0$ it vanishes. Thus $M\ge1/(\alpha\epsilon^2)$ suffices for failure probability at most $\alpha$. This conservative guarantee can cost an enormous number of trials. Without a lower bound on nonzero weights, a link can approach absence continuously in every fixed finite experiment.

## 6. Scope and comparisons

[Szigeti et al.](https://arxiv.org/pdf/1905.03914) discuss short-time powers in quantum walks and cancellation between shortest paths, including their Figure 3. [Wang et al.](https://arxiv.org/pdf/2402.15843) compare tracking with local monitoring in first-detection experiments, including the effect of tracking on dark states in Figure 5. Here the quantity is the final arrival probability after a repeated, randomly selected, unread binary measurement on labels of arbitrary rank. We make no priority claim.

The [replay](paths.py) uses the two outcome projections directly, enumerates the finite menu and computes Taylor coefficients by the density matrix equation. It checks the three examples, the finite thresholds with a disconnected extra station, and a complex network with unequal ranks and $N>d$. The [log](paths.txt) contains synthetic calculations only. A distance in this graph counts allowed changes within a chosen family of measurements. Deriving which measurements physical observers can implement, and whether different observers obtain the same physical geometry, requires further input.
