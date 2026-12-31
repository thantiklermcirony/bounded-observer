# How many levels still pair when the readings are imperfect?

**R487 · Written stability theorem**

[Exact inference](Main.md) · [A less demanding prediction](Forecast.md) · [Code](near.py) · [Results](near.txt) · [Selected algebra](Stable.lean)

Keep the finite tracial model and the averaged probabilities $y_n$ from [the forecast](Forecast.md). Let $L\ge3$, $\theta=\pi/L$, $c=\cos\theta$, $A=(1-c)^{-2}$, $B=4cA$. Define
$$
\varepsilon=1-A(y_2-y_0)+By_1,\qquad K=\frac{L^2(1-c)}{L^2(1-c)-4}.
$$
Then $\varepsilon\ge0$. For any tolerance $`0<t\le1`$, a fraction at least

```math
\boxed{\max\{0,1-\sqrt{(1+K)\varepsilon}-K\varepsilon/t^2\}}
```

of all register eigenvalues, counted with multiplicity, can be placed in disjoint pairs whose smaller angular separation differs from $\theta$ by at most $t\theta$. No upper bound on $h$ enters. These are eigenvalues of $V$. This does not identify their eigenvectors, the visit, the full Hamiltonian or a spacetime geometry.

For $L=4$ and $t=0.1$ a certified $\varepsilon\le10^{-4}$ guarantees over 90% of the levels. The illustrative 0.001 intervals in the forecast are far too loose for this conclusion. A surviving fraction gives a spectral statement on a subspace. An odd register with just one idle level defeats any claim of exact even dimension from a fixed nonzero measurement tolerance.

## 1. Use the midpoint

With $M,D,C$ as in the forecast, put $`\delta=\|D\|^2=y_0/2`$, $N=T^L M$, $u=\langle M,N\rangle$. Both $M,N$ are positive contractions of trace $h$. We have $M-M^2=D^2$, $`\|M\|^2=1-\delta`$, and $u\ge0$. Let $r$ be the nonnegative polynomial of [the main proof](Main.md) and $`\rho=\int r\,d\mu_M`$. Direct expansion gives
$$
\varepsilon-(\rho+u+\delta)
=A(\delta-\langle D,T^2D\rangle)+B(\delta+\langle D,TD\rangle)\ge0 .
$$
Only norm preservation was used for the last inequality.

**A rejected approach.** Using the mean of the two separate autocorrelation deficits $z_n=1-(\langle P,T^nP\rangle+\langle Q,T^n Q\rangle)/2$ led to a false comparison $1-Az_2+Bz_1\le 1-Ay_2+By_1+A(1+2c^2)y_0$. Set $h=2$, take a visit that swaps carrier and register, tick Pauli $Z$, and $L=3$. Then the proposed comparison reads $9\le8.5$. [The regression check](near.txt) keeps this failure.

## 2. Charge spectral displacement to the polynomial

For $0\le\phi\le\pi$, write $x=\cos\phi$, $v=\phi/\theta$, $z=(1-x)/(1-c)$ and $\lambda=L^2(1-c)/2-2$. We use
$$
(1-\cos L\phi)(v-1)^2\le K r(x),\qquad K=(2+\lambda)/\lambda .
$$
Here $1/4\le\lambda<1/2$. Indeed $L^2(1-c)=2L^2\sin^2(\pi/(2L))$ increases from $9/2$ toward $\pi^2/2$ because $\sin t/t$ decreases on this interval.

In the product from the main proof write $a_j=(1-b_j)/(1-c)$. The smallest remaining root in the $z$ variable is $`a_*=(1+2c)^2\ge4`$. The product is $\prod_j(1-z/a_j)$ and $\sum_j 1/a_j=\lambda$ by differentiation at $z=0$ using $T_L'(1)=L^2$. For $`0\le z\le a_*`$ the product is at most $1/(1+\lambda z)$ by bounding each factor by $1/(1+z/a_j)$ and expanding the denominator. Consequently
$$
r(x)\ge2(1-z)^2\lambda z/(1+\lambda z).
$$

* For $0\le v\le1$, the second derivative of $z(v)$ is at least $\theta^2 c/(1-c)\ge1$. The chord bound applied to $z(v)-v^2/2$ gives $z\le v-v(1-v)/2$. Hence $(1-z)^2\ge(1-v)^2(1+\lambda z)$. Now $1-\cos L\phi\le L^2(1-c)z$ by the multiple-angle sine inequality. This gives the claim.
* For $v\ge1$, $z\ge v$. Indeed $(1-\cos\phi)/\phi$ has its minimum on $[\theta,\pi]$ at an endpoint since the numerator of its derivative increases and then decreases. The smaller endpoint value is at $\theta$ by convexity of $1-\cos t$ on $[0,\pi/2]$. Up to $`z=a_*`$ the previous bound and $1-\cos L\phi\le2$ suffice since $(1+\lambda z)/(\lambda z)\le K$.
* Beyond $`a_*`$ we have $r(x)\ge2(1-z)^2-2\ge16(1-z)^2/9$, which suffices as well.

## 3. Keep most of the pairings

Use the eigenbasis of $V$ with smaller phase differences $\phi_{ij}$. Define symmetric weights

```math
w_{ij}=\|(M-N)_{ij}\|_{\rm HS}^2/(2h).
```

They sum to $1-\delta-u$. They are exactly the block weights of $M$ multiplied by $1-\cos(L\phi_{ij})$. Thus $\sum w_{ij}(\phi_{ij}/\theta-1)^2\le K\rho$.

The sum of absolute differences of row masses from $1/h$ is at most $\delta+\sqrt u$. To see this, both $M,N$ have carrier partial trace $I_h$ as for $P,Q$. In the expansion of $(M-N)^2$, replacing $M^2,N^2$ by $M,N$ costs total mass $\delta$, by positivity of the two defects. For the cross products the absolute diagonal block traces sum to at most the trace norm, by choosing a phase per block. Also

```math
\|MN\|_1\le\|\sqrt M\|_{\rm HS}\|\sqrt M N\|_{\rm HS}
\le h\sqrt u ,
```

using $N^2\le N$.

Trim excess row mass above $1/h$, reducing each entry and its transpose equally. Each step costs at most twice its row's excess and no other row increases. The mass left is at least $1-\delta-\sqrt u$ because the initial shortfall plus twice the excess equals the total absolute error.

Choose a uniform random origin for the alternating sectors of width $\theta$. An edge of relative separation $v$ lands on the same color with probability at most $|v-1|$, by comparing its endpoint with the position exactly one sector away. Hence some origin discards at most $\sqrt{K\rho}$ mass by Cauchy–Schwarz. Remove also the edges beyond tolerance, losing at most $K\rho/t^2$. The remaining graph is bipartite with row capacity $1/h$. A vertex cover of size $s$ can cover at most $2s/h$ total symmetric mass. By the bipartite matching theorem the maximum matching has the size of a minimum vertex cover, so its fraction of covered vertices is at least the remaining mass. Equivalently apply Hall after padding the smaller neighborhood deficits with dummy vertices.

Finally, for $\varepsilon\le1$,
$$
\delta+\sqrt u+\sqrt{K\rho}
\le\delta+\sqrt{(1+K)(\varepsilon-\delta)}
\le\sqrt{(1+K)\varepsilon}
$$
by Cauchy–Schwarz and $\sqrt{1+K}\ge2$. For larger errors the bound is vacuous. [The checks](near.txt) compare with a maximum matching calculated by direct enumeration on small devices. The argument remains a written proof with selected algebra formalized.
