# Two experiments for different levels of calibration

**R467 · [The competing laws](Minimum.md) · [Lean scope](README.md)**

Both experiments use the same instrument and one chosen axis. After a fresh reset prepare a unit polarization in the launch space. Apply the spatial plane-wave phase at the selected momentum $k$ along this axis, and apply the corresponding boundary phase $Nk$ as in [R466](../Draft-R466/Observation.md). Read whether any amplitude has moved to the edge sector after one step. All angles below are dyadic fractions of a turn. A periodic room with $N$ divisible by eight needs no extra boundary twist for these settings.

The null is any product of the form in [the setup](First.md) with total charge at most one along this axis, a fixed polarization, unitary evolution and zero launch-to-edge block at zero momentum. The chosen alternative is the incidence model with unit axis ports, so the edge probability is

```math
 p(k)=\sin^2\!\left(2\sin(k/2)\right).
```

Both classes admit a realization with the same whole acoustic law $Q(p)=|p|^2I$. The magnitude of the response on this axis at long wavelength in the chosen polarization is $q$.

## With an independent lower bound on q

Suppose $q\ge0.99$. The [degree-one inequality](Minimum.md) gives an edge probability at $k=\pi$ of at most $4(1-q)\le0.04$ in the null. Allow at most 0.01 additional absolute error in the hit probability of either model on each launch. With independent resets the worst-case false alarms and the guaranteed detection rate follow by coupling each trial to a uniform draw. The same coupling works if these probability bounds hold conditional on all past outcomes. A merely marginal error bound in a correlated run would be insufficient.

Choose **seven** launches at $\pi$ and reject the null for **three or more** hits. The false-alarm probability is below 0.38% and the detection probability for the specified alternative exceeds 99.68%. [Rational calculation](odds.py) · [Output](odds.txt)

The calculation lower-bounds $\sin 2$ by an alternating Taylor truncation with ten terms. It subtracts 0.01 from the resulting squared lower bound and uses 0.05 for the null. Among rules with a fixed sample size and one integer hit threshold using these conservative rates, this is the first size reaching both one-percent error goals. This comparison does not optimize over different phases or adaptive designs. The error in a separately estimated lower bound on $q$ must also be added.

## Without any prior reading of q

For this test return to ideal detector probabilities. Write $P(k)$ for the hit probability of the device under test and $\overline P(k)=(P(k)+P(-k))/2$. Under the null the edge amplitude is $a\sin k+b(\cos k-1)$ for two fixed vectors. Its even probability is

```math
 \overline P(k)=\|a\|^2\sin^2 k+\|b\|^2(\cos k-1)^2.
```

The sine terms cancel in the following difference,
$$
 \overline P(3\pi/4)-\overline P(\pi/4)
 =\tfrac{1}{\sqrt{2}}P(\pi).
$$
This relation is independent of both vectors. [Lean](Rigidity.lean) checks the parallelogram reduction, subtraction and probability inequality.

On every fresh launch draw a new independent uniform integer from 1 to 27. For either signed setting flip an independent fair coin for the sign.

| Draw | Launch | Score one if |
|---|---|---|
| 1 to 10 | $\pm\pi/4$ | Edge detected |
| 11 to 20 | $\pm3\pi/4$ | No edge detected |
| 21 to 27 | $\pi$ | Edge detected |

The pooled success probability is
$$
 \frac{10\overline P(\pi/4)+10(1-\overline P(3\pi/4))+7P(\pi)}{27}
 \le\frac{10}{27}
$$
because $7/10<1/\sqrt2$. Under the alternative it exceeds 0.4198. Indeed the three probabilities are $f(2-\sqrt2)$, $f(2+\sqrt2)$ and $f(4)$ with $f(x)=\sin^2\sqrt x$. The [rational calculation](contrast.py) encloses each series term by bounding $\sqrt2$ between consecutive multiples of $10^{-12}$, then uses the cosine series for $f$. For $0\le x\le4$ the alternating magnitudes decrease from the second term on, so the even and odd truncations used are valid bounds.

Choose **2,500** fresh launches. Reject the null at **988 or more** successes. Exact integer comparison of binomial tails gives a false-alarm bound below 0.56% and a detection probability above 99.4% for the stated alternative. [Output](contrast.txt)

Count scores rather than raw edge hits in this design. Use independent randomization each time. Fixed quotas, optional early stopping or a change of detector model require a new calculation. The two designs are alternatives. Combining them without a multiple-test adjustment changes the total error.

## Interpretation

A rejection challenges the combined dynamics, measurement and resource assumptions of the null. It does not identify a unique alternative. More charge, another form of microscopic evolution, or an instrumental discrepancy could also break the relation. An unknown black box does not certify its own charge limit by passing a finite set of tests.
