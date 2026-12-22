[All studies](../../ORDER.md) · [Original source](../../collection/Sourced-Room/EvolutionTest.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Evolving the measurement instead of inserting the predicted answer

[Guide](README.md) · [Clock calculation](Clock.md) · [Curved field metric](TwoMeasurements.md) · [Evolution program](../../collection/Sourced-Room/evolve.py) · [Recovered parameters](../../collection/Sourced-Room/inverse.txt)

## What was simulated

We tested the central acceleration by evolving the metric and the fields on a short time interval and differentiating the resulting record of the ruler density. Neither the acceleration formula nor the parameter inversion is used as an evolution equation. The calculation shares the underlying gravitational and matter equations with the derivation. It is an internal consistency check.

Set $a=w=1$ and use the free clock reading $T$ as time. Transport the radial coordinate $x$ along clock normals. At launch $x$ equals the field radius for the minimum and flat geometries, and proper distance for the initially stationary metric. Use even functions of $x$,
$$
 ds^2=-N^2 dT^2+e^{2A} dx^2+x^2 e^{2B}d\Omega^2,\quad
 r=xe^B,\qquad f=xh,\quad nf=xq .
$$
Here $A,B,h,q$ are numerical variables, distinct from the matrices of [Clock](Clock.md). The clock wave equation integrates exactly to $`N=\exp[A+2B-(A+2B)_{\rm initial}]`$. The initially constant clock rate is one. Write $k,v$ for the radial and tangential eigenvalues of extrinsic curvature and $\theta=k+2v$. Define
$$
 \partial_l=e^{-A}\partial_x,\quad p=r_l,\quad R_1=r_{ll}/r,\quad R_2=(1-p^2)/r^2,\quad
 U_m=g^2 W(f)^2/(2r^4).
$$
The functions $S,W$ come from the [target geometry](Target.md). The [spherical field equations](Dynamics.md) in this gauge become

```math
 \begin{aligned}
 nA&=k,\quad nB=v,\quad nh=q,\\
 nk&=N_{ll}/N+2R_1-\theta k+f_l^2-U_m,\\
 nv&=pN_l/(rN)+R_1-R_2-\theta v+S^2/r^2+U_m,\\
 x\,n q&= f_{ll}+(2p/r+N_l/N)f_l-\theta xq-
             2SS'/r^2-g^2W S^2/r^4 .
 \end{aligned}
```

Here $n=N^{-1}\partial_T$. For the hyperbolic metric $S=\sinh(bf)/b$, the regular combination $SS'-f=2b^2 W$ avoids cancellation. The diagnostic density is
$$
 J=S(f)^2 f_x \exp(-A-2B)/x^2 .
$$
The programme calculates the Hamiltonian and momentum residuals, respectively
$$
 R_2-2R_1+v^2+2kv-\rho,\qquad 2[(k-v)r_x/r-v_x]-xq f_x .
$$
The clock momentum contributes $1/(2N^2)$ to $\rho$.

## Boundary treatment and a failed run

At zero use smooth even extension and derivative limits. For example $(e^{-2B}-e^{-2A})/x^2$ tends to $e^{-2A(0)}(A_{xx}(0)-B_{xx}(0))$ because $A(0)=B(0)$. A first implementation omitted the prefactor. The centre then violated the equality of radial and tangential Ricci components as soon as the geometry moved. In the unit minimum example the maximum Hamiltonian residual on the finest mesh was about 20 even while the clock result looked close. This rejected that implementation. Restoring the factor, using cancellation-safe expressions for $p^2-1$ at launch and improving initialization of the stationary solution reduced the residuals to the reported range. The current solver contains those corrections.

The mesh extends to $x=1$ initially. Fourth-order centred differences use two neighbours each side. Each of the four explicit Runge–Kutta stages discards two outer points, so no fictitious external data are filled in. With three time steps per mesh length the final retained radius is $1/4$ at $T=1/32$. Residual checks cover $0\le x\le1/8$ and all recorded steps. This is intentionally a short-time calculation, with no claim of long-term stability.

Run with 128, 256 and 512 initial intervals. The backward record is obtained by reversing the initial extrinsic curvature and reversing the sign of the free clock when time is reversed. The clock coordinate again increases in the forward run. This works because the initial rod velocities vanish and the gauge field is purely magnetic. We sample centred first and second differences with a five-point formula at spacings $1/256$ and $1/128$. Spatial refinement keeps those time comparison intervals fixed. It does not remove their truncation error.

## Contrasts

For unit $g$ on the expanding branch the [output](../../collection/Sourced-Room/evolve.txt) gives the following. The initially stationary case is time symmetric in the metric and rods. At the centre $J=1$ initially.

| Launch | $`(\log J)_T`$ | $`(\log J)_{TT}`$ | $J_{TT}$ | $J$ at $T=1/32$ |
|---|---:|---:|---:|---:|
| Minimum | −2.768875 | −4 | +3.666667 | 0.9152587 |
| Initially stationary | 0 | −4 | −4 | 0.9980488 |
| Spatially flat | −2.449490 | −4 | +2 | 0.9244458 |

Switching the source off gives logarithmic acceleration $-3$. Doubling it gives $-7$. The raw density can be bending in the opposite direction from its logarithm. The trial at the centre does not give a lifetime for the spatial chart.

For the [two-measurement test](../../collection/Sourced-Room/inverse.py) the initial spatial curvature is inferred from the metric arrays by integrating proper distances to $x=1/32,1/16,1/8$ and extrapolating $6(\ell-r)/\ell^3$ quadratically in $\ell^2$. A fit to the central time record supplies $D_c$. Only after both fits is [equation (2)](TwoMeasurements.md) used. Four chosen inputs were recovered within $0.0003$ for the squared source and $0.0001$ for the target curvature. These are deterministic simulation tolerances with no experimental noise model.
