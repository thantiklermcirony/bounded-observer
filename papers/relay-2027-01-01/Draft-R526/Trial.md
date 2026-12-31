# The same Bell score can hide eight wrong probabilities

**R526 · Prospective design and exact synthetic calculations**  
[Calculation](trial.py) · [Transcript](trial.txt)

An instrument can pass all nineteen R525 calibrations, give fair marginal bits, win exactly 85% of the games and still miss **every** specified loss probability. A more informative experiment asks where the losses occur. A randomized comparison removes the unknown rate of valid starts and permits history-dependent drift. No experiment has been performed here.

## What calibration leaves free

A game starts with probability $q>0$. After the herald, each separated reader receives a fresh fair bit $x$ or $y$ and reports $a$ or $b$. A loss mark $i=(x,y,a,b)$ has $a\oplus b\ne xy$. There are eight marks. Write $g_i$ for the probability of a start and that answer pair under the specified questions, without the $1/4$ for drawing them. Write $c_i$ for the probability of its corresponding binary loss-arm click in a separate calibration trial. Set $G=\sum_i g_i$ and $C=\sum_i c_i$. Then $p_{\rm win}=1-G/(4q)$.

The six reference pairs and five triples constrain reference weights under the R525 reuse rules. The eight binary loss pairs supply their own click frequencies. Even granting ideal calibration, $c_i=q(2-x)/20$ and $C=3q/5$, there is no calibration-only bound on game transfer beyond the constraints of the admitted game models. Run exactly the same calibrations and use a different device on the separated game. A local device can mix deterministic plans winning one or three of the four questions and flip both answers together with a shared fair bit. This realizes every score from $1/4$ to $3/4$ with fair single-reader marginals. The herald probability can stay fixed. No number of calibration repetitions detects the switch.

Even a quantum control can hide from the final score. Prepare the same heralded Bell vector $(|00\rangle+|11\rangle)/\sqrt2$ and use $Z,X$ for Alice. For Bob use $(3Z\pm4X)/5$ in the intended implementation and $(4Z\pm3X)/5$ in the control, changing only the game. On this vector $\langle ZZ\rangle=\langle XX\rangle=1$ and the crossed correlations vanish. Thus the success rates conditional on $x=0,1$ are $(4/5,9/10)$ and $(9/10,4/5)$ respectively. Each losing answer pair takes half the conditional loss mass. Both controls have overall success $17/20$. Each $g_i$ shifts by $q/20$ in absolute value. This example changes an operation. Its purpose is to test whether the calibration records certify that the intended operation was used.

### Sharp distance to a local explanation with fixed calibrations

For fixed nonnegative $c_i$ with $C\le q$, independent questions and a common start rate,

$$
\min_{\text{local game}}\max_i |g_i-c_i|=\frac{q-C}{8}.
$$

Every deterministic local plan loses on at least one question pair by parity, so $G\ge q$. Summing the eight differences gives the lower bound. To attain it, assign each mark a plan losing **only** there. The three required winning parities and one losing parity have even sum, hence admit two complementary assignments, exactly one with the requested losing answers. Mix the eight assignments with probabilities $(c_i+(q-C)/8)/q$ conditional on a start. They sum to one and realize the desired differences. For ideal calibrations this gives $q/20$, or $1/80$ at $q=1/4$. R525's $2q/191$ allows the calibration tables themselves to move across many comparisons. The two radii answer different questions.

If independent apparatus evidence justifies $|g_i-c_i|\le\delta$, it gives $|p_{\rm win}-(1-C/(4q))|\le 2\delta/q$. The nineteen arms cannot certify that premise. Finite estimates of $C$ and $q$ also carry uncertainty.

## Freeze the comparison before collecting games

1. Specify the preparation, herald, eight physical calibration operations, question generators, bit and port map, timing windows, handling of missing replies, raw caps and primary test in advance. Assign a fixed fallback bit to any missing game reply after a valid start. Record all failed heralds and no-clicks. A broken trial log or violated timing contract invalidates the specified analysis.
2. Use the nineteen calibration arms alone for setup. Never form a calibration click by searching the eventual game log for a loss. Lock the target profile and any tolerance before exposing game data. The swap above is a separate positive control that can be run blinded. Keep its trials separate from the main analysis.
3. In each new attempt randomize independently of the source and past. Choose a real game with probability $1/3$, otherwise choose one of the eight binary calibration arms uniformly. In games draw fresh independent questions **after** the herald, keeping the readers separated until answers are committed. A log of balanced question counts alone cannot guarantee this.
4. In the full raw log mark an event $E$ for a game loss after a start or a calibration click. Record the arm and mark $i$ for each event. All the following probabilities are conditional on the full prior history. Rates can change at every attempt.

The randomization balances the two routes to each label,

$$
P(\text{game},i)=g_i/12,\qquad P(\text{calibration},i)=c_i/12,\qquad P(E)=(G+C)/12.
$$

Under exact transfer the arm is a fair coin given the event and label. Two prespecified event signs answer different questions.

* **Shape** counts a success $D$ for a game loss with $x=1$ or a calibration click with label $x=0$. Under exact transfer $P(D\mid E)=1/2$. The swap gives $2/3$ even if $q$ drifts. The closest ideal-calibration local mixture above gives $1/2$.
* **Excess** counts a success for any game event. The chance is $G/(G+C)$, equal to $1/2$ under exact transfer and under the swap. Every local game with $C\le 3q/5$ has chance at least $5/8$. The condition on $C$ relative to the actual game start rate matters for this power statement.

The comparison uses new data on both arms. It tests transfer without fitting $q$ or the game result to those data. A positive result can reflect a preparation or control difference. A negative result leaves other discrepancies possible. For example, redistributing the loss rates between the two $y$ values within each $x$ can preserve both signs.

## A joint test allowing small transfer errors

For a concrete, replaceable tolerance take the null hypothesis $|g_i-c_i|\le\delta=C/60$ at every attempt. This equals $q/100$ per mark in the ideal calibration. The tolerance is a design choice. Under this hypothesis the conditional chance of a shape success is at most $8/15$ and of an excess success at most $17/32$. To see the first, set $A=\sum_{x=1}(g_i-c_i)$ and $B=\sum_{x=0}(c_i-g_i)$. Shape has chance $(C+A)/(2C+A-B)$, increasing in both variables up to $A=B=4\delta$. Excess is at most $(C+8\delta)/(2C+8\delta)$. When $C=0$ the null gives no event. The bounds are attained for ideal calibrations by mixing one fifth of the swap into the intended game, or adding $\delta$ to each loss, respectively.

Use one interleaved raw stream for both rows. Register both thresholds before starting. Each row uses its first $m$ events by its own cap. Reject if either completed row meets its threshold. An unfinished row is inconclusive. The family false rejection probability is **below 1%** by addition, regardless of dependence between rows.

| Sign | First $m$ | Reject at least | Raw cap | Null tail at most | Power at least, including cap |
|---|---:|---:|---:|---:|---:|
| Shape | 255 | 157 | 13,000 | 0.004855 | 0.9623 under swap |
| Excess | 520 | 306 | 19,000 | 0.004970 | 0.9607 under local game with ideal calibration |

Power assumes conditional $q\ge1/4$ throughout. Under the swap $P(E)=q/10$. Under a local game with ideal calibration $P(E)\ge 2q/15$. False rejection bounds need no lower rate. In particular, substituting an uncertain estimated $q$ into the power statement is unnecessary for error control.

### Other designs one could preregister instead

Each row below is a separate single test at the 1% level. These are alternatives to the joint plan. Selecting the best-looking row after collection would invalidate that level. The first three rows use the randomized stream. The last two use only new games after calibration.

| Null and sign | Alternative | First $m$ | Reject at least | Cap | Power at least |
|---|---|---:|---:|---:|---:|
| Exact transfer, shape | Swap | 145 events | 87 | 7,200 | 0.9589 |
| Exact transfer, excess | Local with ideal calibration | 263 events | 151 | 10,000 | 0.9605 |
| Local with $C\le3q/5$, count calibration events | Intended ideal profile | 264 events | 118 | 14,000 | 0.9629 |
| Frozen ideal game profile, count $x=1$ among losses | Swap | 37 losses | 20 | 1,400 | 0.9523 |
| Local game, count wins | Intended ideal profile | 267 starts | 217 | 1,250 | 0.9590 |

The frozen profile is the cheapest targeted control here. It commits to a stronger prediction before game collection. Among losses the chance of $x=1$ is $1/3$ in the intended game and $2/3$ in the swap. Each profile gives loss probability $3q/20$ per raw game. The ordinary Bell test has equal power against those two profiles and cannot separate them.

## Why the error guarantees survive memory

Suppose at every history a retained sign has conditional chance at most $p_0$ of success when an event occurs. Realize the next event indicator first with its conditional rate, then realize its sign with a fresh uniform variable from a separate sequence indexed by event number. Generate the remaining record conditionally. The first $m$ observed signs are bounded above by the corresponding indicators that those uniforms are below $p_0$. Even if the raw cap prevents completion, the unused uniforms still exist. Rejection therefore implies at least $k$ successes in $m$ comparison coins. Conditioning on completion could bias the result and is avoided.

For power reverse the sign inequality at $p_1$. If each attempt also has conditional event probability at least $r$, the number of events by cap $N$ dominates a binomial count with parameters $(N,r)$ by the same construction. Subtracting the shortage probability gives

```math
P(\text{reject})\ \ge\
P\{\mathrm{Bin}(m,p_1)\ge k\}-P\{\mathrm{Bin}(N,r)<m\}.
```

The script searches exact integer binomial tails for the first deterministic upper-count threshold with the assigned size and at least 96% uncapped power. This efficiency claim concerns that class of count tests. It verifies both controls, the local mixture and the tolerance corners. The guarantees require conditional hypotheses at each history. Agreement only in long-run averages is weaker.

**Scope.** A physical explanation for why the same branch survives a change of context still needs evidence about the actual apparatus. These tests expose particular ways that explanation could fail, including a failure invisible to the score. Agreement would also be expected from standard quantum mechanics for the specified ideal operations.
