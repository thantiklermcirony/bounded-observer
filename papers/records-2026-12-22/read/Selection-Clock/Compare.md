[All studies](../../ORDER.md) · [Original source](../../collection/Selection-Clock/Compare.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A reader with room for two pairs

[Guide](README.md) · [Finite reserve](Engine.md) · [Long blocks](Matching.md) · [Earlier peak proof](../Locality/Peak.md) · [Numerical comparison](../../collection/Selection-Clock/selection.txt)

Two independent pairs $(X_1,Y_1),(X_2,Y_2)$ come from the same stationary joint count law

$$
P(x,y)=b(x)b(y)e^{NAxy}/Z,\qquad b(x)=2^{-N}\binom N{N(1+x)/2},\qquad A\ge0.
$$

Here $x,y$ are normalized means of $N$ signs in successive redraws. Use the old signs to predict only the order of the two new means. The signed agreement is $D=\mathrm{sgn}[(X_1-X_2)(Y_1-Y_2)]$, zero on ties. Its expectation is Kendall's $\tau_a$. Exchange the agreement bit with an initially fair bit when $D\ne0$. Concretely if they differ, interchange the two $Y$ values and flip the bit. Otherwise do nothing. This involution keeps both multisets. Its probability of one is $(1+\tau_a)/2$.

The likelihood ratio between original and swapped pairings is $\exp[NA(X_1-X_2)(Y_1-Y_2)]$. Thus $\tau_a$ equals their total variation distance by symmetry. For a one-bit output, this exchange also maximizes the bias among permutations protecting both ordered $X$ and the $Y$ bag. In a nontied bag there are two assignments and two initial bit values. The two slots labelled one can take the two largest masses, given by the better assignment twice. Ties supply no bias.

## 1. Different readers choose different strengths

[The finite sum](../../collection/Selection-Clock/selection.py) uses a two-dimensional cumulative distribution to count strict concordances and discordances. For $N=450$ a numerical maximization and grid check put the best candidate near **1.0351012**, yielding $p=0.94361213$. At the certified full-information peak 1.043122863 this device gives 0.94261021. At the historical 1.05 it gives 0.94022985. These finite comparisons are floating point. We do not claim finite-size uniqueness here.

**Scaling theorem.** Every global maximizing coupling for this two-pair gate satisfies, as $N\to\infty$,

$$
A_N=1+\lambda_2/\sqrt N+o(N^{-1/2}),\qquad
\lambda_2\simeq0.746349027.
$$

The corresponding coefficient for full information is about 0.884912405. Both observers approach the transition. The first correction depends on what they can do.

## 2. Proof within the transition window

Set $A=1+\lambda/\sqrt N$. By [the local estimate](../Locality/Peak.md#4-proof-of-the-peak-law), $u=N^{1/4}X_1$ has limiting density $f_\lambda(u)=e^{\lambda u^2-u^4/6}/Z_\lambda$, where $Z_\lambda$ is the integral over the real line. On bounded sets the probability per grid point divided by $2N^{-3/4}$ converges uniformly. There is a common integrable envelope of the form $C\exp(Cu^2-cu^4)$ for bounded $\lambda$, absorbing endpoint powers by reducing $c$.

Use $v=\sqrt N(X_1-X_2)$ of spacing $2/\sqrt N$ at fixed $u$. Given $u,v$ with finite limits, the difference $\sqrt N(Y_1-Y_2)$ tends in law to a normal variable of mean $v$ and variance 2. The conditional means follow by differentiating $\tanh(Ax)$ near zero. The two sets of independent bounded signs give variance tending to 2 and satisfy the triangular array central limit condition. The probability of an exact output tie tends to zero by continuity of the limit. Thus the conditional expectation of $1-D$ tends to $2\Phi(-|v|/\sqrt2)$, including $v=0$, where $\Phi$ is the standard normal distribution function.

The derivative of the conditional mean is bounded below by a positive constant on the entire input range for $A$ near one. The bounded-sign exponential tail estimate therefore bounds the conditional defect by $2e^{-c v^2}$. These bounds justify the double Riemann sum with one density evaluated at $u-vN^{-1/4}$. The grid factor is $N^{-1/4}$ after changing the second coordinate from scaled count to difference. The integral over $v$ is $4/\sqrt\pi$. Consequently, uniformly on compact intervals of $\lambda$,

$$
N^{1/4}(1-\tau_a)\longrightarrow
\frac4{\sqrt\pi}\int f_\lambda^2=
\frac4{\sqrt\pi}\frac{2^{-1/4}Z_{\sqrt2\lambda}}{Z_\lambda^2}.
$$

Compact uniformity follows by the same argument along every convergent parameter sequence. Let $M(\lambda)=E_\lambda u^2$. The log derivative is $\sqrt2 M(\sqrt2\lambda)-2M(\lambda)$, negative on $\lambda\le0$ since $M$ is positive increasing. For positive $\lambda$ it equals $2\lambda[r(\sqrt2\lambda)-r(\lambda)]$, where $r(\lambda)=M(\lambda)/\lambda$. [The previous derivative argument](../Locality/Peak.md) proves $r$ strictly decreases to the full-information optimizer $`\lambda_*`$ and then strictly increases. There is exactly one crossing, in $`(\lambda_*/\sqrt2,\lambda_*)`$. Numerical quadrature gives the stated root and minimum scaled defect 0.520506281.

## 3. Why an optimum cannot escape

Write $d=|A-1|\ge N^{-1/2}$. For $0\le A\le8$, [the outer bound](../Locality/Peak.md) puts at least half the mass in two intervals of radius $C/\sqrt{Nd}$ about the signed typical means. Partition them into $O(1/\sqrt d)$ bins of width at most $a/\sqrt N$, with $a>0$ small. The probability of sharing a bin is at least $c\sqrt d$ by Cauchy–Schwarz. Within a bin the two conditional output laws have relative entropy at most $NA^2(x-x')^2/2$ by Taylor expansion of the binary log partition function. Their total variation is at most $Aa/2$ by Pinsker. For fixed $x,x'$ the comparison of outputs of equal laws has mean zero. Changing one law changes the expectation of a signed comparison by at most twice total variation. Take $a<1/16$. Thus $1-\tau_a\ge c'\sqrt d$ and the scaled loss diverges if $\sqrt N d\to\infty$.

For $A\ge8$, write $v_x=\sqrt{P(Y=\cdot\mid X=x)}$ coordinatewise, $s=\sqrt{\pi}$ for the marginal and $R=E[v_Xv_X^\top]$. The affinity of the paired and swapped laws equals
$$
E[(v_{X_1}^\top v_{X_2})^2]=\mathrm{tr}(R^2)
\ge(s^\top R s)^2\ge(E[v_X^\top s])^4\ge e^{-2 I(X;Y)} .
$$
The last inequality uses Jensen twice on the square root likelihood ratio, with information in nats. Cauchy–Schwarz on the sum and difference of square roots gives $\tau_a\le\sqrt{1-e^{-4I(X;Y)}}$. The previous proof bounds $I$ uniformly in this region. This gives a strictly positive lower bound on loss. For fixed $N$, $\tau_a\to1/2$ as $A\to\infty$ since only two aligned corners survive. A finite global optimum therefore exists for large $N$. The exclusion bounds force every maximizer into a bounded scaled window, and compact convergence forces the stated shift.

This calculation concerns independent pairs, no overlapping stream windows, and a specific one-bit exchange. The [single-history protocol](Matching.md) instead consumes the order within a long path.
