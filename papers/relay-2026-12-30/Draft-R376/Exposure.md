# Where a real source can fail the clock test

**R376 · Empirical boundary and an inequality without separate balance**

[Order theorem](Order.md) · [Numerical checks](offbalance.py) · [Results](offbalance.txt)

The assumption most in need of a test is that the observed jumps separately balance the loss associated with them. Stationarity of the full apparatus does not imply this. Here are two ways to expose a failure. Both work for a stationary finite Markov quantum system. One uses a short-delay intensity measurement. The other uses only event order.

## 1. A short-delay check on published evidence

Write $\rho$ for the stationary state of the total generator $F=D+J-K$ on observables. Put $k=J I$, $K X=(kX+Xk)/2$, $`\sigma=J_*(\rho)`$ and $`b=\mathrm{Tr}\,\sigma>0`$. The post-event state is $\sigma/b$. With the self-count excluded, the normalized conditional rate immediately following an event is
$$
 g^{(2)}(0^+)=\frac{\mathrm{Tr}(k\sigma)}{b^2}.
$$
Indeed the conditional rate at positive delay $t$, allowing all intervening events, is $\mathrm{Tr}(\sigma e^{tF}k)/b$. This is a conditional rate divided by the ordinary rate in the displayed limit. It is **not** the probability of two simultaneous events or the third-ring probability.

If $`\sigma=K_*(\rho)`$, then

```math
 g^{(2)}(0^+)=\mathrm{Tr}(\rho k^2)/b^2
 =1+\mathrm{Var}_\rho(k)/b^2\ge1.
```

For the imbalance $`\Delta=\sigma-K_*(\rho)`$ one therefore has, without assuming separate balance,

```math
 -\mathrm{Tr}(k\Delta)/b^2
 =1+\mathrm{Var}_\rho(k)/b^2-g^{(2)}(0^+)
 \ge1-g^{(2)}(0^+).
```

[Kim and colleagues, Nature Communications (2024), Figure 4c](https://www.nature.com/articles/s41467-024-50653-x) report a two-level fit of $g^{(2)}(0)=0.40\pm0.02$ for a selected emission line under continuous-wave excitation. Taking their fitted value as the stationary zero-delay limit gives a minimum signed intensity discrepancy of **0.60** at the central estimate, or **0.58** at the upper end of the quoted interval. This dimensionless projection is not a trace distance. No assumption about the statistical interpretation of the quoted uncertainty is needed for that arithmetic.

This is a negative control. The reported fit is incompatible with treating that detected emission channel as a separately balanced source if the indicated ideal measurement model applies. Antibunching in resonance fluorescence is long established, for example in [Kimble, Dagenais and Mandel (1977)](https://doi.org/10.1103/PhysRevLett.39.691). The deduction here identifies exactly where the model assumption enters. We have not refitted the raw counts. Dead time, detector response, filtering, background, bin widths, pulsed excitation or a difference between the recorded and modelled jumps must be addressed before interpreting any particular apparatus. The cited group did not perform our label or sign tests. This comparison supplies no positive evidence for the programme as a whole.

## 2. A test with no external stopwatch

Keep total stationarity, transience and the definitions $Y,S,G$ from [Order](Order.md). Now $D$ can fail to preserve $\rho$ and the observed jumps can be unbalanced. Since $`D_*(\rho)=-\Delta`$, we still have $S'=-bG$. With $Z=Y-GI$ define
$$
 L(t)=\tfrac12\left[\mathrm{Tr}(\rho Z k Z)+
 \mathrm{Tr}(\sigma Z^2)+\mathrm{Tr}(\rho\Gamma_D(Y))\right]\ge0 .
$$
A direct energy identity gives

```math
 \frac12-b\int_0^\infty G^2 dt
 =\int_0^\infty L(t)\,dt-\int_0^\infty G(t)\mathrm{Tr}(\Delta Y(t))\,dt .
```

To verify it differentiate $\mathrm{Tr}(\rho Y^2)/2$ as in the balanced proof. In the negative derivative the term $-\mathrm{Tr}(\rho D(Y^2))$ inside the half-weighted sum is $\mathrm{Tr}(\Delta Y^2)$. It changes the weight of $Y^2$ from $`K_*(\rho)`$ to $\sigma$. Centring $YkY$ now contributes the extra cross term since $`\mathrm{Tr}(K_*(\rho)Y)=bG-\mathrm{Tr}(\Delta Y)`$.

For two independent identical copies the left side is $p-1/2$, where $p$ is the repeat-label probability. The imbalance is traceless and $0\le Y\le I$, so $`|\mathrm{Tr}(\Delta Y)|\le\|\Delta\|_1/2`$. Also $\int G=1/b$. Thus

```math
 \boxed{\quad \max(0,1/2-p)\le d,\qquad d=\frac{\|\sigma-K_*(\rho)\|_1}{2b}.\quad}
```

Even if $`K_*(\rho)`$ is not positive, this normalized trace norm is well defined. It is a trace distance between states when $`K_*(\rho)\ge0`$. A repeat deficit can quantify why separate balance fails with no direct measurement of time or internal state.

For different independent devices apply the unbalanced identity to each and Cauchy–Schwarz to the cross integral in [Order](Order.md). One obtains
$$
 p\ge1-\frac{\sqrt{b_1b_2}}{b_1+b_2}\sqrt{(1+2d_1)(1+2d_2)}
 \ge\frac12-\frac{d_1+d_2}{2}.
$$
In particular a deficit implies that at least one source has $d_i\ge 1/2-p$. A nonnegative surplus does not prove separate balance. Common external modulation can invalidate independence. A single finite record requires its own sampling analysis.

## 3. Three interpretations of the same rate

A constant balanced Poisson clock has both $g^{(2)}(0^+)=1$ and $p=1/2$. A two-stage clock with rate $r$ per stage and one counted transition per cycle has mean rate $r/2$, $g^{(2)}(0^+)=0$ and $p=3/8$. A balanced clock which changes rate with a slowly moving hidden state can have both quantities above their constant-clock values. Matching the mean rate alone therefore leaves two distinct experimental questions unsettled.
