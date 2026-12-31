# Can a finite record force irreversible dynamics?

**R524 · Inverse problem for the entire observed history**  
[Sharp directed-run experiment](Arrow.md) · [Exact reconstruction examples](words.py) · [Results](words.txt) · [Entropy identity](Pair.lean)

Suppose we know the whole probability distribution of a finite record, including the rare histories. How far does that take us towards an irreversible law? The answer depends on what we know about the observer's starting state and the resources the hidden model can use.

## A precise optimization

Fix an alphabet of time-even observations, a window of $T+1$ readings with $T\ge1$, and a desired distribution $P$ on the words. Use the classical or quantum model of [Arrow.md](Arrow.md). Allow arbitrary preparation, including selection of a hidden direction, with no interventions during the window. Permit the device to depend on the tested window length.

Define $\mathcal C$ to consist of distributions $Q$ on those words satisfying two tests.

1. $Q(w)=Q(w^R)$ for reversal of the word.
2. For every length-$`T`$ string $v$, $\sum_x Q(xv)=\sum_x Q(vx)$. Thus sliding the observation window by one step preserves the shorter record distribution.

**Theorem.** Among all these finite reversible devices, the exact minimum launch cost is

$$
\inf_{\mathrm{devices}} D(\rho\Vert\pi)=\min_{Q\in\mathcal C}D(P\Vert Q).
$$

The right side is a convex optimization over a finite polytope. The minimum exists since a uniform comparison is feasible and relative entropy is lower semicontinuous. Some optimal devices may be very large.

For necessity, the equilibrium history of any allowed device is in $\mathcal C$. Observing the history cannot increase relative entropy. Classically this follows by the log-sum inequality for the fixed conditional law given the start. In the quantum model the history effects commute with $\pi$. Diagonalize each block $P_\lambda\rho P_\lambda$ for the spectral projections of $\pi$ and combine those bases. Replacing $\rho$ by its diagonal in this basis leaves all history probabilities unchanged. Its entropy cannot decrease because diagonal entries are obtained from the eigenvalues by a doubly stochastic matrix, and its expectation of $\log\pi$ is unchanged. The classical log-sum argument now applies to the diagonal of the history effects.

For sufficiency, draw a vertex for each length-$`T`$ word. A length-$`(T+1)`$ word is an edge from its prefix to its suffix, carrying mass $Q(w)$. The second test balances flow at every vertex. Follow positive edges until a vertex repeats. Subtract the smallest edge weight on this cycle from each of its edges. This preserves balance, removes at least one positive edge and terminates in a finite decomposition into cycles with nonnegative weights. Edge weights need not be rational.

Each cycle is a periodic observation string because consecutive edges overlap in $T$ symbols. Use one hidden state per phase. Include a twin running backwards, splitting the reference mass equally between the two copies. Reversal exchanges copies at the same observed label. Both are permutations of their own phase slots. Their combined equilibrium distribution on the words is $(Q+Q^R)/2=Q$. If $s$ distinct words have positive $Q$-mass, at most $s$ cycles of length at most $s$ suffice, giving at most $2s^2$ states. Omit zero mass components.

Every phase $x$ now determines its future word $w(x)$. Prepare it with weight

$$
\rho(x)=\pi(x)\frac{P(w(x))}{Q(w(x))}.
$$

This is normalized, realizes $P$ exactly, and gives cost $D(P\Vert Q)$ by grouping phases. The construction is also a unitary permutation with an antiunitary reversal, as in the clock paper. It can store a great deal of information in the design and weights. We count only how selectively the device must be initialized relative to its own stationary law.

## One bit can explain the orientation of any stationary finite record

Write $M=(P+P^R)/2$. For every symmetric $Q$ one has

$$
D(P\Vert Q)=D(P\Vert M)+D(M\Vert Q).
$$

Indeed $\log(M/Q)$ is symmetric on its support. Its average under $P$ equals its average under $M$. The first term is the Jensen–Shannon divergence between $P$ and $P^R$, bounded by $\log2$ because $M\ge P/2$. This divergence has a long history as a measure of time asymmetry, notably in [Feng and Crooks](https://arxiv.org/abs/0809.0025). Here it equals a minimum preparation cost whenever $M$ passes the second test. In particular this holds whenever $P$ itself has equal prefix and suffix marginals.

Thus **one bit of initial directional selection suffices for any specified finite stationary record law**, however different its forward and reversed histories appear. This need not mean that a one-bit device can reproduce the observations. The word graph can be exponentially large. For example, if every word has positive probability then a deterministic replay device needs at least as many states as there are words.

For a less expensive example, take any finite stationary Markov chain with full-support law $\lambda$ and kernel $K$. Add a permanent hidden sign. In the positive sector run $K$, in the negative sector its stationary reverse $`K^*_{xy}=\lambda_y K_{yx}/\lambda_x`$. Reversal flips the sign, the reference is $\lambda$ times a fair sign, and preparing the positive sign costs one bit. This single enlarged device reproduces all forward lengths. The construction has two invariant classes. A model demanding rapid mixing or a specified finite alphabet can exclude it.

## The inverse problem with a time-symmetric preparation

Now forbid a launch that selects an orientation. The observed record distribution $P$ is still arbitrary. We can solve this version as well, **including quantum devices for which the future and past tests do not commute**.

Consider a string of $2T+1$ readings, indexed from $-T$ through $T$. Describe it by two words $u=(x_0,x_1,\ldots,x_T)$ and $v=(x_0,x_{-1},\ldots,x_{-T})$, both starting at its center. The set of pairs uses only matching initial labels. Swapping $u,v$ reverses the full string.

* Let $Q$ range over reversal-symmetric, prefix-suffix balanced distributions on the full strings, as in the preceding graph construction with length $2T+1$.
* Let $R$ range over symmetric probability distributions on these pairs with first marginal $P$. Its second marginal is then $P$ too. No balance constraint is imposed on the prepared distribution $R$.

**Theorem.** The smallest cost of a time-symmetric launch reproducing $P$ is the same in the classical and quantum models and equals

$$
\boxed{\mathcal I(P)=\min_{R,Q}D(R\Vert Q).}
$$

This is a finite convex program. Use zero contribution for a zero numerator and infinite cost for positive mass over zero. A uniform full-string reference and $R$ supported on the diagonal $u=v$ show feasibility at finite cost for every $P$.

### A device attaining any finite-cost pair

Require $R\ll Q$, so that each occupied launch cell has positive reference mass. A feasible pair with infinite divergence cannot be implemented relative to a faithful finite reference.

Decompose $Q$ into doubled periodic cycles using full-length words. Center each occurrence by advancing its start by $T$ positions. Give the hidden phase the physical pointer label at that center. Time reversal exchanges the two copies **at the same center**, so its action on the full centered window is the swap $(u,v)\mapsto(v,u)$. Reweight each reference phase by $R(u,v)/Q(u,v)$. This preparation is reversal invariant and attains the desired marginal at exact cost $D(R\Vert Q)$. This handles zero weights by removing unused reference components. The quantum permutation implementation works unchanged.

For classical necessity, reweight the central hidden state of a stationary path as in [Arrow.md](Arrow.md). The new full window distribution is symmetric. Observing it loses at most the initial divergence by log-sum. A quantum argument needs care because measuring the past could change the launch. We never assume that a prepared quantum state supplies a joint classical trajectory of its past and future.

### An exact dual for the cost

For a real function $f$ on future words write $h_f(u,v)=(f(u)+f(v))/2$. Then

$$
\mathcal I(P)=\sup_f
\left[\sum_u P(u)f(u)
-\log\max_Q \sum_{u,v} Q(u,v)e^{h_f(u,v)}\right].
$$

To see this extend the value function by $+\infty$ off the probability simplex. It is convex by joint convexity of relative entropy, and closed by compactness of the feasible pair spaces and lower semicontinuity of the objective. Its convex conjugate at $f$ is the maximum over $R,Q$ of $\mathbb E_R h_f-D(R\Vert Q)$ after freeing the marginal. At fixed $Q$ the maximizing distribution is proportional to $Q e^{h_f}$, which is already symmetric. Substitution gives the logarithm displayed above. Finite-dimensional convex biconjugacy gives the claimed supremum, including boundary distributions. Equivalently separate points strictly below the closed convex epigraph by affine minorants. A finite maximizing score need not exist at the boundary.

There is a concrete way to verify the inner maximum. Give each edge of the full-word graph the reward $e^{h_f}$. The maximum is the highest mean reward of a directed cycle. Decomposition bounds any balanced flow by this number, and a maximizing cycle and its reversed twin have the same average, so imposing symmetry costs nothing. A number $c$ bounds the maximum from above exactly when there is a vertex function $V$ with

$$
e^{h_f(u,v)}\le c+V(\mathrm{suffix})-V(\mathrm{prefix})
$$

on every edge. One direction is telescoping. For the other, subtract $c$ from all rewards and take the largest accumulated reward of a walk ending at each vertex, allowing the empty walk and any start. With no positive cycle one can delete repeated vertices without decreasing reward, so the maximum is finite. This supplies a checkable lower bound $\mathbb E_P f-\log c$ from a score and a potential.

### Why quantum devices obey this same dual

Let $K_u=P_{u_T}U\cdots U P_{u_0}$ and $A_u=K_u^\dagger K_u$, summing to identity. Let $B_v=\Theta A_v\Theta^{-1}$. For the stationary reference, the measured centered law is

$$
Q(u,v)=\mathrm{tr}(\pi A_u B_v).
$$

Indeed the earlier half of the word is the reversal of $v$, whose matrix is $\Theta K_v^\dagger\Theta^{-1}$. Its unnormalized output state from $\pi$ is $\pi B_v$. The repeated projection at the shared center is idempotent. This is the actual sequential law of the stationary experiment. It has the required symmetry and balance. Its entries vanish on unmatched centers.

For any finite $f$ set $S=\sum_u e^{f(u)/2}A_u$, $S'=\Theta S\Theta^{-1}$. Both are positive definite, commuting with $\pi$ though not necessarily with each other. The concavity of the operator logarithm under compression gives

$$
\log S\ \succeq\ \tfrac12\sum_u f(u) A_u .
$$

In detail, dilate by the isometry $`x\mapsto(\sqrt{A_u}x)_u`$ and compress the block diagonal with entries $e^{f(u)/2}I$. For any positive definite $X$ and isometry $V$, $(V^\dagger X V)^{-1}\preceq V^\dagger X^{-1}V$. This follows from the Schur complement on the range of $V$. Apply it to the shifted diagonal at each $t\ge0$ and integrate the scalar identity $`\log x=\int_0^\infty[(1+t)^{-1}-(x+t)^{-1}]\,dt`$. This proves the required logarithm inequality. For the general operator result see [Hansen and Pedersen](https://arxiv.org/abs/math/0204049).

With $H=\log S+\log S'$, time symmetry of $\rho$ gives $`\mathrm{tr}\,\rho H\ge\mathbb E_P f`$. On each eigenspace of $\pi$, Golden–Thompson gives

```math
\mathrm{tr}\,\pi e^H\le \mathrm{tr}\,\pi SS'
=\sum_{u,v} Q(u,v)e^{h_f(u,v)} .
```

Using the Gibbs inequality $`D(\rho\Vert\pi)\ge\mathrm{tr}\,\rho H-\log\mathrm{tr}\,\pi e^H`$ and then taking the dual supremum proves the lower bound. The logarithm step matters. A scalar convexity inequality for the exponential cannot simply be applied to a sum of noncommuting effects in the operator order.

For a single event choose $f=2t$ on successful words and zero elsewhere. The exponential reward depends only on whether zero, one or both sides succeed. The run-counting argument of [Arrow.md](Arrow.md) solves the resulting finite optimization for a directed run, with explicit extremizers.

## What finite histories leave open

These equalities concern one passive distribution, one fixed monitoring protocol, a movable hidden design and a selectable preparation. They give no classical simulation of arbitrary quantum interventions with a common finite resource budget. The construction may embed the observed correlations in its wiring and reference weights. Partial histories with selectively omitted failures need their own sampling model. Equilibrium in these propositions means a stationary reversible reference. No Gibbs temperature, unique bath or equilibration mechanism has been derived.

There is a direct challenge to the replay explanation. Choose between operations **after** launch using a fresh independent choice and record what actually reaches the device. A tape with no input path has the same output law for all choices. A controlled physical system can change it. This distinguishes the tapes described here, while a suitably equipped interactive classical system can also respond. To distinguish more general models one must count the signals, memory, preparation and allowed actions and keep them fixed across the choices. The claim is about what observations alone force.

## Three consequences for the observer

**Keep the observed reference law fixed.** The lower proof works with each particular equilibrium $Q$, before maximizing over $Q$. At that fixed $Q$ the convex conjugate is simply $\log\mathbb E_Q e^{h_f}$. The cycle construction preserves $Q$ as well as the prepared future distribution. One can build the classical device once from $Q$ and choose a separate launch for each attainable $P$. This gives no common linear correspondence between preparations and it can have a large state space.

**Reverse a preparation as an additional test.** Suppose we prescribe both the future law $P$ from $\rho$ and the future law $P'$ from its time reverse. The corresponding exact cost at fixed $Q$ is the minimum $D(R\Vert Q)$ over couplings with marginals $P,P'$, without symmetry of $R$. The initial pointer marginals must agree. Even when $\Theta^2$ is nonscalar it commutes with the step and the projectors. Thus conjugation by $\Theta$ or its inverse gives the same reversed effects. An impossible coupling on the support of $Q$ costs infinity. In the lower bound use independent scores $f(u),g(v)$, the two positive operators $\sum e^{f(u)}A_u,\sum e^{g(v)}B_v$, and the same logarithm argument. The dual normalization is $\log\mathbb E_Q e^{f(u)+g(v)}$. In the construction the reversed preparation interchanges the two halves. If $P=P'$, averaging a coupling with its swap never raises the cost, recovering the even problem. Thus one extra observation of the reversed preparation is meaningful, but an arbitrary hidden design can still be far more flexible than a specified apparatus.

**Exactly which finite records demand the most preparation?** With the reference free, every $P$ can be generated by an even launch of cost at most $\log(2T)$. For each desired word play its $T$ moves, retrace them, and repeat. Choose the reversal-fixed starting phase at the turn. Combine these cycles with weights $P$ in both the reference and the preparation. All complexity of the words, including their probabilities, has gone into the apparatus. This is an upper bound on preparation alone.

For a nonempty set $S$ of future words let $\lambda(S)=\max_Q Q(S\times S)$. It is the maximum cycle frequency of simultaneous membership of the two halves in $S$. Among laws supported inside $S$ the minimum even cost is exactly $-\log\lambda(S)$. The event must have prepared probability one, and conditioning the maximizing reference on it attains the bound. Consequently a law with support **exactly** $S$ costs $\log(2T)$ precisely when $\lambda(S)=1/(2T)$. If $\lambda$ is larger, subtract a small positive fraction of the cheaper conditional marginal from the desired law and renormalize the rest. Convexity and the universal upper bound give strict improvement.

For a single desired word $w$, form its palindrome by writing $w$ backwards and appending $w$ without the repeated central label. Let $d$ be its shortest positive period, allowing overlap without requiring that $d$ divide the string length. Occurrences in a periodic record must be at least $d$ places apart, since a shorter overlap would be a period. Repeating the first $d$ symbols attains one occurrence per $d$ places. Reversing the periodic record preserves this frequency because the word is palindromic. The exact minimum is therefore **$\log d$**. This concerns the cost at certainty with time-even preparation. It is computable from a string without estimating an unobserved entropy-production rate.
