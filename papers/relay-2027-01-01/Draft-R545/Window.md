# What does another training count buy?

**Daniel John Murray · Bounded Observer · R545 · 1 January 2027**

[Minimum training length](Timer.md) · [Stationary case](Forecast.md) · [Calculation](window.py) · [Replay](window.txt)

Take a fixed unitary step $U$, unitary probe $S$ and arbitrary fixed initial density matrix $\rho$ in dimension $D\ge2$, including the memory. Write

```math
 p_j=\tfrac14\|(SU^j-U^j S)\sqrt\rho\|_F^2,\qquad
 R(D,M,k)=\sup\frac{p_k}{\sum_{j=1}^M p_j},\qquad k>M\ge D-1 .
```

Take only positive denominators. A zero denominator forces zero future loss by the characteristic equation. The sharp factor on the **training mean** is $MR$.

At the first possible training length $M=D-1$, the [timer argument](Timer.md) gives $R(D,D-1,D)=\binom{2D}D-2$. With **one more training count**, set $C=\binom{2D}D-1$ and $B=\binom{2D}{D-1}$. Then
$$
 \boxed{R(D,D,D+1)=C-B^2/C.}
$$
For instance, the worst multiplier on the mean for a three-state device falls from $36$ to $408/19$. The target also moves forward one count.

## 1. A longer exact range

Write $s=M+1-D$ for the extra training counts and let

```math
 N_s=\frac{s!\,(2D+s)!}{(D+s)!^2},\qquad
 L_s=\frac{N_s-1}{1-1/N_{s-1}}-1 \quad (s\ge1).
```

For the next count, **$R(D,M,M+1)\ge L_s$ always**, with equality in each of the following cases.

* $s=1$ for every $D$.
* $D\ge5s$ for every $s\ge1$.
* The 185 pairs certified by rational arithmetic in [the replay](window.txt), including all $1\le s\le14$ for $D=27$.
* $D=2$ at every training length, by the single sine calculation in [Forecast](Forecast.md). Substitution gives $L_s=(M+1)^2/\sum_{j=1}^M j^2$.

| Dimension | Training through | Predict | Sharp factor on the mean, approximate |
|---|---|---|---|
| 3 | 3 | 4 | 21.47 |
| 6 | 7 | 8 | 739.80 |
| 10 | 14 | 15 | 15,219 |
| 27 | 26 | 27 | $5.0620\times10^{16}$ |
| 27 | 27 | 28 | $3.6878\times10^{15}$ |
| 27 | 31 | 32 | $7.4511\times10^{12}$ |
| 27 | 40 | 41 | $7.7280\times10^9$ |

These are limiting ratios. A prediction of an absolute probability should be capped at one. The extremizing preparations can have very small training and future probabilities.

## 2. An exact optimization for any later count

Fix phases $z_1,\ldots,z_D$ on the unit circle. For $`1\le i<D`$ define a row vector's entries by
$$
 u_{n,i}=h_{n-i}(z_1,\ldots,z_{i+1}),
$$
where $h_j$ sums the monomials of total degree $j$, $h_0=1$ and $h_j=0$ for $j<0$. Stack $u_1,\ldots,u_M$ into $A$. Then

```math
 \boxed{R(D,M,k)=\max_{|z_j|=1} u_k(A^*A)^{-1}u_k^*.}
```

The first $D-1$ rows form a unit lower triangular matrix. The objective is continuous even at coincident phases and a maximum exists. A common phase can be removed.

**Proof.** For distinct phases the scalar sequences $f_n=\sum_\ell w_\ell z_\ell^n$ with $f_0=0$ are exactly the sequences $u_n c$. Indeed, the divided difference of $x^n$ at the first $i+1$ phases is $u_{n,i}$. This follows by taking the divided difference of $1/(1-xt)$, which gives $t^i/\prod_{\ell=1}^{i+1}(1-z_\ell t)$ by induction. Each resulting column lies in the indicated space and triangularity gives independence. Fewer distinct phases can be padded with unused distinct ones. Each entry of the matrix commutator times $\sqrt\rho$ is such a sequence by spectral decomposition. Cauchy–Schwarz in the metric $`A^*A`$ gives the upper bound after summing the entries.

Conversely the maximizing scalar direction is $`c=(A^*A)^{-1}u_k^*`$ when the row is nonzero. For its weights set $T=\sum|w_\ell|$ and choose unit vectors with $|v_\ell|=|\psi_\ell|=\sqrt{|w_\ell|/T}$ and $\bar v_\ell\psi_\ell=w_\ell/T$. Then $`v^*\psi=0`$. The [timer reflection](Timer.md) $`S=I-2vv^*`$ with diagonal $U$ and input $\psi$ gives $p_n=|f_n|^2/T^2$. Distinct tuples are dense, proving the maximum formula. Coincident phases in that formula represent a limit of devices.

**Far beyond a fixed training record.** Let $A_0$ have entries $\binom ni$ for $1\le n\le M$, $`1\le i<D`$. For fixed $D,M$ the sharp asymptotic is

```math
 \lim_{k\to\infty}\frac{R(D,M,k)}{\binom{k}{D-1}^{\,2}}
 =[(A_0^*A_0)^{-1}]_{D-1,D-1}.
```

All phases equal to one give the lower limit. For an upper limit take a converging subsequence of maximizing tuples, removing the common phase so $z_1=1$. All entries satisfy $|u_{k,i}|\le\binom ki$, leaving only the last entry after normalization. If all phases approach one the inverse Gram matrix converges to the displayed one. Otherwise two phases $a,b$ stay apart. With $Z$ the full list,
$$
 (a-b) h_j(Z)=h_{j+1}(Z\setminus b)-h_{j+1}(Z\setminus a)
$$
by generating functions, removing one occurrence each. Thus the last entry is $O(k^{D-2})$ and the normalized objective tends to zero. This proves the limit without a separation assumption.

## 3. Turning the next count into a polynomial problem

Let $P(x)=\prod_\ell(x-z_\ell)$ and write $\int$ for normalized integration on the unit circle. For $k=M+1=D+s$ the objective at this phase tuple equals

```math
 \min_{\substack{q\ \mathrm{monic}\\\deg q=s}}
 \left(\int |Pq|^2-|q(0)|^2-1\right).
```

Indeed the minimum squared coefficient norm of a representation $u_k=\sum_{n=1}^M b_nu_n$ is the Gram objective. At distinct phases this relation means $x^k-\sum b_nx^n$ takes a common value at every phase. Subtract the value to obtain $Pq$. Parseval leaves exactly $\sum|b_n|^2$ after removing the constant and leading terms. The minimum varies continuously since its quadratic part on lower-degree perturbations $v$ is positive definite. A nonzero $Pv$ cannot be constant. The identity therefore extends to collisions.

Rotate so the phase centroid is $-r$, $0\le r\le1$. The arithmetic–geometric mean inequality gives
$$
 |P(e^{it})|^2\le (2+2r\cos t)^D .
$$
For each fixed monic $q$ the resulting upper bound
$$
 F_q(r)=\int (2+2r\cos t)^D |q(e^{it})|^2-|q(0)|^2-1
$$
is convex in $r$. **One polynomial that works at two endpoints works throughout the interval.** Different intervals may use different polynomials. At $r=1$ the majorant is exact, giving our lower bound.

## 4. Solving the coincident case

For weight $W=|1+x|^{2D}$ let $Q_j$ be the monic degree $j$ polynomial orthogonal to lower powers. These are rotated [circular Jacobi polynomials](https://link.springer.com/article/10.1007/s11139-025-01223-2). The needed identities can be checked directly. The coefficient at $x^\ell$ is
$$
 (-1)^{j-\ell}\binom j\ell
 \frac{(D+j-\ell-1)!(D+\ell)!}{(D-1)!(D+j)!}.
$$
Indeed multiply by the moment $\binom{2D}{D+i-\ell}$ for the inner product with $x^i$, $`0\le i<j`$. Apart from the alternating binomial and a common factor, the summand is a product of $j-i-1$ consecutive descending factors from $D+j-\ell-1$ and $i$ from $D+\ell$. This degree $j-1$ polynomial has zero $`j`$th finite difference. Out-of-range moments give zero by the same product. The coefficient magnitudes are bounded by $\binom j\ell$ by pairing factorial factors.

Write $a_j=Q_j(0)=(-1)^jD/(D+j)$, and $`Q_j^*`$ for the polynomial with coefficients reversed and conjugated. Both $Q_j$ and $xQ_{j-1}$ are orthogonal to $x,\ldots,x^{j-1}$. Their difference is $`a_j Q_{j-1}^*`$ because reversal sends the lower powers to the positive powers and $`Q_{j-1}^*(0)=1`$. Orthogonality therefore gives

```math
 \|Q_j\|_W^2=(1-a_j^2)\|Q_{j-1}\|_W^2=N_j
```

starting at $\binom{2D}D$. Write any candidate as $`Q_s+b Q_{s-1}^*+v`$ with $v(0)=0$, $`\deg v<s`$. The three terms are orthogonal. The minimum of $F_q(1)$ is achieved at

```math
 q_*=Q_s+\frac{a_s}{N_{s-1}-1}Q_{s-1}^* .
```

This follows by minimizing $N_s+|b|^2N_{s-1}-|a_s+b|^2-1$. Its value is $L_s$. For $s=1$ this is also the minimum of $C(1+v^2)-2Bv$ for $q=x-v$, giving the opening formula.

## 5. Why the upper bound matches

For $D\ge5s$ we show $`F_{q_*}(0)\le L_s`$. Convexity then settles the whole interval. First,

```math
 N_s>\tfrac{59}{100}\,2^D4^s.
```

For fixed $s$ the ratio $N_s/2^D$ increases for $D\ge5s$, since its successive multiplier is $(2D+s+2)(2D+s+1)/(2(D+s+1)^2)>1$. At $D=5s$ check $s=1,2$ directly. Thereafter the ratio $`(11s)!\,s!/((6s)!^2\,128^s)`$ increases. Cross-multiplication gives
$$
 (s+1)\prod_{i=1}^{11}(11s+i)-128\prod_{i=1}^6(6s+i)^2>0,
$$
whose thirteen coefficients in powers of $s-2$ are all positive, listed by [integer multiplication](window.txt).

Hence $N_{s-1}>N_s>75$. In unweighted circle norm, $`\|Q_j\|^2\le\binom{2j}j`$ by the coefficient bound. Since $\binom{2s}s\le 4^s/2$ and $|a_s|\le1$,

```math
 F_{q_*}(0)\le 2^D\|q_*\|^2-1
 \le 2^D4^s\,\tfrac12(75/74)^2-1
 <N_s-2\le L_s .
```

For the finite certificates the program bisects $[0,1]$ as needed, picks one monic polynomial per interval and checks both endpoint bounds by exact fractions. The $`j`$th Fourier coefficient of the majorant is

```math
 \sum_{\substack{i=j\\ i-j\ \mathrm{even}}}^D
 \binom Di\binom i{(i-j)/2}2^{D-i} r^i
```

by binomial expansion. The correctness of the certificate only uses monicity and these evaluations.

For $s=1$ the remaining cases can also be checked by hand. With $q=x-v$ the bound is $F_q(r)=A(r)(1+v^2)-2B(r)v$. The rows below give breakpoints with one $v$ per successive interval. Substitution at both endpoints of each interval gives at most $136/19$ and $1625/69$ respectively.

| $D$ | $A(r)$ | $B(r)$ | Breakpoints | Values of $v$ |
|---|---|---|---|---|
| 3 | $7+12r^2$ | $12r+3r^3$ | $0,1/10,1/5,2/5,1$ | $0,1/4,2/5,15/19$ |
| 4 | $15+48r^2+6r^4$ | $32r+24r^3$ | $0,1/5,1$ | $0,56/69$ |

For $D=2$, every nonzero scalar sequence above is a multiple of a difference of two powers, so [Forecast](Forecast.md) applies directly.

## 6. Where the argument stops

The conjecture that the coincident value is globally sharp for every next count remains open here outside the proved cases. It is always a strict local maximum modulo common rotation. Write $z_j=-e^{i\epsilon_j}$ with $\sum\epsilon_j=0$. For $f=2+2\cos t$, expanding the product of $2+2\cos(t-\epsilon_j)$ gives uniformly

```math
 |P(e^{it})|^2=f^D-f^{D-1}\sum_j\epsilon_j^2+O(\|\epsilon\|^3)
```

because $f\cos t+2\sin^2t=f$. Testing with $`q_*`$ gives a strictly negative quadratic change. This local statement cannot exclude a distant larger value.

The convex majorant has a real limit. At $r=0$ its minimum for $s\ge1$ is $2^D-1$, already too large at $D=27,s=15$. Failure of this method gives no counterexample. A simple global bound for long windows is
$$
 R(D,M,M+1)\le\frac{(2^D-1)^2}{\lfloor(M+1)/D\rfloor}.
$$
Apply the characteristic equation of $U^q$ at each stride $1\le q\le\lfloor(M+1)/D\rfloor$. The coefficient on the term $i$ strides back has modulus at most $\binom Di$. Weighted Cauchy–Schwarz bounds $p_{M+1}$ by $(2^D-1)\sum_{i=1}^D\binom Di p_{M+1-iq}$. Sum in $q$. For each $i$ these training indices are distinct, with $p_0=0$.

Thus at fixed dimension the sharp next-count factor on the **sum** is of order $1/M$. In fact $N_s=\prod_{i=1}^D(1+D/(s+i))=1+D^2/s+O(s^{-2})$ and $N_s/N_{s-1}=1-D^2/(D+s)^2$. Substitution gives $L_s=(D^2-1)/s+O(s^{-2})$. The next-count factor on the **mean** has lower limit at least $D^2-1$ and upper limit at most $D(2^D-1)^2$. The gap concerns the constant.

Run **python -B window.py** with Python 3.11, NumPy and assertions enabled. The exact checks use integers and rational arithmetic, including 144 checks of the circular Jacobi formulas. The 192 least-squares comparisons and four reflection examples are separate numerical checks. For related continuous-interval extrapolation see [Zhang](https://arxiv.org/abs/2607.10501). No priority claim, formal proof certificate or physical measurement is implied.
