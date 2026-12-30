# A signal here, a bit there

**Daniel John Murray · Bounded Observer R423 · 30 December 2026 · Written result for review**

[Exact switch](../Draft-R422/Chain.md) · [Tests](reach.py) · [Output](reach.txt)

R422 lets the reader touch the switch's neighborhood. Keep the switch exact, and place the output farther away. Count distance by overlapping interactions. There is no assumed ruler or propagation speed.

## Lower bound

Decompose each time-independent Hamiltonian into terms on sets of sites. The two Hamiltonians are identical except for a term supported in a set $S$. Let $D$ be the fewest common interaction terms in a chain from $S$ to the support of the effect $E$, with consecutive sets intersecting. Use $D=0$ if the supports intersect. The states are identical at launch and the effect is fixed for both signals. Keep the occupied centered bandwidth bound $J$ of [Chain](../Draft-R422/Chain.md) separately at each signal. All space, including degrees of freedom used for inspection, must be counted if they couple before reading.

For $m\le D$ the nested commutators $`\mathrm{ad}_{H_d}^m E`$ agree for $d=0,1$. A differing term must first meet the support accumulated from the effect, requiring at least $D$ common terms before it can enter. Equalities are operator identities in the full site space. For later derivatives it suffices to compress to the occupied invariant space for each signal since their expectation values agree with the compressed calculation.

For probabilities $p_i(t)$, Taylor's real remainder yields

$$
 |p_1(t)-p_0(t)|\le\frac{2(2Jt)^{D+1}}{(D+1)!}
 \le2\left(\frac{2eJt}{D+1}\right)^{D+1}.
$$

At error at most $1/4$ the left side is at least $1/2$. Thus $Jt\ge(D+1)/(8e)$. A disconnected signal cannot change the output. This calculation uses the bandwidth constraint. More general local estimates can use sums of interaction strengths and paths.

## Upper bound

Use the same odd chain of $n$ hops and $n+1$ sites as in Chain. Keep the signal on the central link $c=(n+1)/2$. Attach the flag flip to link $c+D$ instead of the central link. Choose $n\ge8D$ and use peak time $T=\pi(n+1)/(2J)$. For $D=0$ the two controls share one link. For $D\ge1$ the path from the switched link through the link carrying the flag uses $D$ common terms. The flip is its only coupling. The term size, incident strength bound and occupied bandwidth are unchanged.

At 0, the excitation never reaches the flag link. At 1, conjugating away the flag recovers the unbroken chain. A miss means at most $c+D-1$ steps along the chain, hence at least $3n/8$ failures in the binomial representation. For $p=\sin^2(\pi t/(2T))$,

$$
 \Pr(\text{miss})\le 2^n (1-p)^{3n/8}.
$$

On $[3T/4,T]$ the bound is at most $[2\sin^{3/4}(\pi/8)]^n$, whose base is below one. On $[T-w/2,T+w/2]$ it is at most $[2(\pi w/(4T))^{3/4}]^n$ when $T\ge w$. Combining with the R422 interpolation lower bounds gives, at fixed $J$ and fixed positive $w$, for $L=\log(1/\epsilon)$ large,

$$
 JT=\Theta(D+L)\quad\text{or}\quad
 JT=\Theta(D+L/\log L),
$$

respectively. The sum and maximum agree within a factor two. The upper bounds choose the next odd $n$ above the larger of $8D$ and a sufficient multiple of the appropriate precision term. This is a distance in the interaction graph. If the graph itself changes, the metric being measured may change. The proof does not generate a spacetime metric or a universal limiting speed.

## Change the assumptions

A qualification to [R422 Chain](../Draft-R422/Chain.md) matters here. A global occupied bandwidth cap and a bound on the sum of incident interaction norms are in general independent. For example many strong interactions can annihilate the occupied space, while the energies of many bounded local terms can add up over a large occupied space. The estimate above needs the former. [Paths](Paths.md) instead uses the local budget with bounded interaction size.

For uncertainty in the setting of one local term see [Relay](Relay.md) and [Flow](Flow.md). Requiring a very specific survival reading changes the cost again in [Budget](Budget.md).
