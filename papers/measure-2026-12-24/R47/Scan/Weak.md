# What assumption selects the square root?

[Linear geometry experiment](Linear.md) · [Numerical limits](recovered.txt) · [Lean algebra](../Reading.lean)

The local and global readings in this edition can be compared by a second route. It begins with a reproducible reference arm and one nonnegative dimensionless frequency $F(q)$ for each load $q$. Available loads add. The path difference in the two arms is a calibrated translation $u$ in the same log-volume coordinate, so the probability of a click in the initially dark output is
$$p_q(u)=\sin^2(u F(q)/2).$$
An unobservable phase of the whole state is insufficient. The model needs coherent control against an independent zero or a calibrated reference. A reference with unknown frequency changes the function being tested to a difference of frequencies. A load of zero here denotes a mathematical origin. The zero-energy solution need not be part of an expanding branch.

## The composition question

Make $m$ independent tests at shift $u/\sqrt m$. Retain the one bit indicating whether any click occurred. Compare one combined load $q+r$ per repetition with two independent instruments at loads $q$ and $r$. Consider the premise that the two no-click probabilities have the same limit for every pair of loads and a fixed nonzero $u$.

The combined limit is
$$
 \lim_{m\to\infty}(1-p_{q+r}(u/\sqrt m))^m
 =e^{-u^2 F(q+r)^2/4}.
$$
The separate limit is $\exp[-u^2(F(q)^2+F(r)^2)/4]$. These are equal exactly when $F(q+r)^2=F(q)^2+F(r)^2$. The calculation uses $m p_q(u/\sqrt m)\to u^2 F(q)^2/4$ and $\log(1-x)/x\to-1$. The scale $m^{-1/2}$ is forced for a nontrivial limit among powers $m^{-\gamma}$ with $\gamma>0$ and finite nonzero $F$. With integer loads, induction gives
$$ F(q)=F(1)\sqrt q. $$
On the full nonnegative real line, nonnegative additivity of $F^2$ implies monotonicity, so rational approximation gives the same result. The [Lean statement](../Reading.lean) named `productCriterion` covers the integer step. The statistical limit and the physical meaning are written assumptions and arguments.

The equality is **testable and additional**. Operational boundedness allows other outcomes. Independent tests require separate preparations. A common gravitational constraint over several bodies gives a single root, whereas independent translations of separate preparations compose probabilities. The difference between these settings is exactly what the proposed test asks about. It is not a theorem that nature must equate them.

For loads 2 and 3 with $u=1$ and $F(1)=1$, the square-root model gives both limits $e^{-5/4}\simeq0.286505$. A linear response instead gives $e^{-25/4}\simeq0.001930$ and $e^{-13/4}\simeq0.038774$. These numbers refer to repeated trials in the postulated instrument, with no data collected.

## An assumption that would be too strong

Demand equality of the single-test no-click probabilities for every sufficiently small shift. Matching the quadratic coefficient again forces square additivity. Write $x=F(q)^2,y=F(r)^2$. The expansion of $\cos^2(uF/2)$ is $1-u^2F^2/4+u^4 F^4/48+O(u^6)$. The combined fourth coefficient minus the separate one is
$$
 \frac{(x+y)^2-x^2-y^2-3xy}{48}=-\frac{xy}{48}.
$$
It is strictly negative if both frequencies are nonzero. The analogous difference for the real amplitude $\cos(uF)$ is $-xy/6$, checked in Lean. Full factorization would therefore rule out the candidate too. A large sample can detect departures at finite shift even under exact weak-limit agreement.

## What remains undecided

The test selects a scalar response to a known load. It does not select the contents of the load, the dimension of space, the particular homogeneous reduction, the expansion branch or the existence of the interferometer. In particular a distribution of frequencies changes the leading statistic to its second moment. An additive second moment alone no longer implies a single sharp line. [The frequency experiment](Linear.md) is a separate check of the sharp-line assumption. The assumption of negligible preparation noise must also survive the limit. A fixed false-click probability per repetition sends both no-click rates to zero regardless of the law.
