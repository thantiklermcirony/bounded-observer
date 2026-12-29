# The clock decides when to stop

**Daniel John Murray · Bounded Observer R403 · 30 December 2026 · Written theorem and protocol**

[Inverse from stops](Mode.md) · [Rotation protocol](Spin.md) · [All minimal orbits](Whole.md) · [Arithmetic](stop.py) · [Results](stop.txt) · [Lean identities](Stop.lean)

Can the device itself create the signal that ends the experiment? Using just the two questions in Spin, the final reading can be triggered by what the observer has already seen. There is **one fixed protocol**, with no random choice of setting, no independent coin, no continuous time label and no postselection. A classical rival can decide when to stop as well. This extra freedom requires a different score.

## 1. Instructions

Take the two-qubit model, initial joint reading and four-tick attempts $F,G$ of [Spin](Spin.md). One tick is $\pi/4$. Write $n$ for completed rounds.

1. Try $F$ up to 16 times. Each attempt checks whether the observed sign $A$ flipped between its endpoints. If none succeeds, read $B$ and stop. Otherwise continue to step 2.
2. Try $G$ up to 48 times. On a flip, one round is complete. Return to step 1. If all fail, terminate with score zero.
3. Use the scoring rule below. Stop with zero if a further round has carried the run beyond the scoring window. Keep every attempted trial.

Nothing about $n$ is used to decide the next instrument setting inside the window. The log keeps $n$ and the initial $B$ answer for final scoring. Only the current instruction, attempts left in that instruction and present $A$ sign are needed inside a round. At each completed boundary $A$ has returned to its original answer and the retry counters reset. No copy of the log is supplied to the apparatus.

Put $z=e^{i\theta}$ with $\cos\theta=-1/3$ and $\sin\theta=2\sqrt2/3$. For a stop with a $B$ result at $n$, score

```math
 w_n\mathrm{Re}(z^n)\,B_{\rm initial} B_{\rm final},
 \qquad
 w_n=\frac1L\#\{(j,l):0\le j<L,\ 0\le l<M,\ j+l=n\}.
```

Here $L\le M$ are positive integers. The weights rise from $1/L$ to one, remain at one and fall back to $1/L$. Only $0\le n\le L+M-2$ can contribute. The score always lies between $-1$ and $1$. This weighting is applied to all trials after they terminate.

## 2. A bound even if the rival chooses when to stop

Condition on the initial signs. Let $P$ be the matrix of joint probabilities of completing one round and reaching a given next classical state from each current state. It is substochastic on at most $k$ states. Let $b_s$ be the expected signed terminal product on stopping in the present round from state $s$, counting other outcomes as zero. Thus
$$
 |b|\le {\bf1}-P{\bf1}
$$
component by component. A history of intermediate read changes, including any private randomness, can be integrated into $P,b$. This places no requirement on how often a particular state stops. It does require the same round structure throughout and no persistent resource outside the counted states accessible to future responses. An externally readable clock or hidden round label would change the comparison.

Let $Q=z^{-1}P$. The predicted mean from an initial distribution $\mu$ is
$$
 \mathrm{Re}(\mu V),\qquad
 V=\frac1L\sum_{j=0}^{L-1} Q^j J,\qquad
 J=\sum_{l=0}^{M-1}Q^l b.
$$
Here $J$ in the displayed sums is a vector of terminal scores. Expanding the two sums supplies exactly the weight $w_n$. The important facts are

```math
 |J|\le\sum_{l=0}^{M-1}P^l({\bf1}-P{\bf1})={\bf1}-P^M{\bf1}\le{\bf1},
 \qquad \|V-QV\|_\infty\le 2/L.
```

The second bound follows by cancelling all interior terms. The first is the payment for permitting an arbitrary stopping strategy. A state that terminates frequently cannot keep contributing that same probability to later attempts.

Use $g_k=1-\sqrt{(1+\max_{1\le j\le k}\cos(j\theta))/2}$ as in Spin. If $`r=\|V\|_\infty`$ and $r g_k>2k/L$, the direction of a longest entry rotated by $j\theta$ has maximum point projection at least $r-2j/L$ for $0\le j\le k$. Indeed $QV$ is an average of entries rotated backwards, with missing mass at zero. The error per step is at most $2/L$ and these lower bounds stay positive. Two directions must then use the same maximizing entry. Its mean projection there is at most $r(1-g_k)$, a contradiction. We have proved the population bound

```math
 \boxed{\qquad |\mathbb E\,\mathrm{score}|\le 2k/(L g_k).\qquad} \tag{1}
```

This proof works for either initial sign and thus any initial distribution. The index cap exists only to end trials after the final possible nonzero contribution. Any device *within* the scoring window that knows the remaining horizon must include that knowledge in its states.

## 3. Prediction of the two signs

For the two-qubit model the failed attempts restore the predictive state, and the two successful ones perform precisely one rotation. The probability of stopping for a final reading in the current round is $\eta=2^{-16}$. The chance of advancing to the next round is $a=(1-\eta)(1-(5/8)^{48})$. After $n$ completed rounds the expected terminal product given a normal stop is $\cos(n\theta)$. Thus the expected score, including compulsory zeros, is

```math
 S=\eta\sum_n w_n a^n\cos^2(n\theta)
   =\frac{\eta}{2L}\left[F(a)+\mathrm{Re}\,F(az^2)\right],
 \qquad F(t)=\frac{(1-t^L)(1-t^M)}{(1-t)^2}. \tag{2}
```

Take $L=20000$, $M=262144$. The first 16 powers give $g_{16}=2/243$. Thus (1) is at most **0.1944** for 16 states. Equation (2) is about **0.423015**, rigorously above **0.421**. Indeed $1-a\le(1+1/50000)\eta$, $1-a^L>0.262$ and $1-a^M>0.981$. The last two use $a^n\le\exp(-n\eta)$. Since $`\mathrm{Re}\,z^2=-7/9`$, the magnitude of $F(az^2)$ is at most four. The [calculation](stop.py) certifies the margins by rational inequalities and compares the sum directly with the product formula.

With 900 independent trials use threshold $0.30$ for the sample mean. The bounded-sample estimate in [Tests](Tests.md), rescaled to $[-1,1]$, bounds either specified one-sided error by $\exp[-900(0.30-0.1944)^2/2]<0.007$. This is a design calculation. It ignores real control and readout drift. It cannot be applied by deleting long trials or detector failures.

The theoretical demands are high. There are at most 282,143 visits to step 1, each costing at most 64 four-tick attempts. The mean number of visits in the ideal model is at most $1/\eta=65536$. The conditional mean cost of a visit is at most $2+8/3$ attempts. The feedback device needs a fixed counter within each instruction. A separate recorder needs 19 bits for the completed-round counter through the cutoff plus sign and validity data. The actual clock, intermediate measurements, recording and reset require physical resources. The 16-state budget is a limit on information that **can influence a future response at a round boundary**. A recorder that feeds its count back invalidates the stated comparison.

## 4. The same construction at any fixed state budget

For any reusable pair of reflections with a nonperiodic product, take the starting second column along the first reflection normal, the direction negated by $F$. Suppose the flip probabilities $p_F,p_G$ are fixed strictly between zero and one, failures leave the columns unchanged and both attempts end at a common unsigned return. This includes the finite-grid construction of [Whole](Whole.md). Let the first retry cap $r$ grow, so $\eta=(1-p_F)^r$ tends to zero. Choose the second cap with failure probability at most $\eta^2$. Put $L=\lceil\eta^{-1/2}\rceil$ and $M=\lceil\eta^{-2}\rceil$.

Now $1-a$ is asymptotic to $\eta$, $L(1-a)$ tends to zero and $M(1-a)$ tends to infinity. Consequently the real positive term of (2) tends to $1/2$. Its oscillatory term tends to zero since $z^2\ne1$ and $|1-az^2|$ stays bounded below. For any fixed $k$ the bound (1) tends to zero. Each selected design is finite. No single finite observation rules out all finite classical state counts.

The random stopping event comes from the observed motion itself. The experiment still presumes a correct fixed step, a prescribed response to each reading and an information boundary isolating the log. It does not derive the physical origin of these conditions. All calculations here are theoretical or synthetic.
