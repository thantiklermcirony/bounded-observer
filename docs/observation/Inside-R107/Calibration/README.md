[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R107/Calibration/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Recovering a clock comparison from a drifting sensor

[R107](../README.md) · [Vacuum formula](../Vacuum/README.md) · [Field reader](../Reader/README.md) · [Numerical checks](../../../../papers/observation-2026-12-24/Inside-R107/Calibration/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R107/Calibration/results.txt)

The mean field gives a volume reading if the sensor is calibrated. The vacuum correlations still carry a time relation when the mean is absent, but different geometries can give the same relation. Put the two records through **the same sensor**. Its multiplicative drift cancels, and the resulting quantity is additive on ordered intervals.

## 1. The observable

Use the continuum calculation in [Vacuum](../Vacuum/README.md). A known proper-time parameter is $\tau$. Set $u'=1/R>0$ on a spatially flat conformal geometry, where $R$ is spatial scale and $u$ is conformal time. Prepare one Maxwell component in a coherent displacement with constant comoving electric mean $d>0$ in this region and unchanged conformal vacuum noise. Let $g_i>0$ be the reproducible, possibly time-dependent gain affecting both signal and fluctuations. The readings are of one fixed orthonormal electric component at the comoving centre. At distinct points the mean and connected covariance are

```math
m_i=g_i d\,u_i'^2,\qquad
C_{ij}=\frac{g_i g_j u_i'^2 u_j'^2}{\pi^2(u_j-u_i)^4}.
```

Here $C_{ij}$ subtracts the mean product. These are distributional kernel values away from coincidence. No finite pointwise variance is assumed. For $`i<j`$ define

```math
\boxed{L_{ij}=\left(\frac{m_i m_j}{\pi^2 C_{ij}}\right)^{1/4}=\sqrt d\,(u_j-u_i).}
```

All the endpoint gains vanish from this expression. In particular

```math
L_{ik}=L_{ij}+L_{jk},\qquad i<j<k .
```

This tests the joint model. Gain varying from trial to trial with uncontrolled correlations, electronic offsets, unrelated detector noise and non-vacuum covariance can break the calculation. Both means and connected covariances require a statistical preparation. This is a different experiment from the one-pass decision.

## 2. Finite records and continuous reconstruction

For an arbitrary finite ordered set with positive means and positive cross covariances, additivity on successive triples with one fixed first endpoint, together with the relations for every pair, is necessary and sufficient for compatibility with **some** smooth $R>0$ and smooth positive gain in the above point-kernel model. More simply, check all the ordered triples.

To prove sufficiency choose units $d=1$, put $u_1=0$ and $u_i=L_{1i}$. Take a positive constant $\epsilon$ smaller than all successive slopes. In each gap use a smooth nonnegative bump supported strictly inside, of integral one. Set $u'$ to $\epsilon$ plus these bumps weighted by the desired gap increments less $\epsilon$ times the gap durations. Integrating gives every assigned $u_i$, with $`u'_i=\epsilon`$. Interpolate the logarithms of $m_i/\epsilon^2$ smoothly for the gain. The resulting scale and sensor give every stated mean and off-diagonal kernel value. The same construction permits any finite positive prescribed endpoint slopes by choosing narrower positive endpoint adjustments with arbitrarily small integral first. Thus finite values alone leave considerable freedom. The argument makes no assertion about the diagonal distribution or a separately specified gravity law.

A continuous family gives more. Fix a reference point and sign the differences by their orientation to obtain $`U(\tau)=\sqrt d\,u(\tau)+\text{constant}`$. Then
$$
R(\tau_2)/R(\tau_1)=U'(\tau_1)/U'(\tau_2),\qquad
g(\tau)=m(\tau)/U'(\tau)^2,\qquad H=-U''/U'.
$$
In the calibrated clock this derives the relative scale and gain even if the gain drifts arbitrarily smoothly. It fixes the fractional linear freedom from the vacuum channel down to the ordinary orientation-preserving affine freedom in $u$. A common rescaling of spatial coordinates remains invisible.

The fourth root also gives a useful test on the vacuum channel alone. Write $D_{ij}=(\pi^2 C_{ij})^{-1/4}=v_i v_j(u_j-u_i)$ with $v_i=g_i^{-1/4}/\sqrt{u_i'}$. For ordered $`i<j<k<l`$,
$$
D_{ik}D_{jl}=D_{ij}D_{kl}+D_{il}D_{jk}.
$$
This is the two-row determinant identity for columns $(v_i,v_i u_i)$. With $m_i$ observed one has $v_i=d^{1/4}m_i^{-1/4}$. The weighted three-point rule $D_{ik}v_j=D_{ij}v_k+D_{jk}v_i$ returns the preceding additivity directly. No separation between four spatial points is being inferred.

## 3. How much survives finite contact?

Take nonnegative smooth sampling windows $p_i$ of unit area with disjoint ordered supports, using the same time-dependent gain for signal and noise. Define $M_i=\int p_i m$ and $`C^{\rm win}_{ij}=\iint p_i p_j C`$. Write $`d\mu_i=p_i m\,d\tau/M_i`$. Direct substitution yields

```math
(L^{\rm win}_{ij})^{-4}=
\frac{\pi^2 C^{\rm win}_{ij}}{M_i M_j}
=\iint[U(t)-U(s)]^{-4}\,d\mu_i(s)d\mu_j(t).
```

Thus the window estimate lies between the least and greatest increments across the two supports. Exact gain cancellation for a point is replaced by a bound independent of the size of gain drift within a window. This assumes positive weights. Exact additivity need not hold at finite width.

In the template times of [Reader](../Reader/README.md), let a pair of windows be centred at $t_i\pm h/2$ with each half-width at most $\epsilon$, and let $|(\log U')'|\le B$ in this pair. Then $L^{\rm win}/h$ divided by $U'(t_i)$ lies in
$$
\left[(1-2\epsilon/h)e^{-B(h/2+\epsilon)},\ (1+2\epsilon/h)e^{B(h/2+\epsilon)}\right].
$$
The logarithmic derivative here is with respect to the same time coordinate used for $h$. In both templates $B\le 2$ on the specified interval. With $h=10^{-4}$ and $\epsilon=10^{-8}$ in these time units the squared ratio differs from one by less than 0.00061. If every positive mean and every connected covariance used in the ratio is known within 0.001 relative accuracy, the squared estimate additionally changes by a factor between $(1-0.001)/\sqrt{1+0.001}$ and $(1+0.001)/\sqrt{1-0.001}$. Together the relative error stays below 0.003. Using these three squared estimates in the decision formula cancels the common normalization. In particular one may estimate the shape without differentiating the noisy quantity $U$ twice.

**What this costs.** For fixed-shape windows of width $\epsilon$ in flat space, pointlike vacuum variance scales as $\epsilon^{-4}$, whereas covariance across a well-separated pair scales as $h^{-4}$. The correlation coefficient scales as $(\epsilon/h)^4$. For independent Gaussian repetitions, estimating such a small correlation to fixed relative precision by sample covariance costs order $(h/\epsilon)^8$ samples. This follows from $\mathrm{Var}(XY)=\sigma_X^2\sigma_Y^2+\mathrm{Cov}(X,Y)^2$ for centred jointly normal variables. At the illustrative ratios this is already an order $10^{32}$ factor before precision and shape constants. The accuracy test is a conditional resolution bound. It is not a feasible repetition proposal or evidence that the instrument in Reader achieves such covariance precision.

## 4. The clock freedom that remains

Suppose the stated clock coordinate is $x$, and the unknown proper lapse is $\lambda(x)=d\tau/dx>0$. The recovered derivative is now $`dU/dx=\sqrt d\,\lambda/R`$. Consequently $m/(dU/dx)^2=g/\lambda^2$. For every positive smooth $f$ the replacements
$$
\lambda\mapsto f\lambda,\qquad R\mapsto fR,\qquad g\mapsto f^2g
$$
leave every mean and connected kernel above unchanged. This includes the finite-window versions when the windows are fixed in $x$. It is an explicit family of indistinguishable operational descriptions. It need not preserve a separately imposed gravity or material law.

One independent proper clock, or a specified gain standard, can therefore matter more than any number of additional repeats of this very comparison. A closed theory must account for how its standards are built and maintained.
