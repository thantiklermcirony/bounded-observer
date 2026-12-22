[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Branches/Trial.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A one-sign test that can fail

[Theory](Signals.md) · [Six-bit implementation](Supply.md) · [Design and simulated run](../../collection/Inside-Branches/trial.py) · [All numbers](../../collection/Inside-Branches/trial.txt)

The hidden-preparation example makes an experimentally legible claim. Prepare two networks whose initial marginal distributions through six sites agree, then run one fixed sequence. An observer who gets those marginals must issue the same forecast. The proposed dynamics predicts a difference of 16.468 percentage points in one final reading.

**Status.** This is a protocol and an internal calculation. No laboratory observations or independent preregistration are claimed. The first simulated run missed the decision threshold. It is retained here.

## One comparison, one primary outcome

1. Use the 34-site graph and the four mixture weights in [the preparation](Signals.md). Schedule 256 independent preparations of each orientation, 512 in total. Randomize their order. Conceal the assigned orientation and mixture index from the updater and reader. Use separate randomness for the preparation, order and updates.
2. Fix $v=40/41$. The six-bit rule takes independent samples with probability $1/82$ of one. Operate on sites 16 down to 1. Stop attempting each site after the first acceptance. Record every failure. Use a maximum of eight attempts per site and call the entire primary run incomplete if any site times out. Do not silently discard timeouts or change schedules.
3. Record only the final sign $x_1$ for the primary outcome. Freeze the counts before opening the labels. Let $A$ and $B$ be positive counts under orientations $+1$ and $-1$. The single one-sided decision rule is **$A-B\ge27$**. The proposed direction comes from the formula before sampling.
4. Independently audit the preparation and bias, single-contact probabilities, mixing labels, rejected attempts and reset. In separate controls scramble the relation between endpoint and mixture index or reverse both labels. Test for drift and differences in hardware assignments, exposure, latencies or failure counts. These controls cannot be pooled into the primary count. A finite check cannot certify equality of every input marginal. The equality is a property of the specified generator.

## Exact operating characteristics

Under the null of independent draws with one unknown common success probability $p$, pair the two arms by index. Each difference has probabilities $(q,1-2q,q)$ on $(-1,0,1)$ with $q=p(1-p)\le1/4$. The one-sided tail at any integer $h\ge1$ is maximal at $q=1/4$. To see this, the convolution of these steps remains symmetric and nonincreasing away from zero. One proof writes each symmetric decreasing mass function as a mixture of uniforms on centred integer intervals. Convolving two such uniforms counts overlaps, which decrease away from zero. Differentiate the $N$-fold convolution in $q$. If $S$ is the sum of $N-1$ steps, the derivative of the tail is $N[\Pr(S=h-1)-\Pr(S=h)]\ge0$.

At $p=1/2$, $A+N-B$ is binomial with $2N$ trials and probability $1/2$. With $N=256$ the tail at $283$ is **0.009538891569**. Reducing the threshold by one would exceed 0.01. Serial dependence, heterogeneous drift or preparation leakage can invalidate this null.

Under the proposed independent model, $A+N-B$ has the same number of trials with probability $p_+=(1+S_{\rm signal})/2$. The [Lean bound](../../collection/Inside-Branches/Six.lean#L21) puts that probability strictly between 0.58233 and 0.58234. Substituting the two endpoints gives exact rational bounds on power, approximately **91.933% to 91.940%** conditional on completion. The chance of at least one timeout is at most $512\cdot16(1-C)^8<1.27\times10^{-6}$ by the union bound. Attempt count and accepted label are independent under the ideal supply. Uncapped expected consumption is about 52,254 biased samples plus the preparations and controls.

## What happened on the first simulated run?

| Base seed | Positive in A | Positive in B | Excess | Threshold | Biased samples | Outcome |
|---:|---:|---:|---:|---:|---:|---|
| 20261222 | 143 | 125 | 18 | 27 | 52,284 | Below threshold |

The generator sampled the initial signs, supplied fresh bit words and executed the reversible rule. It never sampled a final sign from the forecast formula. The expected excess is about 42.16. The chance of failing the decision criterion even with the exact proposed mechanism is about 8.06%. We kept the seed, sample count and threshold. This rehearsal is one negative decision in a known synthetic model. It cannot confirm the mechanism in nature.

A positive result in a physical implementation would show that the reader's initial six-site marginals were insufficient **if** the input matching and controls hold. Standard statistical mechanics with the same conditional update predicts exactly the same effect. A stronger challenge to the wider framework is the independent, held-out frequency comparison in [Supply.md](Supply.md), including the reversed-orientation rival.
