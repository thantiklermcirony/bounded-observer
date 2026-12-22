[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Weak.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When a gentler measurement wins

[Guide](README.md) · [Visibility](Visibility.md) · [One-port design](../Local-Gravity/OnePort.md) · [Independent checks](../../collection/Material-Time/weak.txt)

A large phase shift is not always informative. The incoming clock fluctuations also drive the register. At large Gaussian noise, keeping the original pulse makes the contrast exponentially small. Reducing the pulse makes it fall as an inverse power instead. The same register can then extract the right order of information per copy for distinguishing the two equal-mean clock records.

## 1. Choose a phase before running

Use (2) of [Visibility](Visibility.md) with limiting gain $r=1$ and $z$ the variance of the additive incoming fluctuation in the calibrated clock difference. Fix it from an independent calibration. For a given pulse area $\theta>0$ use $\varphi=\tfrac52\arctan(\theta)-\theta/2$. The contrast is
$$
 C(\theta,z)=\frac{3\theta^2}{8(1+\theta^2)^{5/4}} e^{-z\theta^2/2}.
$$
With $u=\theta^2$, the logarithmic derivative in $u$ has the sign of $4-(1+2z)u-2zu^2$. There is one maximum,

```math
 \boxed{u_*=\frac{8}{1+2z+\sqrt{(1+2z)^2+32z}},\qquad
        \theta_*=\sqrt{u_*}.}
```

At $z=0$ this gives the earlier area two. At $z\to\infty$, $`\theta_*^2\sim2/z`$ and

```math
 z C(\theta_*,z)\longrightarrow 3/(4e).
```

If $r$ is known exactly and differs from one, optimize in $|\theta r|$ with $z$ replaced by $z/r^2$ and use the calibrated phase from Visibility. In the increasing-noise, small-$`H`$ regime $r=1+O(H)$ after the first two limits. Inserting $`\theta_*(z)`$ with the limiting phase changes the leading contrast by a relative $o(1)$, since the ratio of the algebraic prefactors tends to one and the phase mismatch tends to zero. No uniform finite-$`x`$ error over $H,N$ is assumed.

## 2. Keep the direct linear alternative honest

Use the same four preparations as [OnePort](../Local-Gravity/OnePort.md) with displacements $\pm a$, $a=\pi/4$. At the new area the two phases are still $\varphi$ and $\varphi-\pi/2$. For the direct receiver $X=gQ+Z$ with fixed positive gain and common independent additive noise, at $w=g\theta$ the two characteristic differences are
$$
 -\frac{w^4}{16}e^{-w^2/4}F,\qquad
 2i\sin(wa)e^{-w^2/4}F,\qquad F=\mathbb E e^{i\theta Z}.
$$
Thus the click differences obey
$$
 D_{\rm odd}=R(w) C,\qquad R(w)=32\sin(\pi w/4)/w^4 .
$$
For $0<\theta\le2$ and $0.9\le g\le1.1$ this ratio still exceeds 1.3. Indeed $\sin t/t$ decreases on $(0,\pi)$, as differentiation and $\sin t-t\cos t>0$ show. Hence the minimum over this range is at $w=2.2$, where the earlier bound applies. Common noise still cancels from the null relation. A hidden squaring stage, a port observing the idle field, gain drift across groups or different phase errors can invalidate this test.

## 3. A revised count rule

Choose a positive conservative lower bound $C_{\min}$ for the alternative's contrast after including the known noise and any certified model errors, and require its parity symmetry. Take
$$
 A=1+1/1.3^2,\qquad
 N_{\rm group}=\left\lceil4A\log(100)/C_{\min}^2\right\rceil .
$$
Use four independent groups of that size and reject the specified linear alternative if
$$
 \min(\widehat C,\widehat C-\widehat D_{\rm odd}/1.3)>C_{\min}/2 .
$$
For a true linear gain, one fixed combination $\widehat C-\widehat D_{\rm odd}/R$ has expectation zero. The rule requires it to exceed the same cutoff. Under the clock alternative both endpoint combinations have mean at least $C_{\min}$. The bounded independent trial estimate of [OnePort](../Local-Gravity/OnePort.md) gives false rejection at most 1% and power at least 98%. These are sufficient sample sizes. Use independent calibration, randomized masked trials, fresh mixture coins and a fixed analysis without selective exclusions. The [numerical table](../../collection/Material-Time/weak.txt) uses the exact limiting alternative as the assumed lower value for illustration, without margin for finite-regulator errors. It is not a practical experimental guarantee.

When $z$ is large the sufficient count using the optimized pulse is of order $z^2$. In the independent-width example with fixed $\rho$, $z\sim\rho^2\mathcal C/H^2$, so this count grows as $H^{-4}$. Holding the pulse at two in this same count formula instead introduces a factor $e^{4z}$. A zero lower contrast bound gives no finite trial count by this method.

## 4. How much information can any decoding of the noisy scalar recover?

This section concerns the narrower task of deciding which of the two equal-mean preparations generated an independent sequence of **scalar clock outputs**. It does not lower-bound the cost of rejecting every alternative physics model or measurements with additional access to the apparatus.

Let $R=Q^2-1/2$ have either the middle or mixture law. Observe $`R+\sqrt z\,G`$ where $G$ is an independent standard normal. Scale by $\sqrt z$ and write $\epsilon=z^{-1/2}$. With $\phi$ the standard normal density, the rescaled densities are $p_\epsilon(y)=\mathbb E\phi(y-\epsilon R)$. The two laws have a common mean one and second moments differing by $3/2$. Their Hellinger affinity obeys

```math
 \boxed{\int\sqrt{p_{\epsilon,1}p_{\epsilon,c}}\,dy
   =1-\frac{9}{64z^2}+o(z^{-2}).} \tag{1}
```

To see this, put $s_\epsilon=\sqrt{p_\epsilon}$. At $\epsilon=0$ the first two derivatives are

```math
 s'_0=\sqrt\phi\,m_1 y/2,\qquad
 s''_0=\sqrt\phi\left[m_2(y^2-1)/2-m_1^2 y^2/4\right]
```

with $m_j=\mathbb E R^j$. The two square roots differ to leading order by $`\epsilon^2\sqrt\phi\,\Delta m_2(y^2-1)/4`$. Since $\int\phi(y)(y^2-1)^2dy=2$ and one minus affinity is half the squared $L^2$ distance of the square roots, (1) follows.

For the Taylor step it suffices that $\mathbb E R^4<\infty$. On compact $y$ intervals dominated convergence gives continuous pointwise derivatives and denominators bounded away from zero near $\epsilon=0$. In the tails, $`p'_\epsilon/p_\epsilon`$ and $`p''_\epsilon/p_\epsilon`$ are the conditional expectations of $RG$ and $R^2(G^2-1)$ given $y=G+\epsilon R$. Thus the integral of $`|s''_\epsilon|^2`$ over $|y|>M$ is bounded by a constant times

```math
 \mathbb E\!\left[R^4\big((G^2-1)^2+G^4\big)
          \mathbf 1_{\{|G|+|R|>M\}}\right]
```

uniformly for $|\epsilon|\le1$, by conditional Jensen. This tends to zero, giving $L^2$ continuity at zero of the second derivative and the required integral Taylor remainder.

Affinities multiply for independent copies. Total variation is at most the square root of one minus squared affinity by Cauchy–Schwarz. Hence with $o(z^2)$ independent copies the optimal accuracy for two equally likely preparation labels tends to one half, even before digitizing the scalar. The one-bit phase measurement has gap asymptotic to $3/(4ez)$, so a sample mean compared to the midpoint of the known click probabilities succeeds to any fixed desired error with $O(z^2)$ copies. This matches the order of the full scalar observation. It does not imply that one bit is a sufficient statistic or that the leading constants coincide.
