[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Trace/Selection.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does a working observer select the law?

[Guide](README.md) · [Three-bit gate](Decision.md) · [Separated records](Cells.md) · [Earlier gravity](../Autonomous-Reader/Gravity.md)

The same two tests that establish compatibility also give a counterexample to uniqueness. One can change an actual force on the signal, leave the devices and preparations unchanged and keep both tests above 99.99% success. This is a statement about finite tolerances and finite inspection times.

## 1. A continuous family passing the same tests

Let $V=48^3$. In each complete apparatus add the following time-independent term in physical energy units, with $\psi$ the normalized signal,

```math
 \Delta H_\lambda=\frac{\lambda}{2V}\int(1+\tanh\psi(y))\,dy,
 \qquad 0\le\lambda\le0.0003 .
```

It is bounded, positive and translation invariant on the cube. Its spatial form needs no knowledge of the probe mass, signal sign, clock schedule or register. The same parameter is used in the two designs. The extra preparation energy is at most $0.0003$.

The unitary variation formula gives a norm distance at most $t\lambda$ between the evolved states with and without this extra term. For any terminal bad-event projector the square root of the failure probability increases by at most that norm. The three-bit test through time 4 therefore has bad-event amplitude bounded by
$$
 0.00555+0.001365+4(0.0003)=0.008115 .
$$
For the separated memories through time 20 the bound is
$$
 0.00004+0.00329+20(0.0003)=0.00933 .
$$
Both squared bounds are below $10^{-4}$. The margins cover the joint analogue and decision events where those are claimed. The original sharper error ceilings need not survive.

## 2. The difference is a force

Use $`P_\psi=\int\Pi_\psi(y)\,dy`$ in normalized variables. The projection retains the constant mode. At identical preparation the difference from the unperturbed initial slope of its mean is

```math
 \Delta\frac{d}{dt}\langle P_\psi\rangle\bigg|_{0}
 =-\frac{\lambda}{2VL^2}\int\langle\mathrm{sech}^2\psi(y)\rangle_0\,dy .
```

This follows directly by translating the signal by a constant and differentiating the bounded potential. Equivalently compute the commutator in the initial Gaussian. The memory couplings have no dependence on the signal coordinate or momentum. The new slope is strictly different for every positive $\lambda$ since the integrand is positive at every finite field value. An additive energy offset alone could not do this. The uniform signal momentum is a concrete theoretical discriminator. Its sensitivity is suppressed by $L^{-2}$ and resolving it experimentally is a separate question.

The parameterization is for fixed apparatus scales. This does not compare two renormalized continuum theories. It defeats the inference from **these successful observer tasks alone** to a unique dynamics. Requiring an exact symmetry, a continuum limit with scale-independent coupling, or a larger set of records could impose additional restrictions. Each would have to be derived or stated.

## 3. Why the energy budget matters for gravity

Restore the radius unit $R$ and set $\hbar=c=1$. In the homogeneous classical background with field amplitude scale $L/R$ and normalized slopes one, the density of the four labels is $2 L^2/R^4$. Applying only the earlier flat homogeneous **classical** constraint $H^2=4\pi G(t_s^2+3b_s^2)/3$ gives

```math
 HR=\sqrt{16\pi/3}\,L\,\ell_P/R,\qquad \ell_P=\sqrt G .
```

Thus even imposing the illustrative target $HR\le10^{-3}$ on those labels alone requires $`R/\ell_P\ge10^3\sqrt{16\pi/3}\,L`$. The required ratio grows with clock resources. Increasing $L$ at fixed radius is not a free path to arbitrarily good accuracy with negligible curvature.

This comparison omits the timers, memory, vacuum treatment and inhomogeneous stress. It is not a gravitational solution of either quantum model. No theorem gives $10^{-3}$ as a sufficient expansion tolerance for either machine. A joint bound would need the response of the geometry, the causal transport of the comparison and a justified energy prescription at the same cutoff. The background calculation identifies a compatibility condition to investigate.
