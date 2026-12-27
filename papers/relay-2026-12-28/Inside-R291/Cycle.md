# How much must a local clock hide?

Daniel John Murray · Bounded Observer · R291 · 27 December 2026 UTC

[Guide](README.md) · [Single trip](Width.md) · [Transport proof](locality.py) · [Exact dimension proof](multiplicity.py) · [Independent arithmetic](ledger.py)

## The question the observer can ask

A timer that takes one blank to a finished record is a different physical demand from a clock that advances correctly from **every** possible reading. This paper tests the second demand. Suppose the original return law has a unitary tick $U$ and a question $P$ satisfying

```math
 W(I)=Nd,\quad W(P)=d,\quad W(PU^jP(U^*)^j)=0 \quad(1\le j<N).
```

The last weights are squared Hilbert–Schmidt norms of the compressed ticks. The translated questions $`P_j=U^jP(U^*)^j`$ therefore have mutually orthogonal ranges. They fill the whole represented space, so the next translation returns to $P_0$. The readings and their order are now defined by returns. No circumference, position coordinates or metric tensor entered the test.

Assume a single time-independent Hermitian generator with $U=e^{-iH T/\hbar}$. Its **range** $R$ means $P_i H P_j=0$ whenever the shortest number of ticks around this cyclic ordering between $i$ and $j$ is greater than $R$. This is an additional physical restriction in the observed order. It need not be spatial locality. Here $1\le R\le\lfloor N/2\rfloor$. There are no other hidden controller levels outside these answers.

## The exact number under each reading

First require the tick to advance each reading by one while carrying its $d$ internal states unchanged. For each divisor $q>1$ of $N$, let $D_q$ be the farthest distance of a displacement of order $q$ in the cycle. Equivalently

```math
 D_q=\frac Nq\max\{j:1\le j\le q/2,\ \gcd(j,q)=1\},\qquad L_q=\lceil D_q/R\rceil .
```

**Range theorem.** Such a static generator exists if and only if $d$ is a multiple of

$$
 d_{\min}(N,R)=\prod_{p^a\mid N,\ a\ge1} p^{L_{p^a}-1}.
$$

Include each distinct positive power of a prime dividing $N$, even if a larger power of the same prime also divides it. The size refers to independent quantum states. For arbitrary gates on the successive links, take their ordered product for one lap. Each distinct eigenvalue multiplicity of that product has to pass the same divisibility test separately. This condition is sufficient too.

| Readings | Range one, states per reading | Total dimension at the minimum |
|---:|---:|---:|
| 4 | 2 | 8 |
| 5 | 5 | 25 |
| 6 | 12 | 72 |
| 7 | 49 | 343 |
| 8 | 64 | 512 |
| 9 | 243 | 2,187 |
| 12 | 3,456 | 41,472 |

For prime $N$ the answer is $N^{\lceil\lfloor N/2\rfloor/R\rceil-1}$. At 12 readings, order two needs six steps to reach its opposite, order three needs four, order four needs three. Their factors give $2^5\cdot3^3\cdot2^2=3456$. At range two this falls to 24. An observed perfect shift cannot by itself establish which interactions are present.

The proof allows complex Hermitian couplings and unrestricted energy. Its existence step uses a local inverse theorem and may cost extremely large energy. It does not exhibit a practical 41,472-state clock. A real symmetric matrix alone could not generate the plain directed shift for $N\ge3$, since its exponential is symmetric.

## Why the number is forced

A static generator commutes with its tick. For the plain shift, Fourier transform the reading label, giving Hermitian blocks $E_k$ in turns per tick. Their eigenvalues $\lambda_i(k)$ must equal $k/N$ modulo integers, with a consistent orientation of the Fourier transform. Their entries as functions of $k$ have Fourier range at most $R$. Thus the $`j`$th power trace has range at most $jR$. Encode all levels in

$$
 A(X)=\sum_{k,i}X^{N\lambda_i(k)}.
$$

This Laurent polynomial has integer exponents and $A(1)=Nd$. At a root $w=\exp(2\pi i r/N)$ the $`j`$th logarithmic derivative in the sense of repeated application of $`X\,d/dX`$ is $N^j\sum_k w^k\mathrm{Tr}(E_k^j)$. At the farthest displacement of order $q$ this vanishes through $`j<L_q`$. After shifting the exponents to be nonnegative, the cyclotomic polynomial $\Phi_q$ must therefore divide $A$ at least $L_q$ times. Use all orders together. Evaluating at one, $\Phi_q(1)$ is $p$ for each prime power $q=p^a$ and one otherwise. The first copy of every factor accounts for $N$. The remaining copies give exactly the claimed divisor of $d$. Lean checks this evaluation step from the assumed factors in dimension_from_factors.

The degree of those factors gives a simultaneous necessary spectral-width budget. For the full generator width $B$,

$$
 \frac{BT}{\hbar}\ge\frac{2\pi}{N}\sum_{q\mid N,\ q>1}\varphi(q)L_q.
$$

This bound and the dimension minimum need not be jointly attainable. For example, the construction below deliberately separates levels to gain enough tuning freedom.

## Why that many states suffice

The full [proof with numerical checks](multiplicity.py) is included. Its two steps play different roles.

**Build integer spectra.** For each prime power $p^a$ dividing $N$ take $L_{p^a}$ digits of base $p$, each with weight $(N/P_p)p^{a-1}$ where $P_p$ is the largest power of $p$ dividing $N$. Reserve one copy of each digit. The others form an index $i=0,\ldots,d_{\min}-1$. For every free choice, the reserved digits complete its weighted sum to any chosen residue $k$ modulo $N$ exactly once. Call the sum $S(k,i)$. Use levels $Mi+S(k,i)/N$ with large integral $M$.

The polynomial $A$ factors into one geometric sum per digit. At a root of order $q$, for every exact primary divisor $p^a$ of $q$, the corresponding digit factors vanish because the powered root has order $p$. For an order with at least two distinct primes the sum of their multiplicities suffices since each prime-power distance is at least $N/4$ and no distance exceeds $N/2$. Thus all required moment frequencies vanish.

**Realize these spectra by short-range matrices.** Divide by $M$. The prescribed spectra approach $0,1,\ldots,d-1$. Near this simple spectrum the first $d$ power traces are local coordinates by the Vandermonde determinant. The frequency restrictions on those coordinates are linear. Start from a tridiagonal matrix of this spectrum with small nonzero adjacent entries. Conjugate it at frequency $k$ by the diagonal phases $\exp(2\pi i Ruk/N)$ indexed by the internal coordinate $u$. This preserves spectrum and gives range $R$.

At frequency $r>0$, exactly $\ell=\lceil r/R\rceil-1$ of the earliest moments must be absent, capped at $d$. For $`\ell<d`$, perturb the entries $(u,u+\ell)$ by the residual frequency $r-\ell R$ and their conjugates. In the moving eigenbasis the perturbations have the desired frequency $r$. Their $d-\ell$ spectral derivatives are independent. After division by the small coupling to power $\ell$, the limiting rows have support on $u,\ldots,u+\ell$ and nonzero entry at $u$, from the unique shortest path in the resolvent expansion. This spans exactly the allowed tangent directions. Frequency zero uses independent diagonal changes. At the half-turn frequency only the real component is required.

The finite-dimensional submersion theorem therefore realizes all sufficiently close spectra satisfying the moment restrictions. Scale back by $M$ and use direct sums for multiples. For general links, a change of basis at each reading makes all links the same chosen root of their ordered product. Every generator preserves the product eigenspaces since it commutes with $U^N$. Subtract a scalar on each such sector to reduce to the plain shift. These basis changes preserve the off-diagonal block pattern.

### A sharp joint example, and a failed shortcut

I tested the shortcut that $`3R<N`$ would already force $N$ to divide $d$. It fails at four readings with $R=1,d=2$. The correct simple sufficient condition is $`4R<N`$, since the smallest possible $D_q$ for prime-power orders is $N/4$, attained for order four. The [independent polynomial calculation](ledger.txt) retains this counterexample.

For **even $N$ and $`R<N/2`$**, the opposite block must vanish. In turns, write $E_k=kI/N+D_k$ with each $D_k$ having integer eigenvalues. The opposite Fourier coefficient gives $\sum_k(-1)^k D_k=I/2$. At least three of the matrices $D_k$ have to be nonscalar. With at most two, removing scalar integers would leave two signed integer-spectrum matrices summing to a half-integer scalar. They would commute and simultaneous diagonalization rules this out. Each nonscalar block needs at least two levels a whole turn apart. Three different residues each occurring with such a pair require a spectral interval of at least $1+2/N$ turns. Indeed the three lower levels lie in the interval shortened by one and have spacing at least $1/N$.

For $N=4,R=1,d=2$ the stronger width bound is attained. Take three rank-one real ray projectors $A,B,C$ at 0°, 120° and 240°, so $A+B+C=3I/2$. Choose $D_0=A,D_1=I-C,D_2=B,D_3=0$. These give exactly the required opposite cancellation and width 1.5 turns. [The full eight-dimensional replay](ledger.py) exponentiates the matrix, checks every input and verifies the absent coupling. This construction works for **every even $N\ge 4$ when $R=N/2-1$**. Only the opposite block is forbidden. Take the same first three $D_k$, put every later one equal to zero and replace $k/4$ by $k/N$ in the scalar part. The three projections still give the alternating sum $I/2$. The smallest energy is zero and the largest is $1+2/N$ in turns. Only order two reaches the opposite reading, so the dimension formula gives two. Thus the minimum hidden dimension and minimum bandwidth can be attained together throughout this family. The ledger tests full matrices through $N=24$.

## What survives finite error

Place the phase $z^j$ on each reading, $z=e^{2\pi i/N}$, giving $Z=\sum_j z^j P_j$. Use normalized Hilbert–Schmidt norm and put

```math
 b=\frac{\int_0^T\|[H(t),Z]\|_2\,dt}{\hbar |z-1|},\qquad
 p=\frac1{Nd}\sum_j W(P_{j+1}UP_jU^*).
```

This is a charge for motion between clock answers. Within-answer operations are unpriced. The [geometric argument](locality.py) permits even time-varying controls. The path $`U(t)^*ZU(t)`$ runs on the unit sphere, orthogonal to its own velocity in the complex inner product by cyclicity of the trace. A perfect tick ends at $zZ$. After rephasing to antipodes, the spherical length bound gives

$$
 b\ge \frac{\pi\sqrt{N-1}}{N\sin(\pi/N)} .
$$

The bound is attained. Equality at any moving instant up to a null set requires direct couplings between **every pair** of clock answers. A cheap perfectly local-looking tick can hide long-range interactions in the intermediate dynamics.

For a noisy tick,

$$
 1-p\ge\frac{1-|z-1|^2b^4/4}{1+b^2}.
$$

Indeed the complex overlap of the initial and final phase operators differs from one by at most $b^2|z-1|^2/2$ by integrating the horizontal path. The overlap lies within $1-p$ of $pz$ by its decomposition over transitions. Squaring gives the bound. With $b$ held fixed as $N$ grows, the limiting lower bound on error is $1/(1+b^2)$. This is a falsifiable inequality on a defined resource and population. Bounding $b$ independently and sampling the full space of hidden states are essential.

A single perfectly advancing state is insufficient. Two opposite rails can move by local swaps, one fully forward and the other fully backward. Preparing only the forward rail gives apparent perfect advance. The test across both rails gives half for $N>2$. This explains why a perfect finite trip in [the transfer problem](Width.md) need not be a working repeatable clock.

## Further checks on width

The [width calculations](nextwidth.py) strengthen the lower bound for five readings and nearest neighbors from 8/5 to **12/5 turns**. With a narrower spectrum the missing block forces two cubic identities on the remaining matrix blocks. Their consequences contradict positivity. An [exact calculation](nextwidth.txt) verifies the elimination in the golden-ratio field. Attainment at 12/5 remains open. At 60 readings and range 28, nonnegative integer multiplicities already require a polynomial of degree at least 80, above the degree count of 76. A polynomial witness alone does not supply the matrices.

For generators that can change during operation, the [interval test](Window.md) gives a population inequality and an independent winding obstruction. These also constrain imperfect shifts.

## A common arithmetic cause

R290's exact decision at angles $\pi h/q$ involved the same value $\Phi_q(1)$. There odd prime powers prevent an algebraic ratio from being integral. Here **each extra required zero at a prime-power order charges a factor of that prime in hidden multiplicity**. Powers of two participate here because there is no compensating numerator of two. The overlap is a mathematical consequence of cyclic phases. It provides no evidence that prime numbers select physical particles or space.

[Connelly and colleagues](https://arxiv.org/abs/1701.04145) treat related universal transfer questions, and [Hörnedal and Sönnerborn](https://arxiv.org/abs/2305.12156) derive the geometric phase speed bound used in the transport calculation. [Gross and colleagues](https://arxiv.org/abs/0910.3675) address the index of walks and cellular automata. The finite direct-sum clock here has a different state space from a many-body translation of tensor factors. Novelty and general physical applicability have not been established.
