# How far can a hidden energy ladder delay a visible change?

**Daniel John Murray · Bounded Observer R486 · Written proof and model checks**

[Silent-call theorem](Silent.md) · [A clock that can look like a static choice](../Draft-R472/Clock.md) · [Earlier clock cost](../Draft-R476/Clock.md) · [Checks](energy.py) · [Results](energy.txt)

A finite energy range need not limit the number of distinct memories. It can still limit how long a record of energy exchange stays hidden. The decisive restriction here is the number of successive **resonant** steps available to a probe.

## 1. A sharp horizon from a conserved quantity

Use the open input and output ports and the extra discarded call of [the earlier theorem](Silent.md). Each classical button applies a fixed joint **unitary** to the same finite register and a new two-level carrier with energy gap $g>0$. The sum of their energies is conserved at each call. The register's energy eigenvalues are distinct, all in an interval of known width at most $B$. Its initial density may be arbitrary, independent of the laboratory. No unmodelled evolution occurs between calls. All button choices have positive weight in the forgotten call, whose carrier starts maximally mixed. Visible comparisons are complete process equalities and allow coherent probes.

Let $N=1+\lfloor B/g\rfloor$. One can instead supply an upper bound $N$ on the longest chain of levels spaced by $g$. A level can appear in several histories. Many disjoint chains can fit inside the same interval.

**Theorem.** The three conditions below are equivalent.

1. All insertion comparisons through the indicated total depth $L$ agree, counting the forgotten call.
2. From every initially populated energy, every button has zero probability of exchanging energy with the carrier, for either energy input.
3. The visible process is a mixture of fixed tables of diagonal carrier unitaries. Insertion is silent at all depths.

| Bound on chain length | Least universal depth using only this integer bound |
|---:|---:|
| 1 | No test needed |
| 2 to 5 | 3 |
| 6 | 4 |
| 7 and above | $1+\lfloor(N-1)/2\rfloor$ |

The row for six allows multiple chains of six. Finer information about the spectrum or the exact width can exclude the example attaining that row. These bounds concern exact equality. A weak exchange can make the first distinguishing signal arbitrarily small.

### The blocks

Label sites on one chain by successive integers $j$ in units of $g$. In a given button the only pairs that can mix are $|j,1\rangle,|j+1,0\rangle$, with the carrier index last. Write $b_j$ for the amplitude from the first to the second, $c_j$ for the reverse, $z_j$ for staying at $|j,1\rangle$ and
$$
              t_j=|b_j|^2=|c_j|^2=1-|z_j|^2.
$$
The two transition probabilities coincide by unitarity. Missing edges have $t_j=0$. A carrier prepared in 0 at $j$ has probability $1-t_{j-1}$ of staying in 0. Write $+$ and $-$ for the carrier histories $1\to0$ and $0\to1$, so the register goes up and down respectively. Write $Z$ for $1\to1$.

On energy populations the discarded call is a symmetric stochastic matrix $P$ acting on functions, with $P_{j,j+1}=P_{j+1,j}=\bar t_j/2$, where the bar averages buttons. Diagonal entries complete the rows. Each specified carrier energy transition sends one starting site to a unique shifted site. Distinct starting energies stay distinct under that shift. Hence the population calculation works also for initial coherences. The same observation applies to a difference of two path amplitudes with equal net shift. Write $\mu$ for the initial populations across all chains.

### Three calls force equal local probabilities

Choose one button and let $f$ be either no-transfer probability at the current site. Preparing the corresponding carrier energy and selecting no transfer multiplies the site's probability by $f$ without moving it. Two such consecutive successes have probability $\mu f^2$. Inserting a discarded call before both gives $\mu P f^2$, and inserting between gives $`\mu(f\,Pf)`$. Agreement implies
$$
             \sum_{i,j}\mu_iP_{ij}(f_j-f_i)^2=0.
$$
Every neighbor of an occupied site must therefore have the same two no-transfer probabilities for every button. If an occupied site $j$ has an outgoing active edge for a button, applying this result first along that edge forces activity in the other direction at $j$ as well. Applying it along both gives
$$
              t_{j-2}=t_{j-1}=t_j=t_{j+1}>0
$$
for this button. For every other button the same four values agree with each other, possibly at zero. Thus active occupied sites require at least five levels.

If $N=5$, every active occupied site is central. Two discarded steps followed by a test of upward transfer must agree with the test alone, by deleting the steps one at a time. But in two steps one can reach the top with positive probability. The rate of upward transfer there is zero. At every other reachable site it has its central value. This strictly lowers the average for a button active on some occupied site. Sites inactive for every button stay put. This proves the small rows of the upper bound.

### The exact width of five gaps

A further restriction makes a difference at the six-site exception. If at most one six-site chain is possible, **three calls suffice** when $N=6$. This includes an actual energy width at most $5g$, where a six-site chain would use both endpoints.

To see this, use the three-call square identity above. An occupied site with any active transfer must be central in a five-site chain, or one of sites 2 and 3 of the six-site chain numbered from zero. On a chain of five either direction leads to a nearer end two edges away. On the chain of six choose the direction toward the nearer end of the only active occupied central site if there is just one. If both are active and occupied, the two lists of four equal probabilities overlap, so all five edge probabilities agree for each button. Choose either direction. A transfer in the chosen direction, one discarded visit and a second transfer in the same direction can never give greater probability than two consecutive transfers from any occupied site. The discarded step either stays in the constant region for the second transfer or exposes the end. Some active occupied site has a strict loss for a button active there, because the discarded visit can carry it to that end. This contradicts the assumed silence. The mixed two-site lower example still applies under this upper bound on width. For any $`5g<B<6g`$, the several offsets of the six-site construction below can fit inside the extra positive slack, restoring depth four.

If **every** hidden level has positive initial population, three calls suffice at any finite width. The equalities on each active edge would propagate activity to the end and force a further edge there. Full rank is sufficient for this population condition.

### The fourth call compares amplitudes

Each visible energy history indexes a hidden matrix, one block per call multiplied in time order. For two histories $u,v$ of equal length the quantity
$$
                 \mathrm{Tr}[(K_u-K_v)\rho(K_u-K_v)^\dagger]
$$
is determined by four entries of the joint channel on the open slots. It is the squared difference of the amplitudes in the corresponding Choi experiment, up to known normalization. If a call is discarded, sum this expression separately over its common Kraus indices in both histories. Every summand is nonnegative.

Use the same button throughout the two histories $+,-,Z$ and $Z,+,-$. Both matrices are identical, since the closed loop and $Z$ are diagonal. Insert the forgotten call after the first slot. One possible branch uses that very button and takes a $+$ step. Starting at $j$, the two amplitudes in this branch, apart from the same nonzero weight, are
$$
       b_j b_{j+1}c_{j+1}z_{j+1}
       \quad\text{and}\quad z_j b_j b_{j+1}c_{j+1}.
$$
Agreement forces $z_{j+1}=z_j$ on every occupied site with $t_j>0$, by the three-call result. Thus the shorter histories $+,Z$ and $Z,+$ have zero squared difference at the start. For inactive sites both amplitudes vanish. Reversing the energy order of both systems gives the corresponding result for downward motion.

Prefix this shorter experiment by $r$ discarded calls with $r+2\le L$. Its squared difference remains zero by successive deletion. This use of several discarded calls follows from the full one-insertion comparisons by preparing mixed carriers and ignoring outputs at the other slots. Consequently at every site reachable in $r$ steps with positive probability, an active outward edge forces equality of the no-transfer amplitudes across that edge. In particular the next edge must have the same positive transfer probability.

Put $s=\lfloor(N-1)/2\rfloor$. From any active occupied site, choose the direction of the nearer end of its chain. There are at most $s$ edges to that end. The first edge is active. Propagating the preceding equality from $r=0$ through at most $s-1$ forces a positive edge beyond the end. This contradiction uses at most $\max(4,s+1)$ calls. Thus 1 implies 2. When 2 holds, every occupied energy is retained and merely controls diagonal carrier phases. Tracing the register gives 3, including for coherent initial states. Condition 3 immediately gives 1.

## 2. Why the depths cannot be lowered

**Two to five.** Take a two-site chain with full exchange and mixed initial register. The discarded call preserves its distribution, so every comparison through two calls agrees. The three-call signal below is nonzero.

**Seven and above.** Take $N$ sites and start $s$ edges from the nearer end. Use the same real two-by-two rotation on every edge, with transfer probability $1/2$. Through $s$ calls no input path can use an outward edge past an end. The open process is identical to that on the translation-invariant infinite chain through this length. Equivalently, replace each upward shift by a phase and the downward shift by its inverse, and average that phase uniformly. This keeps exactly the pairs of histories with equal net displacement, as does tracing a walk started at one site. Each phase gives one fixed carrier unitary. Hence all insertions through $s$ calls are silent. Inserting one forgotten step after $s-1$ consecutive transfers towards the nearer end reduces the joint probability of $s$ such transfers by $2^{-s-2}$. The inserted step can carry the register to the end one call early.

**Six.** The extra call here is needed because phases as well as probabilities can be hidden. Take a uniform mixture over the following disjoint six-site chains, with distinct energy offsets smaller than one gap so that $N=6$ and all levels are simple.

* On sites $0,\ldots,5$ start at 2 with edge probabilities $(1/2,1/2,1/2,1/2,1)$, or start at 3 with the reversed list. Use equal weights. On each edge use the real rotation with diagonal $\sqrt{1-t}$, upward amplitude $\sqrt t$ and downward amplitude $-\sqrt t$. Isolated boundary states have amplitude one.
* After each call multiply the amplitude at outgoing site $j$ and outgoing carrier value $y$ by $w^j v^y$. Choose $w$ uniformly from the fifth roots of unity and $v$ uniformly from $`\{1,-1\}`$, independently and once for each run. These parameters are encoded by the chain offset, giving 20 chains in one device.

Consider two retained calls. The trace requires equal final displacement on the two sides of any channel entry. If the first retained displacements differ by $d\ne0$, averaging $w$ kills that entry. The exponent difference is $d$ or $2d$ if a discarded call separates the two slots, and $1\le|d|\le2$. Otherwise the trajectories coincide. Without a discarded call both retained steps see the uniform interior. One added call can expose a changed edge only at the last step and only after two moves in the same direction. In this case the first retained step is a transfer. Coherence between the two different no-transfer choices at the last step averages to zero by $v$. For diagonal probabilities the changed outward edge has values zero and one with equal weight, averaging to $1/2$. All other entries with matching trajectories have their interior amplitudes and the same phase factors after cancellation. Summing over discarded outcomes gives the same values as omitting that call. One retained slot follows by discarding a second trailing slot. Thus all comparisons through three calls agree. The fourth-call proof detects the device. [The script](energy.py) also checks every normalized joint Choi entry through this first difference.

## 3. A quantitative three-call signal at equilibrium

Assume now that the hidden state is maximally mixed. For each observed visit independently draw the button with the same weights as in the forgotten call. Prepare the carrier with a fair random energy bit and read its final energy. Let $X_i$ be the energy lost by the carrier in units of $g$. Put
$$
 q=\mathbb E X_1^2,\qquad
 \Delta=\mathbb E[X_1X_3]-\mathbb E[X_1X_2].
$$
The first term ignores the intervening reading. For $N\ge2$,
$$
                  \boxed{\Delta\ \ge\ \frac{18q^3}{(N^2-1)^2}.}
$$
Even a single positive exchange rate forces a change. The inequality can also be read backwards to lower-bound the required chain length.

Use the uniform inner product over all sites. On each connected active segment let $H$ be the integer position centered at the segment mean. Then $`\|H\|^2\le(N^2-1)/12`$. The outgoing mean increment at a site is $-(I-P)H$. By symmetry the incoming conditional mean has the opposite sign. Conditional independence across a visited site therefore gives
$$
 q=2\langle H,(I-P)H\rangle,\qquad
 \Delta=\langle H,(I-P)^3H\rangle.
$$
Apply convexity of the cube to the nonnegative spectrum of $I-P$ with weights from $H$. This gives $`\Delta\ge(q/2)^3/\|H\|^4`$ when $H\ne0$. The zero case is immediate. Equality occurs on one $N$-site chain with transfer probabilities $c j(N-j)$ on the edges numbered $j=1,\ldots,N-1$, for any $`0<c\le1/\lfloor N^2/4\rfloor`$. Indeed $(I-P)H=cH$. The bound is sharp as a uniform coefficient. It need not give the optimum for every larger prescribed $q$.

## 4. What the energy budget cannot buy

**Arbitrarily many visible labels inside one gap.** Choose $M$ distinct hidden energies in a band narrower than $g$. At level $j$ apply the diagonal carrier unitary with entries $1,e^{2\pi i j/M}$. Start with equal populations. A coherent input on $M-1$ carriers uniform over one basis word of each Hamming weight $0,\ldots,M-1$ gives $M$ mutually orthogonal Fourier outputs. Two separate such blocks read perfectly matching uniform labels. With no external communication or retained state across the cut, any device reproducing this law needs at least $M$ hidden levels. Conditional on the first label, the second experiment distinguishes the hidden states perfectly, requiring orthogonal supports. Thus even the minimum physical memory size can be arbitrarily large when the insertion test needs no calls.

**Degeneracy can hide a timer.** Give all $M$ hidden labels the same energy. Advance the label cyclically at each visit and apply a carrier phase flip only when leaving the last label. Start at zero. All histories through $M-1$ calls see identity. An insertion before the final observed visit of an $M-1$ visit run exposes the flip. A plus-state probe reads it. This device conserves total energy exactly and has zero hidden energy width.

The width and absence of degeneracy are physical premises. An observed carrier gap alone supplies neither. The test constrains exchange under a specified dynamics and gives no general count of everything inside the box. All checks here use models.
