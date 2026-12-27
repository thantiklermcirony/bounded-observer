# A finite interval where the two predictions separate

**Daniel John Murray · The Bounded Observer · R243 · An exact background and interval test**

[Guide](README.md) · [Geometric law](Geometry.md) · [Source model](Pulse.md) · [Rational check](tilt.py) · [Results](tilt.txt)

The two proposed signals travel in the same expanding universe. The same gravitating clock runs in both. The same time response is measured on an untilted grid. Choose a different direction for a weak pulse and the two laws give disjoint intervals for the response. No outgoing particle or distant scattering state is required.

## 1 · Build a solution before tilting the signal

Use the homogeneous solution of [Packets](Packets.md). Call the material area $a_0(t)$ here to avoid confusing it with the area of the tilted cell. In covering coordinates take

$$
 ds^2=D(t)(dt^2-d\zeta^2)-a_0(t)(dx^2+dy^2),\qquad X^1=x,\quad X^2=y .
$$

The signal is constant in the background. Choose units with $\kappa=H=1$, $H=a+T$, $a=T=1/2$, and a timelike canonical clock with $Y'=1/a_0$. Primes denote conformal time derivatives. The Einstein equations reduce to

$$
 a_0'=Q,\qquad Q'=2D,\qquad
 D'=D[(2D+1/a_0)/Q-Q/(2a_0)] .
$$

Use $(a_0,Q,D,Y)=(1,2,1,0)$ at zero. The transverse curvature gives the second equation. The longitudinal constraint is $2Q(\tfrac12\log D+\tfrac14\log a_0)'=Q'+1/a_0$. Differentiating it gives the other base equation, $\Omega''=-Q'/(4a_0)-(Y')^2/2$ for the bracket $\Omega$. Both material currents are spatially homogeneous. This is a local cosmological solution of the specified equations.

Two examples of the matter action at weak signal are

* The positive mixture of R242 with $\alpha=1/2$. Write $V(C)=\sqrt{\det(T{\bf 1}-C)}$. Add $\alpha[T-V(C)]+(1-\alpha)b[T-V(C+P)]$ to the vacuum law in [Geometry](Geometry.md), for the two-component signal with the contraction matrices $C,P$. At zero signal its coefficients are $h=(1+b)/2$, $g_s=1/2$.
* Use the quadratic term of [Geometry §1](Geometry.md) with the same $h$ and $g_s=3/8$ instead. Its aligned normalization and weak joint tests agree with the stated assumptions. The reciprocal stiffness is constant in both examples. The alternative is a local probe law. No claim of nonlinear stability for all fields is required.

Their common background is exact. The signal response is the derivative at zero probe strength. Introducing a source that perturbs the metric at first order independently of the signal would change the experiment.

## 2 · A tilted cell with a real metric connection

Write $\zeta=z+\ell x$ with $\ell^2=8$. Identify $x,y$ modulo one at constant $z$, which imposes a screw-like identification in the covering coordinates. Equivalently one can specify that quotient at the outset. The time function and the material windings are well-defined. The base $z$ is noncompact. This choice allows an exact transverse average on a finite torus. A mode constant on this torus is oblique in the covering geometry.

Completing the square gives the variables of [Geometry](Geometry.md),

$$
 L=\sqrt{1+\ell^2D/a_0},\quad
 S=\mathrm{diag}(a_0+\ell^2D,a_0),\quad
 A=a_0 L,\quad g=D(dt^2-dz^2/L^2),\quad
 B^1_z=\frac{\ell D}{a_0+\ell^2D}.
$$

Here $W=-B$, $b=1/a_0$ and the coefficient at fixed labels is $g_{zz}-S_{11}(B^1_z)^2=-D$, so $`\gamma=D\,\mathrm{diag}(1,-1)`$. The evolution of $B^1_z$ is fixed by the solution. The change of coordinates is an independent check that the mixed Einstein equations are retained. This construction uses an oblique family of probes in a homogeneous solution. It does not manufacture an independent incoming material collision.

For either candidate the raw linearized action is

```math
 \tfrac12\int[B(t)\psi_t^2-C(t)\psi_z^2]\,dt\,dz,\qquad
 B=\frac{1+a_0}{2},\quad C=B+8g_s D .
```

One can also obtain this directly in the covering geometry from $\partial_x\psi=-\ell\partial_z\psi$ at fixed $\zeta$. The coordinate speed $\sqrt{C/B}$ is higher than one. The base metric light speed is $L$. The physical squared speed is $C/(BL^2)\le1$.

At the initial event $A=L=3$, $c=5/3$, $B_0=2$, $\beta=3/4$. Contact gives $I^2=BC=5$, the alternative gives 4. The measured comparison $(I^2/B_0^2-1)/(2(c-1))$ is respectively $3/16$ and zero. The latter is an example in which the tilted determinant coincides with the standard blank prediction at the same transverse area despite a nonzero angle. A false identification of the area with the inverse density would also change this comparison.

## 3 · A finite pulse and a bound on drift

Use [the retarded experiment](Pulse.md) with nonnegative smooth source and receiver densities, each integrated to one against $`dt\,dz`$ after the transverse average. For $T_c=1/1000$, place the source in $`0<t<T_c/4`$, the detector in $`3T_c/4<t<T_c`$ and both within $`|z|<T_c/8`$. Since $d\tau/dt=r=\sqrt{C/B}\ge1$, each detector point is strictly inside the future probe cone of each source point. The calibrated clock windows can be specified with $Y(t)=\int_0^t ds/a_0(s)$. This comparison requires coherent access to the transverse mode across the cell. No local device of zero size is assumed.

Write $P=BC$, $Z=P^{1/4}$ and $U=Z_{\tau\tau}/Z$. Then

$$
 U=\frac{1}{r^2}\left[\frac{P''}{4P}-\frac{3(P')^2}{16P^2}
                 -\frac{P'}{4P}\frac{r'}r\right],
 \qquad \frac{r'}r=\tfrac12(C'/C-B'/B).
$$

On any source-to-detector rectangle in characteristic coordinates, $\Delta u\Delta v\le T_c^2\sup r^2$. The dimensionless integral bound is $`q=\sup|U|\,T_c^2\sup r^2/4`$. With $\delta=q/(1-q)$ the measured response is enclosed by

$$
 \frac{1-\delta}{2\sqrt{\sup P}}\ \le G\le\
 \frac{1+\delta}{2\sqrt{\inf P}} .
$$

The [interval script](tilt.py) starts with $a_0\in[1,1.01]$, $Q\in[2,2.01]$, $D\in[0.99,1.01]$. The derivatives point into the lower boundaries at the starting point for the first two variables. Multiplying each derivative interval by $[0,T_c]$ keeps the upper endpoints strictly inside the proposed box and stays away from both lapse boundaries. A first exit is therefore impossible. Substitution narrows the box. The code differentiates the lapse equation and uses rational arithmetic, with enclosing square roots from integer square roots. All tests use unrounded bounds.

| Prediction | Local limit | Enclosure for the finite pulse, rounded outward |
|---|---|---|
| Contact | $1/(2\sqrt{5})$ | 0.22342 to 0.22361 |
| Other weak law | $1/4$ | 0.24979 to 0.25001 |

These intervals separate for every allowed pair of window shapes. An additional additive response uncertainty below 0.013 in each prediction would still leave a gap. This is a mathematical tolerance in source-normalized units. Field calibration, detector noise, transverse access, finite amplitude and preparation of the geometry all need separate treatment. No physical measurements have been supplied.
