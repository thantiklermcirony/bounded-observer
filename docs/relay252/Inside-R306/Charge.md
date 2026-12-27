[Reading edition](../README.md) · [R306 overview](../R306.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R306/Charge.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R306/index.html)

# How much of a clock is visible in the rest of the world?

Daniel John Murray · R306 · 27 December 2026 UTC · [Guide](README.md) · [Checks](../../../papers/relay-2026-12-28/Inside-R306/charge.py) · [Results](../../../papers/relay-2026-12-28/Inside-R306/charge.txt)

Even if the source never touches the reader's pointer, a conservation law can leave evidence of its setting elsewhere. How much evidence is unavoidable when the source can choose a limited part of the rest of the system to inspect? No position, distance or preferred frame enters the question.

## 1 · The state-independent part

Let a pointer have orthogonal settings $t$ with probabilities $p_t$. Its charge at setting $t$ is $q_t$. A second system of $n$ binary sites balances the pointer. Each carries zero or one unit. These systems have fixed combined charge $Q$. Conditional on $t$, the sites contain exactly $M_t=Q-q_t$ units, with $0\le M_t\le n$. The source can inspect a set of $k$ sites before committing a separate input. It chooses the set knowing the preparation but without other evidence about the actual setting. The pointer record is classical in use. A projective reading in this basis commutes with total charge. Interference between settings is outside this question.

For a set $A$ of $k$ sites count the number $j$ occupied in it. Averaged uniformly over the sets, the exact law conditional on $t$ is

$$
 H_t(j)=\frac{\binom{M_t}{j}\binom{n-M_t}{k-j}}{\binom nk}
       =\frac{\binom kj\binom{n-k}{M_t-j}}{\binom n{M_t}}.
$$

Terms with impossible lower indices are zero. In any occupation word the formulas follow by counting subsets or words. All count effects are diagonal in those words, so arbitrary amplitudes, correlations, phases and mixtures in a sector give the same set average. The average effect is a scalar on the entire sector. No distribution on initial states was assumed.

## 2 · A sharp bound for every classical decision

Fix a payoff $u(t,a)$ with finitely many actions $a$. The source chooses its set and any joint quantum measurement on it, acting on the result. Among all allowed preparations, the least possible score of this best-informed source is

$$
 \boxed{\quad \sum_j\max_a\sum_t p_t H_t(j)u(t,a).\quad}
$$

For the lower bound use an optimal action from this expression for each $j$. Its average over the sets attains the formula, so some fixed set does at least as well. The source needs no randomness to select such a set.

For equality, let $|D^n_M\rangle$ be the normalized equal superposition of all words of weight $M$. One allowed pure state is

$$
 |\Psi\rangle=\sum_t\sqrt{p_t}|t\rangle|D^n_{M_t}\rangle .
$$

Across any cut of size $k$, grouping the words by their count gives

```math
 |D^n_{M_t}\rangle
  =\sum_{j:H_t(j)>0}\sqrt{H_t(j)}\, |D^k_j\rangle |D^{n-k}_{M_t-j}\rangle .
```

Thus the source sees a mixture of the same orthogonal states $|D^k_j\rangle$ for every $t$. Every measurement is a classical processing of $j$. The same pure preparation works for every subset size and payoff simultaneously. It also covers classical adaptive choices of untouched sites, with coherent processing of sites already taken, in the absence of intervening dynamics. On each branch exchangeability permits a relabelling of the unvisited sites, so a fixed list of $k$ sites suffices to simulate that strategy. Coherent access to an address superposition across all sites is a different resource.

For two equally likely settings the least achievable best success is $(1+\mathrm{TV}(H_0,H_1))/2$. A single-site read already gives $1/2+|M_0-M_1|/(2n)$. A difference of even one unit prevents exact independence from *every* single site. Complete access distinguishes different charges perfectly. Degenerate pointer settings can evade this entire cost. For example take $q_t$ constant and a product of a pointer superposition with one common battery vector.

**A competing preparation.** Replace each $|D^n_{M_t}\rangle$ by the word whose first $M_t$ sites are occupied. Adjacent charges now differ with certainty at one known site. The total charge, pointer law and mean law over subsets stay unchanged. Conservation forces the average and leaves room for very different local predictions.

## 3 · Turning the source's evidence into a receiver limit

For each setting $t$ let $F_t(X,R)$ be a test of a receiver $R$ against input density $X$. Assume compact convex domains, a continuous payoff convex in $X$ and affine in $R$. The receiver wants the larger payoff. Write $f_t(X)=\max_R F_t(X,R)$. The [one-count quantum game](Model.md) has this form.

The reader holds the pointer and the **complementary** $n-k$ battery sites after the source chooses its fragment. By counting this complement and using $M_t$ the reader obtains $j$ without a message from the source. The source can learn $j$ on its side. The two observables commute and add to $M_t$. Here $j$ refers to the original sectors before the source subsequently processes its sites. The complementary sites must remain available. Only the count and time enter the decoder.

Optimize the preparation for the reader at fixed $p$, and let the source choose its set, inspection and input. The best worst score equals

$$
 \boxed{\quad W(p)=\sum_j\min_X\sum_t p_t H_t(j) f_t(X).\quad}
$$

For the upper bound choose minimizers $X_j$ in this expression. The source counts the sites of a fixed set and prepares a purification of $X_j$ with an isolated reference. For any decoder the score is at most the average of $f_t(X_j)$ under that set's actual law. Some set makes this bound at most $W(p)$ by §1. Even knowledge of the set by the reader does not invalidate the upper bound.

For the matching preparation, conditional on $j$ the source's fragment is the same state at every applicable $t$. It can make an input depend on $j$ but gets no further cue, even by filtering the fragment. No trials may be discarded. For each $j$ interchange the minimum over the common $X$ and maximum over the product of recovery sets by finite convex minimax, then maximize each term separately. This supplies one family of recoveries indexed by $t,j$ giving the displayed guarantee. Additional mixtures of input preparations respect the same bound. There is no other shared input resource or side channel and the body interaction is independently specified.

The formula applies to the granted-body or limiting receiver of [Model](Model.md). The finite-collection correction there is uniform in $j,t$. More accessible sites can only decrease the reader's optimized score. A smaller sample can be simulated by taking a random subsample of a larger one and the reader can disregard extra information. Equivalently, in the expression for $W$ conditioning the minimizing input on a more informative count can only reduce the value. At $k=0$ the original independent game returns. At $k=n$ with distinct charges the best fixed time is optimal.

## 4 · What is actually internal?

All amplitudes of the construction lie in the same charge sector. From one specified word there a charge-preserving unitary can produce them. For the real nonnegative target and a different launch word, reflect through the hyperplane orthogonal to their normalized difference and act identically on the other sectors. This unitary is generated in unit time by $\pi$ times the rank-one projection on that difference with $\hbar=1$. The couplings encode the target. Block-diagonal controls conditional on the pointer can select a packet for counting.

This preparation requires a specified launch state and controls. It supplies no locality theorem, precise clock, reusable supply of choices or free readout blanks. The launch, commitment order, separation of battery and body, and accessible algebra are additional inputs. If the source acts throughout a continuous interval, [Dynamics](Dynamics.md) shows how much more it may reach. [Repeat](Repeat.md) prices reuse. The finite complex return law alone does not specify the charge sectors or assign the fragments.

For the known decomposition see [Moreno and Parisio, All bipartitions of arbitrary Dicke states](https://arxiv.org/abs/1801.00762). For related constraints on correcting quantum erasures under continuous symmetries see [Faist et al.](https://arxiv.org/abs/1902.07714) and [Kong and Liu](https://arxiv.org/abs/2102.11835). The task here concerns a classical timing choice, the best fragment for predicting it and a subsequent adversarial input. No priority claim is made.
