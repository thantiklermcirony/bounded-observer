[All studies](../../ORDER.md) · [Original source](../../collection/Sourced-Room/Clock.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What an internal clock predicts even when the geometry changes

[Guide](README.md) · [Model and minimum](Minimum.md) · [Dynamics](Dynamics.md) · [Checks](Checks.md)

## 1. A comparison that uses no external time coordinate

Take the actual clock $T$ of [the model](Minimum.md). Consider smooth initial data with $T$ spatially constant, $nT=w>0$ uniform, the three scalar velocities $n\phi=0$ throughout the initial patch and $J=a^3$ uniform there. Take zero electric displacement, with the magnetic shift of the model. The spatial metric and extrinsic curvature satisfy the Einstein constraints. First allow arbitrary shear, shape and ordinary magnetic flux satisfying Gauss and Bianchi. No prescribed lapse beyond the physical clock is necessary.

Use spatial coordinates transported along the clock normals, with
$$
 Z=\sqrt{-\nabla_\mu T\nabla^\mu T},\qquad n=Z\partial_T,\qquad
 J=\frac{\det(\partial_i\phi^A)}{\sqrt{\det h}} .
$$
The measured variable is the proper density of ruler labels, or equivalently the inverse proper volume occupied by a small fixed cell of readings. For the initial derivatives below, holding the three rod readings fixed instead gives the same answer. Their velocity across the normal lines is initially zero and the initial spatial gradient of $J$ vanishes. Both qualifications matter at second order.

Let $`\theta=\mathrm{tr}\,K`$, with expansion positive. At launch
$$
 w\partial_T\log J=-\theta . \tag{1}
$$
Thus the two signs of the [minimum embedding](Geometry.md) give opposite initial slopes. There is a different result at second order.

## 2. Eliminate extrinsic curvature from the acceleration

Use the spatial derivative matrix $`A^A{}_i=D_i\phi^A`$, its inverse $`B^i{}_A`$ and $S_i=A^{-1}D_i A$. In this section $B$ without a hat is that inverse matrix. The shifted magnetic vector has a hat. The magnetic force in [Dynamics (1)](Dynamics.md) is

```math
 G^A=s B^i{}_A \widehat B_i .
```

Indeed contraction of the two spatial gradients against the alternating tensor gives the cofactor of $A$, namely $J$ times its inverse with indices exchanged. The constant Euclidean internal metric is part of this chosen model.

The clock is free, so $n\log Z=-\theta$. The clock normals have spatial acceleration $-D\log Z=0$ throughout the initial patch. Raychaudhuri's equation there gives

```math
 n\theta=-|K|^2-\mathrm{Ric}_4(n,n),\qquad
 \mathrm{Ric}_4(n,n)=w^2+|\widehat B|^2/2 .
```

The spatial gradients of the stationary triplet drop out of this trace-reversed component. The rod equations give $w^2\partial_T^2\phi^A=\Delta_h\phi^A-G^A$ on the slice. Differentiate the logarithm of the two volume factors twice. The first derivative of the coordinate rod matrix is zero. Thus

```math
 w^2\partial_T^2\log J
 =B^i{}_A D_i(\Delta_h\phi^A-G^A)-n\theta-\theta^2 .
```

For the spatial part the divergence of $`D_i\log J=\mathrm{tr}\,S_i`$ vanishes by the initial uniformity. Commuting the Laplacian past a scalar gradient gives

```math
 B^i{}_A D_i\Delta_h\phi^A
     =\sum_i\mathrm{tr}(S_i^2)-\mathcal R ,
```

with the sum in an orthonormal frame. Apply $\mathcal R+\theta^2-|K|^2=2\rho$. The result is the local identity

```math
 \boxed{ w^2\partial_T^2\log J
 = -|A|^2-\tfrac12|\widehat B|^2
   +\sum_i\mathrm{tr}(S_i^2)-B^i{}_A D_iG^A.} \tag{2}
```

There is no explicit extrinsic curvature left. The spatial fields and the chosen clock still matter. The traces of squares of general nonsymmetric $S_i$ need not be positive. This is not a global focusing inequality.

## 3. A central value common to different worlds of readings

At a smooth, rotationally symmetric centre with $`\phi=f\,\mathbf n`$ and the regular gauge field, $A=aI$ up to rotation, $D_i A=0$ and $\widehat B=0$. Its divergence is $s$ even there. Consequently $`B^i{}_A D_i G^A=s^2/a^2`$. We obtain

```math
 \boxed{\left.w^2\partial_T^2\log J\right|_c
       =-3a^2-\frac{s^2}{a^2}=-3a^2-g^2 a^4.} \tag{3}
```

This holds at rest, in expansion and in contraction on the specified initial preparations. At the same centre $J_{TT}/J$ generally differs from $`(\log J)_{TT}`$ by $\theta^2/w^2$. The distinction matters even for the sign of the observed change in curvature of a graph. Using external proper time in place of $T$ also changes the second derivative when the clock rate changes.

For a separate spherical check put $z=\chi/r,\ p=dr/d\ell,\ y=z^3$, using initial proper distance $\ell$ and $\chi=f/a$. In a radial frame the stretches are $u=a/z^2$ and $v=az$ twice. Write $t=v'/v=(1/y-p)/r$ where primes denote $d/d\ell$. The radial block of $S$ is diagonal with entries $-2t,t,t$. Each tangential block has two off-diagonal entries $t$ and $(p-y)/r$. The force is $G=(s^2 f/(3u^2))\mathbf n$. Substitution yields

```math
 \sum_i\mathrm{tr}(S_i^2)=
 -\frac{2(1-py)(2y^2+py-3)}{r^2y^2},\qquad
 B^i{}_A D_i G^A=\frac{s^2}{3u^2}(7-4py).
```

These reproduce the independent zero-expansion result in [Dynamics §6](Dynamics.md) and tend to $0$ and $s^2/a^2$ at the centre.

## 4. Remove the unknown coupling from a comparison

At the centre of a **spherical minimum preparation** define the signed slope $L_c=w\partial_T\log J$ and downward curvature $D_c=-w^2\partial_T^2\log J$. Let $k_c$ be the central spatial sectional curvature measured on the clock slice. Equations (1)–(3) and [Geometry (2)–(4)](Geometry.md) give
$$
 \boxed{\frac{s^2}{a^2}
      =D_c-3a^2
      =-\frac{27}{5}k_c
      =\frac35(L_c^2-3\rho_0),\qquad
       \rho_0=(3a^2+w^2)/2.} \tag{4}
$$
The first equality still holds for a smooth spherical preparation away from the minimum. The last two require the minimizing geometry and central isotropy of the embedding. The energy bound, the unit gradient normalization and $8\pi G=1$ are substantive inputs. Equation (4) does not estimate $G$ from pure observation. One could calibrate $g$ from the dependence of the mixed cubic coefficients on the rod values in a separate experiment, as in [the earlier discussion](../Common-Cone/Observables.md).

For $a=w=1$, $|s|=1$, the minimum predicts $k_c=-5/27$, $L_c^2=23/3$, $D_c=4$. The initially nonexpanding comparison gives $k_c=2/3$, $L_c=0$, **the same $D_c=4$**. The coupling is invisible to these sign-blind tests under $s\mapsto-s$. The orientation of shifted flux supplies a separate signed test.

## 5. What would falsify the model here?

Calibrate the clock kinetic normalization, the local slopes and the constancy of the initial label density independently. Infer proper volumes of nearby fixed-reading cells at equal clock readings, and take the small-cell limit. Compare fits to $\log J$ in shrinking time windows. Determine $k_c$ independently from the area of small geodesic spheres, $A(\ell)=4\pi\ell^2(1-k_c\ell^2/3+O(\ell^4))$. A test of (4) requires independent evidence that the preparation realizes the specified energy minimum. A failed minimum test need not reject (3).

Equation (3) alone predicts $D_c\ge 3a^2$ and independence from the spherical expansion rate at fixed $a,g$ under the stated preparation. Violations above controlled errors would exclude the joint assumptions. Finite resolution, variations in the initial data, higher-derivative forces, noncanonical clocks, additional fields, non-spherical jets and actual access to these observables all need separate checks. No existing material is asserted to implement this experiment.
