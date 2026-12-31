# A depth requirement even when every pair can meet

[Result](Main.md) · [Filtered information inequality](Orbit.md) · [Numerical examples](tilt.py)

Fix a full-support nonuniform $p$, and let $L=2^t$ for $t$ layers of disjoint pair gates. Write $\delta=R-D_1$ in nats. Assume the total variation error is at most $1-\epsilon$ eventually for some fixed $\epsilon>0$. With constants depending on $p,\epsilon$,
$$
 \delta + O(N^{-1/2})+O(L/N)\ \ge\ \frac{c}{(L\log L)^{3/2}}
$$
for large $L$, with $c>0$. In particular, if the total extra log memory over $ND_1$ is at most $O(\sqrt N)$, then
$$
 \boxed{t\ \ge\ \tfrac13\log_2 N-\log_2\log N-O(1).}
$$
This is a necessary depth. We have no matching upper bound for arbitrary pair circuits. The [line bound](../Draft-R457/Main.md) is stronger on its own geometry. The result here makes no restriction on which pairs can meet.

## Tilt near the original law

Under the stated one-sided memory bound, applying Orbit with $\lambda=1/2$ to the event below gives $0\le\Delta$ and thus $\delta\ge -O(1/\sqrt N)$. Therefore $R\to D_1$ and [Main](Main.md) excludes bounded $L$ on any subsequence. For growing $L$ use [Orbit](Orbit.md) with all input ports, $B=L$, $q=p$, $\lambda=1/L$, $\alpha=1-\lambda$, $s=(L\log L)^{-1/2}$, $\beta=1+s$, $b=\beta/\alpha$. By Chebyshev applied to the ideal sum of independent information values choose $a=H(p)+c_\epsilon/\sqrt N$ so that $P\ge\epsilon/2$. Consequently
$$
 \Delta\le\delta+c_\epsilon/\sqrt N+(L/N)\log(2/\epsilon),\quad
 \frac1N\sum_i e_i(\alpha)\le 2e^g L\Delta .
$$
The crude worst-eigenvalue ratio in Orbit can grow too quickly. The next estimate uses how rarely the extreme values occur under the tilted law.

## Bounding the exceptional eigenvalues

On one cone write $`u=(\tau_\alpha)_S`$ and $`m_0=\mathrm{tr}\,u\log u`$. Mark a local eigenvalue $x$ when
$$
 \log x>m_0+A\sqrt{L\log L}.
$$
Under eigenvalue weights from $u$ the log value is a sum of at most $L$ independent terms of range at most $g$ plus a private constant. Under weights $`u^b/\mathrm{tr}\,u^b`$ the mean increases by at most $(b-1)Lg^2$. Indeed differentiating the mean along the power parameter gives the variance, bounded by $Lg^2$ throughout by independence. Since $b-1\le4/\sqrt{L\log L}$ for large $L$, take $A=4g^2+2g$. The threshold exceeds the tilted mean by at least $2g\sqrt{L\log L}$ for sufficiently large $L$. Hoeffding gives tilted mass at most $L^{-8}$ on the marked set. A cone without ports has no marked mass.

For unmarked pairs, the derivative comparison in Orbit and Jensen's inequality $`\mathrm{tr}\,u^b\ge\exp((b-1)m_0)`$ bound the multiplier by
$$
 b^2\exp((b-1)A\sqrt{L\log L})\le C_p
$$
for a fixed constant. For pairs with at least one marked entry the larger entry is marked. The squared difference of the two tilted square roots is at most that larger tilted probability. Summing against $|V_{xy}|^2$, use row sums one and column sums one to bound these terms by twice the tilted marked mass. Hence, allowing slack,
$$
 \frac1N\sum_i e_i(\beta)\le 2C_p e^g L\Delta +2L^{-8}.
$$

## Inversion

The entropy loss $H(p)-H(p_\beta)$ is at least $c_0s$ for large $L$, since

```math
 \frac{d}{dv}H(p_v)=-v\,\mathrm{Var}_{p_v}(\log p_X)
```

is strictly negative near one. If $\delta\ge c_0 s/2$ the claimed rate bound follows immediately. Otherwise the entropy count gives
$$
 G_d(2 C_p e^g L\Delta +2 L^{-8})\ge c_0s/2.
$$
For small $x$, $G_d(x)\le x\log(e(d^2-1)/x)$. Substituting $x=c_1s/\log L$ with $c_1>0$ sufficiently small gives strictly less than $c_0s/2$ for all sufficiently large $L$. The tail term $2L^{-8}$ is negligible at that scale. Thus $\Delta\ge c/(L\log L)^{3/2}$, proving the first assertion.

If $L>\sqrt N$, the depth conclusion already holds. Otherwise $\delta\le O(1/\sqrt N)$ implies $\Delta\le O(1/\sqrt N)$. Hence $L\log L\ge c' N^{1/3}$, giving the displayed depth bound. For the more general claim with a near-minimal rate and $L$ bounded on a subsequence, [Main](Main.md) rules out that subsequence. The argument charges simultaneous gates by pair layers and assumes no geometry.

## Finite evaluation

The untruncated estimate can also be made more accurate. Keep the exact factor $(\sum_j p_j^\alpha)^{-l}p_{\min}^{-\lambda l}$ when undoing the filter on $l$ measured sites. The exact worst-eigenvalue multiplier in the derivative estimate is at most
$$
 b^2\left(p_{\max}^{\beta-\alpha}\frac{\sum_j p_j^\alpha}{\sum_j p_j^\beta}\right)^l.
$$
Multiplication gives the usable replacement $C=2 b^2(e^{\lambda g}p_{\max}^{\beta-1}/\sum_j p_j^\beta)^L$ in Orbit. The base is at least one. If one knows the mean information directly, set $\lambda=0$, $\omega=\sigma$, $\alpha=1$ and $\Delta=R-\log d+\mathbb E_Q A/N$. In this unfiltered case the leading two can be dropped because $\sqrt{\sigma_S}$ already commutes with the local algebra. [Examples](tilt.txt) use both comparisons. The displayed asymptotic constants are not optimized.
