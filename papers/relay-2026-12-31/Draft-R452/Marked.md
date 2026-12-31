# When the source must answer too

**Daniel John Murray · Bounded Observer R452 · 30 December 2026 · Written proof for review**

[Main](Main.md) · [Layer construction](Layers.md) · [Source readout](Stack.md) · [Checks](meaning.py) · [Numbers](meaning.txt)

A mixed source can start with randomness for free under some counting conventions. If it has to tell the laboratory which history it produced, even free initial mixing cannot beat the pure-source dimension exponent. The extra requirement is a common readable record of times and count.

## Operational requirement

Use the [layer detector](Layers.md) at time 1. The reference history $\xi$ includes the count $N$ and ordered Poisson times with law $\nu$. A particular device of private dimension $m$ produces a joint laboratory and source state $\rho$. It promises **one fixed normalized source-only measurement** $M(d\xi)$ reporting that history, used for all questions in this test. A question can postselect any measurable subset of reported histories and apply a laboratory effect depending on the reported history. Equivalently it is a single joint effect formed by integrating product effects. The induced probability of each question must differ from the ideal by at most $\epsilon$. Independent randomization in the source readout is allowed. The measurement must get its information from that source alone. Reading the laboratory first to fabricate the source label is excluded.

For fixed $`T_k<\epsilon<T_{k-1}`$ and $k\ge1$, the minimum private dimension, allowing arbitrary mixed starts and arbitrary closed generators with no speed restriction, is of order $W^k$ as the laboratory width $W$ grows. The lower bound actually allows any joint output state with that private dimension. This is a stricter observational contract than testing the laboratory marginal alone.

## A question keyed to the source report

With the notation of Layers, let $w_\xi$ be the full vector in the top reachable layer for that history, including the sign and its norm. Put $w_\xi=0$ outside $k\le N\le J$. Use the laboratory effect $E_\xi=|w_\xi\rangle\langle w_\xi|$. This is an effect because $`\|w_\xi\|\le1`$. Under the ideal law its acceptance measure is $`b(d\xi)=\|w_\xi\|^4\nu(d\xi)`$. The component is an orthogonal projection of the actual reference state. The loss bound in Layers and $x^2\ge 1-2(1-x)$ on $[0,1]$ give
$$
 b(\text{all})\ge \Pr(k\le N\le J)-2(\lambda+\lambda^2)/q .
$$
Also, for $q>\lambda$,

```math
 \int E_\xi\,d\nu=\bigoplus_{n=k}^J\sigma_n\le \beta I,\qquad
 \beta=e^{-\lambda}(\lambda/q)^k .
```

## An overlap bound

Write $\rho_L$ for the laboratory marginal. The measure $`\tau(d\xi)=\mathrm{tr}\,M(d\xi)`$ has total mass $m$. Take the matrix density $D_\xi=dM/d\tau$ entrywise. It is positive with trace one almost everywhere under $\tau$, so $D_\xi\le I$. The actual accepted measure therefore satisfies

```math
 a(d\xi)=\mathrm{tr}[(E_\xi\otimes D_\xi)\rho]\,\tau(d\xi)
 \ \le\ f(\xi)\tau(d\xi),\qquad
 f(\xi)=\mathrm{tr}(E_\xi\rho_L).
```

Take densities with respect to $\nu+\tau$, denoting them by primes. Since $b'\le\nu'$, Cauchy-Schwarz gives

```math
 \int\min(a',b')\,d(\nu+\tau)
 \le\int\sqrt{f\,\nu'\tau'}\,d(\nu+\tau)
 \le\sqrt{m\int f\,d\nu}\le\sqrt{m\beta}.
```

The common measurement allows asking specifically about the set where $b'>a'$. Thus the difference between $b(\text{all})$ and this overlap cannot exceed $\epsilon$. Squaring the positive part and taking the supremum over finite $J$ gives

```math
 \boxed{m\ \ge\ e^\lambda(q/\lambda)^k
 \left[T_{k-1}-\epsilon-2(\lambda+\lambda^2)/q\right]_+^2 .}
```

For $q=1+\lfloor W/(2\pi)\rfloor$ this has the claimed exponent. The [finite source](Stack.md) attains the matching order using one fixed position and count measurement. To use an ordinary chronological history alphabet, map any malformed report to a fixed legal history, identically for every question. The ideal histories are unchanged. Postprocessing cannot increase the supremum error.

The proof permits arbitrary time precision of the joint question, including selection of a finely varying effect. Restricting reports to one fixed coarse bin is a weaker task. An empty versus occupied indicator alone does not certify this dimension law.
