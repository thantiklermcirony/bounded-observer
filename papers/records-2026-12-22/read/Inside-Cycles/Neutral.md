[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Cycles/Neutral.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When global neutrality changes the sign of a thermal reading

[Signed reader](Signed.md) · [Operator proof](../../collection/Inside-Cycles/Neutral.lean) · [Joint scaling limit](Scaling.md) · [Exact calculation](../../collection/Inside-Cycles/neutral.py) · [Tables](../../collection/Inside-Cycles/neutral.txt)

A singlet constraint on the whole system can change what a local pointer reports. For three colours the result depends on how many carriers and conjugates are available. With two or three of each, the thermal pointer has the same sign as the prepared reader at every positive inverse temperature. With four, five or six of each, it changes sign once as the system cools. With seven or more of each, it has the opposite sign throughout.

The switch comes from counting allowed states. **Only three modes touch the pointer.** Additional modes change the multiplicities because the whole system must be neutral. The calculation assumes a particular Gibbs ensemble. It does not establish that a given reservoir prepares it.

## 1. What is held fixed

Let $V=\mathbb C^n$ with $n\ge2$. Take $N\ge2$ labelled carriers in $V$ and $N$ labelled conjugates in $\bar V$, including all spectator partners. Restrict the matter space to

$$
\mathcal H_N=(V^{\otimes N}\otimes\bar V^{\otimes N})^{U(n)},\qquad
D_N=\dim\mathcal H_N,\qquad D_0=1.
$$

The same space results for $SU(n)$ because scalar phases cancel in the balanced tensor product. This is one global constraint. There are no extra flux sectors, spatial gauge links, occupation restrictions or additional energy splittings. Imposing neutrality separately on designated pairs would change the ensemble.

As in the [signed reader](Signed.md#1-the-signal-and-the-probe), choose two carriers in positions 1 and 3 and a conjugate in position 2. Let $A$ and $B$ project onto the 23 and 12 singlets, and let $S$ exchange the two carriers. Set

$$
K=A+B-I,\quad H=gK\otimes Z,\quad
C=\tfrac{I+S}{2}\otimes I+\tfrac{I-S}{2}\otimes X,\qquad
s=\frac{g}{k_BT}>0 .
$$

Here $X,Z$ are Pauli matrices and $g>0$. The pointer is neutral. The state before decoding is proportional to $\exp(-sK\otimes Z)$ on $\mathcal H_N\otimes\mathbb C^2$. The reported number $m_N(s)$ is the mean of $Z$ after applying $C$, equivalently the mean of $S\otimes Z$ before it. The convention makes the prepared answer negative. Since $S$ commutes with $K$, the decoded Hamiltonian is $gSK\otimes Z$.

## 2. Only two traces are needed

Each singlet placement has dimension $d=D_{N-1}$, since removing the fixed singlet leaves a neutral system. Exchange identifies the two placements. Their normalized inclusion maps have cross product $I/n$ by the [singlet contraction](../../collection/Inside-Matter/Reuse.lean), so their span has dimension $2d$. The sums and differences of paired vectors give $d$ directions of each swap sign. Call this span the code. On it $K=S/n$ and hence $SK=I/n$. On the orthogonal complement $K=-I$.

Write $`F_N=\mathrm{Tr}_{\mathcal H_N}S`$. The swap trace on the code is zero. Its complementary multiplicities are therefore

$$
d_+=\frac{D_N+F_N}{2}-d,\qquad
d_-=\frac{D_N-F_N}{2}-d.
$$

| Subspace | Matter dimension | Coefficient of $gZ$ after decoding |
|---|---:|---:|
| Code | $2d$ | $1/n$ |
| Complement, swap even | $d_+$ | $-1$ |
| Complement, swap odd | $d_-$ | $+1$ |

A coefficient $c$ contributes $2\cosh(sc)$ to the partition function per direction and $-2\sinh(sc)$ to the unnormalized reading. Thus

$$
\boxed{
m_N(s)=\frac{F_N\sinh s-2D_{N-1}\sinh(s/n)}
{2D_{N-1}\cosh(s/n)+(D_N-2D_{N-1})\cosh s}.}
$$

Conditioning the Gibbs state on the code gives $-\tanh(s/n)$. At $N=2$ all neutral states lie in that code. Already at $N=3$ there can be an appreciable change in magnitude even when the sign agrees.

## 3. Why the exchange trace is fixed by neutrality

For a fixed carrier $i$, denote its singlet projector with conjugate $j$ by $P_{i\bar j}$ and its swap with carrier $\ell$ by $S_{i\ell}$. On every neutral wave,

$$
n\left(\sum_{j=1}^N P_{i\bar j}-I\right)
=\sum_{\ell\ne i}S_{i\ell}.
$$

[Neutral.bridge](../../collection/Inside-Cycles/Neutral.lean#L55) checks this operator relation. The infinitesimal action of a matrix unit on all carriers equals the sum of the transposed actions on the conjugates. These equations follow from invariance by differentiating the unitary action and extending by complex linearity. Contracting with the opposite matrix unit at $i$ gives $nI$ at the same site, a swap at every other carrier and $nP_{i\bar j}$ at each opposite site. All like swaps have the same trace by relabelling, and every unlike singlet has trace $D_{N-1}$. Taking the trace yields

$$
\boxed{(N-1)F_N=n(ND_{N-1}-D_N).}
$$

### Independent Haar derivation

Normalized Haar averaging of the tensor action projects onto $\mathcal H_N$. For $`Y=\mathrm{tr}\,U`$ this gives

```math
D_N=\int |Y|^{2N}\,dU,\qquad
F_N=\int Y^{N-2}\bar Y^N\mathrm{tr}(U^2)\,dU .
```

The second formula contracts the two exchanged factors into a single trace. Use $U(n)$ and Hermitian generators $T_a$ orthonormal for $\mathrm{tr}(T_a T_b)=\delta_{ab}$. Let $\partial_a$ differentiate left multiplication by $e^{itT_a}$ at zero. Completeness of the full matrix basis gives

$$
\sum_a(\partial_aY)^2=-\mathrm{tr}(U^2),\quad
\sum_a(\partial_aY)(\partial_a\bar Y)=n,\quad
\sum_a\partial_a^2Y=-nY .
$$

For example $\partial_aY=i\mathrm{tr}(T_aU)$ and $\sum_a T_a^2=nI$. Haar invariance makes the integral of each total derivative vanish. Expanding $\sum_a\partial_a(Y^{N-1}\bar Y^N\partial_aY)$ and integrating gives $0=-(N-1)F_N+nND_{N-1}-nD_N$, the same formula.

## 4. The first imbalance and the temperature threshold

[Rains' identity](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r12/0) equates $D_N$ with the number of permutations of $N$ symbols whose longest increasing subsequence has length at most $n$. Consequently $D_N/N!$ is a probability. Couple successive uniform permutations by appending a uniformly ranked final symbol and adjusting the old ranks. An existing increasing subsequence survives. Once $N>n$, a prefix of length $N-1$ with longest increasing subsequence exactly $n$ has positive probability. Appending the largest symbol then violates the bound. The probability therefore decreases strictly at every such step.

For $N\le n$ every permutation is allowed. At $N=n+1$ only the increasing permutation is excluded. Combining these facts with the trace identity gives

$$
F_N=0\ \Longleftrightarrow\ N\le n,\qquad
D_{n+1}=(n+1)!-1,\qquad F_{n+1}=1,\qquad F_N>0\text{ for }N>n.
$$

Define the dimensionless ratio $c_N=nF_N/(2D_{N-1})$. For $s>0$ the sign of the pointer is the sign of

$$
c_N-\frac{n\sinh(s/n)}{\sinh s}.
$$

The second term decreases strictly from one to zero. Indeed $\sinh s/\sinh(s/n)$ is the sum of $e^{(n-1-2j)s/n}$ for $j=0,\ldots,n-1$. Pairing opposite exponents gives increasing hyperbolic cosines and possibly a constant.

| Multiplicity ratio | Reading for $s>0$ |
|---|---|
| $c_N=0$ | Negative throughout |
| $`0<c_N<1`$ | Negative below a unique zero $`s_*`$, positive above it |
| $c_N\ge1$ | Positive throughout, even when the slope at the origin vanishes |

The temperature of a crossing is $`T_*=g/(k_Bs_*)`$. The sign at low temperature is set by the difference of the two complementary multiplicities. When $N>2$ the limiting value as $s\to\infty$ is $F_N/(D_N-2D_{N-1})$. When $N=2$ it is $-1$.

### A finite bound for every colour size

Write $R_N=D_N/D_{N-1}$. From the Haar moments, $R_N$ is a weighted mean of $`|\mathrm{tr}\,U|^2`$, strictly less than $n^2$. Strict Cauchy–Schwarz gives $R_{N+1}>R_N$, since the random variable is nonconstant on its positive support. In particular $R_2=2$ and the complement has positive dimension for $N>2$. Now

$$
c_N=\frac{n^2(N-R_N)}{2(N-1)}>
\frac{n^2(N-n^2)}{2(N-1)} .
$$

At $N=n^2+3$ the right side is at least one for $n\ge2$ and it increases with $N$. Thus **every $N\ge n^2+3$ has a positive reading for all $s>0$**. Only finitely many smaller $N$ need checking at fixed $n$. The bound need not locate the first such $N$.

| Colours $n$ | Negative throughout | $N$ with a crossing, then $`s_*`$ in that order | Positive throughout |
|---:|---|---|---|
| 2 | 2 | 3, 4 at 2.633916, 1.386294 | $N\ge5$ |
| 3 | 2–3 | 4, 5, 6 at 3.584290, 2.022682, 0.770689 | $N\ge7$ |
| 4 | 2–4 | 5, 6, 7, 8 at 5.050420, 3.320153, 2.158402, 1.110977 | $N\ge9$ |

For two colours the dimensions are Catalan numbers, as follows by summing the squared two-row dimensions $\binom Nj-\binom N{j-1}$ for $0\le j\le\lfloor N/2\rfloor$ and applying Vandermonde's identity. Hence $c_N=2(N-2)/(N+1)$. The borderline $N=5$ has zero slope at $s=0$ but positive signal for every $s>0$. For $n=2,\ldots,16$ the [exact scan](../../collection/Inside-Cycles/neutral.txt) covers all sizes below the analytic bound and finds one transition into the all-positive regime for each $n$. We have no general monotonicity proof for $c_N$ as a function of $N$.

## 5. What survives at fixed colour size as the system grows?

The Haar variable $`|\mathrm{tr}\,U|^2`$ has essential maximum $n^2$, since every neighbourhood of the identity has positive measure. The $`N`$th root of its $`N`$th moment tends to $n^2$ by bounding below on any such neighbourhood where the variable exceeds $n^2-\epsilon$. The same root is the geometric mean of the increasing ratios $R_1,\ldots,R_N$. Thus $R_N\to n^2$ and

$$
\frac{2D_{N-1}}{D_N}\longrightarrow\frac2{n^2},\qquad
\frac{F_N}{D_N}=\frac{n}{N-1}\left(\frac N{R_N}-1\right)
\longrightarrow\frac1n .
$$

For fixed $s>0$ the reading tends to

$$
m_\infty(s)=\frac{n\sinh s-2\sinh(s/n)}
{2\cosh(s/n)+(n^2-2)\cosh s}>0 .
$$

These are exactly the relative weights for three unrestricted active modes, where the full dimension, code dimension and swap trace are $n^3,2n,n^2$. [Bath.lean](../../collection/Inside-Cycles/Bath.lean) checks the limiting sign and the bound on the thermal code fraction. For $n=2$ the limit simplifies to $\tanh(s/4)$. The globally constrained system approaches the unrestricted local answer even though it remains exactly neutral.

### Leading finite-size correction

At fixed $n$ put $\alpha=(n^2-1)/2$. The dimension grows as $C_n n^{2N}N^{-\alpha}$ with $C_n>0$, the fixed-height asymptotic of Regev, also given in [Novak, Corollary 1.4](https://arxiv.org/pdf/0906.5167#page=2). A local integral gives the needed ratio precision directly.

Use the equivalent $SU(n)$ Haar integral and set $`q=|\mathrm{tr}\,U|^2/n^2`$. Its maxima are the finitely many scalar matrices in $SU(n)$. Near each one write $U=\zeta e^{iX}$ for traceless Hermitian $X$. Then $`1-q=\mathrm{tr}(X^2)/n+O(\|X\|^4)`$. Haar density in these coordinates is smooth, even under inversion and positive at zero. Outside fixed neighbourhoods the integrals decay exponentially. Under $X=Y/\sqrt{N-1}$ the weight $q^{N-1}$ becomes Gaussian to leading order, with density proportional to $e^{-\mathrm{tr}(Y^2)/n}$. The quartic Taylor error and quadratic density error give relative corrections of order $1/N$ in the integrals of $1$ and $(N-1)(1-q)$. For instance, inside a small fixed ball the exponent error after rescaling is bounded by a constant times $`\|Y\|^4/(N-1)`$ and both exponentials are bounded by $`e^{-c\|Y\|^2}`$ for some $c>0$. The mean-value bound on their difference is integrable with this polynomial factor.

The Gaussian expectation of $\mathrm{tr}(Y^2)/n$ is half the real dimension, $\alpha$. Taking the ratio of the two integrals gives

```math
1-\frac{R_N}{n^2}
=\frac{\int(1-q)q^{N-1}\,dU}{\int q^{N-1}\,dU}
=\frac{\alpha}{N}+O_n(N^{-2}).
```

Thus the code fraction is $(2/n^2)(1+\alpha/N+O_n(N^{-2}))$ and the swap fraction is $(1/n)(1-\alpha/N+O_n(N^{-2}))$. At fixed $n$, imposing global neutrality removes $\alpha\log_2 N+O_n(1)$ bits of log dimension from the full tensor product. This dimension difference alone is not an erasure cost. The expansion holds at fixed $n$ and does not control the [joint limit of $`n`$ and $`N`$&#8203;](Scaling.md).

## 6. Reproduction and proof scope

Run **python -B neutral.py** with the standard library. The [output](../../collection/Inside-Cycles/neutral.txt) gives both outside multiplicities, the exact sign ratio, sample readings and the thresholds.

* Schur–Weyl decomposition gives $D_N=\sum f_\lambda^2$ and $F_N=\sum f_\lambda\chi^\lambda((12))$ over partitions of $N$ of length at most $n$. Indeed the invariant space identifies with the commutant on the carriers, a direct sum of endomorphism spaces of the permutation multiplicities. A swap on the carriers acts on just one factor. Young paths count the two signs independently by following whether the first two boxes share a row or a column. The code checks the [transposition content formula](https://dornsife.usc.edu/jason-fulman/wp-content/uploads/sites/224/2023/06/boltfinal.pdf#page=4), both traces and 28,627 shapes through $N=30$.
* To extend the dimensions to $N=270$, the calculation uses $\tau_n(z)=\sum_N D_N z^N/(N!)^2$. For $z=xy$ the determinant of the matrix with entries $\sum_{k\ge\max(i,j)}x^{k-i}y^{k-j}/[(k-i)!(k-j)!]$ for $`0\le i,j<n`$ equals $\tau_n$. Cauchy–Binet gives the squared tableau dimensions after extracting factorials. Differentiating shifts a row or column to the next index, so only the last survives. The Desnanot–Jacobi identity gives $\tau_{n+1}\tau_{n-1}=\tau_n(z\tau_n')'-z(\tau_n')^2$. The script solves this recurrence in integer coefficients and uses the trace identity for $F_N$.
* For each displayed crossing it brackets $`y=2\cosh(s_*/n)`$ by rational arithmetic using the recurrence $u_0=1$, $u_1=y$, $u_{j+1}=yu_j-u_{j-1}$ and $F_N u_{n-1}=2D_{N-1}$. Decimal values of $`s_*`$ and readings use floating point.

The Lean result is the neutral operator identity. The thermal trace, Haar calculation, permutation argument and limits are mathematical proofs in this note. The sign predictions assume the stated Hamiltonian and thermal preparation. They do not establish a physical mechanism for equilibration or select the actual number of colours.
