# How many missed ticks can one observer count?

**Bounded Observer · R486 · Written proof and synthetic trial**

[Reproduce](single.py) · [Results](single.txt) · [Earlier continuing test](../Draft-R485/Main.md) · [Complementary calibration](Rank.md)

Read a clock, let it run for a secret number of ticks and read it again. Keep the same clock throughout. If an observer can tell zero, one, two and three missed ticks apart reliably, at least four distinguishable alternatives must reach the reader in the sense below. **The same perfect readings can have different dynamical costs depending on who supplies the clock's next step.**

## 1. The test

After the first read of each trial, choose a fresh uniform count $K$ in $`\{0,\ldots,M-1\}`$, with $M\ge2$. Make $K$ unreported visits in a gap of $M-1$ slots, filling unused slots with matched idles. Read again. A decoder guesses $K$ before the count is revealed. Freeze its rule before drawing $K$. It may use the first reading and learn from previous trials. Count failures and missing responses as misses. The schedule must hide the count from the decoder, including timing, logs, actuator noise and access to the random source. A fixed duration alone cannot ensure this.

Let $F$ denote all the available history through the first read. The choice is independent even of private device states conditional on $F$. Let $p$ be the probability of a correct guess conditional on this history. A fixed table of independent channels [as in R485](../Draft-R485/Horizon.md) gives $p=1/M$ for a decoder always making a guess. Even if the first reading identifies an unknown table, unreported visits cannot alter it. For $M=2$, the advantage $2p-1$ is precisely the difference between the probabilities of guessing one in the insertion and control arms.

**Dimension bound.** Suppose the only path from the choice to the decoder passes through an $h$-level register at the end of the gap. Permit classical shared information independent of the choice, but no prior entanglement with a retained decoding system. Then
$$
                         p\le \min(1,h/M).
$$
Indeed, for each fixed shared label the decoder acts by effects $E_k$ summing to identity on the register, whose state for count $k$ is $\rho_k$. Any missing guess can be filled in. Since $\rho_k\le I$,

```math
                 Mp=\sum_k\mathrm{Tr}(E_k\rho_k)
                   \le\sum_k\mathrm{Tr}\,E_k=h.
```

The bound survives averaging. This permits arbitrary drift and feedback between trials satisfying the same physical restriction. With a retained quantum reference $R$ whose marginal $\sigma$ is independent of $K$, a conservative replacement is $h^2/M$. Indeed $\rho_{k,HR}\le h I_H\otimes\sigma$ by deleting the off-diagonal blocks in an $H$ basis and multiplying by $h$. The matrix inequality follows from Cauchy–Schwarz on the $h$ block components of a vector under $\sqrt{\rho_{k,HR}}$, and every diagonal block is at most $\sigma$. The same trace argument applies.

**Attainment without resetting.** Use a classical register modulo $h$. One button outputs its present value $j$ and advances it by one. Ignore its output at each unreported visit. Two readings give $j$ and $j+1+K$ modulo $h$. Guess the least nonnegative representative of their difference minus one. This achieves $\min(1,h/M)$ at every starting value. For a uniform initial value, either reading in isolation stays uniform for each count. The correlation carries the information.

**A false positive.** If the second reading arrives $K+2$ time units after the start and that timestamp is visible, a decoder subtracting two scores perfectly even with a one-level device. An uncounted timer is itself a second path. A predictable count schedule or a detector calibrated on the answer labels during testing can also break the bound.

## 2. What a tick costs

Now add a dynamical premise. Between reads the same closed system undergoes $K$ applications of $U=\exp(-iH\tau/\hbar)$, with idle equal to identity in the chosen description. Include all persistent clocks and controllers in this system. Define the dimensionless width
$$
                  \Theta=(E_{\max}-E_{\min})\tau/\hbar .
$$
Here the energy difference is a spectral interval. The argument puts no lower bound on dissipated work. The count protocol presupposes a way to apply a tick or idle. The following results price the tick generator alone.

**Closed clock.** Perfect decoding requires
$$
                        \Theta\ge 2\pi(1-1/M).
$$
Equality forces the occupied phases to form a uniform set of $M$ equally spaced points, with equal total probability at each. No periodic return is assumed. For imperfect decoding let $a=\tan(\Theta/4)\tan(\pi/(2M))$ when $\Theta\le 2\pi(1-1/M)$. Then
$$
              \sqrt{\max(0,2p-1)}
                    \le a+\sqrt{M(1-p)(1+a^2)}.                 \tag{1}
$$
The finite-error estimate is sufficient and may be loose. The perfect limit is sharp.

**Proof.** Purify the starting state, extending $U$ by identity. Remove its central phase so its eigenphases lie between $-\Theta/2$ and $\Theta/2$. Let $X$ have columns $U^j\psi$ for $`0\le j<M`$, including an isometric implementation of the final measurement. For effects $E_k$ the isometry can send $x$ to the direct sum of $\sqrt{E_k}x$. Retain only the correct output block in each column to form $Y$. Then $Y$ has orthogonal columns with squared lengths $p_j$, the success probabilities at each count, and $`\|X-Y\|_F^2=M(1-p)`$.

Write $c=\pi/M$ and put
$$
 v_j=(-1)^j\sqrt{2/M}\sin((j+1)c) \quad(0\le j\le M-2),
 \qquad w=(v,0),\quad z=(0,v).
$$
The vectors $u=(w-z)/(2\cos(c/2))$ and $t=(w+z)/(2\sin(c/2))$ are orthonormal. Their entries are respectively $(-1)^j\sqrt{2/M}$ times the sine and cosine of $(j+1/2)c$. Before the final isometry the image of $z$ is $U$ times that of $w$. On every occupied eigenphase $\phi$,
$$
                  |1-e^{i\phi}|\le\tan(\Theta/4)|1+e^{i\phi}|.
$$
Hence $`\|Xu\|\le a\|Xt\|`$. Orthogonality of the correct blocks gives $`\|Yu\|^2+\|Yt\|^2=2p`$ and $`\|Yt\|\le1`$. Applying the triangle inequality to $X-Y$ in the two orthogonal directions and then Cauchy–Schwarz gives (1).

For $p=1$ this forces $a\ge1$. At threshold every occupied interior phase must have zero coefficient in the image of $w$, since the phase inequality there is strict. Its polynomial obeys

```math
 (1+2x\cos c+x^2)\sum_{j=0}^{M-2}v_jx^j
       =\sqrt{2/M}\sin c\, (1+(-x)^M).
```

Both endpoints are roots of the right side too. All occupied phases therefore lie among these $M$ roots. Perfect discrimination makes the columns orthogonal, so moments of orders one through $M-1$ vanish. Discrete Fourier inversion gives weight $1/M$ on each root. Conversely a flat superposition on these equally spaced energy levels gives an orthogonal cyclic orbit. Measuring in that orbit basis for both reads allows every trial to continue from the last reading.

**Fresh supply.** Change the physical assumption. At each active step supply a fresh auxiliary in a fixed state, operate by a joint unitary of width $\Theta$ for that step and discard the auxiliary. For this implementation the sharp perfect threshold is now **$\pi$**. In general,
$$
                     Mp\le 1+(M-1)\sin(\min(\pi,\Theta)/2).
$$
Indeed write $\rho_k=\rho_0+\sum_{j=1}^k(\rho_j-\rho_{j-1})$ in the score. Each difference pairs with the effect $\sum_{k\ge j} E_k$, so its contribution is at most half the trace norm of the difference. For $\Theta\le\pi$ a purification of the step input has overlap of magnitude at least $\cos(\Theta/2)$ with its image by the eigenphase interval. The trace distance between the two pure states is therefore at most $\sin(\Theta/2)$ and cannot grow on discarding the auxiliary. For larger widths use one.

To attain $\pi$ interchange $|j,0\rangle$ and $|j+1,1\rangle$ for every $j$ modulo $M$. This involution has eigenvalues $\pm1$. Its negative eigenspace projector times $\pi\hbar/\tau$ generates it. With input bit zero it advances the register exactly. The outgoing bit is one, so reuse requires a separate operation. Measuring the counter before and after the gap gives the same perfect observations as the closed clock. Charging only this gate omits preparation, switching and timing resources. Applying the closed result to the effective register shift would price a generator acting on the register alone.

The coherent examples use a dedicated tick and a separate read. If the forgotten version of the reporting instrument itself acts unitarily on the entire register, each outcome Kraus operator must be proportional to that unitary by rank one of its Choi matrix. The outcome then carries no register information. The single-button example of section 1 instead dephases and advances the register.

## 3. How much evidence is enough?

For each trial $i$ let $X_i$ be one for a hit and zero otherwise. The conditional probability $p_i$ is taken after the first read and before drawing the hidden count. Set $S_n=\sum_i X_i$. Bound any upward shift of the ideal success probability caused by imperfections by a separately justified $\eta$ at every history. A conditional total variation bound on the joint count and guess distribution suffices. That calibration is an input. No simulation below establishes it.

Under $p_i\le p_0$ at every history the upper tail of $S_n$ is bounded by the binomial upper tail at $p_0$. Under $p_i\ge p_1$ the upper tail is at least the binomial upper tail at $p_1$. To see this, the probability of reaching a fixed target with the remaining independent boundary draws increases with the current score. Averaging this function one step ahead under the true conditional law therefore gives at most its current value for the upper bound and at least its current value for the lower bound. Iterate. Independent boundary draws attain both envelopes.

| Prospective test | $p_0$ including allowance | Promised $p_1$ | Hits required | False alarm | Power |
|---|---:|---:|---:|---:|---:|
| Binary insertion, no effect, $\eta=1/32$ | 17/32 | 15/16 | 17 of 21 | <0.81% | >99.16% |
| Four counts, $h\le3$, classical side information, $\eta=1/32$ | 25/32 | 15/16 | 87 of 99 | <0.96% | >99.12% |
| Four counts, closed $\Theta\le\pi$, $\eta=1/125$ | 19/20 | 99/100 | 336 of 344 | <0.98% | >99.14% |

For the last row, $a\le\sqrt2-1<83/200$. At $p\ge471/500$ the left side of (1) is at least $94/100$ and the right side is strictly smaller. Adding the allowance gives $19/20$. [Exact integer tails](single.txt) give the first sample sizes attaining both one-percent goals among fixed integer hit thresholds with the displayed probabilities. At most $M+1$ slots per trial include both reads. In the last row this is 1,720 slots. The three designs are alternatives. Choose one before sampling.

For optional stopping use a separate rule. Under the upper null the expected next multiplicative factor of
$$
                  L_n=(p_1/p_0)^{S_n}
                      ((1-p_1)/(1-p_0))^{n-S_n}
$$
is at most one conditional on the past. Stop on first crossing $1/\alpha$. The stopped nonnegative process has expectation at most one at every finite horizon. Thus the probability of ever crossing is at most $\alpha$. The fixed-time power entries do not apply to this separate rule.

**Information per trial.** For each realized history let $I_i$ be the mutual information between the fresh count and the guess under that conditional law. Comparing the joint law to the product of its marginals and grouping into hits and misses gives
$$
 I_i\ge d(p_i),\qquad d(q)=q\log_2(Mq)+(1-q)\log_2\frac{M(1-q)}{M-1}.
$$
The product law has hit probability $1/M$. This is the uniform-input Fano bound. Fill any missing guess by a specified label for this information analysis and record the filled score. At a fixed $n$, with probability at least $1-\alpha$, the path average of the conditional information values is at least

```math
            d\left(\max\left\{1/M,\ S_n/n-\sqrt{\log(1/\alpha)/(2n)}\right\}\right).
```

Indeed the conditional log moment generating function of $X_i-p_i$ starts with value and slope zero and has curvature at most $1/4$ by the tilted Bernoulli variance. Iteration and exponential Markov optimization give the displayed success margin. Apply convexity of $d$ and its minimum at $1/M$. This information includes any leaked timing signals.

In the [synthetic record](single.txt) the counter runs continuously through 344 trials with error chance one in 100 after a hit and one in 200 after a miss. The observer gets 343 correct. The separate fixed-time 99% lower bound on the path average exceeds 1.44 bits per trial. The experiment demonstrates a distinction between two resource assumptions. A high score can rule out the closed narrow generator while a supplied clock fits it perfectly. It does not establish which physical mechanism produced an unknown clock.

**Context.** [Margolus on distinct states and bandwidth](https://arxiv.org/abs/1109.4994) and R365's return-orbit calculation precede the ideal bandwidth comparison. The argument above starts from count decoding and includes an error bound. The statistical tools are standard. See [Sason and Verdú on Fano bounds](https://arxiv.org/abs/1701.01974) and [Howard and colleagues on time-uniform bounds](https://arxiv.org/abs/1808.03204). No priority or laboratory confirmation is claimed.
