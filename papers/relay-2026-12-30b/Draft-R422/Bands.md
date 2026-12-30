# When does extra timing precision stop helping?

**Daniel John Murray · R422 working result · 30 December 2026 · Outside the R421 release preview**

[Exact switch](Chain.md) · [General local limit](Local.md) · [Checks](bands.py) · [Output](bands.txt)

A bit is called zero if its setting is within $\delta$ of 0 and one if within $\delta$ of 1. No decision is requested in the gap. The reader may arrive anywhere in $[T(1-u),T(1+u)]$. How long must a device run if neither the setting nor the arrival is exact?

## A common bound for two tolerances

Use a finite Hamiltonian $H_d=A+dB$, one fixed initial state and one fixed binary effect. On a common invariant space containing the launch support, require $`\|B\|\le J`$ and the norms of $H_0,H_1$ after scalar centering at most $J$. A common scalar slope in $B$ may also be removed without affecting the result. Let $`\epsilon_*`$ be the infimum over such devices of the worst probability of a wrong answer on both signal bands and the whole read window. Write

```math
 r=\max(u,\delta),\qquad 0<r\le1/8 .
```

For $JT\ge6\pi$, with absolute positive constants,

```math
 \boxed{\log(1/\epsilon_*)=\Theta\big(JT\log(1/r)\big).}
```

A fixed nonzero signal tolerance removes the extra asymptotic accuracy available from a window of fixed duration at later and later times. For exact settings and zero window width the formula is inapplicable. A perfectly timed finite swap can already be exact.

## Lower bound on error

If $r=u$, the [time interpolation argument](Chain.md) has $z=1/u$ and $b=T(1+u)$. Use degree $n-1$ with $n=\max(2,\lceil 4eJT(1+u)\rceil)$. It yields

$$
 \epsilon\ge\frac14(r/2)^{n-1}.
$$

If $r=\delta$, inspect at time $T$. As a function of $d$, the probability $p(d)$ satisfies $|p^{(n)}(d)|\le(2JT)^n$. To see this, perturb the generator by $hB$ and pass to the interaction picture at $d$. The $`n`$th coefficient of the density matrix expansion in $h$ is a time-ordered integral of nested commutators with unitary conjugates of $B$. Its trace norm is bounded by $(2J)^n T^n/n!$. Taking the expectation of the effect and multiplying by $n!$ proves the estimate. This bound does not depend on the strength of the drift $A$.

Interpolate $p$ at the $n$ Chebyshev extrema of $[-\delta,\delta]$ and evaluate at 1. At the nodes $p\le\epsilon$ and $p(1)\ge1-\epsilon$. Exactly as for time, taking $n=\max(2,\lceil4eJT(1+\delta)\rceil)$ gives

$$
 1-\epsilon\le(2/\delta)^{n-1}\epsilon+1/4.
$$

Hence the same lower bound $\epsilon\ge(r/2)^{n-1}/4$ holds. In this case the bound holds even with arbitrarily large drift bandwidth as long as the signal operator remains bounded. In either case $\log(1/\epsilon)$ is at most a constant times $JT\log(1/r)$.

## Construction

Use the same chain and flag as in Chain with the following change. The **whole hopping generator** is multiplied by $d$, with the central exchange always carrying the flag flip. This is an extended signal coupling. We have not proved this rate for uncertainty concentrated on just one link. Keep the peak time $T$ and set $n$ to the largest odd integer with $n+1\le JT/\pi$. Thus $n\ge JT/(2\pi)$ and the unscaled row sums in the common one-excitation space are at most $J/2$. Local strengths also stay below $J$ on both bands. The signal norm on the full many-excitation space is not used.

The spin probability is now $p=\sin^2(\pi dt/(2T))$. In the lower band $|dt/T|\le\delta(1+u)$. In the upper band $|dt/T-1|\le\delta+u+\delta u$. Both deviations are at most $(2+r)r<1/2$. For the lower band use the upper binomial tail and for the upper band the lower tail. Both are bounded by

$$
 \epsilon\le [\pi(2+r)r]^n\le[(17\pi/8)r]^n .
$$

Since $17\pi/8<8$, the logarithm of the reciprocal of this bound is at least $n[1-\log(17\pi/8)/\log 8]\log(1/r)$. This proves the matching order.

## Consequence for the two clocks in a comparison

Let the read window have fixed total duration $w$. Its relative half-width is $u=w/(2T)$. For every fixed $\delta>0$ within the stated range, increasing $T$ beyond $w/(2\delta)$ places the setting uncertainty above the relative timing uncertainty. The bound then scales linearly in $JT$ at fixed $\delta$. With an exact setting it scales as $JT\log(2T/w)$. The equality of the two tolerances locates a change in the order estimate, not an experimentally established sharp transition or an exact optimizer.

This is a conditional resource law for one task. A different dependence on the signal, variable Hamiltonians, controls correlated with the signal, abstention, mass outside the promised bands or a time-dependent decision rule require a new analysis.
