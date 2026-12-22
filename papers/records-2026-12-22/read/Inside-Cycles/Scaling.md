[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Cycles/Scaling.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A sign threshold at one quarter

[Finite neutral reader](Neutral.md) · [Calculation](../../collection/Inside-Cycles/scaling.py) · [Numerical tables](../../collection/Inside-Cycles/scaling.txt)

A pointer touching three modes can change sign when enough other modes share a neutrality constraint. **The number of pairs needed scales as $n^2/4$ for $n$ colours.** The factor $1/4$ comes from the length $2\sqrt N$ typical of the longest increasing subsequence in a random permutation of $N$ objects. To convert that observation into a sign theorem we need control of two consecutive counts, including the small difference between them.

## 1. Statement and scope

Use the [global singlet ensemble](Neutral.md#1-what-is-held-fixed) of $N$ labelled carriers and $N$ labelled conjugates, with $n,N\ge2$. Only the two singlet projectors $A,B$ acting on three modes enter the matter part $K=A+B-I$ of the Hamiltonian $gK\otimes Z$. The decoded reading $m_N(s)$ is the Gibbs mean of $S\otimes Z$ before decoding, where $S$ exchanges the two active like carriers and $s=g/(k_BT)$.

**Theorem.** Fix $`0<s<\infty`$. Let $n\to\infty$ along any sequence with $N/n^2\to t\in(0,\infty)$. Write $x_+=\max(x,0)$. Then

```math
\boxed{\displaystyle n\,m_N(s)\ \longrightarrow
\tanh s\left(1-\frac{1}{4t}\right)_+^2.}
```

On the lower side a smaller negative signal survives,

```math
\boxed{\displaystyle n^3 m_N(s)\ \longrightarrow
-\frac{2s}{t\cosh s}\qquad (0<t<1/4).}
```

At $t=1/4$ the first limit gives $m_N(s)=o(1/n)$. It leaves the sign and the finer scale at that boundary open. All unscaled readings tend to zero in this joint limit.

Two finite tests have the same asymptotic threshold. The first asks whether $m_N(s)>0$ at a given fixed $s$. The second asks whether $m_N(u)>0$ for **every** $u>0$. For either test let $N_{\rm first}$ be the smallest passing size and $N_{\rm last}$ the largest failing size, over $N\ge2$ at each $n$. Then

$$
\frac{N_{\rm first}}{n^2}\longrightarrow\frac14,\qquad
\frac{N_{\rm last}}{n^2}\longrightarrow\frac14.
$$

This statement allows multiple finite crossings as $N$ varies. The first size positive at *some* sufficiently low temperature is much smaller, $N=n+1$, by the [finite calculation](Neutral.md#4-the-first-imbalance-and-the-temperature-threshold).

## 2. Two exact ratios

Suppress the dependence on $n$ in $D_N$, the matter singlet dimension, and $F_N$, the trace of $S$ on it. The [trace identity](Neutral.md#3-why-the-exchange-trace-is-fixed-by-neutrality) and the two code placements give

```math
D_N=\int_{U(n)}|\mathrm{tr}\,U|^{2N}\,dU,\qquad
(N-1)F_N=n(ND_{N-1}-D_N),\qquad D_0=1.
```

Let $r_{n,N}=D_N/(n^2D_{N-1})$. The code dimension fraction $a$ and the normalized swap trace $w$ satisfy

$$
a=\frac{2D_{N-1}}{D_N}=\frac{2}{n^2r_{n,N}},\qquad
w=\frac{F_N}{D_N}=\frac{n}{N-1}\left(\frac{N}{n^2r_{n,N}}-1\right).
$$

With $B_s=a\cosh(s/n)+(1-a)\cosh s$ the exact reading and the Gibbs probability $f$ of occupying the code are

$$
m_N(s)=\frac{w\sinh s-a\sinh(s/n)}{B_s},\qquad
f=\frac{a\cosh(s/n)}{B_s}.
$$

The sign depends on competition between the swap imbalance outside the code and the prepared response inside it.

## 3. From permutations to adjacent dimensions

[Rains, Theorem 1.1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v5i1r12/pdf/#page=2) gives $q_{n,N}=D_N/N!=\Pr(L_N\le n)$ for the longest increasing subsequence length $L_N$ of a uniform permutation. Realize the permutation as the ranks of successive independent continuous uniform random variables. Appending a variable preserves earlier increasing subsequences, so $q_{n,N}$ is nonincreasing in $N$.

We use the [lower tail of Deuschel and Zeitouni, Theorem 1](https://arxiv.org/pdf/math/9803035#page=4), with the rate in [equation (1.3) and the following display](https://arxiv.org/pdf/math/9803035#page=2). For $`0<y<2`$,

```math
\lim_{N\to\infty}N^{-1}\log\Pr(L_N<y\sqrt N)=-2H_0(y-2),
```

$$
H_0(y-2)=-\frac12+\frac{y^2}{8}+\log\frac{y}{2}
-\left(1+\frac{y^2}{4}\right)\log\frac{2y^2}{4+y^2}.
$$

For each $y>2$, their [upper tail, equation (1.5)](https://arxiv.org/pdf/math/9803035#page=2), gives $\Pr(L_N>y\sqrt N)\le e^{-b_y\sqrt N}$ for some $b_y>0$ and all sufficiently large $N$. All logarithms here are natural.

When $t>1/4$ the moving cutoff $n/\sqrt N$ tends to $t^{-1/2}<2$. Sandwich $q_{n,N}$ between the strict lower-tail probabilities for two fixed cutoffs just below and above that limit, then use continuity. At $t=1/4$ take the lower cutoff up to $2$, where $H_0(0)=0$, and use $q_{n,N}\le1$. At $t<1/4$ take a fixed cutoff strictly between $2$ and $t^{-1/2}$ in the upper-tail bound. In this last case $1-q_{n,N}\le e^{-b n}$ for some $b>0$ eventually.

Linearly interpolate the grid values

$$
\Phi_n(k/n^2)=\frac1{n^2}\log\frac{D_k}{n^{2k}}\qquad(k=0,1,\ldots).
$$

Stirling's formula gives $\Phi_n(N/n^2)\to\Phi(t)$, with

```math
\Phi(t)=
\begin{cases}
t(\log t-1), & 0<t\le 1/4,\\
t(\log t-1)-2tH_0(t^{-1/2}-2), & t>1/4.
\end{cases}
```

This also holds along any interpolated points approaching $t$, since both bracketing grid points have that limit. The upper branch simplifies to

$$
t\log t-\frac14+t\log(4t)+(2t+\tfrac12)\log\frac{2}{4t+1}.
$$

The two derivatives are $\log t$ and $2\log(4t/(4t+1))$, equal at $1/4$.

Taking raw differences of leading log asymptotics could leave an uncontrolled error. Here Cauchy–Schwarz on the Haar integral gives $D_k^2\le D_{k-1}D_{k+1}$, so $\Phi_n$ is convex. Its exact slope between $(N-1)/n^2$ and $N/n^2$ is $\log r_{n,N}$. For fixed $`0<\delta<t`$ and sufficiently large $n$, that slope lies between the slopes from $t-\delta$ to the left endpoint and from the right endpoint to $t+\delta$. Pass to the limit in both bounds and then let $\delta$ decrease to zero. Differentiability gives

```math
\boxed{\displaystyle
r_{n,N}\longrightarrow r(t)=e^{\Phi'(t)}
=\begin{cases}
t,&t\le1/4,\\
\left(\dfrac{4t}{1+4t}\right)^2,&t>1/4 .
\end{cases}}
```

## 4. The signal, the code weight and the threshold

Substitution into the exact ratios gives

```math
n^2a\to\frac2{r(t)},\qquad
nw\to\frac1{r(t)}-\frac1t=\left(1-\frac1{4t}\right)_+^2 .
```

At fixed $s$, $B_s\to\cosh s$ and $na\sinh(s/n)\to0$. This proves the first signal formula. Also

$$
n^2 f\longrightarrow\frac{2}{r(t)\cosh s},\qquad
-\log f=2\log n+\log\frac{r(t)\cosh s}{2}+o(1).
$$

The last quantity measures the surprisal of finding the thermal system in the code. It carries no energy units.

For the smaller signal use the exact conditional probability

$$
h=1-\frac{q_{n,N}}{q_{n,N-1}}
 =1-\frac{D_N}{ND_{N-1}},\qquad
0\le h\le 1-q_{n,N},\qquad
w=\frac{n}{N-1}\frac{h}{1-h}.
$$

Here $h$ is the chance that the next symbol breaks the permutation bound given that the preceding symbols met it. For $t<1/4$, the exponential upper-tail estimate gives $n^3w\to0$, while $n^3a\sinh(s/n)\to2s/t$. This proves the second formula.

To establish the threshold uniformly, write

$$
c_N=\frac{nF_N}{2D_{N-1}}=\frac{n^2N}{2(N-1)}h,\qquad
\tau_n(s)=\frac{n\sinh(s/n)}{\sinh s}.
$$

The sign of the reading is the sign of $c_N-\tau_n(s)$. The function $\sinh x/x$ increases strictly for $x>0$, so $0<\tau_n(s)<1$ and $\lim_{s\downarrow0}\tau_n(s)=1$. Thus the test for every positive $s$ is exactly $c_N\ge1$. For the fixed test $\tau_n(s)\to s/\sinh s>0$ as $n\to\infty$.

* For any fixed $`0<u<1/4`$, all $2\le N\le un^2$ have $c_N\le n^2(1-q_{n,\lfloor un^2\rfloor})\to0$ by monotonicity of $q$ and the exponential estimate. Both tests fail uniformly for large $n$.
* For any fixed $`1/4<v<2`$ and $vn^2\le N\le 2n^2$, $h$ is bounded below by a positive constant eventually. Otherwise a subsequence with $h\to0$ would have a further subsequence with $N/n^2\to t\in[v,2]$. The adjacent ratio gives $h\to1-r(t)/t=(4t-1)^2/(4t+1)^2>0$, a contradiction.
* For $N\ge 2n^2$ the Haar integrand bound $`|\mathrm{tr}\,U|\le n`$ implies $r_{n,N}\le1$ and $h\ge1/2$. Thus $c_N\ge n^2/4\ge1$. Both tests pass, and both also pass on the previous interval for large $n$.

Each test fails at $N=2$ and passes eventually, so both endpoints exist. Letting $u$ and $v$ approach $1/4$ proves the two threshold limits without a monotonicity assumption on $c_N$.

## 5. Finite checks

Run **python -B scaling.py** in this directory with the standard library. The [script](../../collection/Inside-Cycles/scaling.py) uses the [integer determinant recurrence](../../collection/Inside-Cycles/neutral.py) for $D_N$ through $n=32$, $N=512$. It checks the exact sign ratios at every scanned size for seven colour counts. For $s=1$, rational bounds on $\sinh x$ use the series through degree 31 and an upper remainder of twice the next term, valid since successive term ratios are at most $1/6$ on $`0<x\le1`$.

| Colours | First positive at $s=1$ | First positive for every $s>0$ | $n^2/4$ |
|---:|---:|---:|---:|
| 8 | 22 | 23 | 16 |
| 16 | 72 | 74 | 64 |
| 32 | 262 | 265 | 256 |

The [full output](../../collection/Inside-Cycles/scaling.txt) reports last failures within the scanned interval only. Its scaled readings use floating point. For instance at $n=32$, $s=1$ the comparison is

| $N/n^2$ | Quantity | Finite | Limit |
|---:|---|---:|---:|
| $1/8$ | $n^3m_N$ | $-10.42785$ | $-10.36887$ |
| $1/4$ | $nm_N$ | $-0.00126$ | $0$ |
| $3/8$ | $nm_N$ | $0.08153$ | $0.08462$ |
| $1/2$ | $nm_N$ | $0.18766$ | $0.19040$ |

## 6. What physical assumption matters most?

The result uses the Gibbs weights of the **entire globally neutral sector**. The isolated Hamiltonian preserves the code and its complement. A preparation confined to the code gives $m_N(s)=-\tanh(s/n)$ and $nm_N(s)\to-s$ for every $t$. To obtain the other reading one needs the stipulated preparation or a bath that establishes the relative sector populations. Additional energies on spectator modes, local gauge constraints or separate conservation of the sector populations can change the calculation.

Both the number of colours and the number of pairs grow. The parameter $s$ stays fixed in the signal limits. Every finite reading is analytic in $s$. The threshold concerns the competition of state counts as the Hilbert space changes. It supplies no thermal singularity at a fixed physical colour count and no selection rule for that count.

The asymptotic argument is a mathematical proof on paper using the cited probability theorems. The [Lean check](../../collection/Inside-Cycles/Neutral.lean) concerns the finite neutral operator identity.
