# The price of one readable bit

**Daniel John Murray · R422 working result · 30 December 2026 · Outside the R421 release preview**

[Local obstruction](Local.md) · [Underlying clock](../Draft-R421/Record.md) · [Replay](local.py) · [Numerical output](local.txt)

One unknown switch controls a single link. One nearby bit is available to the visitor. How long must an autonomous machine run before that bit can be trusted to a given accuracy? The answer depends on how long it must stay available.

## Two matched orders of growth

Use two signals $d=0,1$, a common launch, a fixed binary effect and unitary evolution with a time-independent generator. The target probability is $d$ throughout a prescribed read window. Assume that for each signal the occupied invariant subspace has Hamiltonian norm at most $J>0$ after subtracting a scalar. Energy units have $\hbar=1$. This bandwidth restriction is stronger than [the general local strength condition](Local.md).

Write $L=\log(1/\epsilon)$. As $\epsilon\downarrow0$ at fixed $J$:

| Required window | Order of minimum time |
|---|---|
| $[3T/4,T]$ | $JT=\Theta(L)$ |
| $[T-w/2,T+w/2]$, fixed $w>0$ | $JT=\Theta(L/\log L)$ |

The two orders already hold in a subclass with at most three sites per term, site strength sum at most $J$, a single controlled link, one excitation in the chain and one output qubit. The lower bounds allow any finite device under the bandwidth restriction. Constants are not optimized. Probabilities are for a single visitor arriving anywhere in the window. A guarantee over arbitrarily many inspections is separate.

## Upper bounds

For odd $n$ take $n+1$ two-state sites, indexed 0 through $n$, with one excitation initially at 0. Add one flag qubit initially zero. Let $T=\pi(n+1)/(2J)$. The hopping term between $j-1$ and $j$ has strength

$$
 a_j=\frac{\pi}{2T}\sqrt{j(n+1-j)},\quad j=1,\ldots,n .
$$

It exchanges 10 and 01 with that matrix element and vanishes on 00 and 11. At the middle link $j=(n+1)/2$ multiply the exchange by $d X_{\rm flag}$. Only this link senses the signal. Read the flag in the computational basis. Each term has norm at most $J/2$, and each site meets at most two terms. On the one-excitation sector with flag, absolute row sums are at most $J$, proving the spectral bound. These facts allow the same $J$ in both directions of the comparison.

When $d=0$ the middle link is missing, and the flag always reads zero. When $d=1$ the flag is one exactly on the right half of the chain. Conjugating by a flip on that half recovers the ordinary transfer chain. In the symmetric subspace of $n$ spins this is a sum of flips at strength $\pi/(2T)$. The position distribution is binomial with parameter $p=\sin^2(\pi t/(2T))$. At $T$ transfer is complete. For $p\ge1/2$ the probability of a wrong flag is bounded by

```math
 \Pr\{\mathrm{Bin}(n,p)\le(n-1)/2\}
 \le (2\sqrt{p(1-p)})^n=|\sin(\pi t/T)|^n.
```

Each term before the middle is at most its binomial coefficient times $(p(1-p))^{n/2}$. In the fractional window the bound is $2^{-n/2}$. In the fixed window for $T\ge w$, it is at most $(\pi w/(2T))^n=(Jw/(n+1))^n$. Taking the next odd $n$ above a sufficiently large multiple of $L$ or $L/\log L$, respectively, proves the upper bounds. Engineering precision and initialization of the chain are supplied. It is a reversible flag which can later return to zero.

## Lower bounds

Write the window as $[a,b]$. At least one signal has error at launch of magnitude at least $1/2$. On its invariant subspace compress the effect and use the centered Hamiltonian. For $q(t)=p_d(t)-d$, repeated commutation gives $|q^{(n)}|\le(2J)^n$ for $n\ge1$. This time the bound holds without the factorial in [Local](Local.md).

Interpolate at $n\ge2$ Chebyshev extrema in the window, evaluating at time zero. Set $z=(a+b)/(b-a)>1$. Alternation of Lagrange weights gives absolute sum $T_{n-1}(z)\le (2z)^{n-1}$, where $T_m$ denotes the Chebyshev polynomial. The interpolation remainder and $n!\ge(n/e)^n$ give

$$
 \tfrac12 \le (2z)^{n-1}\epsilon+(2eJb/n)^n .
$$

Take $n=\max(2,\lceil4eJb\rceil)$. Then $\epsilon\ge(2z)^{-(n-1)}/4$. In the first convention $z=7$, hence $L\le\log4+O(1+JT)$. In the second $z=2T/w$, so $L\le\log4+O((1+JT)\log(4T/w))$ at fixed $Jw$. Either $JT\ge L$ or one may replace the logarithm by $O(\log L)$, proving the claimed lower orders. The case $a=0$ has error at least one half directly.

## What the comparison isolates

The observer's deadline, the time allowed for reading and the occupied energy range are different physical resources. A timing tolerance fixed in seconds becomes a smaller fraction of a longer run. This allows the second construction to use the especially flat top near complete transfer. The same switch, chain and bit realize both cases.

The restricted bandwidth matters. Extensive Hamiltonians can have a growing global spectrum even with bounded local couplings. The uniform floor in Local applies at a fixed deadline there as well, but the sharp time scaling for that larger class is open. This analysis assumes quantum dynamics and a prepared excitation. It neither derives their origin nor establishes their physical implementation.
