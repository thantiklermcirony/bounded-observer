# How close can noncommuting words come to a reference?

**Daniel John Murray · Bounded Observer R550 · Supplementary mathematics for review**

Suppose the observer can concatenate a finite collection of unitary controls and their inverses. The question is how good the best word can be. It need not be attained. In this setting one can enclose the optimum by finite matrix calculations and then produce an actual word near the certified value.

Three estimates have different costs. Plain powers suffice for convergence. A Chebyshev test improves the rate using only scalar moments. Using the full coordinate moments gives an **inverse-square error bound**, uniform over compact word closures of the same real rank. The word length also depends on the particular controls.

## 1. Data and conventions

Use the R548 finite mixture assumption on the generated words. In setting $t$ of probability $p_t$, a word $w$ acts by $T_t(w)\in U(d)$. Put $\tau=\mathrm{Tr}/d$ and $z_t(w)=\tau(T_t(w))$. All positive-weight settings have the same real single traces on every joined word. Let $r$ denote the normalized bag score. We maximize

```math
f(w)=\tfrac12(1-F(w)),\qquad
F(w)=r(\{w,w\})=\sum_t p_t\mathrm{Re}(z_t(w)^2).
```

Then $0\le f\le1$. If $M=\sup_w f(w)$, the infimum of the R549 defect is $2(1-M)$.

Let $R$ be the real rank of the kernel $`G(u,v)=r(\{u^*v\})`$. In each setting it is the Gram kernel for the real inner product $`\mathrm{Re}\,\tau(X^*Y)`$. Consequently all settings have the same real linear relations among words. Choose orthonormal coordinates $\alpha(w)\in\mathbb R^R$ in the span of one setting. The same coordinates represent every setting by isometries. In particular $`\|\alpha(w)\|=1`$ and $R\le2d^2$.

Let $H$ be the compact group closure of the tuples $`(T_t(w))_t`$ and $\mu$ its probability Haar measure. The coordinate map extends continuously and separates points of $H$ by the common isometries. Left and right multiplication act orthogonally on the coordinate span. The metric

```math
D(x,y)=\|\alpha(x)-\alpha(y)\|
```

is bi-invariant and is the normalized Hilbert–Schmidt distance in **each** setting. The objective extends to a quadratic polynomial on this orbit, so $M=\max_{x\in H} f(x)$.

All needed finite matrices can be obtained from exact real scores. Grow a word basis by multiplying on the left by generators and inverses until the span stops growing. With the identity at length zero, basis words through length $R-1$ suffice and the next length checks invariance. The kernel gives the orthogonal coordinate actions $L_s$ of the letters. On basis words $u_i$ read $`B_{ij}=r(\{u_i,u_j\})`$. For $\alpha(w)=\sum_i c_i\alpha(u_i)$ we have $F(w)=c^TBc$ by real linearity in each setting. No choice of orientation of an imaginary trace is needed.

For every integer $j\ge0$ compute

```math
\int_H \alpha(x)^{\otimes j}\,d\mu(x)
=\Pi_j\alpha(1)^{\otimes j},
\qquad
\Pi_j=\mathrm{proj}_{\bigcap_s\ker(L_s^{\otimes j}-I)} .
\tag{1}
```

Indeed averaging an orthogonal representation gives the orthogonal projection onto its fixed vectors. Being fixed by the letters is equivalent to being fixed by their compact closure. Thus polynomial integrals require finite linear algebra. This statement assumes exact inputs and access to exact ranks. The tensors can be large.

## 2. Two bounds using scalar moments

Let $V_j$ be the real polynomial functions of degree at most $j$ in $\alpha$ restricted to $H$. Put $D_j=\binom{R+j}{j}$. For $h\in V_j$,

```math
\|h\|_\infty^2\le \dim V_j\int h^2\,d\mu\le D_j\int h^2\,d\mu .
\tag{2}
```

To see this, sum the squares of an orthonormal basis at a point. This sum is unchanged by left translation, since translation gives another orthonormal basis of the same space. The constant is its integral, the dimension. Cauchy–Schwarz gives (2). Full support of Haar measure ensures that zero in this norm means zero everywhere.

Write $`m_k=\int f^k\,d\mu`$. For $k\ge1$, (2) applied to $f^k$ gives
$$
m_k\le M^k\le D_{2k}m_k .
$$
Indeed $M^{2k}\le D_{2k}\int f^{2k}\le D_{2k}M^km_k$, and the zero case is immediate. Since the constant term of $f$ can be represented by a multiple of $`\|\alpha\|^2`$, the homogeneous monomial count $\binom{R+2k-1}{2k}$ also works here.

**Chebyshev improvement.** If $m_1=0$ then $M=0$. Otherwise let $T_k$ be the polynomial with $T_k(\cos\theta)=\cos(k\theta)$ and choose the smallest $b>0$ satisfying

```math
\int T_k(2f/b-1)^2\,d\mu\ \le\ 1.
```

This uses only $m_0,\ldots,m_{2k}$. The left side tends to infinity at zero and the choice $b=M$ works. One can find the least feasible point by a polynomial inequality after clearing $b^{2k}$, without assuming monotonicity. Then

```math
\boxed{\quad b\le M\le
 b\cosh^2\!\left(\frac{\mathrm{arcosh}\,\sqrt{D_{2k}}}{2k}\right).\quad}
\tag{3}
```

At a maximum $2M/b-1\ge1$. Equation (2) bounds $T_k(2M/b-1)$ by $\sqrt{D_{2k}}$. Use $T_k(\cosh u)=\cosh(ku)$ to obtain (3). For fixed $R$ the width is $O_R(\log^2(k+1)/k^2)$.

## 3. An inverse-square bound with coordinate moments

For $K\ge0$ compute the largest generalized eigenvalue

```math
\lambda_K=\max_{P\in V_K,\ \int P^2>0}
\frac{\int fP^2\,d\mu}{\int P^2\,d\mu}.
```

In a monomial list use the matrices $\int fP_iP_j$ and $\int P_iP_j$, first removing the null space of the second. This needs coordinate moments only through $2K+2$.

**Theorem.** For $R\ge2$ put $N=\lfloor K/R\rfloor+1$. Then

```math
\boxed{\qquad
\lambda_K\le M\le\min\{1,\lambda_K+60/N^2\}.
\qquad}
\tag{4}
```

For $R=1$ every word is $\pm I$ in each setting and $f=0$. The numerical constant in (4) is a convenient upper bound.

**A quadratic estimate at a maximum.** Fix $x$ with $f(x)=M$ and put $\delta=D(g,1)$. In one setting write $U=T_t(x)$, $V=T_t(g)$, $z=\tau(U)$ and $a_\pm=\tau(U(V^{\pm1}-I))$. Then $|a_\pm|\le\delta$ by Cauchy–Schwarz. Also

```math
|a_++a_-|\le \tau(2I-V-V^*)=\delta^2,
```

since $`2I-V-V^*\ge0`$ and $|\tau(UB)|\le\tau(B)$ for positive $B$. Expanding the two squares yields
$$
|(z+a_+)^2+(z+a_-)^2-2z^2|\le4\delta^2.
$$
Taking real parts and averaging over settings gives
$$
0\le M-\tfrac12(f(xg)+f(xg^{-1}))\le\delta^2 .
\tag{5}
$$
The use of both directions avoids any assumption about a smooth surface containing the maximizer.

**A concentrating polynomial.** For $\cos\theta=\langle\alpha(x),\alpha(y)\rangle$ set
$$
J_N(\cos\theta)=\left|N^{-1}\sum_{\ell=0}^{N-1}e^{i\ell\theta}\right|^2,
\qquad P(y)=J_N(\cos\theta)^R .
$$
This normalized Fejér kernel is a polynomial of degree $N-1$ in $\cos\theta$, so $P\in V_K$. For $y=xg$ we have $\delta=2\sin(\theta/2)$ and the same value of $P$ at $xg^{-1}$. Inversion preserves Haar probability. By (5),

```math
M-\lambda_K\le \frac{\int D(x,y)^2P(y)^2\,d\mu(y)}{\int P(y)^2\,d\mu(y)}.
\tag{6}
```

The polynomial centered at the unknown $x$ is used only in this proof. Computing $\lambda_K$ requires no maximizer.

The geometric sum gives $J_N\le4/(N^2\delta^2)$ for $\delta>0$. On $\delta\le1/N$ we have $J_N\ge8/9$. Indeed expanding the square and using $1-\cos(j\theta)\le j^2(1-\cos\theta)$ gives $1-J_N\le (N^2-1)\delta^2/12$.

**Ball volumes.** Let $v(u)$ be the mass of a closed ball of radius $u>0$ in $H$, independent of its center. For $t\ge1$,
$$
v(tu)\le(1+2t)^R v(u).
$$
Take a maximal collection of points in the larger ball more than $u$ apart. Their radius-$`u`$ balls cover it. Their open Euclidean balls of radius $u/2$ in the ambient $\mathbb R^R$ are disjoint and lie inside the Euclidean ball of radius $(t+1/2)u$. Volume comparison bounds their number. This also applies to finite or disconnected groups.

In (6) the denominator is at least $(8/9)^{2R}v(1/N)$. The region $\delta\le6/N$ contributes at most $36/N^2$ to the ratio. On
$$
6\cdot2^j/N<\delta\le12\cdot2^j/N,\qquad j\ge0,
$$
the ball mass relative to $v(1/N)$ is at most $(25\cdot2^j)^R$. The kernel relative to $8/9$ is at most $1/(8\cdot4^j)$. Thus all remaining contributions total at most
$$
\frac{144}{N^2}\left(\frac{25}{64}\right)^R
\sum_{j\ge0}2^{(2-3R)j}<\frac{24}{N^2}
$$
for $R\ge2$. This proves (4).

**What degree-limited moments can miss.** Even at $R=2$ the inverse-square order is sharp when only the coordinate moments and objective polynomial are given. Take scalar rotations of orders $q=2K+3$ and $4q$, acting on any $d\ge2$. Their orbit coordinates are $(\cos\theta,\sin\theta)$ and $f=\sin^2\theta$. Both uniform orbits integrate every coordinate polynomial through degree $2K+2$ exactly as the full circle does, since all nonconstant Fourier frequencies in that range average to zero. Yet their maxima are $\cos^2(\pi/(2q))$ and one. The difference is of order $1/K^2$. The two generating matrices themselves differ. This is a limitation on the truncated moments only.

## 4. Extracting a finite word

Fix a maximizing polynomial $P$ for $\lambda_K$, normalized by $\int P^2=1$. For $0<\eta\le1$ let
$$
h=(f-\lambda_K+\eta)P^2,\qquad J=2K+2 .
$$
Then $h\in V_J$, $\int h=\eta$ and $`\|h\|_2\le2\sqrt{D_K}`$ by (2). A positive value of $h$ certifies $f>\lambda_K-\eta$.

Let $S$ be a nonempty finite symmetric list of generators with inverses equally weighted. Average a step which stays put half the time and otherwise uses a uniform letter on the left,
$$
(Qh)(x)=\tfrac12 h(x)+\tfrac1{2|S|}\sum_{s\in S}h(sx).
$$
For each tensor order $0\le j\le J$ form the finite symmetric matrix
$$
Q_j=\tfrac12 I+\tfrac1{2|S|}\sum_{s\in S}L_s^{\otimes j}.
$$
Let $\rho$ be the largest eigenvalue strictly below one among these matrices, taking zero if there is none. Their eigenvalues lie in $[0,1]$. On $V_J$ the spectrum of $Q$ is contained in that of their direct sum. Indeed tensor coefficients map onto the polynomial restrictions, and the averaging intertwines the two maps since the letter list is inverse symmetric. On $V_J$ the eigenvalue-one space consists of constants. Equality in averaging forces invariance under each generator, hence under the entire closure. Thus the mean-zero part contracts in $L^2$ by at most $\rho<1$.

Choose any positive integer $l$ satisfying

```math
2\sqrt{D_JD_K}\,\rho^l<\eta .
\tag{7}
```

By (2), $(Q^lh)(1)>0$. This average supplies an actual word of length at most $l$. At each step keep the letter or idle choice with largest remaining conditional average $(Q^{l-1}h)(s)$, continuing from the chosen point and reducing the number of steps. Each value can be computed by the same finite tensor matrices. The average cannot decrease, so the terminal word $w$ satisfies
$$
M-f(w)<60/N^2+\eta .
$$
Its R549 defect exceeds the infimum by less than twice that amount. The length depends on the observed generator actions through $\rho$. There is no asserted uniform gap as the controls vary, or as tensor degree grows.

## 5. A noncommuting example and limits

Take the two-level swap $X$ and $S=\mathrm{diag}(1,i)$. They generate the 32 monomial matrices with fourth-root entries. Indeed $XSX$ phases the other coordinate and the two diagonal generators give all 16 diagonal choices, with another 16 after swapping. The real rank is eight since differences of such matrices isolate each real and imaginary matrix unit. At $\pm I$ the objective is zero, at $\pm iI$ it is one and on every other element it is $1/2$. Hence $P=f(f-1/2)$ has degree at most four and vanishes away from the optimum. Already $\lambda_4=1$. The word $(XS)^2=iI$ attains it. This example has finite closure. In general even $M=1$ guarantees only approximate words.

The argument is conditional on exact R548 mixture data. A mathematical calculation with the invariant measure does not require the laboratory to sample Haar-random controls. Conversely, a small estimated eigenvalue gap or a poorly resolved Gram null space can obstruct numerical certification. Accuracy of those inputs needs its own analysis.

**Prior work.** The polynomial-density Rayleigh quotient is the measure-based method of Lasserre. See [Lasserre on extremal eigenvalues and moments](https://arxiv.org/abs/1907.09784), [Slot and Laurent on a univariate rate](https://arxiv.org/abs/2001.11289), and [de Klerk and Laurent on the inverse-square rate on the sphere](https://arxiv.org/abs/1904.08828). The orbit here can occupy a proper subset of a sphere with singular Haar measure. The argument above uses the common Hilbert–Schmidt orbit, the two-sided estimate (5) and a ball covering to obtain the explicit bound on that orbit. No priority claim is made.

*AI-assisted written proof for independent review. No empirical or formal certification is claimed.*
