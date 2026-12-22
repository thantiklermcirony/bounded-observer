[All studies](../../ORDER.md) · [Original source](../../collection/Structure/Ruler.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# There is time for a ruler. Which wave could make it?

[Chapter guide](README.md) · [Original timing test](../Return-Field/Repair.md) · [Calculation](../../collection/Structure/ruler.py) · [Output](../../collection/Structure/ruler.txt)

The previous example had enough time for a signal with an effective speed near 0.44 to cover one ruler length. The new equations allow a stricter question. Does either of the two scalar disturbances already in this world produce that ruler?

## 1. One relation across four measurements

Allow $c_m$ to vary while keeping the closed identity map and the derivative action. Let $w=a_0^{-2}$ be the curvature from distances, and $B=(c_m/2-1)w$ the residual coefficient of $y^2$ in the background after separating the phase energy. Use conformal time and $\ell=n(n+2)$, $n\ge2$. In [Scalar §1](Scalar.md) the metric difference generalizes to $\Psi-\Phi=2c_m r$, with unchanged rod Jacobi equation. Combine with [Tensor §§2–3](Tensor.md).

| Mode with amplitude $u$ | Index $j$ | Coefficient $\lambda_j$ in $u''+2\mathcal H u'+\lambda_j u=0$ |
|---|---:|---:|
| Longitudinal rod | 0 | $\ell-4+2c_m$ |
| Transverse rod | 1 | $\ell-3+2c_m$ |
| Gravitational wave | 2 | $\ell+2c_m$ |

Separate the common spatial contribution $k^2=\ell w y^2$ from the cosmic-time restoring coefficient. Then
$$
 \boxed{(\lambda_j-\ell)w y^2=(4B+j^2 w)y^2.}
$$
Each wave supplies the same inferred $B$ once the distance curvature is supplied. The three coefficients move together when tuning the kinetic normalization. In particular exactly removing the longitudinal shift relative to $\ell$ is equivalent to removing the residual curvature term in the expansion for $w>0$. This links observations within the chosen class. It does not force either cancellation. Distinct independent shear sources would change the comparison. These three classical sectors give no identification of elementary particles.

## 2. A wave that arrives too far away

Return to $c_m=2$. The longitudinal mode in (1) of Scalar is an exact massless wave on the closed expanding background. Its radial characteristic in present ruler units travels
$$
 d(y_s)=\int_{1060}^{y_s}\frac{dy}{H(y)}.
$$
The radius here is geodesic arc length. There is no wrap around the sphere since $w d^2<10^{-6}$. This is the path of the sharp leading front of a localized source with a nonvanishing outgoing front. A smooth finite pulse can have an interior peak or a tail. The calculation makes no identification of those peaks with the front.

The [energy envelope](../Return-Field/Repair.md) gives $C(1-0.00003)\le H^2/y^3\le C(1+0.00003)+A/1060^3$ on this interval. Inserting either endpoint $Q$ gives $2(1060^{-1/2}-y_s^{-1/2})/\sqrt Q$. Integer square roots with outward rounding give

```math
 2.27379<d(10600)<2.27387,\qquad
 d(2167.65)<1<d(2167.71).
```

So the **sharp rod front** launched at $y=10600$ and read at $y=1060$ misses a unit ruler. If a later excitation is allowed, a unique light-speed start giving one ruler exists in the stated bracket by strict monotonicity. This is an inferred start time from the desired length. The model supplies no event that selects it or that stops the imprint at 1060. Varying a constant coupling changes a restoring term, leaving the principal wave speed fixed.

## 3. A component that is too smooth in scale

For zero rod wave and the initial growing pair of [Bound](Bound.md), $`0<k_0\le30`$, each normalized contrast response relative to the cold solution lies within $0.00028$ of one throughout the interval. The cold growth from a given epoch to another is independent of the spatial mode. Even if initial amplitudes vary from mode to mode, the relative **change** in the ratio of any two nonzero linear mode powers between two epochs is bounded by
$$
 \left(\frac{1+0.00028}{1-0.00028}\right)^4-1<0.00225 .
$$
Thus free evolution of that phase mode cannot build, for example, a one-percent modulation of relative power from an initially smooth pattern in this band. Initial spectral features, scale-dependent starting velocities, forcing by rod waves, extra material and nonlinear evolution are outside this bound. The short-scale phase reversal in this chapter occurs far beyond the band.

## 4. The missing experiment

The two calculations rule out two specific shortcuts. [The exact linear separation](Split.md) also rules out building a phase density wave by linear forcing from the pure marker sector. [The quadratic response](Forced.md) shows one way that clean separation fails beyond linear order. Neither result identifies a measured acoustic peak with a light cone. The standard [baryon and photon calculation](https://arxiv.org/abs/1509.08199) motivates looking for a real mechanism that launches, propagates and deposits a disturbance. A credible replacement must supply those events and predict the pattern before using the length to fit distances. The assumed four-field world has yet to do that.
