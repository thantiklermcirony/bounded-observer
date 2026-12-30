# How can a 1.56-point error become an 11-point error?

**Daniel John Murray · Bounded Observer R444 · 30 December 2026 · Computational example**

[Computing](README.md) · [Experiment and assumptions](../../papers/relay-2026-12-30b/Draft-R444/Main.md) · [Exact calculation](warning.py)

A device keeps working until it gives a permanent warning. At every visit, for every sequence of inputs, a small simulation gets the probability of still working right to within **1.5625 percentage points**. Yet the probability of one yes-or-no answer is off by **11.04 percentage points**.

The extra information is the time of the first warning. The observer can group several times into one event, collecting errors that a single survival check misses.

## Try the strongest question

For 12 visits, an input zero survives with probability $p_0=15/16$ and a one with $p_1=7/8$. The reference draws one threshold uniformly on the unit interval. The simulation chooses one of the 32 equally spaced midpoints with equal probability. Both keep the same draw for the entire run.

Send **110001111101** from left to right. At the end ask whether the first warning came at visit **3, 5, 7, 9, 10 or 12**. Count every launch. Staying quiet throughout gives a negative answer.

| Probability | Exact value |
|---|---:|
| Uniform threshold | 325322887351/1099511627776 |
| Midpoint grid | 13/32 |
| Difference | 121353711433/1099511627776 |

This is the largest absolute event gap in the experiment below. The input word is unique. Other events can tie, for example by adding a time with equal probability under both laws or taking the complement.

## What the flag reveals

Let $w$ be a binary input word of length $N$. Put $q_0=1$ and $q_j=\prod_{r=1}^j p_{w_r}$. Stay quiet through visit $j$ if the threshold $U$ satisfies $U\le q_j$. A tie stays quiet. For a threshold law with cumulative distribution $F(q)=\Pr(U\le q)$, put $e_j=F(q_j)-q_j$. The initial error $e_0$ is zero.

The first warning at $j$ corresponds to $`q_j<U\le q_{j-1}`$. Its probability changes by $e_{j-1}-e_j$ when the uniform law is replaced by $F$. The remaining outcome, no warning, changes by $e_N$. These differences sum to zero. Accepting just the positive ones gives the largest absolute probability gap, equal to half the sum of absolute differences. Thus the answer over all words is

$$
 D=\frac12\max_w\left(\sum_{j=1}^N |e_{j-1}-e_j|+|e_N|\right).
$$

If $|e_j|\le\eta$ everywhere, the triangle inequality gives $D\le N\eta$. Alternating signs can attain the factor $N$. Take $p_0=p_1$ strictly between zero and one. Set $e_j=(-1)^j\eta$ for $j\ge1$. Choose $\eta>0$ smaller than $q_N$ and half every gap $q_{j-1}-q_j$. The resulting values $q_j+e_j$ are ordered and extend to a cumulative distribution by interpolation.

## Why coherent controls cannot increase this gap

Use [R444's complete dephasing model](../../papers/relay-2026-12-30b/Draft-R444/Main.md). The two devices differ only in the independent threshold law. A quiet step records the incoming basis bit privately and returns that bit. A warning replaces the port by a fixed state, freezes the examiner and retains the warning time. Distinct histories and flag outcomes add as probabilities after tracing the private records.

First run the laboratory mathematically with complete dephasing and every visit quiet. The successive basis projections define a common probability distribution over full words, even if the laboratory retains entangled systems. Now draw the threshold independently and stop the word at the first crossing. A diagonal warning effect followed by port replacement gives the same state on the rest of the laboratory as projecting onto each incoming bit, discarding the port and adding the weighted alternatives. The probabilities of all hypothetical continuations after that prefix sum to one.

Consequently the final laboratory state is a mixture over words and stopping outcomes. Given both labels the state is common to the two models. Any binary test on it contributes a number between zero and one. For each word the difference is therefore bounded by that word's flag gap. Averaging preserves the maximum bound. Reading earlier only merges later stopping outcomes for that prefix.

Conversely a clock and scheduled port flips can send any one basis word. A final test on the visible flag then attains its full gap. Equality assumes the laboratory can implement the maximizing word and test. A restricted list of laboratory designs still obeys the upper bound. Residual coherence between histories, a hidden warning time or a threshold correlated with the examiner changes the question.

## Find the word without listing every history

At visit $j$ with $k$ ones so far, $q_{j,k}=p_0^{j-k}p_1^k$ and $e_{j,k}=F(q_{j,k})-q_{j,k}$. Start with $A_{0,0}=0$. Keep the largest sum of absolute warning differences reaching each count pair,

```math
 A_{j,k}=\max_{\substack{i\in\{0,1\}\\0\le k-i<j}}
 \left(A_{j-1,k-i}+|e_{j-1,k-i}-e_{j,k}|\right).
```

Appending bit $i$ adds exactly the displayed difference. Every future increment depends only on the current counts and the next bit, so keeping one maximizing predecessor suffices. Finish with $D=\max_k(A_{N,k}+|e_{N,k}|)/2$. This uses $O(N^2)$ arithmetic operations and cumulative distribution evaluations. Exact integer bit costs depend on the inputs.

For $M$ midpoints, $F(q)=\lfloor Mq+1/2\rfloor/M$. At $M=32$ the two opening ones give $q_2=49/64$, exactly a midpoint. Counting the tie gives $F(q_2)=25/32$. This realizes the largest individual error $1/64$.

The [replay](warning.py) checks the recurrence against all 4,096 words. The independent count follows the actual grid points until each first fails and sums the positive probability differences. All comparisons use exact fractions. This is a synthetic test of threshold discretization. R444's construction splits intervals at the tested levels and assigns their actual masses. The midpoint error here belongs to a simpler approximation.

Run from the repository root with Python 3.11 or later and the standard library.

    python -B branches/computing/warning.py
