[All studies](../../ORDER.md) · [Original source](../../collection/Return-Field/Frame.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When do all internal directions look alike?

[Guide](README.md) · [Composition](Composition.md) · [Field dynamics](Dynamics.md) · [Sky test](Sky.md) · [Checks](../../collection/Return-Field/compose.py)

**Conditional dimension test.** Suppose a single reversible system must carry a scalar phase and a complete set of equivalent traceless directions. Every normalized traceless Hermitian generator must be convertible to every other one by a change of basis of that same system. At least one such direction must exist. Exactly two matrix channels pass. They give one scalar and three traceless directions.

The test is a statement about elementary calibration. Higher-dimensional composites do not have to be elementary themselves. There is no inference that all physical particles or all observers are qubits.

## 1. Direction equivalence and an operational cone

Use the cost calibrated by [Composition](Composition.md) for one nonzero slot. Normalize $\tau(H^2)=1$. For $d=2$ the nonzero traceless Hermitian generators of unit length have spectrum $(1,-1)$, so a unitary basis change takes any one into any other. For $d\ge3$ compare generators proportional to
$$
 \mathrm{diag}(1,-1,0,\ldots),\qquad
 \mathrm{diag}(1,1,-2,0,\ldots).
$$
They still differ in rank after normalizing. A scalar $d=1$ has no traceless direction. Even a requirement that every direction be convertible to its own negative by unitary conjugation gives the same answer since the second spectrum is not sign symmetric.

For two channels write an arbitrary infinitesimal return as $H=tI+\mathbf x\cdot\boldsymbol\sigma$ with Pauli matrices. Its normalized trace square is $t^2+|\mathbf x|^2$. Ask a different question. When does **every pure probe** give a nonnegative expectation of the increment? By the extremal eigenvalues this is precisely $t\ge|\mathbf x|$. The quadratic determining the boundary is
$$
 \det H=t^2-|\mathbf x|^2
       =2\tau(H)^2-\tau(H^2).
$$
This derives a positive cost and an ordered cone on the same tangent space from two different operations. On the determinant-one positive sheet $t=\cosh r$, $`\mathbf x=\sinh r\,\mathbf n`$, the induced positive distance element from the negative of the determinant form is $`dr^2+\sinh^2r\,d\Omega_2^2`$. It agrees with a flat polar expression only to lowest order near the origin. This is the standard hyperboloid construction. Neither the existence of a matrix representation nor positivity of the cost says that ordered increments are physical future directions.

If a spacetime frame is **by premise** locally coordinatized by this one subsystem, with all four infinitesimal directions independent and used, it has dimension four. Requiring merely an isotropic subspace or allowing redundant directions loses that conclusion. For example a Pauli block and its copies fit inside much larger matrices. The calculation of [Dynamics](Dynamics.md) assumes three spatial dimensions and derives a physical characteristic cone in its chosen metric. Equating that cone to the order cone is a further test.

## 2. A possible shortcut that fails

Try to identify them at every event in a full-rank patch. In the local U(2) product coordinates $U=e^{i\alpha}S$, the order cone of $\theta=-iU^\dagger dU$ is the null cone of $g_0=-d\alpha^2+d\Omega_3^2$. Two Lorentz metrics with the same cone are conformal. Indeed evaluate the second metric on $(1,\pm\mathbf n)$ for every unit spatial vector in an orthonormal frame of the first. The mixed terms vanish and the spatial part is a multiple of the identity. Thus $g=e^{2\omega}g_0$ in the chart provided by $U$. This step assumes a local diffeomorphism to that chart. No FLRW ansatz is needed.

Now the target metric $h_T=d\alpha^2+d\Omega_3^2$ has the same Levi-Civita connection as $g_0$. The tension of the identity map from $g$ to $h_T$ has components
$$
 g^{ab}(\Gamma^k_{ab}(h_T)-\Gamma^k_{ab}(g))
 =2 e^{-2\omega} g_0^{kb}\partial_b\omega .
$$
The free field equation in [Dynamics (5)](Dynamics.md) forces $\omega$ constant. Write $`a_*=\exp\omega`$. Time and spatial components of the Einstein equation respectively give

```math
 0=-\Lambda a_*^2+c_m,\qquad 2=\Lambda a_*^2+c_m .
```

Hence **$c_m=1$, $`\Lambda a_*^2=1`$, and the space is locally static**. Conversely these choices solve the local equations. Unwrapping the phase locally does not justify a globally periodic time. This result excludes this direct identification for a smoothly expanding universe made solely of this matter. It does not rule out an expanding solution without the identification.

## 3. What happens if the equality holds at only one epoch?

On the full-rank FLRW solution in [Sky §1](Sky.md), $a|\dot\alpha|=|Q|/a^2$ measures the relative conversion of a clock and a length. Equality at one epoch is possible. It then drifts as the inverse square of the scale factor. In particular, its being exactly one twice at different scale factors is impossible.

For the same $c_m=1$, $`\Lambda a_*^2=1`$ and $`Q=a_*^2`$ that admitted the static solution, but allowing an independent scale factor, put $`x=a^2/a_*^2`$. Then

```math
 a_*^2 H^2=\frac{(x-1)^2(2x+1)}{6x^3}.
```

An expanding branch with $x>1$ approaches the static value in the infinite past and departs exponentially near it. Its $H$ increases toward the future, since the derivative of the right side is $(x^2-1)/(2x^4)$. This is opposite to the ordering of the widely separated published radial distance readings in Sky. The more general three-row test there does not need the static tuning.

The two roles of a metric are experimentally distinct here. Applying the positive trace square as a spacetime interval would leave no causal cone. Applying the determinant cone exactly to every material frame would preclude expansion under the same field equations. A law relating physical clocks to the metric must account for their dynamics.
