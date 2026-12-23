# The boundary of the apparatus

**R67 · Scope of the shift argument**  
[Central proof](README.md) · [Finite network](../Network/README.md) · [Driven ring check](../Network/check.py)

## A field can vary inside the experiment

In the continuum action of [Mix](README.md) the substitution $\vartheta_j=\chi+L_j(\sigma)$ absorbs the full space-time derivative. It works for arbitrary inhomogeneous fields when the same function $b_j(\sigma)$ is used throughout, the action outside the specified kinetic terms is invariant under the substitution, and the transformed initial and boundary conditions agree. In that case the Einstein equations have exactly the same transformed source for each label, even for nonzero spatial gradients. This is a classical equivalence of equations. It does not show that initial data evolve through a complete clock interval or that all clocks finish simultaneously.

The conditional quantum analogue has a precise finite regulator. Take a finite graph with site targets $(s_i,\chi_i)$, smooth positive kinetic metrics as in (1) of Mix, and a common sign schedule across the graph. Put the same Laplace–Beltrami prescription on each target. Couple adjacent sites by bounded functions of their **intrinsic target distance in that metric**. Assume a smooth complete extension respecting the angular symmetry and the same self-adjoint realization after the coordinate shift. The point transformation is an isometry to the common metric $`D\,ds^2+F\,d\vartheta^2`$. Its pullback is unitary by the target volume measure, intertwines the Laplacians by their gradient forms, and intertwines the distance interactions. This uses a very specific link rule. The interaction of two sites can itself depend on the switch.

On input support entirely before the switches the unitary is the identity. On output configurations in which all sites have completed the pulse it is a simultaneous angular translation. If the common dynamics conserve the total angular charge and the input has fixed total charge, the completed part therefore carries exactly the phase of [Mix §3](README.md). Local charge may have moved between sites. The projector to completion commutes with total angular charge. If its probability is $p$, the total failure is at most $1-p$ plus the ideal completed loss. This identity is conditional on $p$. A bound for $p$ is supplied for [a separate choice of links](../Network/README.md). There is no claim of quantized inhomogeneous Einstein gravity.

## An ordinary spatial mask can break the equivalence

Suppose one simply turns on the mixed term inside a subregion with a scalar material mask $m(x)$ and uses unchanged spatial derivatives elsewhere. A local angle redefinition would need

```math
 dL=m(x)\,\frac{b_j(\sigma)}{F(\sigma)}\,d\sigma,
 \qquad 0=d^2 L=\frac{b_j(\sigma)}{F(\sigma)}\,dm\wedge d\sigma.
```

A varying spatial edge and a timelike clock generically violate this necessary condition. The sign of the memory can then be available outside the covered region. This is a failure of the direct cancellation argument. It is not a theorem that all local controls must fail.

A concrete test takes four real angular displacements on a ring with spring Laplacian $L$ and prescribed clock. In a branch $z=\pm1$ use

```math
 H_z=\tfrac12\|p-z b(t)m\|^2+\tfrac12\chi^TL\chi,\quad
 b(t)=\sin(\pi t),\quad 0\le t\le1.
```

Start at zero. The uniform mask leaves only a uniform shift. For $m=(1,1,0,0)$ the nonconstant part has norm one and eigenvalue two. The mode obeys $\ddot x+2x=-z\dot b$ with zero data. Its final energy is

```math
 \tfrac12\left|\int_0^1\dot b(t)e^{i\sqrt2\,t}dt\right|^2
     =\frac{4\pi^2\cos^2(1/\sqrt2)}{(\pi^2-2)^2}\simeq0.36843.
```

The two signs give opposite mode displacements, hence a potential record despite the same energy. The [independent numerical integration](../Network/results.txt) resolves this difference. This is a driven mechanical ring without gravity.

## The reference and the boundary are physical inputs

The general angular field permits angular gradients. An alternative is to put an independent internal rotor on each material site and connect only the clock fields. This preserves the angular translation separately at every site. It changes which physics is probed. The [single-receiver experiment](../Network/README.md) uses that choice. The [radiation calculation](../Radiation/README.md) asks what happens to local sources that cannot rely on the angular symmetry. Both qualifications matter when extrapolating to living observers or real instruments.
