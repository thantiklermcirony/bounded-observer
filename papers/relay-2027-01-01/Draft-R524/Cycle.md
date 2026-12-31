# A controller that returns without being told

**R524 · What changes when a direction survives?**  
[First-write and reset frontier](Latch.md) · [Stopped motion](Stopped.md) · [Checks](cycle.py) · [Output](cycle.txt)

The no-direction result in [Latch.md](Latch.md) is sharp. It assumes ordinary detailed balance on every controller state. What happens if the controller has an internal variable that changes sign under time reversal, while every **observed** instruction label stays fixed under that reversal?

The answer changes from a quadratic to a linear minimum for a full cycle. The same trajectory that attains the sharp information bound at certainty in [Arrow.md](Arrow.md) attains the fast physical cycle bound in the model below.

## A common specification

Use a finite irreducible continuous-time Markov chain with layers $0,\ldots,L$, a unique start at 0 and display region $D$ at layer $L$. All crossings are between neighboring layers. Internal transitions are allowed. From any state **outside** the display, the combined rates to the next higher and to the next lower layer are each capped by $r$. This separate cap in each direction gives the unbiased ordinary line and a persistent walker the same access to either direction. The departure rate from the display is free to set the required duty fraction $`0<p<1`$. No information is retained outside after a full reset. The gate on a reverse crossing is the true inverse. Reset includes uncomputing the copied answer.

Let $T$ be the expected time to first display, and $C$ the expected elapsed time from launch through the first display to the first subsequent return to zero. The stationary display fraction must be at least $p$. It describes availability over long observation, a separate question from reaching the display by a deadline.

| Permitted dynamics | Least $rC$ | $rT$ at the exhibited minimum |
|---|---:|---:|
| Ordinary detailed balance | $L^2/(1-p)$ | $L(L+1)/2$ |
| Detailed balance with a direction reversed | $(2L-1)/(1-p)$ | $L$ |

In the ordinary class the lower bound in [Latch.md](Latch.md) already holds under only the forward cap. Its minimizing line also satisfies the present backward cap. The second minimum in fact bounds any finite chain under the stated local rate constraints.

## Proof and construction

Each successful outward leg contains at least $L$ forward crossings before first display. Their total conditional rate is at most $r$ so $rT\ge L$. After that first display the return leg has to take at least $L-1$ downward steps from outside $D$, even if the chain crosses into $D$ again. The expected time **outside** the display before reset is at least $(2L-1)/r$. Cycles regenerate at the unique launch state. Their expected occupation vector is invariant by integrated flow conservation, so the outside time is $(1-\pi_D)C\le(1-p)C$. This proves the lower bound independently of detailed balance.

For attainment, advance around $2L$ hidden phases $i$ modulo $2L$, reporting only layer $\min(i,2L-i)$. The chain takes only the forward phase edge. Use rate $r$ except at phase $L$, where the rate is

$$
\gamma=\frac{r(1-p)}{p(2L-1)}.
$$

Stationary weights are proportional to the mean holding times. Each edge carries the same stationary flow. Under the involution $\theta i=-i\bmod 2L$ the reverse of the edge $i\to i+1$ is $-i-1\to-i$, another forward phase edge. Also the departure rates of paired states agree. Thus the process satisfies generalized detailed balance, including the diagonal of the generator. It violates ordinary detailed balance when $L>1$. All hidden positions away from the endpoints encode whether the controller is going out or returning. The start itself is invariant under reversal.

The full mean time is $(2L-1)/r+1/\gamma$. At $L=12,r=1,p=0.95$ the predicted write time is 12, full cycle 460 and mean uninterrupted display 437. The ordinary minimizing line gives 78, 2,880 and 228. These figures use the exact caps and stationary fraction above. They do not compare energy consumption.

## Which resource changed?

Observe only at jumps, and use the layer index modulo any ring size $m\ge3$ as pointer. The hidden phase permutation and deterministic start of the fast cycle are precisely the turn construction of [Arrow.md](Arrow.md) with $T=L$ and one offset. The embedded jump chain has uniform stationary phases. Launch at the unique turn costs $\log(2L)$ relative to that reference. There is no need for an initial preference between hidden velocities. The identity of the turn is itself selective.

At an arbitrary physical instant the invariant distribution weights holding times instead. Its mass at the start is $(1-p)/(2L-1)$, giving launch cost $\log((2L-1)/(1-p))$ for selection from this different ensemble. A device returning to its start by itself still needs a way to couple a new input or let a reader retain a previous answer. Equating jump counts with samples at uniform times would confound these two references.

## A three-reading test of the missing direction

The hidden direction can have an observable consequence even when a reader sees only the pointer. Let $g(x,y)=-g(y,x)$ be a real score in $[-1,1]$ on successive pointer labels, for example $+1$ on an upward move, $-1$ on a downward move and zero for no change. In a stationary experiment record

$$
W=\mathbb E_\pi[g(X_0,X_1)g(X_1,X_2)] .
$$

For any ordinary detailed-balance Markov chain, including arbitrary time-even hidden states, **$W\le0$**. This holds for fixed equally spaced observations of a stationary continuous-time chain, and also for the stationary embedded jump chain when every jump is counted. A selectively retained series of visible changes needs a separate sampling proof.

To see the distinction, let $m(z)$ be the expected next score given full state $z$. Given the central full state $z$, the preceding score has mean $-m(\theta z)$ by generalized detailed balance. The preceding and following states are conditionally independent. With $m_\pm=(m\pm m\circ\theta)/2$ we get

```math
W=\|m_-\|_\pi^2-\|m_+\|_\pi^2 .
```

Ordinary detailed balance sets $m_-=0$. The directed turn, observed at every jump, gives $W=1-2/L$ because two of the $2L$ phases reverse the sign of the next increment. The unbiased ordinary line at jump equilibrium gives $-1/L$ since only endpoints have nonzero mean next score. Thus for $L=12$ the sign comparison is $5/6$ versus $-1/12$. The positive value requires no stationary arrow on the visible trajectory. Forward and reversed pointer movies have the same distribution.

**Quantum version.** Use the monitored equilibrium of [Arrow.md](Arrow.md), with the same pointer score. Define

$$
M=\sum_{x,y}g(x,y)P_x U^\dagger P_y U P_x,\quad
M^\theta=\Theta M\Theta^{-1},\quad M_\pm=(M\pm M^\theta)/2.
$$

Weighting the reference states left after the first transition by its score gives $-\pi M^\theta$ by antisymmetry and reversal. The next score has effect $M$. Since $\pi$ commutes with both, 

$$
W=-\mathrm{tr}(\pi M^\theta M)
=\mathrm{tr}(\pi M_-^2)-\mathrm{tr}(\pi M_+^2).
$$

Thus $W>0$ certifies a reversal-odd contribution of squared size at least $W$ under the assumed model. If all pointer projectors have rank one, $M$ is a real combination of them and $W\le0$. Positive persistence alone cannot distinguish a hidden classical velocity from a hidden quantum degree of freedom.

**A finite version.** Preselect 12 separately initialized three-reading trials with the up/down score. Require conditional samples from the stationary null at each new trial, with probability of recording the event $g_{01}g_{12}=+1$ inflated by at most 0.01 over the entire trial. Since $-1\le g_{01}g_{12}\le1$ and its ideal mean is nonpositive, the event probability is at most 0.51. Ten or more such events reject the joint null at a risk bounded by the upper tail of a binomial with 12 trials and parameter 0.51, below 0.023. This follows by coupling each trial to a uniform variable and its conditional threshold. The ideal $L=12$ turn has probability $11/12$ for the event, with detection probability above 0.92 across 12 independent trials. A single trajectory sliced into overlapping triples, a prepared launch at the bottom, or sampling only successful returns would invalidate the calibration. These are prospective calculations.

The comparison identifies a possible missing state variable under a stationary Markov or monitored unitary description. Memory, a driven readout or a bad stationarity assumption could also explain a positive observation outside that description. Persistent motion does not establish microscopic irreversibility.
