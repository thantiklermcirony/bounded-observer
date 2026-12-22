[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Sky/Tensor.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When a simple law needs a large tensor

**[P] Written result in a controlled phase model**  
[Guide](README.md) · [Clock comparison](Quarter.md) · [Calculation](../../collection/Clock-Sky/tensor.py) · [Results](../../collection/Clock-Sky/tensor.txt) · [Lean bounds](../../collection/Clock-Sky/Load.lean)

Can a very simple dynamics give observers an almost independent world at one setting and demand a large joint description at another? We can answer exactly for one type of tensor, the matrix of amplitudes across a cut. Its rank is the Schmidt rank. The bond dimension across that cut of an exact matrix product representation must be at least this large. This counts the description of the **prepared state across that cut**. It does not measure how long a formula describing the dynamics has to be.

## 1. One function of the sum

Give the left and right registers independent load settings $x_j,y_k$ in equal coherent superpositions of $m$ alternatives each. Let the phase per unit exposure be $F(x_j+y_k)$, including any base density in $F$. After exposure $S$ the amplitude matrix is

$$C_{jk}=m^{-1}\exp[-iS F(x_j+y_k)].$$

The [expanding model](Sky.md) has this form for proportional load profiles with a common shape after integrating over the window, up to local phases. For the square-root example take $\rho(V)=\rho_b(V)(1+x_j+y_k)$ on a plateau, giving $`S=\int2\sqrt{\rho_b(V)/3}\,dV`$. This ideal plateau calculation omits the cost and transients of switching, coherent preparation and protection of the levels.

Row and column phases give local unitary changes. Only the mixed part

$$D(x,y)=F(x+y)-F(x)-F(y)+F(0)$$

matters for the Schmidt spectrum. It is precisely the four-setting difference in [the two-clock test](Quarter.md).

**Weak regime.** If $|F''|\le B$ and both load ranges are $[0,r]$, then $|D|\le Br^2$ by double integration. Removing local phases and replacing every entry by $1/m$ gives Frobenius error at most $|S|Br^2$, independent of the number of alternatives. This is state-vector norm error. A rank-one model can be accurate even if exact arithmetic would distinguish every row.

**Exact rank.** For any twice continuously differentiable response with nonzero second derivative somewhere, center on a small region where the derivative has fixed strict sign. Choose strictly increasing loads with all sums in that region. Every square minor using the same number of distinct rows and columns has a determinant which is an exponential polynomial in $S$. Its exponents are sums of $F(x_j+y_{\pi(j)})$ over permutations. A swap of an inverted pair changes that sum strictly by a mixed difference, with sign set by the curvature. The ordered pairing is thus a unique extremum. Its coefficient cannot cancel in the exponential polynomial, since exponentials of distinct real frequencies are linearly independent. The determinant is analytic and not identically zero. It can vanish only at isolated exposures. An affine law gives rank one at every exposure. This exact result alone says little about experimental accuracy.

## 2. A robust lower bound for the square root

Use $F(x)=\sqrt{1+x}$ and $x_j=y_j=rj/m$ for $`0\le j<m`$. Since $F''(0)=-1/4$ and $|F'''|\le3/8$ for nonnegative loads,

$$|D(x,y)+xy/4|\le(3/16)xy(x+y).$$

Choose $S=8\pi m/r^2$. The leading approximation to the locally corrected state is now the normalized Fourier matrix $Q_{jk}=e^{2\pi i jk/m}/m$. Its columns are orthogonal with squared norm $1/m$. All Schmidt weights are equal.

Take $r=0.02/(3\pi m)$. Entry phase errors are bounded by $`0.01\,uv(u+v)`$ with $u=j/m,v=k/m$. Since $|e^{ia}-e^{ib}|\le|a-b|$, the squared Frobenius error from $Q$ is at most

```math
10^{-4}\int_0^1\int_0^1u^2v^2(u+v)^2\,du\,dv=10^{-4}(31/120).
```

The left-endpoint sum is at most this integral by monotonicity. Thus the norm error is **below 0.0051** at every size.

A rank-$`R`$ approximation to $Q$ must lose norm at least $\sqrt{1-R/m}$: its kernel has dimension at least $m-R$ and $Q$ has norm $1/\sqrt m$ on every unit vector. If the actual state is approximated within $\epsilon$, triangle inequality forces

$$\boxed{R\ge m[1-(\epsilon+0.0051)^2].}$$

At $m=256$ and $\epsilon=0.05$ this is strictly greater than 255. **All 256 are necessary.** With eight binary settings on each side, use binary weights $`r\,2^i/m`$ for $i=0,\ldots,7$. The Hamiltonian still sees just the sum. In contrast, identical weights have only nine distinct totals per side, giving rank at most nine for those eight bits, however long the exposure.

## 3. What the computation showed

| Settings per side | Minimum rank at 5% error, fixed $S=40,r=0.05$ | Minimum rank at 5% error, tuned | Tuned exposure $S$ |
|---:|---:|---:|---:|
| 4 | 1 | 4 | $3.57\times10^8$ |
| 16 | 1 | 16 | $2.29\times10^{10}$ |
| 64 | 1 | 64 | $1.46\times10^{12}$ |
| 256 | 1 | 256 | $9.36\times10^{13}$ |

The fixed case already obeys the rank-one error guarantee $40(1/4)(0.05)^2=0.025$. The [numerical run](../../collection/Clock-Sky/tensor.txt) uses stable differences and singular values. It changes both load spacing and exposure between the two settings. The tuned construction pays a cubic cost in $m$ in the dimensionless exposure, plus fine load resolution and phase coherence. It is a sufficient construction, with no optimality claim for its cost. No experiment has prepared this state.

**Implication.** The same mixed phase used in a two-clock comparison sets a tensor-rank test after scaling to many loads. Finite precision, correlated controls and finite exposure can hide that rank. Nothing in this calculation establishes a particular tensor-network geometry for physical space or a need for a large classical description of every prediction. The compact formula above produces any individual entry directly.
