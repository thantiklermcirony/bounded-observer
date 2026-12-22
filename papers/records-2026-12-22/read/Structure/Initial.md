[All studies](../../ORDER.md) · [Original source](../../collection/Structure/Initial.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can real solutions carry the sign change?

[Guide](README.md) · [Scalar equations](Scalar.md) · [Signed response](Bound.md) · [Clocks](Clock.md)

**Yes, locally in amplitude on the entire stated time interval, with a calibrated comparison.** The linear equations alone do not prove this. On a compact space a solution of the linearized constraints can sometimes fail to be tangent to any solution of the full constraints. Here an explicit construction supplies the missing family.

## 1. Solve for the velocities on the final slice

Use the same positive-expansion convention as [Clock §2](Clock.md). Choose the **present** slice to complete the data because $\alpha=0$ and $v=\sqrt{3C}>0$ there. Evolve the linear mode of interest to this slice by [Scalar (2)](Scalar.md). In the zero rod wave sector take, for a real parameter $\lambda$,

```math
 h=a_0^2\exp(-2\lambda P Y_n)\gamma,\qquad
 K^i{}_j=[H-\lambda vqY_n]\delta^i{}_j,\qquad
 S=\mathrm{id},\qquad \alpha=\lambda qY_n .
```

All amplitudes in this line are evaluated today and $Y_n$ is a fixed real harmonic. These are the desired first variations of the spatial geometry, extrinsic curvature and fields. Let $\nu$ be the unit slice normal and set $z=\nu\alpha$ and $Z=dS(\nu)$. The two nonlinear constraints take the pointwise form

```math
 \gamma(Z,dS)=\tfrac12(\mathrm{div}\, K-d\mathrm{tr}\, K)-z\,d\alpha,
```

```math
 z^2+|Z|_\gamma^2
 =\tfrac12(R_h+(\mathrm{tr}\, K)^2-|K|^2-2\Lambda)
 -|d\alpha|_h^2-m^2\sin^2\alpha-|dS|_{h,\gamma}^2 .
```

Spatial derivatives on the right are of the prescribed data. Since $dS$ is spatially invertible, the first constraint determines $Z=U-zV$ with smooth known vectors $U,V$ on the target. If the second right side is $D$, set $a=1+|V|^2$, $b=\gamma(U,V)$ and take
$$
 z=\frac{b+\sqrt{b^2+a(D-|U|^2)}}{a}.
$$
At $\lambda=0$ the radicand is $3C>0$ everywhere. For each fixed mode compactness keeps it positive for all sufficiently small $|\lambda|$. There is a unique nearby branch. Its derivative agrees with the prescribed linear normal velocities $pY_n,0$ because they satisfy the differentiated constraints and the Jacobian in these velocities is invertible. In particular there is no need to suppose the rods have exactly zero normal velocity at second order.

## 2. Follow that family backward

The analytic input here is ordinary finite-time Cauchy stability for smooth quasilinear hyperbolic systems. For context see [Rendall's survey](https://link.springer.com/article/10.12942/lrr-2005-6). In wave-map gauge relative to a smooth background, the reduced Einstein equations have principal part $g^{\mu\nu}\partial_\mu\partial_\nu$ acting on each metric component. The phase and the sphere map have the same principal part. The stress, potential and target connections use no second derivatives. One may embed the sphere in four coordinates with the usual normal term to enforce its constraint. Matter conservation gives the homogeneous gauge propagation equation with zero initial data by the constraints and the gauge choice.

The background extends a little beyond both ends of the finite interval and has compact spatial sections. In a sufficiently high Sobolev norm, the local energy estimate and continuous dependence on a finite cover of this interval give nearby smooth solutions on the same slab, in either time direction. For this smooth one-parameter family take a difference quotient of the reduced equations. Uniform higher derivative bounds give convergence to the linearized solution by applying the linear energy estimate at lower regularity to the remainder, whose coefficients converge to zero. This uses smooth data at each fixed harmonic, with as many spare derivatives as needed. Longitudinal gauge and wave gauge describe the same linearized data up to coordinates. Only a coordinate-independent reading is used below.

Both the volume clock $j$ and the corrected energy clock of [Clock](Clock.md) have strictly timelike gradients on the compact background slab. Rank, time orientation and timelikeness persist by sufficiently strong smooth closeness. Using a slightly enlarged slab ensures that the two chosen endpoint clock levels exist everywhere on the nearby solutions. No uniform amplitude or practical measurement precision follows from this argument.

## 3. Compare readings without a preferred slicing

Fix an epoch of the reference model by its volume clock value $j=a^{-3}$. On the nearby solution use this same clock level. The rod labels $S$ identify that surface with the target sphere by closeness to the identity. Let $e_\lambda$ be the phase reading of [Clock §1](Clock.md), using the actual rod velocity. Form the calibrated function of the labels
$$
 \mathcal D_\lambda=\frac{e_\lambda-e+3Hv(\alpha_\lambda-\alpha)}{e} .
$$
The unadorned readings and coefficients belong to the reference model at that level. A displacement of the slice makes no first-order contribution because $\dot e+3Hv\dot\alpha=0$. A shift in rod labels differentiates a constant background, hence contributes zero as well. The derivative at zero is exactly $\Delta Y_n$ of Scalar §4. This defines one realizable comparison of field values in the classical model. It requires knowledge of the background history, including where it is on the phase cycle.

Project $\mathcal D_\lambda$ on $Y_n$ using the fixed sphere volume and divide by the squared harmonic norm. The resulting number is $\lambda\Delta+o(\lambda)$ at each endpoint. At $n=32{,}104{,}579$ the initial $\Delta$ is negative for the normalization in [Bound](Bound.md), while the final $\Delta$ is positive. Thus for all sufficiently small positive $\lambda$ the exact projected reading changes sign. Taking negative $\lambda$ reverses both signs. At $n=20{,}964{,}104$ the endpoint signs agree. The amplitudes allowed may be extremely small. The result concerns the specified calibrated contrast. It gives no sign theorem for the raw energy on every conceivable choice of time slice, and no prediction about already collapsed structures.
