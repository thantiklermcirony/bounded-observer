# Where the uniform gravity model stops

[Receiver](README.md) · [Local quantum dynamics](Quantum.md) · [R71 constraint](../../R71/Signal/Dynamics.md) · [Classical alternative](../Launch/README.md)

The 64-site calculation quantizes a longitudinal matter lattice and a local memory. We can include their total action in a single gravitational degree of freedom. The spatially varying part of the gravitational equations remains open. Here is a way to see both statements in the same setup.

## The part we can keep

Use $s=\log t$, volume normalization $\mathcal V=64M/r_0^2$, homogeneous log length $\sigma$, $p_\sigma=-\mathcal V\lambda$, $\lambda>0$ and $z=1/\lambda$. Take the averaged constraint as a model assumption

$$
-\frac{p_\sigma p_s}{\mathcal V}+\frac{p_\sigma^2}{4\mathcal V}+H_m=0.
$$

Then $-p_s=\lambda\mathcal V/4+zH_m$. This gives exactly the same multiplier for every action in the [circuit](Quantum.md) if we specify their order as a split evolution in area time. Each field gate has action $`K=M[a]_1`$. For the station and delivery use their actual positive actions $K$. Include the freely evolving homogeneous material clock $T$ and multiply the ordered product by the commuting phase

```math
\exp\{-i\tau(\lambda\mathcal V/4+z p_T^2/(2\mathcal V))\}.
```

Here $\tau$ is the elapsed log area, $\log(5/4)$ through tick 16. Delivery can extend that duration. Equivalently one can distribute these actions over ordered subintervals of area time. This defines a scheduled model. It does not derive the schedule from a material controller. The front advances one edge per discrete tick. No claim is made about continuous propagation within a tick.

All actions commute with $p_\sigma$ and $p_T$. Choose smooth normalized wave packets compactly supported in the interior of $1\le z\le1+2^{-136}$ and $|p_T/\mathcal V-1|\le2^{-137}$. Matter and record probabilities for observables diagonal in these momenta are averages over the separate calculations. The clock advances by $\tau z p_T/\mathcal V$. Its ideal rate differs from unity by less than $2^{-134}$. Clock localization is not used to time the operations.

On smooth packets differentiate the product with respect to $p_\sigma$. The shift of the conjugate coordinate is

```math
\Delta\sigma=-\tau/4+z^2\left[\tau p_T^2/(2\mathcal V^2)
+\frac1{\mathcal V}\sum_j U_{<j}^\dagger K_j U_{<j}\right],
```

where $`U_{<j}`$ is the actual earlier product. Indeed $\partial z/\partial p_\sigma=z^2/\mathcal V$. All displayed contributions inside brackets are positive. Clipping bounds the field part of the bracket by $4160 M/\mathcal V=65r_0^2$ through tick 16. The **direct** apparatus actions including delivery contribute less than $7\cdot10^{15}/\mathcal V$ before multiplying by $z^2$. They can also change the field term indirectly. The small norm estimate for the restricted record circuit gives no estimate of that indirect effect on all later gates. This argument uses a bounded action and the exact product. It assumes no equality between output probabilities and energy estimates.

## An explicit obstruction

Take the initial one-sided launch with a quiet link at the observer and a changed link just outside the quiet interval. Initial radial velocities coincide and angular momenta vanish. In the classical center data the two link energies in the proposed lattice rule differ by the positive quantity

$$
S(0.15)^2(1-\cos(\alpha h)).
$$

Even if one divides every edge equally between its endpoints, deep quiet sites and sites touching the changed link have different local sources. A uniform left side of a local gravitational energy constraint cannot equal both with a common clock and no other compensating source. This is a failure of the proposed **uniform** completion. A single average cannot settle it. An additional localized apparatus raises a further source question.

A concrete next target is a dynamics with local geometry that solves both the energy and momentum constraints on this launch, propagates them under each step and allows the receiver to form a calibrated clock ratio. The [separate classical calculation](../Launch/README.md) provides one example of local gravity and arriving signals with different preparations. It has no quantum apparatus. Combining the two requires a shared state and equations. Counting them as one proof would hide the very assumption this comparison exposes.
