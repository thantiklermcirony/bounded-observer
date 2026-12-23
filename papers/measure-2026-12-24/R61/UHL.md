# Which way does the internal surface bend?

**A signed curvature test from three gravitational readings · R61**  
[Experiment and assumptions](Drive.md) · [Wave calculation](Ball.md) · [Exact checks](Curvature/check.py) · [Lean implications](Curvature/Curvature.lean) · [Log](Curvature/Lean-log.txt)

Three launches can have exactly the same initial geometry and total stress yet distinguish a flat, spherical or hyperbolic space of controls. In a specified family of dynamics the readings determine the **signed Gaussian curvature of that internal surface** in a weak-signal limit. They can even reject the interaction model if a consistency relation fails.

The spacetime itself has three spatial dimensions and one time dimension. The two-dimensional surface here describes possible states of two control fields. Keeping these geometries separate is essential.

## 1. Where the Universal Hyperbolic Law enters

On the unit future hyperboloid in an auxiliary Minkowski three-space put
$$
 Y(C,K)=(\cosh K\cosh C,\ \cosh K\sinh C,\ \sinh K).
$$
It has $Y\cdot Y=-1$ and induced metric $`dK^2+\cosh^2 K\,dC^2`$. The ratios of the two spatial entries to the time entry lie inside the unit disk. A boost by $a$ along direction one translates $C$ by $a$. Thus $v=\tanh C$ changes to $(v+\tanh a)/(1+v\tanh a)$. This is the one-axis composition used in UHL. Taking the full two-direction boost geometry supplies a unit of rapidity and curvature $-1$.

We **assume** that geometry when testing the UHL specialization. An associative operation on an interval by itself admits many additive coordinates. Even a confirmed one-axis addition rule does not select how independent directions fit together. Nor does that rule say which object a receiver transports.

Here is the additional proposal. Let the receiver store a **tangent vector** of the control surface. Use the length of the covariant derivative for its kinetic term, with the same normalization as the base term. This is the Sasaki metric on the tangent bundle, with an additional decoupled scalar if the spare trial is desired. The geometry fixes the connection once this choice is made. Other receiver species and kinetic metrics remain possible. For the standard construction see [Riemannian Metrics on Tangent Bundles](https://link.springer.com/content/pdf/10.1007/BF01761461.pdf#page=1).

## 2. How curvature fixes the coefficient

Work on any smooth Riemannian surface near a chosen point $p$. Run a unit-speed geodesic through $p$ with parameter $C$ and use unit normal geodesics at distance $K$ to give local coordinates. The velocity $\partial_K$ has unit norm. Its inner product with $\partial_C$ is zero initially and has zero $K$ derivative by the geodesic equation and commutation of coordinate derivatives. Thus
$$
 d\ell^2=dK^2+w(C,K)^2dC^2,\qquad w(C,0)=1,\qquad w_K(C,0)=0.
$$
The last identity follows because the base curve is geodesic. In the frame $e_1=w^{-1}\partial_C,\ e_2=\partial_K$ the nonzero coordinate Christoffels are $\Gamma^C_{CC}=w_C/w$, $\Gamma^C_{CK}=\Gamma^C_{KC}=w_K/w$, $\Gamma^K_{CC}=-ww_K$. Direct substitution gives

```math
 \nabla e_1=-w_K dC\,e_2,\qquad
 \nabla e_2=w_K dC\,e_1,\qquad
 \kappa=-w_{KK}/w.
```

Consequently the tangent vector $M e_1+B e_2$ obeys the derivative convention of Drive with $A=w_K dC$. Its curvature coefficient at $p$ is
$$
 \lambda=w_{KK}(0,0)=-\kappa(p).
$$
This sign convention gives $`A=\sinh K\,dC`$ for the unit hyperbolic plane and $`A=-\sin K\,dC`$ for the unit sphere.

### Why the same experiment still works

Use the launch of [Drive §2](Drive.md) in this frame. Whenever $dC$ is nonzero initially, $K=0$, $w=1$ and $w_K=0$. Hence the controller stress and the blank state of the output pair agree **exactly** across every surface, to all orders at launch in amplitude. This refers to the values of the stress on the initial slice, without any assertion that all future time derivatives agree. The gravitational initial data are identical as well.

For $`A=a\,dC`$ let $f=a_K$. The two control equations now read
$$
 \square_g C=-\frac{w_C}{w}(dC)^2-2\frac{w_K}{w}dK\cdot dC
 +\frac f{w^2}j\cdot dK,\qquad
 \square_g K=ww_K(dC)^2-fj\cdot dC .
$$
The $F$ equation is unchanged. All contractions here use spacetime signature. The **base** Christoffels vanish at the center of the chart, so the new terms are $O(\epsilon^3)$. The mixed interaction still contributes to $B$ at second order. In Ricci and the energy replace the $C$ term by its multiple $w^2$. Since $w=1+O(\epsilon^2)$, the proof of (1) and the receiving-ball estimates go through. The comparison to the inactive spare for the original blank experiment also survives. The changed controller stress between trials is still $O(\epsilon^4)$.

For $s=3$ the central leading reading in the adding trial becomes $\epsilon^4\beta^2\kappa(p)^2$. **The blank trial alone cannot tell the two signs of curvature apart.**

## 3. Reverse a known reference, without changing its energy

Use three new trials, all at rest. Introduce a radial reference
$$
 p_0(r)=\frac{r^2}{18}L(2(r-2))L(2(4-r)),\qquad
 F=(\cos(\epsilon^2 p_0),\ \delta\sin(\epsilon^2 p_0)),\qquad \delta=\pm1 .
$$
The signs here specify an angle from $e_1$ toward the calibrated $e_2$. A reproducible orientation relative to the control directions is essential. The center stays blank initially. The reference makes the initial spatial derivative Gram matrix of the output pair exactly $\epsilon^4 dp_0\otimes dp_0$ since $A=0$ on the launch. That is the same for both reference signs, both port signs and every tested surface. In the constraint equation replace $\epsilon^2 H$ by $\epsilon^2 H+\epsilon^4|\nabla p_0|^2$. The same small-data solution works. The extra reference energy is included explicitly. These three trials agree with **each other**, while their initial energy differs from that of the earlier blank runs.

In (1) replace the coefficient of $\epsilon^2$ in $B$ by $\lambda b+\delta U_{p_0}$. The initial $M$ change is $O(\epsilon^4)$, and the reaction on the controls remains cubic. Since $U_{p_0}(t,0)=\partial_t(t^3/18)$ on the read window, its derivative at $t=3$ is one. In fact on the whole receiving ball the free solution there is $(|x|^2+3t^2)/18$, by averaging the quadratic on the sampling sphere. Its derivative at $t=3$ is again one.

At the central geodesic with proper time 3 denote the readings in the adding port by $P$ for positive reference and $N$ for negative reference. Write $Z$ for the cancelling port with positive reference. Uniformly for a fixed surface and calibration,
$$
 \epsilon^{-4}(P,N,Z)
 =
 \left((1+\kappa(p)\beta)^2,(1-\kappa(p)\beta)^2,1\right)+O(\epsilon).
$$
In particular $Z>0$ at sufficiently small nonzero strength. There are now two independently checkable consequences,
$$
 \boxed{\quad
 \lim_{\epsilon\to0}\frac{P-N}{4\beta Z}=\kappa(p),\qquad
 \lim_{\epsilon\to0}
 \left[\frac{P+N}{2Z}-1-\left(\frac{P-N}{4Z}\right)^2\right]=0 .
 \quad}
$$
The first extracts signed curvature. The second checks consistency even if $\beta$ is unknown. The common strength and a common multiplicative gain cancel. Additive offsets, mismatched reference amplitudes and misaligned clocks need separate control. The measured quantity is Ricci contraction. A sign inferred from an arbitrary detector voltage without a calibrated response would not implement this test.

| Unit model | $w$ | $P/Z$ at the center in the limit | $N/Z$ | Which response is larger? |
|---|---|---:|---:|---|
| Hyperbolic | $\cosh K$ | 0.176 | 2.500 | Negative reference |
| Flat | 1 | 1 | 1 | Equal |
| Spherical | $\cos K$ | 2.500 | 0.176 | Positive reference |

The decimals use the numerical $\beta\approx0.58103488$. The interval $\beta\ge3/8$ alone gives strict order. On the ball at proper time 3 the adding coefficient $\beta$ changes by less than $10^{-4}$, and the cancelling coefficient is below $10^{-4}$ in magnitude. Thus the ordering also survives on the whole aperture for the unit curved surfaces at sufficiently small strength. Curvature recovered exactly in the limit by the displayed ratio uses the center. For finite receivers the aperture requires a calibration or an additional spatial error bound.

## 4. What symmetry selects and what it leaves free

On the unit hyperbolic plane, suppose the connected proper isometry group $SO^+(1,2)$ acts genuinely on an oriented two-dimensional Euclidean vector bundle by linear fiber isometries and preserves a metric connection. At a chosen point the isotropy group is $SO(2)$. Its smooth action on the oriented fiber is rotation by $n\theta$ for rotation angle $\theta$. Indeed the infinitesimal angular speed is constant by the homomorphism law and $2\pi$ periodicity forces $n$ to be integral. Transitivity identifies the bundle with the associated bundle of oriented frames using this isotropy action. To see the identification, transport a vector at the base point by any group element taking that point to the desired one. Two choices differ by the stated rotation of that vector.

The Levi-Civita connection on oriented frames induces $`A=n\sinh K\,dC`$ there. It is invariant. Any other invariant metric connection on that same bundle differs by an ordinary one-form since the adjoint action on planar infinitesimal rotations is trivial. At a point the half-turn negates every tangent vector but leaves a scalar unchanged. Its invariance forces the difference to vanish. This gives uniqueness for a **fixed lift**. The normalized blank response is then $n^2$ at the UHL origin. Tangent transport fixes $n=1$.

The lift is physical information. Allowing the double cover gives half-integers, and the universal cover allows arbitrary real angular rates. Invariance up to separate gauge choices for each motion does not by itself impose the group multiplication law on those choices. A different kinetic metric can also change the scale. For example adding the positive term $\alpha[(JF)\cdot DF]^2$ preserves the frame symmetry but changes angular energy at unit length by a factor $1+\alpha$. Thus even full boost symmetry does not establish the assumed kinetic metric.

A sphere, a plane and the unit hyperboloid all allow an internally consistent measuring experiment. None is eliminated by requiring a finite record. This result explains **which observation would decide among these three choices within the model**. It does not show that the actual universe contains these control fields, that their velocities equal physical relative velocities, or that ordinary three-dimensional space has negative curvature. Three-dimensional rapidity space has a different isotropy group. A planar tangent experiment can be embedded in the tangent bundle of a totally geodesic hyperbolic plane in that space by reflection symmetry. Identifying those internal variables with actual spacetime velocities would require additional coupling to the spacetime connection.

## 5. How this could fail

A nonzero limiting consistency residual would contradict the common preparation, transport and readout assumptions taken together. A zero residual with a sign opposite to the UHL row would exclude the unit hyperbolic **tangent** version under those calibrations. Agreement with that row alone cannot distinguish every theory having the same local curvature and transport weight. The limit also requires controlling errors relative to a signal that decreases as the fourth power of the launch strength.

The [algebra checks](Curvature/results.txt) test the frame, curvature, matched reference energy, scaling and a deliberately mismatched reference. The [Lean file](Curvature/Curvature.lean) covers the inference given the reduced response equations. Existence, propagation and the interpretation of the controls use written mathematics. This is a proposal for testing candidate dynamics in the framework. No laboratory observation is reported.
