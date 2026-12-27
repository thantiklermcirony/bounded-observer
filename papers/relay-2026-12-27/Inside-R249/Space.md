# What do the empty positions cost?

**R249 · Resource bounds for the layered receiver**

[Guide](README.md) · [Original construction](Apparatus.md) · [Finite test](Finite.md) · [Calculation](capacity.py) · [Results](capacity.txt)

The original unwrapped layout uses 232,337,573 carrier positions to deliver one qubit. Could nearly all those positions be removed? That depends on which missed signals the machine must keep physically distinct.

We give an upper and lower bound in a specified class. Count orthogonal spatial modes per fixed internal label, summed across the separate clock layers. In the literal layout these are possible positions of one carrier. The count measures hardware space. It is neither mean occupancy nor heat nor the Hilbert dimension of a general many-body world.

## 1 · What is held fixed

During each forward flight step the fast input occupies a finite set of $w_j$ transverse indices on the integer line. On the fast output set retain the restriction of the half-sum of identity and a unit shift, allowing link phases. No wraparound. The step is an isometry on **every** incoming mode. Everything outside the fast output is assigned to the slow sector. Previously slow modes remain in that sector under every forward step, through the terminal layer. They can mix with one another there. The clock Hamiltonian still permits backward hops applying the adjoints. The record accepts only a fast output.

A world with recombination of fast and slow outputs, source-dependent compression, multiple excitations, nonorthogonal time registers or an external absorber need not satisfy this model. In particular, nothing in finite quantum theory requires all these premises. A device only imitating the final binary probability could be much smaller.

## 2 · Exact answer for a constant width cap

If both ends of every flight step have at most $W$ fast indices, the optimal fast probability over $n$ steps is

```math
 p_{\rm fast}=\cos^{2n}\!\left(\frac{\pi}{2W+1}\right).
```

To see the upper bound put the fast input and output indices on opposite sides of the bipartite graph of nonzero entries. The infinite parent graph is an alternating line. A finite restriction is a disjoint union of paths, each with at most $2W$ vertices. Phase factors can be removed on each path. The Hermitian block matrix with the fast map $K$ and $K^\dagger$ off diagonal has norm $`\|K\|`$. On a path of $m$ vertices the eigenvectors are sine waves with Dirichlet endpoints, giving eigenvalues $\cos(\ell\pi/(m+1))$, $1\le\ell\le m$. Therefore $`\|K\|\le\cos(\pi/(2W+1))`$. Multiply these bounds.

For attainment take the same contiguous interval and alternate $K=(I+S_W)/2$ with $K^\dagger$, where $S_W$ is the clipped one-step shift. The input is the top right singular vector of $K$. It maps to the top left singular vector and back, acquiring the largest singular value each time. The final collecting vector matches the appropriate singular vector. This construction changes the boundary conditions of the original open flight. The [unwrapped deadline](Deadline.md) uses the original flight kernel.

**Local completion.** The matrix $I-K^\dagger K$ is positive definite and tridiagonal, so its upper Cholesky factor $B$ is bidiagonal. Thus $K^\dagger K+B^\dagger B=I$. Send the $W$ components of $Bf$ to new slow positions and march the earlier slow ones onward as before. The same construction works with $K^\dagger$ in place of $K$. The entries occupy the same transverse range as the splitters. The clipped guide has exactly $W$ new slow positions per flight step. Both routes and the clock remain local.

## 3 · Why allowing variable widths still costs space

At flight step $j=0,\ldots,n-1$ even the map with **all** outgoing fast positions available satisfies

```math
 \|K_j\|\le \cos\frac{\pi}{2(w_j+1)}<1 .
```

Indeed its squared norm is the largest eigenvalue of the compression of the lazy walk $(2I+S+S^{-1})/4$ to the input set. Gaps split the matrix into smaller tridiagonal blocks. The largest value is obtained on a contiguous interval. Restricting the output can only decrease it.

Two consequences follow.

* For overall success at least $p\in(0,1)$ the fast path itself needs at least this survival. Using $\cos^2 z\le e^{-z^2}$ gives $\sum_j (w_j+1)^{-2}\le 4(-\log p)/\pi^2$.
* The lost component satisfies $B_j^\dagger B_j=I-K_j^\dagger K_j>0$. It has rank $w_j$. Its image is orthogonal to the image of every earlier slow mode by isometry, since the latter has no fast part. The slow dimension therefore increases by at least $w_j$ at this step. That increase persists until the terminal layer.

Let the first flight input be at layer $r$ and the last layer at $M$. The new dimensions from step $j$ occur in $m_j=M-r-j$ layers. The total number $V$ of positions is at least $\sum m_j w_j$. Hölder's inequality gives

$$
 \left(\sum m_j^{2/3}\right)^3
 \le\left(\sum m_j(w_j+1)\right)^2\sum (w_j+1)^{-2}.
$$

In particular

$$
 \boxed{ V\ge
 \frac{\pi}{2\sqrt{-\log p}}\left(\sum_{j=0}^{n-1}m_j^{2/3}\right)^{3/2}
 -\sum_{j=0}^{n-1}m_j .}
$$

The [formal file](Record.lean) verifies the weighted inequality and dimension recurrence, given their scalar premises. If $M-r$ is of order $n$ with $M-r\ge n$, this gives a lower bound of order $n^{5/2}$ at fixed nonzero target probability. A constant-width cap of order $\sqrt n$ throughout that flight, with a suitable constant, achieves the same order. Here width is constant along one trip and grows between experiments. Choose enough additional time for the [clock](Clock.md) to succeed with high probability. The exponent does not rely on exact contact with the original unwrapped boundary.

## 4 · The 256-step comparison

Take $n=256$, $r=s=160$, $L=577$, $M=2308$, with the same clock as the [finite certificate](Finite.md). Take $p=0.99$. The calculation uses $-\log(0.99)\le1/99$, a rational lower bound for $\pi$ and downward cube-root rounding in the general lower bound.

| Layout or constraint | Carrier positions | Intact success at any one inspection from 336 through 577 |
|---|---:|---:|
| Original unwrapped guide, width 321 at the instruments | 232,337,573 | at least 99.2657% |
| Clipped guide, constant width 321 | 166,752,037 | at least 99.2656% |
| Clipped guide, constant width 269 | 139,735,775 | at least 99.0093% |
| Lower bound for the stated class, allowing varying widths | 128,800,761 | required for 99% |

For width 269 use 134 outward layers and leave the first 26 layers at one transverse site. Reverse collection also fits the allocated depth. The layout counted in [the script](capacity.py) retains the fast width on the receiving side, including unused positions. The upper count is within 8.5% of the general lower bound. This does not establish exact minimality.

The conditional width requirement using the certified clock factor 0.998741802 first passes the 99% product test at width 268. The calculation checks both adjacent widths with rational cosine bounds. We exhibit the odd width 269 for a symmetric layout. A tighter clock bound could pass a product test at a smaller width.

The point is that a small probability of loss can require many available states. In this model the slow route retains the possibility of asking *where did the signal leave the fast one?* The need to retain every possible answer is a significant premise. Dropping it changes the resource question.