# A sharp equilibrium limit for a marked particle

**Daniel John Murray · Bounded Observer R424 · 30 December 2026 · Written result for review**

[Supply](Supply.md) · [Exchange](Exchange.md) · [What fails beyond free motion](Pairing.md) · [Calculation](exchange.py)

Consider a line with independent occupancy $p$ on both sides and one forced tag at $x\le0$. All other sites retain the same occupancy probability $`0<p<1`$. Particles cannot overtake. In the uncolored description the motion is an exterior power of one-particle evolution, as in [Supply](Supply.md). Then at **every** single time and **every** setting, the probability that the tag fails to get as far as $D\ge1$ obeys
$$
 \boxed{\Pr(\text{tag short of }D)\ \ge\ \min(p,1/2).}
$$
The constant is sharp over free order-preserving lines for a single time. This is an obstruction on the signal band that requires crossing. It does not give a matching design for the full two-band task at equilibrium.

## Conditioning in a basis of transmission modes

In the untagged model let $Q$ be the net gain of the positive half. Forcing the tag at $x$ gives the conditional launch distribution given that $x$ is occupied. Reaching $D$ requires a strictly positive gain, and for $x=0,D=1$ this condition is sufficient.

Use the two-projection blocks in [Supply](Supply.md). Include unused left orbitals with transmission probability $\lambda_j=0$. Write the initial site orbital as $|x\rangle=\sum_j c_j |u_j\rangle$ in the left transmission basis. Conditional on occupancy of the site, the law of $Q$ is a mixture with weights $|c_j|^2$ of the laws obtained by forcing occupancy of left mode $u_j$.

To prove this, denote by $P$ the initial right projector and by $P'$ the final right projector in the interaction picture. The initial state $\rho$ is diagonal and proportional to the identity in each fixed total-number sector. The conditional state is $\rho n_x/p$, where $n_x$ is the occupation projector. This commutes with the initial right count. Joint probabilities use traces of this conditional state times products of spectral projections of the two counts. Both counts commute with the total number in each two-projection block, including each unused one-dimensional orbital. In

```math
 n_x=\sum_{i,j} c_i\overline{c_j}\,a^\dagger(u_i)a(u_j)
```

each off-diagonal term changes two block totals, hence contributes zero to the trace. Each diagonal term gives the ensemble conditioned on its own mode being occupied, since that condition has probability $p$. This uses no classical joint model for noncommuting counts at different times.

In component $j$ the selected block contributes $+1$ with probability $\lambda_j(1-p)$ and zero otherwise. It is independent of the sum $S_j$ from other blocks. Each remaining increment is symmetric, with probabilities $p(1-p)\lambda_i$ for each sign. Thus
$$
 \Pr(Q>0\mid n_x=1)=
 \frac12+\sum_j |c_j|^2\left(\lambda_j(1-p)-\frac12\right)\Pr(S_j=0).
$$
Bounding the last probability between zero and one proves the claim.

## Sharpness and the long line

For $p\le1/2$ take only the hop from zero to one at unit transfer probability, tag zero and read at $D=1$. Crossing fails precisely when site one is full. For $p>1/2$, use the long line of [R423](../Draft-R423/Current.md) with $x=0,D=1$ and the low signal. Write $\mu=\sum_i\lambda_i$. For $\mu>1$ and $c=p(1-p)$,

```math
 \Pr(S_j=0)=\frac1{2\pi}\int_{-\pi}^{\pi}
 \prod_{i\ne j}\big(1-2c\lambda_i(1-\cos t)\big)\,dt
 \le \frac{\sqrt{\pi}}{4\sqrt{c(\mu-1)}} .
```

All factors are nonnegative. Bound the product by $e^{-2c(\mu-1)(1-\cos t)}$, use $1-\cos t\ge2t^2/\pi^2$ on the interval, and extend the Gaussian integral to the whole line. The mean transmission grows at least as $2R/3$ uniformly over the final quarter of the run on the low band. Thus for **every fixed** $`0<p<1`$ the crossing probability at $x=0,D=1$ tends uniformly to one half there. This also bounds the best crossing probability with any permitted tag and cut from above by one half plus a vanishing term, since the same estimate controls the mixture for all $x$.

The forced mark is already a departure from a homogeneous preparation. The conclusion concerns what that single departure can achieve with the stated interactions. Equal densities alone do not enforce this bound for arbitrary dynamics. [Pairing](Pairing.md) gives an explicit failure.

## A leading correction that can be checked

For the specific line with $d=0$, $x=0$, $D=1$ and fixed $`0<p<1`$, the prediction is more precise. In dimensionless units throughout the final quarter,
$$
 \Pr(\text{failure})=\frac12+
 \frac{\sqrt{p/(1-p)}}{4\sqrt{2h\tau}}+o(\tau^{-1/2}).
$$

For the proof, rescale the characteristic integral above by $t=y/\sqrt\mu$. For bounded $y$ the log of the product tends to $-cy^2$ uniformly in the omitted index since $\sum_i\lambda_i^2\le\mu$ and removing one term changes the sum by at most one. The earlier integrable Gaussian bound applies on the expanding domain. Thus $\Pr(S_j=0)=(1+o(1))/\sqrt{4\pi c\mu}$ uniformly in $j$. The weighted average $\sum_j |c_j|^2\lambda_j$ is the probability that a single particle launched at zero lies on the right. Reflection symmetry makes it $(1-|W_{00}|^2)/2$. The return amplitude vanishes. Indeed on the infinite line the return is the Fourier integral of $e^{-2ih\tau\cos k}$ with uniform $k$, which tends to zero by the integrable arcsine density and the Riemann–Lebesgue lemma. Finite ends change that amplitude by a vanishing tail of its exponential series, since $M\ge100U$ and powers through degree $M$ agree. Substitute $\mu\sim 2h\tau/\pi$ from [Current](../Draft-R423/Current.md) and the displayed correction follows.

More generally the same half limit holds on **both** promised bands whenever $D+|x|=o(\sqrt U)$. The transport integral has a strictly positive uniform lower bound on the two compact bands. The absolute value of the Fourier integral for each point mass of $S_j$ is bounded by the same Gaussian estimate. The mixture and the added binary increment preserve this uniform bound. Conditional on occupancy at $x$, crossing requires $Q>0$ and is assured if $Q\ge D-x$. The possible extra thresholds therefore change the probability by $O_p((D+|x|)/\sqrt U)$, where the implicit constant depends on the fixed density.
