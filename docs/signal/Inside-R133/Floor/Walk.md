[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Floor/Walk.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Why does the reader force the same cost everywhere?

[One-record theorem](README.md) · [Lean proof from recurrence](../../../../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean) · [Checks](../../../../papers/signal-2026-12-25/Inside-R133/Floor/check.txt)

The random walk below is a proof device on the repetition index. It specifies no microscopic motion for the physical system.

## The return estimate

Let $w(s)=|\cos s|$, and write $p_k$ for the weights in equation (3) of the [main argument](README.md). Their characteristic function is $\phi(x)=\sum_k p_k e^{ikx}$. All sums here converge absolutely. A triangular array of width $m$ has Fourier polynomial

```math
\sum_{|k|<m}(m-|k|)e^{ikx}
=\left|\sum_{r=0}^{m-1}e^{irx}\right|^2
=\frac{1-\cos(mx)}{1-\cos x}.
```

Let $D(x)=\langle w(s)w(s+x)\rangle_s$. Split the integral over $[-\pi/2,\pi/2]$ at $\pi/2-x$ and integrate the product of cosines with the appropriate signs. For $0\le x\le\pi$,

$$
D(x)=\frac{(\pi/2-x)\cos x+\sin x}{\pi}.
$$

Using the squared Fourier coefficients of $w$ and $D(0)=1/2$ gives

$$
\phi(x)=\frac{1-2D(x)}{1-\cos x},
\qquad
1-\phi(x)=\frac{2}{\pi}\frac{\sin x-x\cos x}{1-\cos x}.
$$

Use the continuous value at zero. The numerator in the last ratio starts at zero and has derivative $x\sin x\ge0$. Since $\sin x\le x$, the ratio is at most $x$. Thus $\phi(x)\ge1-2x/\pi$ on $[0,\pi/2]$. The walk is symmetric and its even powers have nonnegative integrands. Fourier inversion gives

```math
P^{2n}(0,0)=\frac1\pi\int_0^\pi \phi(x)^{2n}\,dx
\ge\frac1\pi\int_0^{\pi/2}(1-2x/\pi)^{2n}\,dx
=\frac1{2(2n+1)}.
```

Here $P$ denotes averaging with $p_k$. The expected number $V_N(x,x)$ of visits to the starting point through times $0,\ldots,N-1$ is unbounded in $N$ by the harmonic series. This directly proves the recurrence property used in Lean. See [Cénac et al.](https://arxiv.org/abs/1712.02999) for related Fourier methods in a different, persistent-walk setting.

## Why a single drop is impossible

Suppose $G\ge0$, $P G\le G+e$ everywhere and $e\ge0$. At some site $x$ let $G_{x+u}\le G_x$, where $p_u>0$. Cap $G$ at $G_x$, writing $H_j=\min(G_j,G_x)$. Everywhere $P H\le H+e$ because averaging respects both upper bounds. At $x$ the cap gives the stronger inequality

$$
P H(x)\le H(x)-d,\qquad d=p_u(G_x-G_{x+u}).
$$

Consequently $P H+d\mathbf1_x\le H+e$. Iterate, drop the nonnegative terminal value, and obtain

```math
d\,V_N(x,x)\le G_x+Ne.
```

At zero error the visits diverge, so $d=0$. Both adjacent moves have positive weight. Apply the argument in both directions to conclude that $G$ is constant. For a uniform nonzero error this still gives a finite inequality for every $N$. It does not turn a finite sample of sites into a global bound on $e$.

## What has been checked

[Floor.lean](../../../../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean) treats the integer weights as an abstract recurrent walk with explicit positivity, normalization, summability and connectivity premises. It proves the cap bound, the iteration with slack, constancy and the quadratic conclusion. The final two inequalities check ancillary scalar steps. Fourier inversion, the measurement calculus and the proof of recurrence for these particular weights above are written mathematics.

For context on the distinction between energy changes of system and apparatus see [Mohammady and Romito](https://arxiv.org/abs/1809.09010). Their analysis supplies none of the sign assumptions here. No claim of priority is made.
