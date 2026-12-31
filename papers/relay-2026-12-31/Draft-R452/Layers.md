# Counting the memory of a source with no intermediate operations

**Daniel John Murray · Bounded Observer R452 · 30 December 2026 · Written proof for review**

[Main](Main.md) · [Finite construction on the source side](Stack.md) · [Numerical check](layers.py) · [Results](layers.txt)

A fixed detector can force a lower bound on the dimension of an unknown source. The sign of the port determines which neighboring layers of memory can interact. The detector is allowed to be large. Here we are pricing the source which has to work for **every** detector of bounded spectral width.

## 1 · Alternating layers

Fix integers $q\ge2$ and $J\ge1$. Use the memory
$$
 \mathcal L=\bigoplus_{n=0}^J(\mathbb C^{q-1})^{\otimes n}
$$
with ready vector the unique empty word. Use the sign basis in which $Z$ interchanges $+$ and $-$. The single fixed laboratory Hamiltonian is block diagonal in this sign.

In the minus block couple layers $0,1$ then $2,3$ and so on, as an orthogonal direct sum. In the plus block use $1,2$ then $3,4$ and so on. Unpaired layers have zero Hamiltonian. For each paired parent and child layer, each word in the parent and its $q-1$ extensions form a $q$-dimensional block. Give it energies $2\pi j$ for $`0\le j<q`$ in the discrete Fourier basis. Thus the total width is $2\pi(q-1)$ regardless of $J$. The experiment starts in plus and empty. All choices of block and word order are part of the allowed laboratory design.

In one active block let $u$ denote the parent, $U(s)$ its evolution and $w(s)$ the child part of $U(s)u$, expressed in the new letter basis. The return amplitude is $r(s)=q^{-1}\sum_{j=0}^{q-1}e^{-2\pi i j s}$. Fourier orthogonality gives

```math
 \int_0^1 |r(s)|^2\,ds=\frac1q,\quad
 \int_0^1 |w(s)\rangle\langle w(s)|\,ds=\frac{I_{q-1}}q,\quad
 \|w(s)\|^2=1-|r(s)|^2.
```

## 2 · The top reachable layer

For exactly $n$ Poisson flips, $1\le n\le J$, let $s_1,\ldots,s_n$ be the lengths of the successive intervals **after** those flips, including the final interval. The initial idle time is $1-\sum_i s_i$. The unconditional density of this count and these lengths is $e^{-\lambda}\lambda^n$ on the unit simplex. Layer $n$ can only be reached by advancing at every step. Its component is exactly $w(s_1)\otimes\cdots\otimes w(s_n)$ with a fixed final sign. No component missing one advance can catch up. The integrated density $\sigma_n$ on that layer therefore satisfies

```math
 0\le \sigma_n\le e^{-\lambda}(\lambda/q)^n I,\qquad
 \mathrm{tr}\,\sigma_n\ge \Pr(N=n)(1-n^2/q).
```

The first inequality enlarges the simplex to the cube for a positive integrand. For the second, the conditional density of each length is $n(1-s)^{n-1}\le n$. Bound the loss of the product of the $n$ success probabilities by the sum of their losses and apply the return integral. These estimates concern a block of the state. They need no assumption that coherences between layers are absent.

## 3 · One final binary question

Let an independent finite source have dimension $m$ and initial rank $r$. The laboratory starts pure. Under any closed joint unitary, its reduced density has rank at most $mr$ by expanding the initial mixture and tracing out the private system. For each $n=k,\ldots,J$, $1\le k\le J$, project the support of that reduced density into layer $n$ with the prescribed sign. Inside this layer take the orthogonal complement of the projected support. The sum of these mutually orthogonal complement projections is one allowed final effect. It never fires for this source. It can depend on the simulator being challenged, as appropriate for a worst-case test. It is not a universal test for an unknown black box.

On the reference, keep only the nonnegative contributions of count $n$ to its corresponding layer. This gives the finite inequality
$$
 \boxed{\epsilon\ \ge\
 \Pr(k\le N\le J)-\frac{\lambda+\lambda^2}{q}
 -mr e^{-\lambda}\sum_{n=k}^J(\lambda/q)^n .} \tag{1}
$$
Here $\epsilon$ bounds every binary probability error at time one and $N$ is Poisson of mean $\lambda$. We used $\mathbb E N^2=\lambda+\lambda^2$. Every $J$ uses only the same width. If one source covers all finite laboratories and $q>\lambda$, take the supremum as $J$ tends to infinity in (1). This step can also be avoided by choosing one sufficiently large finite $J$.

```math
 mr\ \ge\ e^\lambda(1-\lambda/q)(q/\lambda)^k
 \left[T_{k-1}-\epsilon-\frac{\lambda+\lambda^2}{q}\right]_+ .
```

At $q=1+\lfloor W/(2\pi)\rfloor$ and $`\epsilon<T_{k-1}`$ the right side is of order $W^k$. Counting a purification or requiring a pure launch sets $r=1$ for that enlarged private dimension. With a mixed launch whose preparation is free the bound is on $mr$ alone. For a fixed small laboratory or a restricted final observable this lower bound need not apply.

The earlier [R448 argument](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30b/Draft-R448/Main.md) used a supplied control sequence. Here the detector writes while it evolves. A final measurement at unit time, the full memory capacity, the interaction graph and the high spectral resolution of the detector are still supplied. The integer frequencies describe the chosen apparatus. They imply no spatial geometry of the surrounding world.
