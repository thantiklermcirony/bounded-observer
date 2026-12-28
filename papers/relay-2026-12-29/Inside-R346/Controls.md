# What recording the middle buys

**Daniel John Murray · R346 · Three waits with a hidden setting**

[Guide](README.md) · [Unknown clock](Tables.md) · [Lean](Mixture.lean) · [Code](mixture.py) · [Report](mixture.txt)

In the [two-reading experiment](Tables.md) the first three repetition counts can identify an interaction if the waits are independent. A setting that persists during each trial can fool every two-reading check. Here we give the instrument a memory.

## 1. A weaker clock assumption

Draw a hidden setting once per trial from an arbitrary fixed distribution. Conditional on that setting, the durations in the trial are independent draws from an arbitrary common law. A setting can even specify a fixed duration reused throughout that trial. The law of the setting and the preparation are the same in all measurement arms. The clock must continue in the same way when a pointer makes a record. The system evolves under the same Hamiltonian throughout the waits. Only the time, never the coupling, is allowed to vary.

Start in the opposite space. One may condition on a first observation of that space. All averages below refer to the same accepted population. Each symbol is the frequency of a path, conditional only on its start. A digit says how many waits to run before reading again.

| Record | Observed frequency |
|---|---|
| $+\to-$ across $n$ waits, no intervening reads | $r_n$, for $n=1,2,3$ |
| $+\to-\to+$ across 1 then 1 | $D_{11}$ |
| $+\to-\to+$ across 1 then 2 | $D_{12}$ |
| $+\to-\to+\to-$ across 1 then 1 then 1 | $D_{111}$ |

Separate arms are needed because leaving a record changes subsequent evolution. An unresolved crossing into the adjacent space stays entirely in its returning part. A crossing back leaves only the opposite space. The conditional crossing probability in either direction in this active pair of spaces is the same for *every* incoming state confined to one of them. Hence the products of crossing probabilities below follow from the [two identical blocks](Square.md), even for coherent superpositions of the two channels.

### The same information with ordinary site readings

A special parity meter is optional for these six numbers. Resolve all sites at each specified read and classify the results afterwards. A definite opposite state has the same forward crossing probability as before. A definite adjacent state has **exactly one half** its weight in the returning subspace, since the diagonal of $uu^\dagger+vv^\dagger$ is $1/2$ on every adjacent configuration. Its remaining weight is dark. The next crossing back to opposite therefore has half the former probability, independently of which adjacent site pair was seen. After a successful return, resolving the resulting opposite pair again leaves the next forward rate unchanged.

Each of the three longer paths has exactly one return from adjacent to opposite. Multiply each of their observed conditional frequencies by **two** before applying the inversion. Leave the three endpoint rates unchanged. This comparison assumes ideal nondestructive site reads. The [direct simulation](mixture.py) checks all six frequencies with both instruments. For the sign, include the single-site initial arm from [the local reconstruction](Square.md), since resolving all sites initially also erases the sign information used there.

## 2. Exact recovery after averaging

For one setting let $w=1-a+ib$ be the conditional characteristic value from [Tables](Tables.md), $C=K/2$, and $`q_n=C(1-\mathrm{Re}\,w^n)`$. Now $a,b$ vary between trials. The six observed quantities are the averages of $q_1,q_2,q_3,q_1^2,q_1q_2,q_1^3$. Define

$$
D=D_{111},\qquad I=2D_{11}-D_{12},\qquad V=3r_1-3r_2+r_3 .
$$

Expanding the real powers **before averaging** gives, for $X=\mathbb E[a^3]$ and $Y=\mathbb E[ab^2]$,

$$
D=C^3 X,\qquad I=C^2(X-Y),\qquad V=C(X-3Y).
$$

Whenever $r_1>0$, $X>0$ and $Y\ge0$ because $a\ge0$. Thus $9I^2-8DV=C^4(X+3Y)^2$. The physical square root fixes the answer uniquely,

$$
\boxed{K=\frac{8D}{3I+\sqrt{9I^2-8DV}}.}
$$

[Mixture.lean](Mixture.lean) checks the polynomial identities, closure under weighted combination, discriminant, recovery and uniqueness. General expectations use ordinary linearity for bounded variables. This is an exact identification result, without a stability guarantee as crossings become rare. A nonpositive denominator, significantly negative discriminant, $K$ outside $(0,1]$, $`D_{11}<r_1^2`$ or $`D_{111}<r_1^3`$ would each be cause to investigate. The last two tests use convexity. Passing these checks cannot establish the assumed clock law.

The recovered magnitude is $4\sqrt{1/K-1}$. Obtaining the sign from the one-wait table still needs the energy-ordering premise and a timing law independent of the initial state and outcomes. The magnitude formula uses only the positive-start records. The theory of the clock is now less restrictive, paid for by retaining more of what happened.

## 3. An experiment that distinguishes two perfectly matched endpoint models

In [case I and frozen II](Tables.md), the chances of a return through the intervening adjacent space are 3.24% and 7.56%. The first record already has probability $13/30$ of being positive in each case. On fresh independent trials declare frozen II above a conditional rate of 5.40%, case I otherwise. With 3,211 positive starts a one-sided bounded Bernoulli tail gives either wrong-decision probability at most 0.05. The bound is $\exp[-2n(0.0216-\epsilon)^2]$ for systematic absolute bias at most $\epsilon<0.0216$. With bias 0.005 the number becomes 5,436. Keep all starts and report their frequencies. Decide eligibility before later readings, avoid data-dependent exclusions and report an inconclusive run if the target is unmet. This design distinguishes two specified models. It gives no general guarantee of accurate coupling reconstruction or of laboratory feasibility.

With resolved sites, the midpoint probabilities become 1.62% and 3.78%. The corresponding threshold is 2.70%. Under the same trial assumptions the one-sided bound requires 12,842 positive starts with no bias, or 21,743 with absolute bias 0.0025. The choice of instrument has a measurable sampling cost.

[The numerical control](blind.txt) includes a different correlated clock exposed by the fourth rate alone. The [mixture replay](mixture.txt) checks 240 laws, finite projections and the harder examples. All calculations use synthetic probabilities.

## 4. A boundary that survives every parity history

Drop conditional independence. Let the phases $2\Omega T$ alternate between $\pi/2$ and $3\pi/2$, with either starting order equally likely. Use $K=9/25$ and $k=4/5$. Compare a constant phase $\pi$ with $K'=9/50$ and $k'=\sqrt{41/50}$. In both cases take $H=2/3$, $M=1/3$, $z=1/5$, with $G=z/k$ or $z/k'$ and equal weights within each energy doublet. The preparations are passive.

Every segment with an even number of waits crosses with probability zero. Every odd segment crosses with probability $9/50$, in both models, from either active side. The first reading removes opposite-to-adjacent coherence. The middle-energy subspace remains adjacent forever. Its amplitudes are orthogonal to the active subspace through every allowed evolution and parity projection. The history probabilities therefore add as an inert mass $M$ and a two-state chain with initial weights $A,B$ and those segment probabilities. Induction gives **identical probabilities for every sequence of these parity readings**, including adaptive choices of the next number of waits. The six-frequency inversion would give $9/50$ for both, missing the alternating world's true $9/25$.

### A different question breaks this equality too

Resolve the sites on the initial read and condition on the left-top pair. After two waits read the right-bottom pair, without an intervening measurement. Both clocks accumulate exactly $2\Omega T=2\pi$. The adjacent subspace propagator at this revival is given in [R345 section 5](../Inside-R345/Square.md). Its off-diagonal element between these two configurations is half the difference of the two eigenphases. The probability is

$$
\cos^2(\pi k/2),
$$

or **9.55% versus 2.19%**. The [direct matrix replay](mixture.py) checks both predictions and all 256 histories with eight consecutive parity readings. This test distinguishes these particular clocks. Other clocks could accumulate additional whole turns. A proof of recovery for unrestricted temporal correlations would need more information.

The distinction is physical. In the first example the observer needs to keep a record halfway through. In this one the observer can keep every parity record forever and still miss the answer, because the instrument treats four adjacent arrangements as a single outcome.
