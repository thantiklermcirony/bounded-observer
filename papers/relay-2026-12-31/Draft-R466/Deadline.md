# Which observers can promise a deadline?

**R466 · [Main theorem](Main.md) · [Adaptive methods](Stop.md) · [Previous cost theorem](../Draft-R465/Main.md)**

## A uniform criterion

Fix the cap $B$, dimension, period and query interface. Consider a class closed under zeroing every port beyond any chosen radius, with the same padded hardware and side information. No nondegeneracy promise is needed for full reconstruction. Define
$$
 H(R)=\sup_{\rm class}\sum_{|v_a|>R}|v_a|^2t_a .
$$
The entire law can be estimated at every positive tolerance with success at least $2/3$ and a finite class-wide query budget **if and only if** $H(R)\to0$.

**Sufficiency.** On each of the six rays of [the direct method](Stop.md), the tail contributes at most $2H(R)$ to the displacement bias. For the remaining terms apply the displacement estimate up to radius $R$ and retain the tick estimate for the whole device. Thus

```math
 \|Q(w)-S_h(w)\|\le 2H(R)+h^2(R^2B/3+4B^2/3).
```

First choose $R$, then $h$, then enough shots to give each ray total error at most one third the target. An explicit budget needs a known modulus for the tail. The assertion about existence needs only uniform convergence.

**Necessity.** Otherwise for arbitrarily large $R$ a world loses at least a fixed $c>0$ of trace when its remote ports are deleted. The two targets differ by at least $c/(3d)$ on one axis and polarization by positivity. Their generators differ by at most $2\sqrt B/R$ uniformly over twists and winding counters. For any fixed call count the [probability discrepancy](Boundary.md) tends to zero, contradicting success on both targets at error below $c/(6d)$. The hard alternatives exploit deletion closure. Giving the observer an exact total separately can invalidate that hypothesis.

## Even an exact census and total do not give a uniform budget

Take a common strictly positive scalar baseline on the three axes. Add one port $v=m e_1$ for a large multiple $m$ of the period. In one device take $A=\tau I_d/(dm^2)$, and in the other $A=\tau uu^\mathsf{T}/m^2$ with a unit polarization $u$. Both devices have the same $K$, the same $L$, and identical ordinary untwisted incidence. Choose fixed positive $\tau$ and baseline small enough to fit the cap. The generator difference is $O(1/m)$ at every setting, while one law is common and the other has split size $\tau(1-1/d)$. Thus there is no uniform call count for sufficiently fine target errors. Even uniform expected cost would imply a uniform finite test by truncating at a large constant multiple of that cost, which is impossible.

## What if the cap is removed?

Keep the exact active count and allow arbitrary finite dyadic boundary phases and matched launches. On a fixed world, any event of returning a correct estimate with probability greater than the permitted error has a subevent still exceeding that error at some finite time and finite maximum denominator $2^j$. This follows by taking an increasing union over finite cutoffs. Change one active lift by an arbitrarily large integer multiple of $N2^j e_1$ without making its displacement zero. Every accessed dyadic phase on those histories is unchanged, including the untwisted endpoints. The new law can differ by more than twice the tolerance. The event transfers exactly to an error.

For finite integer counters of other moduli use a common multiple of all addressable moduli on the retained histories. This exact alias argument concerns digital controls of the stated kind. It does not cover a device with an unbounded direct crossing meter or exact continuous random phase data. [Five digital menus](census.txt) show the alias explicitly. A known diverging weight bound on $t_a$ as a function of length can replace $B$ for some census procedures by bounding each length once a lower strength is known. This alone gives no uniform tail guarantee.

In all positive adaptive results, every realized experiment uses finitely many resources almost surely. The controller is allowed to extend the experiment. A single fixed memory, time or phase-resolution ceiling is a different physical assumption.
