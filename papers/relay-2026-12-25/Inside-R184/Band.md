# How wide a spectrum does the cheapest transfer need?

**Daniel John Murray · Bounded Observer · R184 · Sharp bandwidth limit**

[Guide](README.md) · [Mean price](Price.md) · [Fluctuation price](Spread.md) · [Exact checks](band.py) · [Transcript](band.txt)

The best mean launch energy barely distinguishes two links from two hundred. The bandwidth needed to approach that mean retains a precise record of the number of links. Optimizing the bandwidth and optimizing the variance require different spectra once there are at least three links.

## 1. The result

Use the general block model of [Price](Price.md) and notation of [Spread](Spread.md). A perfect transfer across $L\ge2$ links in time $T$ gives a law $\mu$ for $X=(K-\inf\sigma K)T/\hbar$ with

```math
 m_k=\int x^k e^{ix}\,d\mu=0\quad(0\le k<L).
```

Write $`\Lambda=\sup\mathrm{supp}\,\mu-\inf\mathrm{supp}\,\mu`$ for the occupied bandwidth in these units. The physical width is $\hbar\Lambda/T$. Put $`e=\int x\,d\mu-C`$ for the excess above the sharp mean infimum. The constants from the minimizing triangle $`\mu_*`$ on $0,a,b$ are

```math
 v=\int xe^{ix}\,d\mu_*=-Ve^{i\theta},\qquad C=\int x\,d\mu_*+V,\qquad
 D(x)=C(1-\cos x)+B\sin x,\qquad A=-D(\theta)>0 .
```

**Theorem.** Over exact transfers with fixed finite $L$, the following lower limits are sharp.

```math
 \boxed{\begin{aligned}
 L=2\qquad &\lim_{\epsilon\downarrow0}\inf_{0<e<\epsilon}e\Lambda=AV,\\
 L\ge3\qquad &\lim_{\epsilon\downarrow0}\inf_{0<e<\epsilon}e^2\Lambda
             =8(L-2)^2 A V^2 .
 \end{aligned}}                                                     \tag{1}
```

Finite spectra suffice to approach both limits. For $L\ge3$ approaching the sharp fluctuation limit $`e\mathrm{Var}_\mu X\to2AV^2`$ of Spread forces $e^2\Lambda\to\infty$.

## 2. Allocating the excess mean

Write $`U=\sup\mathrm{supp}\,\mu`$. We can use $U$ throughout since $0\le U-\Lambda\le C+e$. Define
$$
 G(x)=x(1-\cos(x-\theta))-D(x),\qquad w(x)=1+\cos(x-\theta).
$$
From [Price §4](Price.md), $G\ge0$ with equality precisely at the three contacts. By the first two phase moments $`\int G\,d\mu=e`$. For fixed $R>2\pi$ put

```math
 p=\mu(x>R),\qquad J=\int_{x>R}x(2-w)\,d\mu,\qquad A_R=\inf_{x>R}G(x).
```

Along any sequence with $e\to0$, [Spread §2](Spread.md) gives $p\le e/A_R$, $A_R\uparrow A$, and

```math
 \int_{x>R}x\,d\mu\to V,\qquad \int_{x>R}xw\,d\mu\to2V .
```

In particular $U\to\infty$. The first integral is at most $Up$, giving the lower bound for two links after $R\to\infty$. The single high node in [Price §5](Price.md) attains it asymptotically. With $Y=2\pi N$ its location is $Y+\theta+O(Y^{-1})$ and mass $V/Y+O(Y^{-2})$ by smooth dependence. Its slack is $A+O(Y^{-1})$, and the low nodes have zero slack.

For more links we need the joint cost of $p$ and $J$. Since
$$
 |D(x)-D(\theta)|\le\sqrt{2(C^2+B^2)(2-w(x))},
$$
Cauchy–Schwarz on the tail gives
$$
 e\ge Ap+J-\sqrt{2(C^2+B^2)pJ/R}
 \ \ge (1-\kappa_R)(Ap+J),\qquad
 \kappa_R=\sqrt{\frac{C^2+B^2}{2AR}} .                                \tag{2}
$$
Use $R$ sufficiently large that $\kappa_R<1$. Then $J=O(e)$. The cutoff remains fixed during each sequence limit and tends to infinity afterwards.

## 3. A polynomial that uses every available cancellation

Take $n=L-2\ge1$. Since $m_2=0$, the second moment obeys

```math
 M_2=\int x^2\,d\mu=\int x^2(2-w)\,d\mu\le 2R^2+UJ .
```

For each fixed $0<\eta<1$, the mean from $x\ge\eta U$ is at most $M_2/(\eta U)\to0$. The interval $`I=\{R<x<\eta U\}`$ therefore carries $`\int_I xw\,d\mu\to2V`$. As $w\le2$, Cauchy–Schwarz gives

```math
 \liminf_{e\to0} p\int_I x^2 w\,d\mu\ge 2V^2 .                         \tag{3}
```

Let $T_n(\cos u)=\cos(nu)$ be the Chebyshev polynomial and set
$$
 q(y)=\frac{1-T_n(1-2y)}{2}=\sin^2(n\arcsin\sqrt y),\qquad 0\le y\le1 .
$$
Then $0\le q\le1$, $q(0)=0$, $q'(0)=n^2$, and $q(y)\le n^2 y$ by the sine addition formula. The polynomial $xq(x/U)$ has powers from 2 through $n+1=L-1$. Thus $`\int xq(x/U)e^{ix}\,d\mu=0`$. Taking its real part after multiplication by $e^{-i\theta}$ gives

```math
 \int x q(x/U) w\,d\mu
 =\int x q(x/U)(2-w)\,d\mu
 \le J+2n^2R^2/U .                                                     \tag{4}
```

On $I$ the left integrand is at least $c_\eta x^2 w/U$ with $c_\eta=\min_{0\le y\le\eta}q(y)/y$, extended continuously at zero. Multiply (4) by $pU$, apply (3), and then let $\eta\downarrow0$. This yields
$$
 \liminf_{e\to0}pUJ\ge 2n^2 V^2 .                                      \tag{5}
$$
Finally $e^2U\ge4A(1-\kappa_R)^2pUJ$ by (2). Taking $R\to\infty$ proves the second lower bound.

If $eM_2\to2AV^2$, (3) forces $\liminf Ap/e\ge1$. Then $J/e$ tends to zero in the iterated limit by (2), while $p/e$ stays bounded. Equation (5) rules out every bounded subsequence of $e^2U$. Thus a transfer attaining the smallest possible variance penalty must allow even greater bandwidth growth.

## 4. A construction for arbitrary nodes

Choose any fixed $`0<y_1<\cdots<y_n=1`$. Let $\lambda_j$ be the weights evaluating a polynomial of degree below $n$ at zero by interpolation on these nodes. By the signs of the Lagrange products, $\lambda_j=(-1)^{j-1}\nu_j$ with $\nu_j>0$. Thus

```math
 \sum_{j=1}^n\lambda_j y_j^k=\mathbf1_{k=0}\quad (0\le k<n).
```

For arbitrary fixed $h>0$ choose $Y=2\pi N$, $r=1/Y$, $Z=hY^2$. Start with the fixed low nodes $0,a,b$ and their three adjustable weights. Add a node at $Y+\alpha$ of weight $u/Y$. Add another $n$ nodes at
$$
 Z_j+\alpha_j,\quad Z_j=2\pi\lfloor Z y_j/(2\pi)\rfloor,\qquad
 \text{weight }u_j Y/Z^2 .
$$
The phases and the positive coefficients $u,u_j$ will be solved for. The intended limits are
$$
 u=V,\quad \alpha=\theta,\qquad
 u_j=V\nu_j/y_j^2,\quad e^{i\alpha_j}=(-1)^j e^{i\theta}.
$$

**Solving the exact equations.** Treat $\xi_j=Z_j/Z$ as independent real parameters near $y_j$ and set $t_j=\xi_j+r^2\alpha_j/h$. Write $\ell_k$ for the phase moments of the three adjustable low masses, and $\ell$ for their sum. The following system is smooth at $r=0$ and represents the desired equations at the permitted values of $Y,Z_j$.

```math
 \begin{aligned}
 1&=\ell+ru+(r^3/h^2)\sum_j u_j,\\
 0&=\ell_0+ru e^{i\alpha}+(r^3/h^2)\sum_j u_j e^{i\alpha_j},\\
 0&=\ell_1+u(1+r\alpha)e^{i\alpha}
       +(r/h)\sum_j u_j t_j e^{i\alpha_j}.
 \end{aligned}
```

For $2\le k\le n+1$, divide $m_k=0$ by $YZ^{k-2}$ to get
$$
 0=\frac{r^{2k-3}}{h^{k-2}}\ell_k
   +u(r/h)^{k-2}(1+r\alpha)^k e^{i\alpha}
   +\sum_j u_j t_j^k e^{i\alpha_j}.                                   \tag{6}
$$
At $r=0,\ \xi_j=y_j$, the first two equations give the triangle weights. The third gives $u e^{i\alpha}=-v$. Equations (6) hold by interpolation. The real Jacobian in the unknowns is block triangular. The low block is invertible by noncollinearity of the triangle. The middle block is the polar coordinate derivative at positive radius. The last block combines $n$ such derivatives with the complex matrix $`(y_j^k)_{k=2,\ldots,n+1}`$, an invertible Vandermonde matrix times a positive diagonal.

The implicit function theorem therefore gives exact positive solutions for all sufficiently large $N$. The actual rounded parameters obey $\xi_j-y_j=O(r^2)$, so all solved parameters change by $O(r)$ from their limiting values. No differentiation of the floor function is required. The $L+2$ distinct nodes realize a block path by [Price §2](Price.md).

**Accounting for the slack.** At the first high node $G(Y+\alpha)=A+O(r)$ since $\alpha-\theta=O(r)$. At the other nodes the leading contribution comes from the odd $j$, for which $2-w$ tends to two. The bounded $D$ term there costs only $O(r^3)$ in total. Hence

```math
 \begin{aligned}
 e&=\frac{AV}{Y}+\frac{2VY}{Z}\sum_{j\ {\rm odd}}\nu_j/y_j+O(Y^{-2}),\\
 \Lambda&=Z+O(1),\qquad M_2=VY\left(1+\sum_j\nu_j\right)+O(1).
 \end{aligned}                                                        \tag{7}
```

The moment estimate follows by multiplying each weight by its squared node.

## 5. Attaining the sharp bandwidth

Take the interior extrema of $q$ and its right endpoint, given by $y_j=\sin^2(j\pi/(2n))$, $1\le j\le n$. Here $q(y_j)=\mathbf1_{j\ {\rm odd}}$, so evaluating the polynomial $q(y)/y$ at zero by interpolation gives
$$
 \sum_{j\ {\rm odd}}\nu_j/y_j=n^2.
$$
Set $h=2n^2/A$. Equation (7) now gives $e=2AV/Y+O(Y^{-2})$ and $e^2\Lambda\to8n^2 A V^2$, proving sharpness in (1).

For this grid $\sum_j\nu_j=2n-1$. Indeed the node polynomial is proportional to $P(y)=(y-1)q'(y)$. The value $\lambda_j=-P(0)/(y_j P'(y_j))$ has magnitude 2 at every interior node and 1 at the endpoint. For the interior nodes differentiate $q'(\sin^2(u/2))=n\sin(nu)/\sin u$ to get $q''(y_j)=n^2(-1)^j/[2y_j(1-y_j)]$. At the endpoint $|q'(1)|=n^2$. These identities include $n=1$. Thus this construction has $`e\mathrm{Var}_\mu X\to4nAV^2`$.

The [replay](band.py) verifies the interpolation and cancellation identities at selected degrees through 32 using exact polynomial arithmetic, including irrational nodes through their power sums. The limit and existence arguments are analytical. The result concerns exact transfer at fixed link count and imposes no cost model for building the required couplings.
