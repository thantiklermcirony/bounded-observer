# Which quantity stays fixed when the reader changes?

**R596 · Independent proper-time proof and numerical checks**

[Integer interval and floating-point routines](proper.py) · [Bounds](proper.txt) · [Material definition](../Draft-R595/Material.md) · [Gas equations](../Draft-R594/Signal.md)

The response has **opposite signs** in two plausible experiments. Hold the microscopic rest coefficient $m$ fixed, as required when different internal levels of the same material gravitate. Increasing the mean coefficient $a$ then reduces the final action $S$. Instead compensate the extra energy by changing $m$ so the initial expansion stays exactly fixed. The action rises. Both experiments pass through precisely the same six R595 histories at $a_0=1/16$.

## 1. Check of the constraint and reduced dynamics

Use proper time, $q_i=\log a_i$, $V=\exp(\sum_iq_i)$, $D=1/V$, $\kappa=1/3$, $B_i=\dot q_i$, $\theta=\sum_i B_i$ and $p_i=V(B_i-\theta)/\kappa$. Write $R=-(n_1-n_2)^2/2$ and $r_i$ for the three spatial Ricci entries. Then $\partial_{q_i} R=-2r_i$. The per-coordinate-volume constraint in these variables is

$$
 C=\frac{\kappa}{2V}\left(\sum_i p_i^2-\frac{(\sum_i p_i)^2}{2}\right)
   -\frac{VR}{2\kappa} + V\rho=0,\qquad
 V\rho=m+a f(D)+b e^{-q_3}+\sum_g w E_g .
$$

Here $g$ runs over twelve equal-weight quartets with $w=1/3$. Their representatives have initial longitudinal momentum $\sigma=\pm1$, $6+6\beta$ of them positive. With $L_i=e^{-2q_i}$, fixed transverse coordinate momenta, and $z$ the representative longitudinal displacement,

```math
 E_g^2=1+L_1(1+\sin(2kz))+L_2(1-\sin(2kz))+L_3 p_3^{\,2}.
```

In this formula $p_3$ denotes the **gas** momentum. Its canonical one-form on this reduced family is $`w p_3\,dz`$. The simultaneous two-sign flips take each displacement and longitudinal momentum to equally signed copies and preserve their product in the one-form. The cyclic transverse momenta stay fixed. Thus $`Q=\sqrt w\,z,\ P=\sqrt w\,p_3`$ give the stated Hamiltonian equations. The choice of twelve distinguishable streams implements this menu. Classical relabeling of identical streams has no effect on the stress. The quantization of separate collective coordinates is an additional model choice.

At fixed gas coordinates $\partial_{q_i}(V\rho)=-V P_i$, with $P_i$ here denoting physical pressure. In particular the reader contributes $D^2 a f'(D)$. On the constraint surface Hamilton's equations yield

$$
 \dot p_i=V[(R-r_i)/\kappa-\rho+P_i],\qquad
 \dot B_i=-\theta B_i-r_i+\kappa[P_i+(\rho-\sum_jP_j)/2].
$$

Decomposing $p_i=\pi_i+p_v$, $\sum_i\pi_i=0$, gives $p_v=-2V\theta/(3\kappa)$ conjugate to $v=\log V$. The expanding branch has $H_{\rm red}=-p_v$. Differentiating the constraint at fixed reduced coordinates gives $\partial_a H_{\rm red}=f(D)/\theta$ at fixed $m$. Its integral in $v$ is the clock action $`S=\int f(D)\,dt`$. This argument no longer gives that integrand if $m$ varies with $a$.

## 2. Initial conditions for the derivatives

Set $c=3/8$, $`f=(D-c)_+^2`$, $m=999/1024$, $b=45/64$, $s=3/4$, $k=2$. Varying $a$ at fixed initial shape and traceless momentum requires

$$
 H^2=\frac{81}{64}+\frac{25}{576}(a-a_0),\qquad
 H'(a_0)=\frac{25}{1296}.
$$

This follows directly from $3H^2-s^2=\kappa[8+b+m+a f(1)]$. The alternative family in the R595 helper with a variable mean implicitly sets $m(a)=1-25a/64$, so $H=9/8$ throughout. Treating its variable mean as a derivative at fixed $m$ would change the experiment.

For each initial shape displacement $\delta q$ and traceless momentum variation $\delta\pi$, work in the zero-sum plane at $V=1$. Vary each initial gas sign group together by $\delta z_\sigma,\delta p_\sigma$. At the nominal launch, for the shape and gas derivatives,

```math
 \delta \rho=-b\,\delta q_3+\sum_{\sigma=\pm1}(1+\sigma\beta)\sigma\,\delta p_\sigma,\qquad
 \delta H=\frac4{81}[\delta\rho+s(\delta\pi_1-\delta\pi_2)],\qquad
 \delta B_i=\delta H+\kappa\delta\pi_i .
```

The gas contribution from $\delta q$ vanishes because each initial squared momentum vector is $(1,1,1)$. The spatial curvature has zero first derivative at launch. Evolve unnormalized shape and momentum directions $(1,-1,0)$ and $(1,1,-2)$ and divide by $\sqrt2$ and $\sqrt6$ respectively. Permutation symmetry gives the same first derivative for every quartet of a sign. Divide a collective derivative by its count and by $\sqrt w$ to recover a single canonical component. If a sign is absent its table entry is a placeholder of zero with multiplicity zero. The squared norm sums the four shape and shear contributions and all 24 gas contributions with these multiplicities.

## 3. How the bounds were obtained

The independent proper-time integrator evolves the three $B_i$, three $L_i$, $(n_1\pm n_2)/2$, $D$, axial light frequency, $S$ and two sets of gas variables. In each sign group use

$$
 x=(p_1^2-p_2^2)/2,\qquad y=p_1 p_2,\qquad p=p_3,\qquad u=1/E .
$$

The transverse squared momenta are $1\pm x$. Their rotation gives $\dot x=2kL_3puy$, $\dot y=-2kL_3pux$, $\dot p=k(L_2-L_1)yu$. Initially $`\delta x=2k\,\delta z`$, $\delta y=0$, $\delta u=-\sigma\delta p/8$. The energy equation for $u$ and pressure terms use the R594 equations with the material change above. The axial light stays dynamical. Its initial energy per ray varies by $-\delta q_3$.

* Form the polynomial equations for the state, its first variations, and in a separate run the first two $a$ derivatives. The coefficient of order two is half the second derivative. Differentiate the active polynomial through the crossing, using its extension beyond the event solely to bracket the root.
* At each step of length $1/64$, check strict containment of the initial box plus the derivative range times the step interval inside an enlarged box, including every variation. This first-exit check validates the enlarged box. Verify positive $\theta,D$, so the cutoff crossing is unique. Integrate using normalized proper-time coefficients through degree 15, enclosing the degree 16 remainder coefficient on the entire enlarged box. All polynomial arithmetic rounds outward with scale $10^{26}$. At grid times, intersect the full-$`a`$ enclosure with the Taylor bound obtained from the nominal first jet and full-$`a`$ second derivative.
* Bisect the final step using the enclosed density on both sides of the crossing. Evaluate each variation over the whole bracket. Since $f(c)=f'(c)=0$, the boundary terms from the moving endpoint vanish both for first derivatives and for $S''(a)$. In particular, reading the first variation at the nominal event gives the fixed-volume response without a time correction.
* As a separate arithmetic check, evolve logarithmic scale factors and gas angles with adaptive DOP853, recompute energies by square roots, and use five-point differences with step $1/32$. The Hamiltonian residual is below $10^{-12}$ at accepted nodes. The two slopes agree with the interval midpoints to $10^{-13}$. Only the integer computation supplies the bounds.

## 4. Results and a lost distinction

The [transcript](proper.txt) gives each enclosure on an outward $10^{-16}$ grid. Across the six preparations the nominal norm and susceptibility obey

```math
 501<\frac{320\times10^6}4\|\nabla_{X_0}S\|^2<504,\qquad
 51027<-\frac{320\times10^6}2S'(a_0)<51041 .
```

These numbers refer to the coordinate normalization above. The interpretation of the norm as a noise coefficient additionally assumes the corresponding isotropic packet. The compensated family instead has $`0.000303<S'(a_0)<0.000304`$. For fixed mass, on the **entire** interval $0\le a\le1/8$,

```math
 -0.000320<S'(a)<-0.000318,\qquad
 0.00001075<S''(a)<0.00001175 .
```

In particular the action is strictly decreasing and convex. A scalar primitive $G'=S$ has quadratic Taylor error at most $`0.00001175\,|a-a_0|^3/6`$. This is a bound on a scalar function. The full quantum evolution also transports the packet.

There is a sharp classical calibration limit. Suppose the reader mean can vary independently in each preparation within $\delta$ of $a_0$ and the only datum is the exact action. At what $\delta$ can two different gas populations first give identical data? The first pair is $x=-1/2,\ y=-1/3$. Their smallest remaining gap is

```math
 S_y(a_0+\delta)-S_x(a_0-\delta)
  =S_y(a_0)-S_x(a_0)+\delta[S_y'(a_0)+S_x'(a_0)]+r,\qquad
 |r|\le 0.0000005\,\delta^2.
```

Here the second derivative bound controls the **difference** of the remainders. The gap decreases strictly. Interval substitution gives its first zero in

```math
 0.00040434010 < \delta_* < 0.00040434037 .
```

Every other adjacent gap remains positive there by the slope bound. At independent errors below $0.005$, all six can already yield the very same $S=0.03382295$, by continuity and the lower bound on $|S'|$. This ambiguity applies to an unknown shift in the gravitating source and an action-only observation. A common known mean, additional readings or a quantum superposition with a fixed preparation are different estimation problems.

## 5. What this checks

The calculation supports the classical derivatives used in the quadratic joint model. It holds the diagonal homogeneous symmetry, paired momenta, transverse coordinate momenta and comoving reader fixed. It omits spatial variations, unpaired momentum perturbations, off-diagonal gravitational modes, changes of the stream decomposition and local radiation fluctuations. It supplies no bound on omitted nonlinear quantum terms or on the error of replacing the full universe by these modes.
