# What it costs to keep a record

**Daniel John Murray · Bounded Observer R438 · Antecedents and scope for review**

[Guide](README.md) · [Exact flag checks](flag.py) · [Output](flag.txt)

Count the first red tick among the $N$ ticks. The cost depends on what the observer must be able to verify during that interval.

## Exact retention

When the launch isometry $J$ fills the entire quiet space $Q=I-R$, write $M=J^\dagger UJ$ and $B=RUJ$. Then $B^\dagger B=I-M^\dagger M$. Keeping the first red amplitude inside $R$ through tick $N$ implies $J^\dagger U^jJ=M^j$ for $1\le j\le N$. This is exactly the unitary $N$-dilation problem. [Levy and Shalit, Theorem 1.3 and Corollary 2.2](https://arxiv.org/pdf/1012.4514#page=4) give the minimum total dimension $`h+N\mathrm{rank}\, B`$. The [orthogonal packet argument](Flag.lean) also bounds the red dimension directly when the launch occupies only part of the quiet space.

## Repeated projective checks

The trace budget has a direct precedent. [Bourgain, Grünbaum, Velázquez and Wilkening, Theorem 3.2](https://arxiv.org/pdf/1302.7286#page=16) give the mean monitored return time to $Q$, averaged over its unit sphere, as $\dim\mathcal K/\dim Q$, where $\mathcal K$ is the cyclic span of $Q$ under $U$. Summing the return-time tails and removing the initial term gives

```math
\sum_{j\ge1}\|(RU)^jQ\|_{\rm HS}^2
=\dim\mathcal K-\dim Q\le\dim R .
```

Here the norm uses ordinary trace. Restricting to launches in $J$ and keeping the first $N$ terms gives the budget for the finite retention bound. The error allowance concerns the probability of passing **all** later checks conditional on first red. Separate per-tick guarantees are weaker.

## A single later inspection

[Ambainis and Nahimovs, Theorem 2 and §3.2](https://arxiv.org/pdf/0805.1686#page=3) already use random rotations and a single final test to suppress return at every nonzero residue modulo a prime $p$ using $O(\log p)$ states at fixed error. Pairing opposite eigenvalues here also enforces exact first red. [Kotowski and Oszmaniec, Theorems 1 and 3](https://arxiv.org/pdf/2601.10409#page=2) bound continuous-time recurrence after departure and show exponentially long recurrence times for random diagonal Hamiltonians. The discrete flag asks for small overlap at each allowed tick, a stronger condition than avoiding near-complete return.

The logarithmic recurrence argument counts total dimension, equivalent up to one level to red dimension when the quiet space is a line. It supplies no guarantee for an observer who measures the same system repeatedly.
