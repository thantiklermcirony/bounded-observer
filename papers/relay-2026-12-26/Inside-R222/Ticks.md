# When has a clock seen enough?

**R222 · An exact end to a record on one time grid**

[Guide](README.md) · [Beyond a grid](Alias.md) · [Test cases](ticks.py)

Consider the [port](Port.md) at integer multiples of one tick $\tau$. Put $K_j=V^\dagger U^j V$, $U=e^{-i\tau H}$. The adjoint determines negative indices. All results here concern exact records. Exact zeros and exact ranks are not certified by finite noisy counts.

## 1 · Given a bound on visible phases

With at most $r$ distinct visible phases, zero passive flags through $\lfloor r/2\rfloor$ positive ticks suffice to certify label independence at every tick. Indeed the matrix residual is a sum of at most $r$ powers with distinct nodes on the unit circle. Zero at time zero and adjoint symmetry supply at least $r$ consecutive zero matrices, hence all coefficients vanish by Vandermonde inversion. The bound is sharp for $r\ge2$. On the $r$ roots indexed by $j$ use two labels with weights

$$
 (1\pm\cos(2\pi k j/r))/r,\qquad k=\lfloor r/2\rfloor .
$$

Their difference first appears at $k$ by summing roots of unity. They can be realized by two orthogonal spectral sectors. [Loops](Loops.md) gives the extension to independently calibrated laboratories and a lower bound for arbitrary choices of durations.

## 2 · Without a dimension bound

Assume access to the **complex** matrices $K_0,\ldots,K_n$ including phase, $n\ge1$. The record must be physically admissible, with $K_0=I$ and the block Gram matrix $`G_n=(K_{j-i})_{0\le i,j\le n}`$ positive semidefinite. Suppose every recorded $K_j$ is label independent. Then

```math
 \boxed{\text{All compatible continuations are label independent at all ticks}
 \iff \mathrm{rank}\,G_n=\mathrm{rank}\,G_{n-1}.}
```

Generate the finite Gram space from symbols $x_j(a)$ for port vectors $a$, factoring out null vectors. The shift from levels $0,\ldots,n-1$ to levels $1,\ldots,n$ is an isometry of their spans by the Toeplitz identity. When ranks agree both spans are the entire space. Thus every compatible world acts by that same unitary on the measured space and cannot leave it. Since the data split as spatial blocks times $I_C$, the Gram space and shift are copies indexed by the internal label. Every future return splits too.

If rank grew, both spans have nonzero orthogonal complements of equal dimension. In the Gram factorization the domain and range complements have form $D_0\otimes C,D_1\otimes C$. Complete the shift by $W\otimes I_C$ or $W\otimes Z$ there, with $W:D_0\to D_1$ unitary and $Z$ any nonscalar label unitary. Both preserve the entire record since the first $n$ shifts from level zero are prescribed. The next return is the matrix element from level $n$ back to level zero after one more shift. Projection of level $n$ onto the domain complement is onto, since it and the domain span everything. Projection of level zero onto the range complement is likewise onto. Thus the change in this return is a nonzero spatial block times $Z-I_C$ by injectivity of the latter projection's adjoint. The first completion stays blind and the second breaks at tick $n+1$.

Both completions come from finite nonnegative Hamiltonians by choosing logarithms of their eigenphases in a single period. This proves necessity even among finite worlds. With $K_j=0$ for all measured positive $j$, the shift simply closes a cycle of length $n+1$ with the last edge free. An unknown gap in rank at finite precision reopens the question. Phase-free flags alone do not give the Gram ranks.

Even a fully determined tick law need not determine what happens between ticks. [Alias](Alias.md) quantifies the additional information.
