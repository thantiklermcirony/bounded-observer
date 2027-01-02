# Why adding length can fail, and adding width can work

**R558 · A finite-window result proved by comparison with an open system**

The [112-level receiver](Receiver.md) works in a particular window. Would a longer path eventually take the entire signal away from the active states? Even an endless path at each port can leave a trapped component. Here is a criterion and a repair. Only the elimination of invisible active modes is formalized in Lean.

Fix a finite active triangle $x,y\ge1$, $x+y\le C$ with the transfers and toggles of [the instrument](Receiver.md), zero potential and $0.45\le m\le0.55$. Let $H$ be its active matrix and $P$ the projection onto the whole $y=1$ face. The bare graph suffices for readiness by [transport](Source.md).

## No active eigenvector avoids the face

Extend a putative eigenvector by zero off the triangle. Suppose its values on $y=1$ all vanish. Write its transfer weight as $a\ne0$. The equation at $(i+1,1)$ gives

$$
a f(i,2)+m f(i+1,2)=0 .
$$

Start at $i=C-2$ and work downwards. The second row vanishes. Once all rows through $y\ge2$ vanish, the equation at $(i+1,y)$ leaves just $a f(i,y+1)=0$. This eliminates every row. An arbitrary real diagonal changes nothing. [Theorems second and no_dark](Meter.lean) apply to real components. For a real symmetric matrix take real and imaginary parts of the eigenvector separately.

## Why a single lane falls short

Attach a separate semi-infinite path to each face site, using hopping $b$ on each path and coupling $\lambda$ at its entrance. The endpoint resolvent $g$ of a free path satisfies $g=1/(z-b^2g)$ by removing its first site. Take the root behaving as $1/z$. Restricting the full resolvent to the active triangle gives

$$
g_b(z)=\frac{z-\sqrt{z^2-4b^2}}{2b^2},\qquad
G(z)=(zI-H-\lambda^2 g_b(z)P)^{-1}.
$$

For $b=\lambda=2$ at the upper edge $E=4$ we have $\lambda^2g_b(4)=2$. At cap 48 set $v(x,y)=(7/10)^{y-1}$. [Rational arithmetic](controls.py) gives

$$
\langle v,(H+2P-4I)v\rangle>10.926
$$

at $m=0.45$ and the expression increases with $m$. The [printed value](controls.txt) is rounded down after multiplying by 1,000. The test sums the transfer and toggle contributions in both directions. This is an unnormalized quadratic form.

Thus the largest eigenvalue of $H+4g_2(E)P$ exceeds $E$ at 4 and lies below it for sufficiently large $E$. By continuity there is an equality at some $E>4$. The active graph is connected at positive $m$ since transfers traverse each size and toggles connect successive sizes. Its positive top eigenvector extends along each path with ratio $2g_2(E)$ of magnitude less than one. This square-summable eigenstate overlaps every active basis site.

For each such starting site the survival amplitude has a spectral atom. Its squared modulus has strictly positive long-time mean, as follows by integrating the two-frequency phase against the product spectral measure and using dominated convergence. Active probability dominates that return probability. Thus universal decay to zero fails in this open comparison system, despite access to the face. This conclusion does not exclude an excellent finite observation window.

## A two-lane sufficient condition

Give each receiver level two sites. Connect the face site to both first sites, then use all four edges between consecutive levels, every link of weight 2. On the symmetric combination at each level the effective entrance coupling is $2\sqrt2$ and the effective path hopping is 4. Antisymmetric combinations are decoupled and unoccupied from the active starts. They remain eigenstates of the full system.

At real $|E|\ge8$ including both edges,

```math
\|H+8g_4(E)P\|\le5.1+8/4=7.1<8 .
```

Inside the band the upper boundary value of $g_4$ has strictly negative imaginary part. Taking the imaginary part of the quadratic form of any supposed kernel vector forces its contact projection to vanish. It would then be an invisible active eigenvector, already ruled out. Hence the inverse for $G(E+i0)$ exists throughout the real line, including the edges, and is continuous jointly with $m$.

By Stieltjes inversion the projected spectral measure has continuous density $`-\mathrm{Im}\,G(E+i0)/\pi`$ supported on $[-8,8]$. Indeed the boundary values converge uniformly on compact real intervals by continuity of the square root and invertibility there, so the Poisson integrals converge against every compactly supported continuous test function. The density family is compact in $L^1$ as $m$ varies over the closed interval. The Riemann–Lebesgue lemma, a finite net in that family and finite active dimension now give decay to zero of the entire active-to-active propagator in operator norm, uniformly in $m$ for fixed $C$.

**Finite consequence.** For any positive error tolerance $\epsilon$ and any finite window length $T$, there exist a starting time $t_0$ and a finite path depth $n$ giving readiness at least $1-\epsilon$ for all active starts, all allowed $m$ and each single terminal read in $[t_0,t_0+T]$. Choose $t_0$ so the open active norm is below $\sqrt\epsilon/2$. The two Hamiltonians, with paths truncated or infinite, have absolute row sums at most 8. From the active space their powers agree through degree $n$ under zero extension. The norm difference on these inputs is at most

$$
2\frac{[8(t_0+T)]^{n+1}}{(n+1)!}
$$

by the unitary Taylor remainder. Choose $n$ to make this below $\sqrt\epsilon/2$. For basis starts the correct residue at the receiver follows as before.

This proof costs extra sites and greater total coupling per level. It supplies no competitive numerical depth, uniform time over unbounded caps, irreversible memory, or lower bound on the number of lanes for other weights. It uses an infinite system to prove a statement with finite resources. A finite unitary system can still recur. That distinction also matters for the parallel research note *Comes back, or opens*.

Scattering and bound states on graphs with tails have an established literature. See [Varbanov and Brun](https://arxiv.org/abs/0906.2825) and [Childs and Gosset](https://arxiv.org/abs/1203.6557). The calculation above specifies the graph, unequal effective couplings, finite receiver comparison and the parameter interval covered here.

[Back to the guide](README.md)
