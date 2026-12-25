# What one expanding region can reveal about its clock

**R176 · Daniel John Murray · A conditional inverse problem**

[Guide](README.md) · [Three regions and a wave](Matched.md) · [Lean](ClockSlice.lean) · [Calculation](track.py) · [Results](track.txt)

Two observers may agree perfectly on expansion, spatial curvature and the local speed of a gravitational wave, while disagreeing about the speed of a disturbance in the matter making the clock. What extra observation would settle that question?

In the single-field setting below, follow **the same region** as its volume changes. The logarithmic drift of the tensor speed per clock tick gives the squared ratio of scalar to tensor signal speeds. In the ideal limit an interval of these data can determine a local nonlinear matter Hamiltonian. Even perfect readings at finitely many states leave genuine freedom.

## 1. Additional inputs

Take the positive active branch of [Matched §§3–4](Matched.md) **after** the canonical translations and curvature normalization. Assume an actual smooth evolution on a homogeneous isotropic interval, one scalar $T$ with shift symmetry, no other matter, and no explicit $T$ dependence of the normalized law. Assume its nonzero reading is used in an affine calibration throughout. A potential that varies with $T$, a change of clock convention during the run, or a second matter component can break the inference. Unlike the instantaneous comparisons this step requires an evolution. We give examples below.

Let $V$ be the volume of a fixed comoving cell, $`\lambda=\log(V/V_*)`$, $s=|\nabla T|^2/2$. Choose an interval of monotone volume, with $s=0$ on the background. In the notation of [Matched](Matched.md) put $\kappa=\sqrt{-2C}$ and write $q'$ for the translated canonical scalar momentum per volume. Define the rescaled momentum $p=\kappa q'/2$ and denote the curvature-normalized source by $m(p,s)$. Work where $p>0$ and $m_p>0$ with a fixed orientation. The observations recover this rescaled momentum in a common length and clock convention. They do not fix the absolute gravitational coupling.

The matter identity of [Control §7](Control.md) is $m_{q'}m_s=(\kappa^2/4)q'$ before the change of variable, where subscripts denote derivatives at the indicated fixed arguments. Thus in the new variables, by smooth extension from nonzero gradients,

$$
 m_p m_s=p,\qquad pV=\text{constant},\qquad
 c=1/m_p,\qquad m=3(E^2/c^2-Y).                                  \tag{1}
$$

Here $c$ is the positive tensor speed in the scalar clock units, $E$ is one third of the fractional volume expansion per tick and $Y=-R/6$. The second relation follows from the scalar equation. There is no explicit field derivative and the flux vanishes on a homogeneous slice, so the canonical momentum density of each comoving cell is conserved. In lapse units of the standard Einstein normalization the matter energy is $2m/\kappa$ and the clock rate is $m_p$. The last two equalities follow from the tensor calculation and the scalar constraint. Each speed readout must use the same local spatial convention as curvature and volume.

## 2. A one-history prediction

In standard gravitational time the principal scalar subsystem about the homogeneous state is

```math
 \partial_t \delta T=(\kappa/2)m_{pp}\,\delta q',\qquad
 \partial_t\delta q'=(2/\kappa)m_s\,\Delta\delta T
```

up to lower orders. This is the short-wavelength characteristic calculation in a regular fixed gravitational gauge. The mixed gradient and momentum derivatives vanish at zero gradient. In a second-order wave formulation the minimally coupled stress contains at most first derivatives and the scalar connection terms contain at most first derivatives of the metric. They do not alter these principal cones. Assume a regular scalar kinetic response for the wave interpretation. The squared scalar to tensor speed ratio is $D=m_{pp}m_s$. The same ratio holds in the clock units. Differentiating (1) along the changing volume yields

```math
 \boxed{D=\frac{d\log c}{d\log V}=\frac{p\,m_{pp}}{m_p}},
 \qquad
 \boxed{p=-c\,\frac{dm}{d\lambda}}.                                \tag{2}
```

Indeed $p_\lambda=-p$, $m_\lambda=-p m_p$ and $c_\lambda=p m_{pp}/m_p^2$. [ClockSlice.track](ClockSlice.lean) checks the product-rule step given these derivative inputs for $m$ and $m_p$, and the reciprocal relation. The cancellation fails for a nonlinear regraduation of the clock along the track. If $\widetilde T=f(T)$ with positive derivative, the inferred drift changes by $-d\log f'/d\lambda$. This is an observable calibration requirement.

**A finite test without differentiating data.** If the independent scalar pulse experiment or a model restricts $D$ to $[d_-,d_+]$ throughout two ordered volume readings, then

$$
 d_-\le\frac{\log(c_2/c_1)}{\log(V_2/V_1)}\le d_+ .               \tag{3}
$$

This is a mean over logarithmic volume. A constant unknown conversion of time or length units cancels. For a real scalar characteristic no faster than the tensor cone, the tensor speed per tick must satisfy $1\le c_2/c_1\le V_2/V_1$ on expansion. The upper bound assumes that ordering of cones. It does not follow from the clock constraint alone.

A second finite relation uses the same interval without a scalar pulse,

```math
 m_1-m_2=P\int_{\lambda_1}^{\lambda_2}\frac{e^{-\lambda}}{c(\lambda)}\,d\lambda,
 \qquad P=p V/V_* .                                                \tag{4}
```

All adjacent intervals with resolved positive integrals must give the same $P$. If only bounds $`0<c_-\le c\le c_+`$ are available throughout the interval, the integral lies between $(e^{-\lambda_1}-e^{-\lambda_2})/c_+$ and the analogous expression with $c_-$. Endpoint readings alone do not certify such bounds. Equation (4) supplies a direct test for the existence of one conserved scalar charge in these units. Passing it does not prove that charge is the only matter present.

## 3. A continuum of indistinguishable first readings

Choose $\kappa=2$. Compare the canonical law $m_{\rm lin}=1+p^2/2+s$ with the family, $A>0$,

$$
 m_A=\sqrt{(p^2+A)(4+A+2s)}-1-A .
$$

Both obey $m_p m_s=p$ identically. At $p=2,s=0$ every law gives $m=3$, $m_p=2$, $c=1/2$, $E^2=(1+Y)/4$. Yet $D=1$ for the canonical case and $D=A/(4+A)$ in the family. Every value strictly between zero and one occurs. All three matched regions can therefore pass the expansion and tensor tests while the scalar characteristic is still undetermined.

These homogeneous states have local expanding solutions. For example set $Y=0$, choose any fixed $`V_*`$, set $`p=2V_*/V`$ and integrate $d\log V/dT=3c\sqrt{m/3}$. The right side is smooth and positive nearby. The spatial generator vanishes, the constraint and scalar charge equation hold, and differentiating the constraint along the nonzero expansion recovers the remaining homogeneous momentum equation. Equivalently, the reduced isotropic Hamiltonian has one gravitational canonical pair and a conserved scalar momentum. The clock and volume velocity equations fix the derivative of the remaining conjugate momentum by the constraint where its derivative with respect to that momentum is nonzero.

When the volume doubles from $`V_*`$, the canonical case predicts $c=1$ while $A=4$ predicts $c=\sqrt{5/8}$. These are dimensionless example values in a specified clock convention. The separation is a consequence of the two laws, with no observation of nature inserted.

## 4. What ideal data can reconstruct

Suppose the exact differentiable data give positive $m$ and $c$ on an interval, with $p=-c m_\lambda>0$ and $p e^\lambda$ constant. These statements concern $\lambda$ as an observational parameter. A physical history must also satisfy $d\lambda/dT=3E$, the homogeneous spatial curvature evolution and the remaining geometric assumptions. Since $p=P e^{-\lambda}$, each sampled $p$ determines one $u=p^2/2$. The observations fix $f(u)=m(p,0)$ on an open interval. Direct differentiation gives $f'(u)=1/(pc)>0$.

For one isotropic scalar the matter identity becomes $m_u m_s=1$ in the variables $u,s$. It determines the local extension to nonzero spatial gradients. Set $b=f'(\xi)$ and use

$$
 u=\xi+\frac{s}{b^2},\qquad m=f(\xi)+\frac{2s}{b}.                 \tag{5}
$$

The derivative of $u$ with respect to $\xi$ is $1-2s f''(\xi)/b^3$, equal to one at zero gradient. Wherever the local inverse exists, $m_\xi=b u_\xi$ and $m_s$ at fixed $u$ is $2/b-b/b^2=1/b$. This proves the identity. Conversely for a twice differentiable solution $B=m_u$ satisfies $B_s+B_u/B^2=0$. It is constant along exactly the lines in (5), which fixes the solution until a characteristic leaves the data interval or the coordinate map loses regularity. No global extension through a crossing is asserted.

This is a **local uniqueness result from a continuum of readings** under a specific matter ansatz and the gravitational identity. It is stronger than fitting a few free coefficients. It also specifies a boundary to what can be inferred.

Suppose instead there are finitely many distinct sampled $u_i>0$. On a compact interval about them start with the canonical $f=1+u$. Perturb it by $\epsilon\prod_i(u-u_i)^2$ with sufficiently small $\epsilon$. The source and first derivative at every sampled point are unchanged. The second derivative shifts at each mark. Positivity of $m_p$ and $m_{pp}$ survives on a small compact neighborhood by continuity. Apply (5) to obtain genuinely different local matter laws that satisfy the identity. Higher multiplicities hide any finite jet order at the marks while changing values elsewhere. These are point readings at specified volumes. Travel times between marks or integrated pulse records would be additional data. The finite construction makes no claim about such additional constraints.

## 5. How to read this result

The clock and scalar signal must belong to the same autonomous field. If another component contributes a changing source, or the clock is driven or reprogrammed, (2) and (4) need not hold. Curvature, volume, tensor signals and scalar pulses require independent operational definitions. The present calculation treats them as ideal readings. A conventional survey of expansion histories by itself does not provide these readings.

The scalar characteristic and shift-symmetric evolution have established counterparts in [Garriga and Mukhanov](https://arxiv.org/abs/hep-th/9904176) and [Scherrer](https://arxiv.org/abs/astro-ph/0402316). Here they have been written in the clock and source conventions of the gravitational comparison, with a finite failure test and an explicit local inverse. No claim of priority or physical verification is made.
