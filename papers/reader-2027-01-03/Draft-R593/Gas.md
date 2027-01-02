# One massive gas can change every pressure at fixed particle flow

**R593 · Exact control of smooth initial data and a passive obstruction**

[Pressure test](Fork.md) · [Finite collision bank](Elastic.md) · [Rational certificate](gas.py) · [Output](gas.txt)

Can the pressure settings needed in the gravity argument exist in a constrained matter model when even the distribution of phase-space density values must stay fixed? There are two very different answers. An open class of nonequilibrium gases admits all six variations. A passive gas can forbid every nontrivial exact operation of this type. The mass, spacetime dimension and observer can be the same.

## 1. Conditions on a local preparation

Use one species on the future unit mass shell. Write $p=(E,\mathbf p)$ in a reference frame, $E=\sqrt{1+|\mathbf p|^2}$. For a future unit normal covector $n$ let $e=n\cdot p$ and $`d\mu_n=e\,d^3\mathbf p/E`$, the usual momentum element on that slice. A nonnegative smooth distribution $f$ gives

```math
 N^a=\int (p^a/e)f\,d\mu_n,\qquad
 T^{ab}=\int (p^a p^b/e)f\,d\mu_n .
```

The charge across the slice is $`N\cdot n=\int f\,d\mu_n`$. We ask to hold fixed at **each position on the patch**

* every integral $`\int C(f)\,d\mu_n`$ for which it exists, with $C(0)=0$,
* all four components of particle current $N$,
* the four energy and momentum densities $Tn$.

Within that constraint we seek all six transverse stress changes. The first requirement includes fine-grained entropy with $C(f)=-f\log f$. Only one distribution is used. Requiring equality for every $C$ is stronger than conserving a few low moments. A volume rearrangement of momenta suffices for these scalar invariants. Such a rearrangement need not be a canonical transformation of position and momentum together. No claim about dynamic reachability by collisionless motion follows from the invariants.

## 2. A full-rank family

Take a smooth nonnegative compactly supported $`f_*`$ with two disjoint open balls where it is positive and its gradients in the reference spatial momentum coordinates are respectively $(1,0,0)$ and $(0,1,0)$. For example use balls of radius $3/5$ centred at $(15/8,0,0)$ and $(0,15/8,0)$. Multiply $3+p_1$ and $3+p_2$ by smooth cutoffs equal to one there, supported inside the corresponding balls of radius $3/4$. Add the reflected copies to make the distribution even. These affine patches are an existence device. Nearby distributions remain admissible by the rank test.

Keep as thirteen moments the three reference spatial components of $N$ and all ten components of $T$. The missing $N^0$ follows from fixed $N\cdot n$ because $n_0\ne0$. Let $F$ be a linear combination of the thirteen moment functions. Move momenta by the flow of
$$
 Z=\frac{E}{e}\nabla_{\mathbf p}\times A,
$$
where $A$ is smooth with compact support in either patch. The weighted divergence is zero. The first variation of the integral of $F$ under transport of $`f_*`$ is

```math
 -\int F\,(\nabla\times A)\cdot\nabla f_*\,d^3\mathbf p
 =-\int A\cdot(\nabla F\times\nabla f_*)\,d^3\mathbf p .
```

If it vanishes for all choices, then $\nabla F$ is parallel to the first axis on one ball and to the second on the other. The moment functions are real analytic throughout the connected mass shell because $e>0$. Both parallelism conditions thus hold everywhere, forcing $F$ constant.

There is no nontrivial constant combination. Multiplying by $e$ gives a quadratic in $p$ plus a linear form vanishing on the unit mass shell. Separate the odd part under spatial inversion. Varying the radius forces both the mixed time-space terms and the spatial linear term to vanish. The even part implies the spatial quadratic is isotropic. Substituting $|\mathbf p|^2=E^2-1$ leaves a polynomial of degree at most two in $E$ on an interval. Its coefficients force the remaining terms to vanish. Since the omitted linear coordinate has coefficient $n_0\ne0$ in $e$, the constant itself vanishes. This argument uses positive mass. On the massless shell the metric trace supplies an immediate dependence.

Thus the differential onto the thirteen moments is surjective. Select thirteen vector potentials giving an invertible matrix. Compose their flows at thirteen small times and use the inverse function theorem. **Every sufficiently small target moment change is attained exactly** by a reversible rearrangement, including
$$
 \Delta N=0,\qquad \Delta T=Y,\qquad Y n=0 .
$$
Every integral of $C(f)$ above is unchanged for the finite map. Following a small line in the six-dimensional target via the inverse chart keeps the stipulated moments fixed along the entire preparation path. The inverse operation uses the reversed flows. These parameters index Cauchy data. They are not elapsed time in the Einstein–Vlasov solution.

The [integer and rational test](gas.py) fixes the same thirteen centres and potential axes for all 38 orientations and for the rest normal. Take normalized bump potentials near the centres. On the affine patches the limiting derivative columns are, up to chosen signs, the sampled momentum partial derivatives perpendicular to the gradient. The script uses rational unit-shell points and unnormalized normals, which only scale the rows by nonzero constants. It verifies 39 nonzero rational determinants. Since the list is finite, one sufficiently small positive bump width works throughout. This is a rank certificate. A tiny determinant can make a poor device. No positive lower bound on useful amplitude uniform over arbitrary distributions or boosts is inferred.

## 3. What this buys on a spacetime patch

Vary the prescribed $Y$ smoothly in a local slice frame, multiplying by a bump supported in a small spatial patch. The inverse matrices persist by continuity. The parameter-dependent inverse function theorem therefore makes the controls smooth in space, identically zero outside the preparation region. The unchanged initial geometry and unchanged $Tn$ then satisfy the **same** Einstein constraint equations, including every tangential derivative. The open rank condition persists for small changes and small changes of the slice. At the central state the analytic argument works for every timelike normal, so a finite collection can be accommodated simultaneously. At any frame in a fixed compact range one can also use a finite subcover of invertible control charts.

For an explicit initial state take a compact flat three-torus, homogeneous even $`f_*`$, extrinsic curvature $K=Hh$ with expanding sign and $3H^2=\kappa\rho$ for $\kappa>0$, zero cosmological constant. The momentum constraint holds by evenness, and the scalar constraint holds since $`(\mathrm{tr}\,K)^2-|K|^2=6H^2`$. The prepared data therefore have smooth local Einstein–Vlasov developments by [the Cauchy theorem reviewed by Andréasson, Theorem 1](https://arxiv.org/pdf/1106.1367#page=14). One can tilt the surface locally while preserving spacelikeness, using a sufficiently small tilt if necessary. The interpolation proof allows shrinking the spatial tilts uniformly. For selected larger tilts a small core and a smooth transition over a larger ratio of radii suffice, so the added slope from the cutoff can be made small. In a smooth local development the distribution at the central event is the same scalar on the mass shell. Thus nearby slice data retain the needed freedom. All trial restrictions use the normal of the slice actually prepared.

This establishes existence of the individual initial states and their local developments in a known gravitational model. At the central event smooth changes in the curvature readings follow directly by Gauss, Codazzi and the Einstein relation. An application of the full [scan theorem](Fork.md) to a proposed microscopic theory would additionally require smooth dependence of all iterated experiments and nearby event readings. The cited existence statement alone is not used to assert that stronger property. There is no derivation here that a finite apparatus can implement these spatially distributed momentum maps. In particular the construction cannot silently ignore a force, battery or compensating stress in a time evolution. [Elastic](Elastic.md) supplies a different finite model that explicitly counts its controller.

## 4. A passive obstruction and the energy cost of changing pressure

Let $a$ be a future unit covector, $h(p)=a\cdot p$, and $f_0=\phi(h)$ nonincreasing with bounded superlevel sets of finite measure above zero. Assume the integrals below exist. Among distributions with the same superlevel volumes in $d\mu_n$, $f_0$ minimizes $`\int h f\,d\mu_n`$. Indeed each superlevel set of $f_0$ is a lowest-cost sublevel of $h$. Exchanging mass outside that set with the missing equal volume inside strictly lowers cost unless the two sets agree up to null sets. Level surfaces have zero measure. Integrate over levels to get equality only for $f=f_0$ almost everywhere. This proof allows compact momentum support.

But the cost is exactly $a_b T^{bc} n_c$. Holding $Tn$ fixed **exactly** therefore prevents any such rearrangement from changing pressure. The obstruction survives tilt. It applies to this gas without a compensating sector. A rotation of the full apparatus, exchange with a reservoir or a change in the density histogram would be a different experiment. The [discrete control](gas.txt) enumerates all 5,040 rearrangements of seven ordered bins.

For a thermal example $f_0=A\exp(-\beta h)$ with $\beta>0$, write $`M=\int f\,d\mu_n`$ and $`D=\int f\log(f/f_0)\,d\mu_n`$. At equal number and equal $\int f\log f$, direct substitution gives

```math
 \beta\,a_b\Delta T^{bc}n_c=D\ge0 .
```

The inequality follows by integrating $x\log(x/y)-x+y\ge0$. It also gives a quantitative control. For positive $x,y$ the integrand bounds $(x-y)^2/[2(x+y)]$ from below, by integrating the second derivative $1/x$ between $x,y$ and replacing it by $1/\max(x,y)$. Cauchy–Schwarz then gives for any bounded readout $F$,

```math
 |\Delta\!\int F f\,d\mu_n|^2\le4M\|F\|_\infty^2\,\beta\, a_b\Delta T^{bc}n_c .
```

A finite energy window makes a pressure component a bounded readout. The full thermal tail requires a separate estimate. This inequality charges an increase in the measured energy for an exact density rearrangement. It allows a first-order signal at second-order energy cost. At rest with an isotropic differentiable $f_0$, however, the trace-pressure function $|\mathbf p|^2/E$ is radial, so its first variation under these solenoidal controls also vanishes. The exact passive obstruction alone must not be used to exclude every infinitesimal tilted experiment.

**Lesson.** Even with identical kinematics and the same preserved quantities, availability of these controls can distinguish a prepared nonequilibrium gas from a passive one. This is a precise limitation on an observer's options. It does not select an initial thermodynamic state of the universe.
