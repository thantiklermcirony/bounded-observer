# What the distance data reject, and what an oscillating field can match

**R47 · A test, a conditional reconstruction and a failed inference**  
[Quantum model](Model.md) · [Proof of two moment bounds](Bound.md) · [Radiation response](Distance.md) · [Instrument](../Crossing/README.md) · [Calculation](check.py) · [Output](results.txt)

## 1. Two radial distances rule out a stationary expansion momentum

Use a homogeneous flat metric, a common comoving ruler $r_d$, $y=1+z$, and the usual radial interpretation $d=D_H/r_d=1/(H r_d)$ with light speed one. In the [chosen gravitational reduction](../Background/Geometry.md) the expansion momentum magnitude is $12 K V_0 H/y^3$. These are substantive assumptions. For two radial bins, low and high, the inferred ratio is independent of the normalization of the ruler and of $K V_0$,
$$
 \frac{\mathcal E_l}{\mathcal E_h}
 =\left(\frac{y_h}{y_l}\right)^3 \frac{d_h}{d_l}.
$$
The input comes from [DESI DR2 Results II](https://arxiv.org/abs/2503.14738). The [mean vector](https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt) and [covariance](https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt) are saved here with byte checks in the script. Use the lowest and highest radial rows, $z=0.510$ and $2.33$. Change the high-redshift value down and low-redshift value up by multiples of their respective marginal standard errors.

| Allowed movement of each row | Minimum ratio | Maximum share of a constant nonnegative term in $\mathcal E_l^2$ |
|---:|---:|---:|
| none | 4.23430 | 5.58% |
| 2 marginal errors | 3.97904 | 6.32% |
| 4 marginal errors | 3.74235 | 7.15% |

The last column rounds upward. If $\mathcal E^2=L+T(y)$ with $L,T\ge0$, then $L\le\mathcal E_h^2$. These are sensitivity boxes, without an assigned joint confidence level. Replacing the square root in a stationary model by **any fixed function of conserved homogeneous loads** still gives ratio one for a fixed preparation and reading convention. It fails this check if that function supplies the entire expansion momentum. This does not exclude a particular subcomponent, different sampling through time, or a modified gravitational constraint.

## 2. An example with changing energy

Give the full determinant angle a preferred resting value. This breaks one of the original calibration symmetries. Rapid scalar oscillations near a quadratic minimum have long been known to give matter-like averaged scaling. [Turner, 1983](https://doi.org/10.1103/PhysRevD.28.1243) treats the classical effect. The [earlier classical example](../Background/Repair.md) and the [present quantum model](Model.md) have different reductions.

The new example combines a nonstationary common phase with conserved relative exchanges. In a highly occupied state prepared at the present slice, two of its energy moments are controlled from $y=1$ back to $10600$. [The proof](Bound.md) concerns the unitary evolution with a time-dependent square root. [The independent small calculation](virial.py) checks the correction identities and convergence at much smaller scales, giving [these results](virial.txt). Boundary modes of a finite Fourier truncation violate the unprojected commutator identity. Comparing the interior removes the discrepancy. The computation cannot resolve the oscillations in the large example.

The reference expansion is $`H_*^2=A_0+C y^3`$ with $A_0=0.00080594$, $C=0.00034124$ in ruler units. Both coefficients were chosen using the same late data. The positive vacuum term, torus, potential and special initial packet were supplied. The matter coefficient scales as inverse volume in the effective background. The reference expansion is shared with the familiar flat dust and cosmological constant model.

For the late comparison use the flat relations $D_M/r_d=\int_1^y dt/(H r_d)$ and $D_V/r_d=[(D_M/r_d)^2 z D_H/r_d]^{1/3}$. The script computes monotone endpoint sums on 65536 intervals in double precision and expands them for a fractional $10^{-6}$ uncertainty in $H^2$. The [expected inverse expansion bound](Distance.md) fits inside that allowance. We use these relations on a deterministic response, without inferring the mean of every nonlinear distance observable. The residual quadratic form with the full supplied covariance for the 13 reference entries is **10.27104**. The largest absolute residual in the numerical envelopes is **1.966 marginal errors** rounded up. This reuses the fit data. It gives no preference over other models with the same expansion.

On $1060\le y\le10600$ the comparison integral lies between 2.2738318 and 2.2738342 ruler units with the same allowance. The check brackets $`H_*^2/y^3`$ by $C$ and $C+A_0/1060^3$ and integrates the resulting powers with rational root enclosures. [A separate operator estimate](Distance.md) gives a probability below $10^{-8}$ for response at most one in the specified state. This is the model's spectral probability. The designated interval supplies a distance budget if a radiation probe is admitted. It gives no plasma dynamics, speed of sound, formation of the ruler, recombination physics, primordial spectrum or evidence that the early universe followed this expansion. The comparison omits a realistic radiation background.

## 3. A close value can hide a factor of two in the derivative

For the unperturbed state define $F(\alpha)=\langle H_{\rm red}^2\rangle$. Since $[R,R^2]=0$ at a given slice and the potential and vacuum terms scale as $V_{\rm phys}^2$, the derivative is exactly
$$
 \frac{d F}{d\alpha}=-6\frac{\langle p^2+q/s\rangle}{(12 K V_{\rm phys})^2}.
$$
At the present slice the real envelope $f$ gives $`\langle p^2\rangle=P^2+\|f'\|^2`$. Thus $F'(0)$ is $-6C$ with relative error below $10^{-48}$. The smooth reference gives $-3C$. The dimensionless diagnostic $-1-F'/(2F)$ is approximately $-0.10762043$ for the packet and $-0.55381021$ for the reference. This is a property of today's selected packet phase and a derivative of a mean square. Interpreting it as a measured acceleration would require its own measurement theory.

By contrast, compute slopes from the changes between $y=1$ and $y=1+10^{-6}$ in either common coordinate. From [the moment bound](Bound.md),

```math
 |F-H_*^2|\le C y^3 (3\cdot10^{-15}+Y^3/E).
```

With $t=(1+10^{-6})^3$ the ratio of the two secants differs from one by at most $(3\cdot10^{-15}+Y^3/E)(1+t)/(t-1)<2.1\cdot10^{-9}$. Both claims can hold in the very same state. A small error in values implies no such control on instantaneous pressure. This distinction is measurable in the model by changing the resolution of a comparison. There is no demonstrated practical detector for the instantaneous slope.

## 4. Implications for the observer

A detector that waits for a hidden unit of relative load to move its state through the free expansion alone has a [vanishingly small advantage](../Meter/README.md) at this scale. The [three crossings](../Crossing/README.md) ask a different question. They use larger, physically counted energy differences to record a weighted expansion interval. They also require prepared levels and switches at known volumes. Finding interactions that generate such a record locally, without a programmed dependence on the total volume, is a remaining problem.
