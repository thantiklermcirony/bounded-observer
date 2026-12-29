# When is another beginning fresh enough?

**R378 second pilot · 29 December 2026**

[Five-block result](Cross.md) · [Check the wait calculation](restart.py) · [Results](restart.txt)

The five-block construction assumes independence. Here is one physical model where we can weaken that premise, make the amount of waiting explicit and exhibit a mechanism that reaches the bound. The only timescale used is the ratio of two internal rates.

## A controlled renewal model

Keep the fixed five-vote experiment. The first block begins from its stationary event law. During each of the four gaps switch the source into a waiting mode. One independent Poisson process produces complete renewals of the relevant hidden preparation at rate $g>0$. Each renewal replaces it with a fresh stationary event preparation, independently of prior records. Between renewals the waiting dynamics preserves that preparation law. The observer cannot see the renewal itself. A second independent clock rings at rate $r>0$. Upon counting $m_j$ rings in the gap, the observer starts the next block. The four nonnegative integer counts are preselected. A gap of zero ticks is allowed.

Every measurement block has a fresh independent mask coin. Given a renewed preparation the null vote is fair by reversal pairing in [Cross.md](Cross.md). There is no restriction on the vote after a gap with no renewal. Block dynamics may retain the previous orientation. The null concerns reversibility of the source in a stationary measurement block. The measuring controller can expend resources and its schedule is externally provided in this comparison.

## The exact worst-case false positive probability

In the race to the next clock ring, a renewal loses with probability $z=r/(r+g)$. Restarting at each ring or integrating over the Erlang waiting time gives the probability $z^{m_j}$ that the gap ends without renewal. This remains the conditional probability after any previous successful blocks. Consequently,
$$
 \Pr(\text{all votes positive})\le \frac12\prod_{j=1}^4\frac{1+z^{m_j}}2 .
$$
The bound does not require the observer to know which particular gaps renewed. It does require the independence and regenerative assumptions, including that waiting times give no selection bias to the renewed law.

**Equality device.** Use two copies of an ideal noiseless four-site rotor with a fair orientation and uniform phase. One copy runs strictly clockwise. The other is its stationary reverse, carrying the same even event reports on reversed edges. Reversal exchanges copies. All $AB$ and $BA$ scores are positive in the first branch and negative in the second. This follows from the orientation identity in Cross.md in the first branch and reversal of the marked word in the second. Freeze the branch between renewals. Refresh both branch and phase on each renewal. A block conditioned on the previous positive vote succeeds with probability one if no renewal occurred and $1/2$ otherwise. Hence the product is attained by a reversible null source.

## The waiting budget

For a fixed total number of ticks, allocate counts as equally as possible. Indeed for $a\ge b+2$,
$$
 (1+z^a)(1+z^b)-(1+z^{a-1})(1+z^{b+1})
 =(1-z)(z^b-z^{a-1})>0.
$$
Moving one tick from the longer to the shorter gap reduces risk. Additional ticks always improve the bound.

For equal rates $g=r$, twelve ticks split evenly give $6561/131072=0.05005646\ldots$. This **misses** a 5% target. Thirteen ticks split $3,3,3,4$ in any order give $12393/262144=0.04727554\ldots$. Thus thirteen is the exact minimum for this specified rule, gap model and fixed schedules. If all four counts must be identical, four per gap are needed. The script checks all 2,380 ordered nonnegative schedules with at most 13 ticks, using an independent orientation transition calculation.

For the noisy ring alternative, even an arbitrary starting site in a subsequent block leaves the score law unchanged if fresh reporting errors and direction steps are supplied. Its score depends on those new random variables alone. Therefore the joint miss probability is still $1-q^5=0.0425312\ldots$ when the fresh random variables are independent of prior blocks.

## The price of the assumption

A clock tick certifies elapsed opportunity for renewal only because the hazard ratio and the effect of a renewal were specified. If the two rates speed up together the result is invariant. If a hidden flag can survive a supposed complete renewal, twelve, thirteen or arbitrarily many ticks may provide no guarantee. Verifying this independence for an observer whose only access is the source itself is the central open issue.

These are exact probability calculations and a written argument for a controlled model. [The autonomous reader](Machine.md) gives two model implementations of the schedule. There is no laboratory validation of renewal, of the bath or of the rate ratio. [Parity.lean](Parity.lean) checks the reversal pairing and selected numerical implications in Cross.md. [Wait.lean](Wait.lean) checks the exchange inequality and the two numerical thresholds. The stochastic model, optimality argument for schedules and equality construction are written proofs.
