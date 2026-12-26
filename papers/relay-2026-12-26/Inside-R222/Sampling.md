# How many quiet readings count?

**R222 · From ideal probabilities to a conditional experimental statement**

[Guide](README.md) · [Passive flag](Port.md) · [Active bound](Feedback.md) · [Ticks](Ticks.md)

## 1 · A one-sided guarantee

Run $m$ independent, identically calibrated launches, at fresh uniform ages in $[0,2T]$. Count all launches. Use the flag with efficiency factor $\nu=1$ for the entangled test or $\nu=d/(d+1)$ for randomized labels. The probability of zero flags is $(1-\nu\bar p)^m$. Fix $m$ in advance and choose $0<\alpha<1$. With zero flags report

```math
 P=\min\{1,(1-\alpha^{1/m})/\nu\}.
```

With any flag report the trivial upper bound one for this rule. For any fixed world the probability this procedure understates $\bar p$ is at most $\alpha$. This is a coverage statement across repetitions. It assigns no posterior probability to the world. A stopping or selection rule needs its own coverage analysis.

Under the hypotheses of [Feedback](Feedback.md), one explicit bound is

```math
 |\Delta\Pr|\le
 \min\{1,\ 8NB,\ 36N^2\sqrt{rDP},\ 160N^{5/3}(BDP)^{1/3}\}.
```

For the last coefficient use $18(4+2\sqrt2+2)<160$ in the small regime of section 5, and the first two bounds elsewhere. The event of coverage gives this bound **simultaneously** for all the allowed readers, even if a reader is chosen after inspecting the data. The bound presumes the same stationary world in later trials and a genuine upper bound on the launch mean energy or visible frequency count for the term used.

In particular for error $\epsilon\in(0,1)$, a sufficient zero-flag sample size is the ceiling of

```math
 \frac{D\log(1/\alpha)}{\nu}
 \min\{36^2 r N^4/\epsilon^2,\ 160^3 B N^5/\epsilon^3\}.
```

Omit unavailable terms. If $8NB\le\epsilon$ no flags are needed. In the two-label family of [Echo](Echo.md) with $s=N$ and perfect contrast, even a 95 percent chance of one passive flag takes order $N^5$ launches at fixed bounded launch budget. For $D$ growing the single exceptional component gives order $DN^5$. This tests the cost of this particular certificate. Measuring a phase directly or choosing resonant times targets other information.

## 2 · What if the clock is imperfect?

A physical trigger need only dominate uniform sampling by a known fraction $c>0$ in the checking interval. A density at least $c/(2T)$ there suffices, even with an arbitrary tail. Then replace $\nu$ by $c\nu$. An independent exponential delay of mean $2T$ works with $c=e^{-1}$. A detection lower bound for true flags may likewise multiply the efficiency, provided missed events and preparation errors are actually covered by that bound. A time distribution correlated with the signal under test is not automatically valid.

For a different implementation round a uniform draw to the nearest of $L$ equal-cell midpoints, with additional timing error of root mean square at most $\sigma$. If $P_{\rm run}$ bounds the actual mean normalized flag probability for that schedule then

$$
 \sqrt{\bar p}\le \sqrt{P_{\rm run}}+2B/L+2E\sigma.
$$

Use the coupling just described. The normalized matrix residual $R/\sqrt D$ is $2E$-Lipschitz in Hilbert–Schmidt norm by Feedback section 4. Apply the triangle inequality in mean square. This requires a valid calibration of the joint schedule and measurement. More repetitions cannot undo unknown systematic errors. An adaptive policy with many distinct possible contact times is bounded by the number of intervals on its **combined** preset grid, which can exceed the count on one realized branch.

## 3 · Exact zero and arbitrarily late failure

If $H\ge0$ then exact $\bar p=0$ on any nonempty open age interval forces global factorization. Continuity gives zero residual there. Each entry of $R(z)$ is holomorphic for $`\mathrm{Im}\,z<0`$, continuous up to the real line by spectral integration against a finite complex measure. Reflect across the zero interval by conjugation. The joined function is holomorphic there by splitting triangles across the interval and applying Morera's theorem. It vanishes identically by the identity theorem. Take real boundary values and apply [Port](Port.md).

There is no stable infinite-time inference of this form. With two label energies $0,\delta$ we have $p(t)=\sin^2(\delta t/2)$, with mean asymptotic to $\delta^2 T^2/3$ on the finite interval as $\delta\to0$. The flag becomes certain at $\pi/\delta$. The operational theorem specifies the time and resources of the prediction.
