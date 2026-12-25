# What does the reader have to remember?

[Serial relay](../Relay/README.md) · [Calculation](check.py) · [Table](check.txt) · [Return test](../Trace/README.md) · [Try the square](../index.html)

Two messages travel to a common station. The receiver can compute **agreement** without changing their joint position law. If the receiver is also capable of distinguishing the two orders of arrival on calibrated routes, the leading probability of a completed comparison falls. In the smallest device two perfect order markers give different long-time rates of completing the job.

## 1. Two independently moving messengers

Here the two local input bits $x,y$ are independent of the apparatus, with all four choices allowed. There is no source carrying their product. The [serial relay](../Relay/README.md) addresses a different preparation with a common pump. This experiment removes the launch order constraint. It belongs to the same class of local reversible hopping dynamics. Compare [Breuckmann and Terhal on circuits with local clocks](https://arxiv.org/abs/1311.6101).

Use two distinguishable carriers, each confined to its own lane $0,\ldots,n$, each with a scratch bit initially zero. A central station has the two arrival flags $f_L,f_R$ and a comparison bit $q$, initially all zero. Use the sum of the following fixed transitions and their adjoints. Hopping has unit strength in units with $\hbar=1$. All internal labels are degenerate. Each carrier has fixed bare energy and every hop conserves both carrier numbers.

* At the first outward hop copy the local orthogonal bit into scratch by exclusive OR. Keep the input bit in place. Reverse transport undoes this copy.
* The hop from position $k-1$ into the station at $k$ toggles that carrier's flag and adds its scratch value to $q$ by exclusive OR. The station has no coupling to the original input. Take $2\le k\le n$ with an actual intervening lane. The analytic square $n=k=1$ below combines loading and receipt on one link, with the adjoint in reverse order.
* Extra hops after contact are through storage modes at the receiver. Hops not updating a bit carry scratch intact. Both carriers start at zero. There is no control that checks absolute time or coordinates the two launches.

In the reachable space each flag indicates that its carrier is at or beyond $k$. The accumulator is

$$
q=(f_L x)\oplus(f_R y).
$$

Any retreat across the contact removes the corresponding term. A ready comparison requires **both** flags set. It gives the correct parity on every ready configuration even after arbitrarily many reversals. Reversible retention costs the flags and both scratch records. Uncomputing them can erase readiness. A superposed input entangles with the comparison. This is copying in an orthogonal basis.

The two updates commute, including at the station. Every walk to a fixed position pair gives the same internal state for a given input. The joint motion is therefore exactly that of two free walkers. The positions form a product graph because there are two independent moves. Its square is a diagram of possible transitions, with no assumption that external space is flat or two-dimensional.

For equal lanes and equal weights, let $p(t)$ be the probability that one free walker is at or beyond $k$. At common time $t$ the ready probability is $p(t)^2$. At large uniformly random inspection times for these flat links, $\overline p=1-(k+1/2)/(n+2)$ by the [sine-mode calculation](../Relay/README.md). Therefore $\overline{p^2}\ge(\overline p)^2$. This inequality avoids assuming independent inspection times. Storage can bring the mean arbitrarily close to one at fixed $k$. No claim about permanent stability follows.

## 2. Put a marker at the station

Add a unit marker vector $\xi$. On right entry apply a unitary $U$ to it if the left flag is set. Do nothing otherwise. Use the adjoint on exit. This is local at the meeting. On the two direct arrival routes the marker ends in $U\xi$ for left then right, and $\xi$ for right then left. The isolated-route experiment tests whether these states can be distinguished. A coherent superposition of walks need not have a definite first arrival. Walks can wind backwards. This marker does not preserve the first event through arbitrary later erasure.

Let $\mu=\langle\xi,U\xi\rangle$. For the two equal-prior pure markers the optimal guessing probability is $(1+D)/2$, with $D=\sqrt{1-|\mu|^2}$. This follows by diagonalizing the two-projector difference or by the [two-route argument](../Evidence/README.md) with its optimal measurement.

The shortest completed walks have $2k$ hops. All end at $(k,k)$. Of $\binom{2k}{k}$ interleavings, precisely half end with each carrier. All have the same positive weight. The leading amplitude there is

$$
\frac{(-it)^{2k}}{(2k)!}\binom{2k}{k}\frac{\xi+U\xi}{2}
$$

with the common receipt and input factors suppressed. Other ready sites appear at higher order. Thus the ratio of the $t^{4k}$ coefficients of the tagged and free **ready probabilities** is

```math
C=\frac{1+\mathrm{Re}\,\mu}{2},\qquad
(2C-1)^2+D^2\le1 .
```

A perfectly distinguishable order halves the leading completion rate at **every distance**. A phase alone can suppress it further. The bound is a two-path interference relation applied to completed comparisons. It does not imply a universal penalty on mean speed or total energy. The [return theorem](../Trace/README.md) provides a test at the origin alone.

## 3. All delays on the smallest square

Use $k=n=1$. In an eigenchannel $e^{i\theta}$ of $U$, $-\pi\le\theta\le\pi$, the square of the hopping operator on the origin and completed corner has diagonal two and conjugate off-diagonals $1+e^{\pm i\theta}$. Odd powers connect to the other corners. The two frequencies are $2\cos(\theta/4)$ and $2|\sin(\theta/4)|$. Set $a=\cos(2t\cos(\theta/4))$ and $b=\cos(2t\sin(\theta/4))$. Then

$$
P_{\mathrm{origin}}=(a+b)^2/4,\qquad P_{\mathrm{ready}}=(a-b)^2/4.
$$

Average probabilities over the spectral weights of $\xi$. At $\theta=0$ one cosine is constant, yielding mean readiness $3/8$. At $|\theta|=\pi$ the two coincide and the opposite corner is dark. At intermediate nonzero phases the distinct nonzero frequencies give mean $1/4$.

| Update on a zero bit | Can the two direct orders be distinguished? | Ready at $t=\pi/2$ | Long uniform mean |
|---|---|---:|---:|
| Identity | No | 100% | 37.5% |
| Flip $X$ | Perfectly | 50% | 18.75% |
| Flip $iX$ | Perfectly | 44.34% | 25% |
| Minus identity | No | 0% | 0% |

The flip and its phase-shifted version have exactly the same output rays for each isolated route, even for **arbitrary marker inputs**. Running the full apparatus separates them. This matters when two component tests appear to certify the same operation. The silent phase becomes relative when the two routes coexist.

The [program](check.py) generates the entire reachable basis using both directions of each edge. It checks each flag, each input and the arrival parity, compares free motion with the product law and tests the square formula. The apparatus is autonomous up to a final interrogation. The extra marker and its calibration are assumed physical resources.
