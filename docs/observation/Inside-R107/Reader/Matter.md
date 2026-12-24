[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R107/Reader/Matter.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# When the same readings admit a different gravitational explanation

[R107](../README.md) · [Volume inversion](README.md) · [Independent sky check](../Ages/README.md) · [Calculations](../../../../papers/observation-2026-12-24/Inside-R107/Reader/matter.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R107/Reader/matter.txt)

The three-reading decision separates a linear volume from a curved volume in the stated bands. The further conclusion that the gravity law was a shifted square or a trigonometric function used a known source. We can isolate that assumption exactly.

## 1. Two histories with every geometric reading in common

Use $6\pi G_{\rm N}=1$, a flat homogeneous metric and $H=\dot V/(3V)$. With $\rho_c=1/\lambda^2$, the trigonometric gravity model and stiff matter $\rho_s=D/V^2$ give

```math
\frac94 H^2=\rho_s(1-\rho_s/\rho_c),\qquad
V=\sqrt{D/\rho_c}\sqrt{1+Y^2},\qquad
Y=2(\tau-\tau_*)/\lambda .
```

This follows from $\dot V/V=-g'$ and $\rho_s=g=\sin^2(\lambda p_V)/\lambda^2$.

Now take the ordinary Einstein square $g=p_V^2$, and instead put $x=\rho_s/\rho_c$ and
$$
\rho_{\rm eff}=\rho_c(x-x^2),\qquad
P_{\rm eff}=\rho_c(x-3x^2).
$$
Since $x\propto V^{-2}$, the effective pressure is exactly $-d(V\rho_{\rm eff})/dV$. The first equation for $H^2$ is the same, and so is the second equation from the Hamilton system, including at the turn. Directly,
$$
H=\frac{2Y}{3\lambda(1+Y^2)},\qquad
\dot H=\frac{4(1-Y^2)}{3\lambda^2(1+Y^2)^2}
=-\frac23(\rho_{\rm eff}+P_{\rm eff}).
$$
Thus every metric-only geometric recording of this unloaded history can agree. A common *test* Maxwell state also agrees. We have not included the measuring device or extra radiation in this particular equivalence. Additional interactions with the material sourcing the expansion can break it.

The price is substantial. $\rho_{\rm eff}+P_{\rm eff}=2\rho_c x(1-2x)<0$ for $|Y|<1$. Ordinary matter obeying the null energy condition cannot produce this interval in spatially flat Einstein gravity. A canonical minimally coupled scalar has $\rho+P=\dot\phi^2\ge0$, so it cannot do this at the minimum. The effective stress here is a homogeneous countermodel, with no claim of stable microscopic matter near the turn.

## 2. A stronger ambiguity on a purely expanding interval

On any compact subinterval of $Y>1$ one can realize precisely this metric in ordinary Einstein gravity using a canonical scalar with nonnegative potential. Choose

```math
\phi(Y)=\phi_*+\frac1{\sqrt2}\int_{Y_*}^Y\frac{\sqrt{z^2-1}}{1+z^2}\,dz,\qquad
U(\phi(Y))=\frac{\rho_c}{(1+Y^2)^2}.
```

It is strictly monotone there. Then $\dot\phi^2/2=\rho_c(Y^2-1)/(1+Y^2)^2$ and the sum and difference with $U$ give exactly $\rho_{\rm eff},P_{\rm eff}$. Energy conservation and nonzero $\dot\phi$ give the scalar field equation. This comparison does not use negative kinetic energy on that interval. It need not extend through the turn.

For example the three instants $Y=1.1,3,4.9$ all lie here. The spacing 1.9 is just outside the uniform Reader band, yet the exact $Q$ is still above the decision threshold. For a triple strictly inside that band with $Y>1$ at every point, $w-v>1$ would be required, impossible for $w\le3,v\ge2$. The endpoint $w=3,v=2$ reaches $Y=1$. The example shows how little an extension beyond the tested domain would establish about the gravity law alone.

## 3. What would break this ambiguity?

Within the stated flat Einstein background equations and nonnegative $\rho+P$, $H$ is nonincreasing. More generally this gives a **finite**, derivative-free restriction on the already measured means. Equal proper steps imply
$$
R_1^2\ge R_0 R_2,\qquad
m_1^2\le m_0m_2
$$
because $\log R$ is concave and $m=b/R^2$. If all reading errors have relative magnitude at most $e<1$, a measured ratio
$$
\frac{\widehat m_1^2}{\widehat m_0\widehat m_2}>
\left(\frac{1+e}{1-e}\right)^2
$$
excludes that entire class of sources on this interval, subject to the clock, flux and geometry assumptions.

For B the true cubed ratio is
$$
\left(\frac{m_1^2}{m_0 m_2}\right)^3
=1+\frac{v^2(v^2+2-2w^2)}{(1+w^2)^2}.
$$
Thus some triples give an exclusion even with finite errors and unknown equation of state. Others discriminate the two templates yet give no such exclusion. At $w=0,v=2$ the ratio is $5^{2/3}$, whereas at $w=3,v=2$ it is $(52/100)^{1/3}$. In particular raw positive curvature of $V$ is not enough. The second test asks for positive curvature of **log volume**, a much stronger condition.

This provides a check against a wider competitor without supposing that all of Einstein gravity consists of one massless scalar. It allows no inference that an observed violation would uniquely prove the proposed turning law. Spatial curvature, violation of the energy condition, gain or timing errors and changes to the field response would have to be checked independently.

## 4. A second flag in the same pass

The three stored Fourier bins admit both decisions. If desired add a blank bit, use a second commuting control in the same write interval and flip it precisely when $`\widehat m_1^2>1.02\,\widehat m_0\widehat m_2`$, with no flip if any bin vanishes. The sum of the two positive gate terms has norm at most $2\pi\max f$, far inside the existing bounds on $U$ and its derivatives. The two flags depend on the same bins, so **no extra three-bin probability penalty** is needed.

For $|w|\le1.5$, $2\le v\le3$ the true cubed ratio is at least $1+6/(3.25)^2>1.56$. Its cube root exceeds 1.15. At $e=0.003$ the error multiplier in either direction is below 1.013. Thus the flag is set on all these turning templates within the same one-pass error budget. A flat Einstein history with nonnegative $\rho+P$ cannot set this flag on a good reading. This last statement extends beyond the two templates **when the same reading tolerances hold**. For instance the pointer proof still works on any such background with $1/2\le R\le3$, $1\le b\le2$, the stated homogeneous Maxwell state and $|(\log m)'|\le4$ in the sampling windows. Here the template is the actual curve. No assertion of those bounds for arbitrary matter is needed.
