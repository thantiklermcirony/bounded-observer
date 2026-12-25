[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R132/Record/Finite.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# How far must a bounded reader look?

[Record theorem](README.md) · [Exact checks](../../../../papers/signal-2026-12-25/Inside-R132/Record/check.py) · [Examples](../../../../papers/signal-2026-12-25/Inside-R132/Record/check.txt)

Suppose the true mean charge $F_j$ stays inside an interval of known width $B>0$ from $-2N$ to $2N$, with $N\ge2$. Define $G_j=(F_{j+1}+F_{j-1})/2-F_j$ and $R_j=(G_{j+1}+G_{j-1})/2-G_j$. If the second copy adds at most $\epsilon$ more than the first at each $|j|\le 2N-2$, with $\epsilon\ge0$, put

$$
D=\frac{B}{N^2}+\frac{\epsilon(N^2-1)}6,\qquad
c_N=\frac{4N^2-1}{2N^2+1}.
$$

Then

$$
-D\le G_0\le c_N D.
$$

Consequently whenever the right side below is positive, some tested launch has

```math
R_j\ \ge\ \frac{6}{N^2-1}
\left(\max\{G_0/c_N,-G_0\}-\frac{B}{N^2}\right).
```

The test is local. It makes no assumption outside the stated interval. An observed $G_0$ with per-mean absolute error $\eta$ has uncertainty at most $2\eta$. Use the least favourable endpoint or zero when applying the bound. Include range uncertainty in $B$. Observing a positive $R_j$ directly requires clearing a separate $4\eta$ error allowance, simultaneous over the search if relying on statistical bounds.

A [sharp version with a compensating supply](Supply.md) reduces the required radius for exact data. This version is useful when quoting a simple tolerance for a chosen search width.

## Proof

The corrected sequence $G_k-\epsilon k^2$ is concave. For any $|j|\le N$ it gives $G_{j+k}+G_{j-k}\le2G_j+2\epsilon k^2$ up to $k=N-1$. Sum with triangular weights $T_k=N-|k|$ over $`|k|<N`$. The second-difference identity yields

$$
-B\le A_N(j)=\tfrac12(F_{j+N}+F_{j-N})-F_j
=\sum T_kG_{j+k}\le N^2G_j+\epsilon N^2(N^2-1)/6.
$$

Thus $G_j\ge-D$ throughout that central interval. Apply concavity of the same corrected sequence between zero and each endpoint. For $0\le k\le N$,

$$
G_{\pm k}\ge(1-k/N)G_0-(k/N)D-\epsilon k(N-k).
$$

The triangular sum at zero is at most $B$. Inserting these lower bounds gives

$$
B\ge \frac{2N^2+1}{3}G_0-\frac{N^2-1}{3}D-\epsilon N^2(N^2-1)/6.
$$

Here $\sum T_k^2/N=(2N^2+1)/3$ and $\sum |k|T_k^2=N^2(N^2-1)/6$. Rearrangement proves the claim. Take $\epsilon$ equal to the larger of zero and the maximum true $R_j$ to obtain the witness inequality.

## Scale and limits

With unit span and $G_0=0.1$, take $N=6$. One of 21 centres from $-10$ through 10 must have $R_j\ge 0.00398$ (rounded down). The full table needs 25 means. For a small initial response $g>0$, taking $N$ near $2\sqrt{B/g}$ forces an excess of order $g^2/B$.

This order cannot generally be increased. On an even ring with $M\ge4$ sites, $F_j=B(1-\cos(2\pi j/M))/2$ gives $g=B\sin^2(\pi/M)$ and maximum $R_j=2g^2/B$. A shift on the site basis and diagonal energy realize the sequence. The exact optimal constant is open here.

The width must describe actual expectations or a stated finite model. An apparent bound due to saturation of an uncalibrated instrument can make the instrument itself violate the law.
