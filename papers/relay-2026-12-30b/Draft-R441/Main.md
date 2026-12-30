# What information keeps accumulating before the first warning?

**Daniel John Murray · Bounded Observer R441 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Error exponent](Exponent.md) · [Exact process](../Draft-R438/Process.md) · [Bounded examiner](../Draft-R439/Main.md)

At each visit a device can stay quiet and return a quantum system or raise a permanent warning. Imagine trying to reproduce its behavior using one closed apparatus. A quiet event of tiny probability still has to be represented perfectly in an exact model. What does a fixed tolerance change?

## 1 · The task

Keep the port and flag convention of [R438](../Draft-R438/Process.md). The accessible output space $A$ has dimension $h$. Each new input must lie in a fixed nonzero subspace $S\subseteq A$ of dimension $s$. The user may store the previous output, supply a fresh input entangled with other systems and adapt to previous observations. The user supplies all such registers. In particular, the input restriction applies again after every quiet event. The model does not grant continuation on an unrestricted output unless it belongs to $S$.

The memoryless target has independent quiet Kraus maps $K_1,\ldots,K_q:S\to A$ (linearly independent, $q\ge1$) and warning effect
$$
 T(X)=\sum_i K_i X K_i^\dagger,\qquad D=I_S-\sum_i K_i^\dagger K_i\succeq0 .
$$
A warning leaves no further accessible port output. Only its time and correlations with earlier registers matter. The device has a quiet space $A\otimes M$ and a separate red space. It starts with a pure independent private state in $M$. Apply one fixed unitary each tick and measure just the binary flag by projection. There is no other internal disposal, supply or reset. Red must stay red through horizon $N$, with no further port intervention after the first warning. The total dimension $m_N$ counts the entire device including the port and any clock.

Error $\epsilon_N$ is the worst trace distance (half the trace norm of the difference) of the user's **complete normalized state including the classical flag history**, over all allowed users and all prefixes through $N$. It bounds unconditional event differences. We never divide by the probability of a rare branch. All logarithms are base two.

For an input density operator $\rho$, put

```math
 (\sigma_\rho)_{ij}=\mathrm{Tr}(K_i\rho K_j^\dagger),\qquad
 H_*=\max_{\rho:\ \mathrm{supp}\,\rho\subseteq\ker D} S(\sigma_\rho),
```

with $`H_*=0`$ if $\ker D$ is zero. Here $\sigma_\rho$ records the environment on the quiet branch, of trace $1-\mathrm{Tr}(D\rho)$. It is normalized on the indicated inputs. A change of minimal Kraus basis conjugates all these matrices by one unitary, so the entropy is independent of that choice.

**Theorem.** For every fixed $0<\epsilon<1$, if $m_N^\star(\epsilon)$ is the least dimension allowing error at most $\epsilon$, then

```math
 \boxed{\displaystyle\lim_{N\to\infty}\frac{\log m_N^\star(\epsilon)}N=H_* .}
```

Below the rate, the error tends to one when such a smaller nonnegative rate exists. Above it, exponentially small error is possible. [The exponent calculation](Exponent.md) gives the sharp rate of decay between $`H_*`$ and $\log q$. Exact agreement has rate $\log q$ even if the warning probability is high.

When $D=0$, the maximum entropy exchange already occurs in prior work on closed repeated channel simulation, including [Seth Douglas's general bath resource theorem](https://arxiv.org/abs/2609.18267). Here the device starts pure, the quiet channel can lose trace and the first warning must persist. The user has unrestricted external memory. The [finite examiner in R439](../Draft-R439/Main.md) is a different resource assumption.

## 2 · The converse

Suppose $`H_*>0`$. Repeatedly send halves of fresh purifications of a maximizing input and keep every output and reference. The target stays quiet with certainty. Its joint state has nonzero eigenvalues equal to those of $\sigma_\rho^{\otimes N}$ by the Schmidt decomposition, applied first to one quiet dilation and then to its tensor power.

For the simulator the branch that stays quiet is a single unnormalized pure vector including the remaining device. The user's state on that branch has rank at most $m_N$. If $`\log m_N/N\le H_*-\delta`$, the target weight of **any** such support is at most

```math
 \Pr\left[-N^{-1}\log P(X)<H_*-\delta/2\right]+2^{-N\delta/2}.
```

Here $X$ is a word drawn from the product of the eigenvalue distribution with itself $N$ times, of probability $P(X)$. Split the spectral sum at the threshold and use the trace of the projection on the light part. The first probability vanishes by the weak law on the finite positive support. Measuring quiet and the complement of the proposed support therefore gives probability approaching one for the target and zero for the replacement. This argument also excludes any subsequence with the indicated rate. For $`H_*=0`$ the lower bound is immediate.

For zero error, use the maximally mixed input on $S$ with its purification. Its unnormalized quiet environment has full rank $q$ by independence of the Kraus maps, so exact agreement requires $m_N\ge q^N$. Keeping all words in the construction below supplies the matching exponential rate. If all quiet maps vanish, excluded above, a single immediate warning with an isometry from $S$ and $N$ red ages suffices.

## 3 · One choice of weights serves every input

For $t>0$ define
$$
 a=(1+t)^{-1},\qquad F(t)=\max_\rho(1+t)\log\mathrm{Tr}(\sigma_\rho^a),\qquad G(t)=\max(0,F(t)).
$$

Choose a maximizing environment matrix $`\sigma_*`$ and write $`Z=\mathrm{Tr}\,\sigma_*^a`$. It is full rank. Indeed a mixture with a fraction $u$ of the full rank environment of $I_S/s$ would otherwise gain a term of order $u^a$ at a zero eigenvalue at a cost of only $O(u)$ on positive ones. The directional derivative toward any feasible $\sigma_\rho$ is nonpositive, so

```math
 \mathrm{Tr}(\sigma_\rho\,\sigma_*^{a-1})\le Z .
```

The trace derivative follows by diagonalizing the positive matrix and differentiating the sum of powers, also on each repeated eigenspace by taking the trace there. Let $`\tau=\sigma_*^a/Z`$. Since $-at=a-1$,

```math
 \mathrm{Tr}(\sigma_\rho\,\tau^{-t})\le Z^{1+t}=2^{F(t)}.
```

Rotate the Kraus list into the eigenbasis of $\tau$. Define lengths $\ell_i=-\log\tau_i\ge0$. The inequality for every input is exactly
$$
 \sum_i 2^{t\ell_i}K_i^\dagger K_i\preceq 2^{F(t)}I_S .
$$
An entangled input obeys this bound by taking its marginal. A history-dependent user also obeys it at each call, because no assumption on that marginal was used.

As shown in [the optimization argument](Exponent.md), $`G(t)/t\to H_*`$ as $t\downarrow0$. With positive hazard on every allowed input, $F(0)<0$ and this limit is zero. Otherwise the derivative at zero selects precisely the maximum entropy among inputs with no hazard.

## 4 · Cut only branches that are uniformly rare

For a given user expand the target into unobserved Kraus words, keeping all user registers. At any prefix $w$ of quiet outcomes let $p(w)$ be its unnormalized weight. The local bound gives
$$
 \sum_i 2^{t\ell_i}p(wi)\le2^{G(t)}p(w).
$$
Write $L(w)$ for the sum of its letter lengths. The weights $p(w)2^{tL(w)-|w|G(t)}$ have children summing to at most the parent. Stop a branch on its first crossing of $NR$ in length, or at depth $N$. The first crossings form a prefix-free set, so their total transformed weight is at most one by induction. Since $G(t)\ge0$, their total actual probability is at most
$$
 \delta_N=2^{-N(tR-G(t))}.
$$
For every retained word of one depth, $\prod_{i\in w}\tau_i=2^{-L(w)}\ge2^{-NR}$, counting repeated letters separately. The products sum to at most one at each depth, so at most $2^{NR}$ words at each depth survive. [Tree.lean](Tree.lean) proves the scalar estimates.

## 5 · One unitary, even after a warning

Give each retained prefix including the empty one its own private quiet label. For every label $w$ of depth $`j<N`$ prescribe the action on columns $S\otimes |w\rangle$ as

```math
 \psi\longmapsto\sum_{i:\,L(wi)\le NR} K_i\psi\otimes|wi\rangle
       \ \oplus\ B_w\psi,
 \qquad
 B_w^\dagger B_w=D+\sum_{i:\,L(wi)> NR}K_i^\dagger K_i .
```

Give each parent its own red entry subspace of dimension at most $s$ for $B_w$, followed by distinct red ages. Use $N-j$ such spaces counting the entry. Advance between them by identity on the internal coordinate. This retains every warning through the requested horizon.

Each prescribed input block maps isometrically. Outputs for different parents are orthogonal. The red shifts use only later ages, disjoint from all entries and from one another. The prescribed columns extend to a unitary on the same space. No unused input columns are visited under the access condition. The total dimension is bounded by

```math
 m_N\le\big[h(N+1)+sN(N+1)/2\big]\,2^{NR}.
```

To see the error bound even with coherent user operations, trace the private labels only at the end of each tested prefix. Different retained words are orthogonal and have distinct descendants. Every original warning contribution is preserved, because tracing the red entry against user registers depends linearly on the effect $B_w^\dagger B_w$. The added part of that effect is precisely the probability operator of the discarded children. The ideal and simulated user states therefore contain the same positive substate of trace at least $1-\delta_N$, consisting of retained quiet histories and original warnings before any crossing. The remaining positive parts have equal trace at most $\delta_N$, so the trace distance costs at most $\delta_N$. This argument needs no intermediate reading of a private label.

For any $`R>H_*`$ choose $t$ small enough that $tR>G(t)$. The device then meets every fixed positive error target eventually. With all words kept, the construction is exact using at most polynomial overhead times $q^N$. This proves the theorem. It counts dimensions and does not bound the cost of finding the optimizing state or synthesizing the gates.
