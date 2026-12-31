# Expansion measured by echoes inside a recurring world

**Bounded Observer R536 · Conditional finite construction and inverse test**  
[Exact arithmetic and reversible simulation](relay.py) · [Transcript](relay.txt)

Can a reader in a finite world see all its radar distances increase, and receive increasingly separated signals, without consulting a distance or clock outside the world? **Yes over any prescribed finite span, with growing resources.** In a complete cycle the same experiment must also exhibit compensation. The sign seen most often can depend strongly on what the reader counts.

The [One Law skeleton](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean) gives arbitrarily late approximate trace returns for powers of a fixed step undone by its echo. Our example has a stronger property. The step permutes a finite basis including the timers and records. It is exactly periodic. Neither the law nor bare finite dimensionality selects this step.

## 1. Measurements

Take a finite set of named sites. Messages move one link per transfer, in both directions, without waiting between transfers. Across the web the time between transfers $j$ and $j+1$ is a positive integer $a_j$ in local oscillator ticks. The sequence has period $L$. Clocks count identical units and phases are indexed consistently. No shared clock origin is required for elapsed times. Common pulse order, equal oscillator standards, reversible relays, and an unchanging undirected graph of possible routes are assumptions. There is no prescribed ruler, coordinate system or spatial dimension.

A route of $d$ links takes

$$
H_d(j)=\sum_{r=0}^{d-1}a_{j+r}.
$$

A signal immediately reflected after $d$ links gives radar distance $H_{2d}(j)/2$ in local time units. Tag two signals launched one transfer apart. The received interval divided by the transmitted interval, measured by local clocks at the endpoints, is

$$
Z_d(j)=\frac{a_{j+d}}{a_j},\qquad
H_d(j+1)-H_d(j)=a_j(Z_d(j)-1),\qquad
Z_{d+e}(j)=Z_d(j)Z_e(j+d).
$$

Use $d$ equal to the complete round-trip length to do the interval comparison at just one site. The second identity follows by cancelling common terms and the third by multiplication. These are falsifiable joint predictions. Relative stretch can be inferred from changing echo times even if one never reads a distant clock.

This is the finite interval analogue of the cosmological factor $1+z$ with transfer index playing the role of conformal time. The sender need not have a stable repetition rate, since it transmits its measured separation. This is a timing calculation. It does not specify electromagnetic propagation, atomic lines, gravity, or spacetime dynamics. Compare [Bunn and Hogg on interpretations of redshift](https://arxiv.org/abs/0808.1081) and [Loeb on redshift drift](https://arxiv.org/abs/astro-ph/9802122).

## 2. When can the observer reconstruct the ruler?

Suppose the retained archive contains only elapsed times by route and launch phase. Inter-launch clock readings were discarded. The following inversion identifies precisely what is lost.

**Echo ambiguity.** Given one positive integer solution $a$ to a complete cyclic archive for route lengths in a nonempty set $S$, put $g=\gcd(L,S)$ and $m_r=\min_{j\equiv r\bmod g}a_j$. The exact number of possible indexed words, at the same clock unit, is

$$
\binom{\sum_{r=0}^{g-1}m_r-1}{g-1}.
$$

Indeed the difference $b$ of two solutions sums to zero in every window of length $d\in S$. Subtract neighbouring windows to obtain $b_{j+d}=b_j$. Thus $b$ repeats a block of length $g$ whose entries sum to zero. Conversely every such difference works if $m_r+b_r\ge1$. These new minima are an arbitrary positive integer composition of $\sum m_r$. This proves the formula.

Even-length returns on an even period can hide all the alternating variation. The words $(1,3,1,3,1,3)$ and $(2,2,2,2,2,2)$ give identical elapsed times for every even route. On the first link their first pulse stretches are 3 and 1. A triangle and a two-link echo from the same site resolve the ambiguity locally,

$$
a_j=H_3(j)-H_2(j+1).
$$

For arbitrary supplied data, reconstruct by subtraction, check positivity and integrality, and recompute every retained time. This is necessary and sufficient for consistency with a common word. Absolute error at most $\epsilon$ per time gives error at most $2\epsilon$ per recovered interval. A reconstructed increase greater than $4\epsilon$ fixes its sign. Keeping the original launch separations would also determine the word.

**Recover the geometry.** With the word known and the roster complete, suppose all shortest round-trip times for one launch phase are available. For each pair $u,v$ seek an integer $`0\le d_{uv}<N`$ such that the time equals $H_{2d_{uv}}(j)$ on an $N$-site roster. Strict positivity gives at most one answer. Require a symmetric distance with zeros precisely on the diagonal and the triangle inequalities. For every distinct pair also require a site $w$ with $d_{uw}=1$ and $d_{wv}=d_{uv}-1$.

These checks are necessary and sufficient. Join all pairs at distance one. The predecessor condition constructs a path of length $d_{uv}$ and the triangle inequality excludes shorter ones. The minimal unweighted graph is thereby fixed. Extra parallel links or hidden sites are outside this inference. For instance, uniform off-diagonal distances two satisfy the metric conditions but fail on a complete roster. The script recovers all 728 connected labelled graphs on five sites from synthetic echoes.

A slice of this inferred graph has metric $a_jd_{uv}$ from the measured single-link cost at that phase. A signal actually crossing it samples a sequence of costs. Replacing the elapsed time by $d_{uv}a_j$ while the costs are changing would be an error. The measurable expansion claim below holds directly for the travelling echoes as well.

## 3. Autonomous growth, a sharp cost and a necessary reversal

In a finite controller let a single mark rotate cyclically through $L$ places. In place $j$ a local counter runs from zero to $2^j-1$. At its last value it returns to zero, advances the mark and transfers the signals. This is a permutation on $P=2^L-1$ controller states. Equivalently the transfer interval doubles on each carry until the wrap. The rule supplies growth without a growing state space or a schedule supplied from outside.

While $`j+d<L`$,

$$
H_d(j)=2^j(2^d-1),\qquad Z_d(j)=2^d .
$$

Each observed radar distance doubles on consecutive launches whose two complete routes stay in the growth interval. For a connected graph of diameter $D$, choose $L>n+2D$ for $n$ such consecutive increases starting at phase zero. Every pair can then report increasing distance, the further sites give larger stretches, and all shifts at a fixed hop count have zero drift. A different carry rule $a_j=2j+1$ yields $H_d(j)=(j+d)^2-j^2$ and $Z_d(j)=1+2d/(2j+1)$. All distances can grow again, but the stretch at fixed separation now decreases at rate $-4d/((2j+1)(2j+3))$ per transfer before the wrap. Finite recurrence permits both laws and selects neither.

**Clock cost.** To realize $n$ consecutive one-link interval ratios exactly $p/q>1$ in lowest terms, the positive integer intervals must be a common positive integer multiple of $p^j q^{n-j}$, $0\le j\le n$. This follows by divisibility of the first interval by $q^n$. Hence the minimum elapsed count through the last of those intervals is

$$
P_{\min}=\frac{p^{n+1}-q^{n+1}}{p-q}.
$$

The listed word followed by a wrap attains the count. A counter that directly distinguishes every elapsed value from zero through $P_{\min}$ needs at least $P_{\min}+1$ distinguishable states. The cyclic controller can identify the end with the start if it gives up the completed-cycle count. Six exact ratios of 2 require 127 ticks, while six exact ratios of 11/10 require 9,487,171. The latter price is for exact integer timing. If ratios need only be at least $p/q$, starting at one tick and iterating $a_{j+1}=\lceil p a_j/q\rceil$ minimizes every interval by induction.

**The compensating observation.** On any periodic positive word, 

$$
\prod_{j=0}^{L-1} Z_d(j)=1,\qquad
\sum_j a_j Z_d(j)=\sum_j a_j=P .
$$

For any threshold $r>1$, the fraction of *emission ticks* in intervals with $Z_d\ge r$ is strictly less than $1/r$. Positivity and the equality of total received and emitted time prove it. For integer $r$ take $a_j=r^j$ and $d=1$ to approach this bound. At $r=2,L=12$, eleven of twelve events are red. Their launch intervals occupy $2047/4095$ of a cycle, and their reception intervals occupy $4094/4095$. The remaining event has stretch $1/2048$. Which part of a cycle dominates a sample depends on which records are sampled. Nothing here gives a probability distribution for the existence of a reader.

## 4. Include the observer in the return

The [simulation](relay.py) keeps actual elapsed timers and a finite archive for two feedback routes of lengths $d=2,3$. Use modulus $M=1+\max_{j,d} H_d(j)$ and one circular queue of $L+d$ registers per route. The front $d$ are packet timers on the way. The remaining $L$ hold successive arrivals for the reader. Increment the front timers modulo $M$ at every local tick. On each transfer rotate the queue forward once, so one packet enters the archive and the oldest archive register enters the outgoing path.

Initially put zero in each archive position. In-flight packets already $r$ transfers old are initialized to age $H_r(-r)$. One can ignore those first arrivals when assessing only newly sent packets. At the end of the first controller cycle, all the archived times are correct, the initially prepared packets included. The reader can recover the word by the subtraction in Section 2. The controller has returned, while the archive has changed.

The full step has an inverse. Step the controller back to determine whether the queue moved, undo that rotation and subtract one on the front timers. The whole state count for this particular reader is $P M^{2L+5}$. After $K=\mathrm{lcm}(L,L+2,L+3)$ transfers all register positions and the controller recur. The remaining action is addition of fixed amounts to each register modulo $M$. Thus the full state recurs within $M K P/L$ elementary ticks. With six doubling intervals the controller returns in 63 ticks and the full initialized state first returns in 14,364. Every step was reversed as a check. Static extra routes can use further queues with the same construction.

This observer has a **finite useful archive**. Reusing a nonblank register in the next cycle can corrupt an age. The example neither treats those later values as fresh measurements nor silently clears the registers. The reader includes the timers and accessible records. Any further retained calculation or comparison with a previous cycle must be added to the state budget. There is no free external record of how many times the experiment has run.

## 5. What the echoes fail to identify

The same records have a competing explanation. Transfer the signals one step per fixed cycle on a static graph. During cycle $j$ let each oscillator add $a_j$ units to its register, using the same cyclic controller. Every measured $H_d$ and $Z_d$ is identical. Observing the absolute oscillator rate relative to a *second* protected process that does not change with it could distinguish these implementations. No such process was granted.

Thus a finite reader can identify expansion in a network of measured durations. It cannot infer from those records alone that physical space itself expanded, that the expansion will persist, or how the reader acquired its initial resources. The exact compulsory compensation in this example uses periodicity. The more general approximate trace recurrence theorem should not be read as a finite-period claim for every dynamics.
