[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Readout.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# When will the distant register contain the qubit?

[Material model](README.md) · [Optimal pair](Pair.md) · [Two histories](History.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R123/Crossing/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R123/Crossing/check.txt)

## 1. From a wave to a readout

Call the cosmic scale factor $a$ and use $\ell$ for each station width. The first station occupies $0\le X\le\ell$, the second $L\le X\le L+\ell$. On both gates require $w_0\le W\le w_0+b$. Use a single passage and $L>\ell+b$. The two rails see identical interactions with the [matched profiles](Pair.md), with $\ell$ in place of the width there. Prepare the selected sending mode, no incident tag on the beam, an empty receiver and an arbitrary rail qubit. A transverse wave function of unit norm can be carried through unchanged.

For material time $T$ the probability of any excitation on the second station is
$$
 p(T)=t^2\int_0^\ell F_B'(x)
   \left[\frac{Q(w)}{1-t F_B(x)(1-Q(w))}\right]^2dx,\qquad
 w=\min(b,\max(0,T-L-w_0-x)).
$$
Here $t$ is the probability at each completed gate, $F_B(x)=1-F(\ell-x)$. The sender contributes the first amplitude $\sqrt t$. The [receiving solution](Transfer.md) supplies the rest. The integrand is increasing in $Q$ since $1-tF_B>0$. Thus $p$ rises from zero at $L+w_0$ to $t^2$ at $L+w_0+\ell+b$.

At a fixed volume the success probability is $\bar p=\int |F_u(T)|^2p(T)dT$ with the clock packet of the material model. Each successful spatial wave function is independent of the rail. On failure the single excitation is outside the receiver. Those two alternatives are orthogonal after tracing the rest. Reading the rail without resolving the successful spatial mode therefore gives the channel

```math
 \rho\ \longmapsto\ \bar p\,\rho\ \oplus\ (1-\bar p)\,|\mathrm{empty}\rangle\langle\mathrm{empty}|
```

for a normalized input. This identity extends to a reference, which keeps its marginal on erasure. A measurement restricted to the final selected spatial mode during a partial crossing has different statistics.

For example, start with a maximally entangled reference and rail. Use the usual $Z,X$ reference axes and $(Z\pm X)/\sqrt2$ on arrival for the real Bell pair with positive $XX,ZZ$. Give an independent unbiased sign for an empty receiver. The four correlations give $`S=2\sqrt2\,\bar p`$ including every preparation. This is a channel diagnostic under the assumed measurements. The experiment has no implemented random setting devices or verified spacelike separation.

## 2. A nonasymptotic clock margin

Use the normalized positive momentum packet
$$
 f(P)=\delta^{-1/2}\cos\left(\frac{\pi(P-P_0)}{2\delta}\right)e^{-iT_0P}
$$
on $`|P-P_0|\le\delta<P_0`$ and zero elsewhere. At any volume define $t_c=T_0+\partial_P\Phi(P_0,u)$, a reference center. Plancherel applied to the first weak derivative gives
$$
 \sigma_c^2=\int (T-t_c)^2 |F_u(T)|^2dT
 =\left(\frac{\pi}{2\delta}\right)^2+
 \int |f(P)|^2[\partial_P\Phi(P,u)-\partial_P\Phi(P_0,u)]^2dP .
$$
The envelope vanishes at both ends. Its derivative term is in quadrature with the phase term. Hence probability outside a margin $r$ is at most $\sigma_c^2/r^2$. This bound does not presume a Gaussian wave or replace the spread by its mean.

Set $\lambda=m=P_0=65536$, $\delta=1024$, $T_0=0.04$, $\alpha=\sqrt{3/(\kappa P_0)}$. Change only $\kappa$ between two runs. The reference time is
$$
 t_c=0.04+\alpha\int_{1/a}^1 \frac{dy}{\sqrt{1+y^3+y^4}} .
$$
Differentiating the corresponding group travel with respect to momentum bounds its variation over the band by $\alpha\delta/(10P_0)$ since $\int_0^1 y^4dy=1/5$. Fix $\ell=0.05$, $b=0.10$, $w_0=0.10$, $L=0.48$, $t=0.99$. The receiver changes between $T=0.58$ and $0.73$.

The integral from zero to one lies between $0.867$ and $0.868$ by monotone sums with 8,192 subdivisions and integer square roots. For **every** $a\ge25$ the missed part at the bottom is at most $0.04$. Consequently

| Clock parameter | Margin | Bound on arrival |
|---|---|---:|
| $\alpha=1$ | more than 0.137 beyond completion | $\bar p>0.97984$ |
| $\alpha=1/2$ | more than 0.106 short of onset | $\bar p<0.00026$ |

The first correlation score exceeds 2.77. At $a=1$ the probability of sampling the clock after even the first gate starts is below 0.00066 in either case. No claim of exact isolation at finite positive bandwidth is necessary. The [numerical replay](../../../../papers/records-2026-12-25/Inside-R123/Crossing/check.txt) independently sums the evolving packet by Fourier transform with two resolutions and integrates the partly filled receiver. The analytic inequalities supply the tail certificates.

## 3. What must the observer have access to?

This comparison specifies the same preparation and a single queried volume, identifiable in the model by the matter density. A bare tag effect need not commute with the kinetic load $\Pi$. Its compression to the positive subspace is a valid effect there. An observer confined to effects commuting with $\Pi$ would get constant probabilities in this model since the whole evolution is a function of $\Pi$. A recorder driven only by material time cannot automatically execute a measurement conditional on the independent density. The [history test](History.md) makes the resulting ambiguity exact. The [density probe](Pointer.md) shows a different readout which persists and commutes with the final generator. It does not implement every possible receiver measurement.
