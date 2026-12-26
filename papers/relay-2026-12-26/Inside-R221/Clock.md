# A clock that leaves the decision alone

**R221 · Finite construction for the transfer bound**

[Guide](README.md) · [Detector](Flag.md) · [Long storage](Hold.md)

We need a clock that barely visits a gate either too early or too late. A high probability of arriving on schedule only at one instant would give insufficient control over a physical reader that can push back.

## A finite spectrum

Fix a write deadline $T>0$, a final use time $`H_*\ge T`$, and a multiple $l\ge12$ of four. Use an elementary system with $`h=\lceil16\pi H_*/T\rceil`$ equally spaced energies

```math
 E_j=(j-(h-1)/2)/H_*,\quad j=0,\ldots,h-1 .
```

Initial weights are uniform in energy. For $`0<t\le H_*`$ the absolute return amplitude is

```math
 |a(t)|=\left|\frac{\sin(ht/(2H_*))}{h\sin(t/(2H_*))}\right|
 \le\min(1,T/(16t))
```

by $\sin x\ge2x/\pi$ on $[0,\pi/2]$. For $l$ copies take the sum of their Hamiltonians and the product of their launches. There are $l(h-1)+1$ distinct occupied energies, consecutive and separated by $`1/H_*`$. The norm is at most $C l/T$ with $C=8\pi+1$.

Restrict to the cyclic span of this product state. Orthogonalize its successive Hamiltonian powers from order zero, as in [Leakage](Leakage.md), to get a nearest-neighbour chain $J$. The span dimension is precisely the number of occupied energies by Vandermonde independence. The first site represents the initial state. The tensor product defines the spectrum and the proof. Only this single finite chain is needed for the actual clock.

## How often is the trigger visited?

Write $\chi(t)=e^{-itJ}|0\rangle$ with gate between $d-1$ and $d$, $d=l/2$. At early times a term of order below $d-1$ cannot reach those sites. Taylor's integral remainder for a unitary and $j!\ge(j/e)^j$ give

```math
 \|\Pi_{\ge d-1}\chi(t)\|\le\frac{(\|J\|t)^{d-1}}{(d-1)!}
 \le4^{-l/3}\quad(0\le t\le T/(12eC)).
```

Indeed $d-1\ge l/3$.

For late times the space of sites $0,\ldots,d$ is the span of powers through degree $d$ of the sum of copy Hamiltonians acting on the launch. Each monomial has changed at most $d$ factors. This space is contained in the span of configurations with at least $l-d$ copies in their initial vector, using initial versus orthogonal as the two alternatives on each copy. The independent product evolution before restricting therefore gives

```math
 \|\Pi_{\le d}\chi(t)\|^2
 \le \sum_{j=l-d}^l\binom lj |a(t)|^{2j}(1-|a(t)|^2)^{l-j}
 \le 2^l|a(t)|^l .
```

Taking square roots proves the late estimate $(T/(8t))^{l/2}$ used in [Flag](Flag.md). Its time integral from $T$ to $`H_*`$ is bounded by $`T\,8^{-l/2}/(l/2-1)`$, independent of the horizon. Inserting the controlled edge changes the physical evolution. The two estimates apply to the bare clock appearing in the comparison argument of equation (8).

All clock phases return up to a common phase at $`2\pi H_*`$. This is finite retention by design. The proof gives a sufficient size. [Hold](Hold.md) analyzes sharper memory tradeoffs for an incoming bit.
