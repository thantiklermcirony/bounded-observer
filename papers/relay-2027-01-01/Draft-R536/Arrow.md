# Which way did the observer write?

**Bounded Observer R536 · Finite model and paper proofs**  
[Reproducible counts](arrow.py) · [Transcript](arrow.txt)

A recurring world can have two equally populated directions of recording. Every reader who has enough history can see the same increase in its own order. A separate question is how often a retained record could pass an independent check. Choosing a favourable moment and choosing a reliable observer for an entire run have different prices.

For example, let a reader have 24 writing steps and check its latest six bits at every eligible age. Under a specified uniform reference count, selecting the best 1% of eligible moments can give **100%** correct reports. Selecting the best 1% of entire runs and testing every eligible age gives at most **29.634%** correct reports. This comparison needs a persistent independent witness for every bit. Remove that requirement and a reversible exchange gives perfect records on every run.

## 1. Three distinct assumptions

The theorem [the_whole](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean) gives a finite matrix representation, cyclicity and $`W(g^*)=\overline{W(g)}`$. Its late return of $W(g^t)$ near $n$ requires repeating one operation with $`g^*g=1`$. Its no-stretch conclusion concerns an eigenrelation tested against **all** continuations. The adjoint identity alone gives neither a physical action of time reversal on every observed record nor a cosmological sampling law.

Here we add three explicit choices.

1. A finite set of configurations with a permutation $U$ for one autonomous step. This fits the law through permutation matrices in the full finite matrix algebra with ordinary trace. Exact periods are a feature of this example.
2. An involution $J$ satisfying $JUJ=U^{-1}$. A scale reading $r$ has values $0,\ldots,K$ and is even under $J$. A clock orientation $s=\pm1$ is odd. The reading can be an ordered comparison with a local reference. No metric, duration in seconds, field equation or mechanism selecting such a scale is derived.
3. Uniform counting of configurations, written $\mu$, the normalized trace on the diagonal. This is an ensemble choice. It gives the same weight to a configuration and its partner. A particular orbit need not visit every configuration.

For a selection $A$ of positive mass the imbalance of the two clock orientations satisfies

$$
\left|\Pr(s=+1\mid A)-\Pr(s=-1\mid A)\right|
\le \frac{\mu(A\triangle JA)}{2\mu(A)}.
$$

Integrate $s$ against $(1_A-1_{JA})/2$ and use $|s|=1$. Thus every reversal-even selection has equal populations. Conditioning further on any collection of reversal-even records leaves this true. A clock momentum, asymmetric initial ensemble or direction-sensitive selection changes that inference. The conclusion also holds under any $J$-invariant probability measure.

## 2. How many moments can show a sustained increase?

Connect a configuration $v$ to $U^{s(v)}v$ only when the orientation is unchanged and $r$ strictly increases. The exponent uses the forward step or its inverse. A moment qualifies if it is reached by $\ell$ such consecutive edges, with $1\le\ell\le K$. Both ends of each comparison must carry the same orientation.

**Sharp bound.** The fraction of qualifying moments is at most

$$
d=1-\frac{\ell}{K+1}.
$$

The permitted edges have indegree and outdegree at most one. Strict increase rules out directed cycles. Each path has at most $K+1$ vertices. Of its $m$ vertices exactly $\max(0,m-\ell)$ qualify, at most $dm$. Sum over paths including isolated vertices. This bound holds separately on every cycle of $U$. The qualifying event is even under $J$ since $JU^s=U^{-s}J$. The external direction balances while every qualifying comparison increases in the stipulated clock order.

**Attainment.** Use the repeating sequence

~~~
(0,+), (1,+), ... , (K,+), (K,−), (K−1,−), ... , (0,−).
~~~

Let $J$ flip the sign at fixed reading. The two oriented paths have $K+1$ vertices each. Every $r\ge\ell$ qualifies. At fixed $\ell$ the eligible fraction approaches one as $K$ grows. If the entire previous run is required, $\ell=K$, only one age per sign qualifies. Every finite example has a turnaround. Most of a period need not be spent in a static phase merely because the whole recurs.

Here the two halves are described in their own orders, a possibility also motivating [Barbour, Koslowski and Mercati](https://arxiv.org/abs/1409.0917) in a very different Newtonian setting. If the direction of intervention is fixed in advance as $U$, only the plus half writes in that direction. The other half undoes those writes. Counting the two as two independent forward data sets would double the evidence in the example below.

## 3. Actual storage, genuine matches and misleading memories

Give the world a $K$-bit tape $X$ and $k\ge1$ reader tapes $M_i$ of $K$ bits each. On passing between levels $j-1$ and $j$ in either direction, XOR $X_j$ into cell $j$ of every reader. Do nothing to the tapes on a turn. Take $J$ to leave all bits unchanged. Every gate is its own inverse. The entire step is a permutation with $JUJ=U^{-1}$ and $U^{2(K+1)}=I$.

Write $B_{ij}$ for the starting cell at level zero. At age $r$, each already written cell contains $X_j\oplus B_{ij}$ and every unwritten cell still contains $B_{ij}$. Thus a blank cell genuinely receives its input. Flipping the input flips the result. With fixed direct decoding a wrong initial bit yields a systematically inverted inscription. The external return sweep restores every original cell by using the retained source. This is uncomputation, with the tape still available. It is not a universal operation for turning unknown cells into blanks.

Call the latest $\ell$ entries correct if all $k$ readers match the surviving source on all of them. Under uniform counting the probability at an eligible moment is $2^{-k\ell}$. The fraction of **all** moments both eligible and correct is exactly

```math
d\,2^{-k\ell}.
```

In general this expression is an upper bound if the geometry of section 2 holds and, at each eligible clock history, the reference and inscriptions occupy separate, uniformly counted full binary registers. Conditioning on clock history must leave these registers independent under that count. Without this product condition one cannot simply multiply the two bounds. The figure concerns a truth test with a retained reference. Agreement alone would cost fewer independent comparisons. The XOR model witnesses actual transfer on the all-blank subset and gives an explicit failure on other subsets.

A reader seeing only its written cells at the current age finds the same uniform inscription statistics for any fixed initial error pattern with a uniform independent source. The arrival of familiar-looking memories cannot by itself verify the initialization. This extends the terminal-evidence ambiguity of R531 to an exactly repeating implementation.

## 4. Selecting a moment versus selecting an entire run

Use an episode of exactly $K$ writes and let $N=K-\ell+1$. Each reader retains every inscription until the end. Assume a persisting source, and a full uniform product of source and reader registers in the endpoint reference ensemble. These assumptions alone fix the law of the $k$-bit error vector at each write. It is uniform and independent between writes. They hold for the reversible example. If cells can be changed before the endpoint audit, their endpoint values no longer certify the past windows.

A selection may keep any fraction $0<\alpha\le1$ of reference mass, including partial ties. Among eligible **moments** the best conditional accuracy is $\min(1,2^{-k\ell}/\alpha)$. Keep correct moments first. For an entire **run**, a single keep decision applies to all $N$ windows, each tested with weight $1/N$. Write $S$ for the number correct in the run. Overlapping windows share entries and must be counted jointly.

**Exact selection law.** Let $G(z)=\mathbb E_\mu z^S$ and take $q$ between zero and $N$ integer. The best conditional fraction of correct windows is

```math
\boxed{\quad p_{\rm run}(\alpha)=
\min_q\frac{\alpha q+\mathbb E_\mu(S-q)_+}{\alpha N} .\quad}
```

For inclusion weights $0\le a\le1$, $\mathbb E a=\alpha$, use $`aS\le aq+(S-q)_+`$. Include all runs above a threshold, exclude all below, and use just enough mass at the threshold. This attains equality. In the example one can select by initial error tapes, before the input is processed. No claim is made that preparing such a selection is costless.

To compute $G$, initialize a single count at $(u,S)=(0,0)$. Here $u$ is the current run of correct writes capped at $\ell-1$. At each of the $K$ steps send one copy of each count to

$$
\big(\min(u+1,\ell-1),\ S+\mathbf1_{u=\ell-1}\big)
$$

and $2^k-1$ copies to $(0,S)$. Sum the final counts over $u$ and divide by $2^{kK}$. This is the coefficient list of $G$. In particular $G'(1)=N2^{-k\ell}$, while the probability of $S=N$ is $2^{-kK}$ because the windows cover all $K$ entries. Perfect accuracy throughout therefore requires $\alpha\le 2^{-kK}$.

| Selected fraction | Best eligible moments | Best entire runs, testing every age |
|---:|---:|---:|
| 100% | 1.5625% | 1.5625% |
| 50% | 3.125% | 3.125% |
| 1% | 100% | 29.6335% |
| 1/1024 | 100% | 45.7083% |
| 1/16777216 | 100% | 100% |

The table uses $K=24,\ell=6,k=1$. Eligibility is $19/25$ of the cycle. At 1% the exact whole-run ceiling is $11807733/39845888$. A collection of correct six-bit snapshots can therefore be much easier to select than a continuing observer whose records remain correct. All comparisons use fixed decoding conventions.

## 5. An exact preparation cost in bits

A nonuniform ensemble can change these numbers. Let $\nu$ be a preparation on whole runs with mean score at least $pN$, where $2^{-k\ell}\le p\le1$. Price its departure from the reference by relative entropy in bits. The sharp minimum is

```math
\inf_{\nu:\ \mathbb E_\nu S\ge pN}D_2(\nu\|\mu)
=\sup_{\gamma\ge0}\{\gamma pN-\log_2 G(2^\gamma)\}.
```

Indeed $`\nu_\gamma=\mu\,2^{\gamma S}/G(2^\gamma)`$ is normalized. Expanding the nonnegative divergence $`D_2(\nu\|\nu_\gamma)`$ gives the lower bound. The tilted mean varies continuously from the reference mean to $N$, increasing at rate $`\ln(2)\mathrm{Var}_{\nu_\gamma} S`$. Choose the matching tilt for equality, taking the perfect endpoint as a limit. This is the elementary finite exponential tilt argument applied to the window counts.

The optimum can be stationary and reversal-even in the example. Weight each orbit by the score of its initial error tapes and retain both orientations and every age. The selected set of perfect runs consists of only the all-blank error pattern, with all choices of source still available. Its entropy deficit is exactly $kK$ bits. In the example table, weighting a run by $4^S$ gives 92.8722% mean correctness at a deficit of 20.1166 bits. This explains how highly reliable records can coexist with time symmetry at the price of a special ensemble.

For energy-degenerate registers relative to the uniform thermal state at a common temperature $T$, this deficit corresponds to excess free energy $`k_{\rm B}T\ln(2)\,D_2`$. It is a state comparison, not the heat necessarily lost in each step. The returning gate sequence does not consume a new set of blank tapes each period. For thermodynamic resource assumptions see [Brandão et al.](https://arxiv.org/abs/1111.3882).

## 6. The counterexample if nothing independent survives

Use one reader. Replace each XOR by the exchange of source bit and memory cell, still an involution. In the reader's order, every inscription copies the source **just before** the exchange, for every initial memory. The old source cell instead contains the previous memory bit. Thus perfect sequential correspondence is possible for the entire uniform ensemble. There is no independent unchanged copy of the input at the endpoint. Checking the reader against the current source would give a misleading verdict.

Now exchange and complement both bits. Every written bit is wrong relative to the input just before the gate, under the same decoding convention. Both gates are permutations with the same uniform current-state law, even if all registers are inspected at one age. Knowing the actual dynamics or having a separate pre-write observation would distinguish them. In particular a hidden external ledger of pre-write values would itself need to be counted.

The [check](arrow.txt) enumerates all configurations for three writes, checks the mirror step and the full return, and uses actual pre-write inputs in both clock orders. It compares the window polynomial to brute force for 30 small cases and checks 20,024 cycle/window combinations.

**Boundary.** This is a model of an ordered scale, a clock orientation and the reliability of inscriptions. It does not derive gravity, expanding space, the physical origin of a clock, a population of living readers or their subjective arrow. It demonstrates why global recurrence alone cannot decide those issues. Related treatments of the assumptions needed for temporal memory include [Mlodinow and Brun](https://arxiv.org/abs/1310.1095) and [Wolpert and Kipper](https://arxiv.org/abs/2309.10927). No priority claim or new observation is asserted.
