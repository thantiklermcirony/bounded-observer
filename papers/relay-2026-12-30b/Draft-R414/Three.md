# The price of a visible phase

**Daniel John Murray · The Bounded Observer · R414 · 30 December 2026 · Written analysis for independent review**

[Detector model](Direction.md) · [Lean](Levels.lean) · [Log](Levels-log.txt) · [Exact and numerical checks](triples.py) · [Output](triples.txt)

Three energy levels suffice for an arbitrarily long delay before the first possible comparison. For one explicit family the first nonzero signal takes $M$ identical copies. A signal giving more than 75% optimal success on the two opposite imaginary path states takes order $M^2$. These are simultaneous copies available in **one joint measurement**. Repetition, multiple signal copies or a different detector pose other questions.

## 1. Exact calculation

Take energies $0,1,M$ with integer $M\ge2$, in fixed grid units. Give the reference amplitudes $(\sqrt{p_0},\sqrt{p_1},i\sqrt{p_M})$, all populations positive and summing to one. In $n$ copies use occupation counts $x=(a,b,c)$, total energy $b+Mc$ and multinomial mass

```math
 P_n(x)=\frac{n!}{a!\,b!\,c!}p_0^a p_1^b p_M^c .
```

At each energy $E$, let $A_E,B_E$ be the sums of these masses with even and odd $c$ respectively. Then
$$
 C_n=\sum_E 2\sqrt{A_E B_E}. \tag{1}
$$
Indeed in each energy sector the pure vector has form $u+i v$ with orthogonal real vectors of squared norms $A_E,B_E$, one on each parity. The difference of the two unnormalized projectors has eigenvalues $\pm2\sqrt{A_E B_E}$ when both are present, zero otherwise. Energy sectors add in the trace norm. Discarding the last copy after pinching gives the previous pinched pair. Thus $C_n$ cannot decrease.

A change of at least one in $c$ requires a change of at least $M$ in $b$ at the same energy. For $`n<M`$ this is impossible. At $n=M$ the only collision is $(0,M,0)$ versus $(M-1,0,1)$. These occupation statements are [checked in Lean](Levels.lean). Therefore
$$
 C_M=2\sqrt{M p_1^M p_0^{M-1} p_M}.
$$
For equal populations this is $2\sqrt M/3^M$. Weighted arithmetic–geometric mean gives the maximizing populations proportional to $(M-1,M,1)$ in energy order. Even that optimum is just
$$
 2^{1-M}\left(\frac{M-1}{M}\right)^{(M-1)/2}.
$$
The detector has become sensitive to something real in the model, but at first the difference can be extremely small.

## 2. A quadratic resource law

Write $C_n$ below for equal populations unless otherwise specified. For every $n\ge1$,

```math
 \boxed{1-\frac{3M^2}{2(n+1)}\ \le C_n\ \le
 \sqrt{1-\cos^{2n}\!\left(\frac{\pi}{2M}\right)} .} \tag{2}
```

The upper bound works for every common population choice in section 1. Evolving the conjugate reference by time $\pi/M$ leaves its pinched density unchanged. This aligns the top level with the original reference. The two pure states now differ by a phase $\pi/M$ on the middle level only. Their overlap modulus $|1-p_1+p_1 e^{-i\pi/M}|$ is at least $\cos(\pi/(2M))$. Tensor powers multiply overlaps. Pinching cannot increase trace distance, and the pure-state distance follows by diagonalizing their difference in their two-dimensional span. In particular $C_n\le\pi\sqrt n/(2M)$ using $1-(1-s)^n\le ns$.

For the lower bound extend $P_n$ by zero to the whole integer count lattice. Write $F(P,Q)=\sum_x\sqrt{P(x)Q(x)}$. Translation by $\ell=(M-1,-M,1)$ preserves energy and switches parity. The affinity of $P_n$ and its translate is at most $C_n$ by Cauchy–Schwarz, separately for each direction across parity within each energy sector. Equivalently, each parity contributes at most $\sqrt{A_E B_E}$ per direction.

For a shift by one item from level $i$ to $j$ let $X$ have distribution $P_{n+1}$. Pair the two rows by adding the extra item to the respective missing level. The identities $P_n(X-e_i)=3X_i P_{n+1}(X)/(n+1)$ for count vectors $X$ give exactly
$$
 1-F=\frac{3}{2(n+1)}\mathbb E(\sqrt{X_i}-\sqrt{X_j})^2
 \ \le\frac{3}{2(n+1)} .
$$
Indeed given $S=X_i+X_j>0$ the squared difference is at most $(X_i-X_j)^2/S$ and the conditional expectation of the numerator is $S$ by equal binomial splitting. At zero the difference vanishes. Since $\sqrt{1-F}$ is Euclidean distance between square-root distributions divided by $\sqrt2$, it obeys the triangle inequality. The shift $\ell$ takes $M$ single transfers. Squaring proves (2). The Euclidean identity here follows from probabilities. It imposes no geometry on spacetime.

For $C_n>1/2$ one needs $n>M^2/\pi^2$ and $n=3M^2$ suffices. Thus the number of copies for this fixed contrast grows quadratically. The weaker sufficient estimate $n+1\ge6M^2$ for $C_n\ge1/2$ is also checked at the arithmetic step in Lean, conditional on the total variation bound. For that version use $1-F\le{\rm TV}$ and the same extra-item identity to bound one shift by $3\mathbb E|X_i-X_j|/(2(n+1))\le\sqrt{3/(2(n+1))}$. The Lean sector estimate bounds the translated overlap of pointwise minima. Neither the Hellinger argument nor the quantum reduction is formalized here.

## 3. A limiting curve for equal populations

For $n/M^2\to t>0$ define $f_t(s)=\sqrt{3/(\pi t)}\exp(-3s^2/t)$ and $w_t(s)=\sum_{j\in\mathbb Z} f_t(s+2j)$. The candidate limiting calculation gives

```math
 \lim C_n=\int_0^2\sqrt{w_t(s)w_t(s+1)}\,ds . \tag{3}
```

Here is the written argument. Center $b,c$ by $n/3$ and scale each by $M$. On compact sets the multinomial formula and Stirling expansion give $M^2P_n\to g_t(x,y)$ uniformly, with
$$
 g_t(x,y)=\frac{3\sqrt3}{2\pi t}\exp[-3(x^2+xy+y^2)/t] .
$$
The covariance matrix in these units has diagonal $2t/9$ and off-diagonal $-t/9$, which fixes the coefficient. In the logarithm of the factorial ratio the cubic remainder on bounded sets is $O(M^3/n^2)$ and vanishes.

Write $b-n/3=M(j+r)$ with $j$ integral and $0\le r<1$. The $M$ possible residues $r$ form an equally spaced shifted grid. Set $c=k-j$. Energy fixes exactly $(r,k)$, since $E=n/3+M(k+r)$. For bounded $j$ and $y=(k-n/3)/M$, the scaled count coordinates are $(j+r,y-j/M)$. Parity of $c$ partitions $j$ into even and odd in some order. On bounded sets equation (1) becomes a Riemann sum, with cell area $M^{-2}$, for twice the geometric mean of the two parity sums of $g_t(j+r,y)$. Truncating to bounded $j,y$ costs arbitrarily little uniformly in large $M$. The scaled centered counts have bounded second moments and $|j|\le |x|+1$. Removing total mass $\delta$ changes the affinity sum by at most $4\sqrt\delta$ by Cauchy–Schwarz applied to the square-root vectors. This justifies removing the truncation after taking the compact limit.

Complete the square in $x$. The conditional density in $x$ is $f_t(x+y/2)$. Translating $r$ by $y/2$ has no effect on the integral over a full unit interval since the product of even and odd sums is one-periodic. Integrate the remaining marginal in $y$ to obtain (3).

The right side is continuous and strictly increases from zero to one. The two wrapped densities concentrate at opposite points for small $t$ and approach the uniform density for large $t$ by the Gaussian Fourier coefficients. For any positive increase of $t$, convolution with a strictly positive wrapped Gaussian increases affinity by Cauchy–Schwarz. Equality would require proportional input densities, excluded by their opposite nonzero first Fourier coefficients. Because $C_n$ is monotone in $n$, the first half-contrast crossing divided by $M^2$ tends to the unique solution of (3) with right side $1/2$. Numerical integration gives approximately **0.57937**. This decimal is a numerical estimate. Using $M^2-M+1$ in the numerical comparison has the same leading limit and captures the exact quadratic form along the occupation shift. It is not an error estimate for finite $M$.

## 4. Checkable consequences

| Highest energy in grid units | First nonzero signal | First n with contrast greater than 1/2 | Method for crossing |
|---:|---:|---:|---|
| 2 | 2 | 3 | Integer brackets |
| 5 | 5 | 13 | Integer brackets |
| 10 | 10 | 54 | Integer brackets |
| 20 | 20 | 222 | Integer brackets |
| 64 | 64 | 2,338 | Floating-point calculation |
| 256 | 256 | 37,823 | Floating-point calculation |

For an imaginary path $z=\pm i$, contrast $1/2$ means a 75% optimal success probability on an equal mixture of the two signs. At $M=10$ the first signal has contrast about $0.000107$. With exactly the specified reference and effects, success exceeding the bound before onset would falsify the model of the experiment. A physical test must check energy alignment, shared phase, unwanted timing information, control of the path and preparation of the reference. Failure to reach an optimum with a restricted detector is inconclusive.

[The calculations](triples.py) include 99 explicit density matrices and integer-enclosed crossings for small gaps. [Output](triples.txt) distinguishes those checks from the large-gap extrapolation. No empirical data or independent referee judgement is claimed.
