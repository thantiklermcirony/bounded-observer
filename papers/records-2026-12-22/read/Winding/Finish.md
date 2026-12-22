[All studies](../../ORDER.md) · [Original source](../../collection/Winding/Finish.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The clock and the world, solved together

**Daniel John Murray’s Bounded Observer programme · Research draft · 22 December 2026**

[Plain-language guide](README.md) · [Interactive comparison](../../collection/Winding/index.html) · [Proofs and verification](Checks.md)

**Question.** Can a physical system carry a record whose simplest calibrated use gives a correct prediction of its surroundings, when the system itself helps produce those surroundings?

**Answer in the class below.** Exact agreement constrains the record and the world jointly. An isolated kinetic clock has precisely the wrong gravitational response to be the sole source of the expansion it predicts. A second motion of the same matrix field can compensate exactly for a finite interval. In the chosen compact model the upper limit on this interval is sharp. Keeping the original analytic interaction removes exact agreement in this sector altogether. A separate solution with the original interaction retains good approximate predictions and a detectable failure.

This is an inverse problem. The requirement of exact agreement is deliberately strong. It is neither an axiom of bounded observation nor an empirical fact about our universe.

## 1. Leave both sides unknown

Suppose a local volume $V$ increases strictly. Write $`x=\log(V/V_*)`$, and leave both $F(x)=dt/dx>0$ and the rate $p(x)=dz/dt>0$ of an internal hand unknown and continuous. No spatial shape or dimension is specified yet. Compare successive increases of volume by a common factor $e^d$, $d>0$.

The reader has one displacement and one current speed. Require that changing hand units leave the estimate unchanged, changing time units rescale it as a duration, and a very short run give the correct elapsed time to first order. With only those two inputs the unique estimate is displacement divided by present speed. The [short argument](Clock.md) explains what changes when other inputs are allowed.

Demand that the stored estimate equal the upcoming duration for **every** centre and width that fits,

```math
 \underbrace{\frac{1}{p(x)}\int_{x-d}^x p(v)F(v)\,dv}_{\text{past record in present time units}}
 =\underbrace{\int_x^{x+d} F(v)\,dv}_{\text{future duration}}. \tag{1}
```

**Reciprocal classification.** On any connected open interval equation (1) is equivalent to

$$
 \boxed{ F(x)=F_0 e^{\lambda x},\qquad p(x)=p_0e^{-2\lambda x}. } \tag{2}
$$

In particular $pF^2$ is constant. Neither the expansion history nor the rate law has been prescribed.

**Proof.** Differentiate in width. With $f=\log F$ and $g=\log p$ this gives
$f(x+d)-f(x-d)=g(x-d)-g(x)$. Equivalently $g(u)-g(u+h)=f(u+2h)-f(u)$. Add the identities on successive steps and compare with a single double step. This gives

$$
 f(u+4h)-f(u+3h)=f(u+2h)-f(u+h).
$$

Thus a step of size $h$ repeats after a shift of $2h$. Use this for both halves of a step to see that a step repeats after a shift of its own length. This is the midpoint identity for $f$. On an open interval take steps small enough that the auxiliary points also fit. Continuity gives local affinity by dyadic subdivision. Overlaps make the slope and intercept global. The original relation forces $g+2f$ locally constant and hence constant throughout. Conversely (2) gives the differentiated relation and both sides of (1) vanish at width zero. [Pair.lean](../../collection/Winding/Pair.lean) formalizes the endpoint classification on the real line. [Mirror.lean](../../collection/Winding/Mirror.lean) treats the integrals in the quadratic case.

For $\lambda=0$ the volume is exponential and the rate constant. Otherwise $`(V/V_*)^\lambda`$ is affine in time. In either case the hand is a fractional linear function of time, including the linear limit. Its local Schwarzian derivative vanishes. What fixes the remaining exponent?

## 2. Allow the hand to cost energy

Assume a shift-symmetric kinetic action $`\int V K(\dot z)\,dt`$ on the sampled range with $K'>0$, $K''>0$. It conserves $V K'(p)$. As $V$ increases, $p$ decreases, so (2) requires $\lambda>0$. Eliminate $V$ to get

$$
 K'(p)\propto p^{1/(2\lambda)},\qquad
 K(p)=K_0+k p^{1+1/(2\lambda)},\qquad k>0.
$$

In this class the expansion and kinetic laws determine one another on the visited range. A quadratic cost gives $\lambda=1/2$, $p\propto1/V$ and $V\propto(t-t_0)^2$. Conversely that volume history and exact agreement require a quadratic kinetic law. In three homogeneous spatial dimensions $a\propto(t-t_0)^{2/3}$.

The project's [earlier composition argument](../Return-Field/Composition.md) gives a separate route to a quadratic cost for infinitesimal comparisons under explicit assumptions about flags, erasure and independent composition. Using it as kinetic energy is a physical identification. It supplies a reason to test this member of the family. The reciprocity calculation does not pick it without that extra input.

**A conflict that is the same for every exponent.** Now impose a homogeneous, spatially flat Einstein cosmology. Include any constant term in the total density and pressure, and separate $K_0$ from the moving hand. The total density is proportional to $(\dot V/V)^2\propto V^{-2\lambda}$. Energy conservation gives $P_{\rm total}/\rho_{\rm total}=2\lambda-1$. The kinetic contribution has pressure $K-K_0$ and density $p K'-(K-K_0)$ by varying volume and taking the Legendre transform. Thus

$$
 \boxed{w_{\rm hand}-w_{\rm total}=1,\qquad
 \rho_{\rm hand}/\rho_{\rm total}\propto V^{-1}.} \tag{3}
$$

The ratio $w$ means pressure divided by density. A sole positive kinetic source cannot sustain the expansion it predicts on any open interval. Changing just the kinetic exponent cannot repair this. For the quadratic hand the pressure is positive and equal to its density, while exact agreement requires zero total pressure. A second component must supply negative pressure. This uses standard scalar-field stress relations, as in [Garriga and Mukhanov](https://arxiv.org/abs/hep-th/9904176). It makes no assertion that all observers are described by a single homogeneous kinetic mode.

## 3. Solve for the missing interaction in one field

Keep the kinetic part and normalization of the [four-channel field](Kinetic.md). Use its opposite-rotation control
$$
 U=e^{i\alpha}\mathrm{diag}(S e^{iq\sigma_3}, S e^{-iq\sigma_3}),
$$
where $S$ is the identity map on the unit round three-sphere viewed as $SU(2)$ and $\sigma_3=\mathrm{diag}(1,-1)$. Use no bath or cosmological constant. In this section allow a general smooth determinant potential $\kappa W(\alpha)$, periodic with period $\pi/2$ because $\det U=e^{4i\alpha}$. This changes the original cosine interaction. The kinetic term is unchanged.

Each block has a harmonic spatial map and a uniform rotation. The mixed time-space trace terms cancel by the opposite signs and cyclicity of trace. The gradient contributes $3\kappa/(2a^2)$ to the density and $-\kappa/(2a^2)$ to pressure. At $\kappa/(2K)=2$ the spatial curvature terms cancel these contributions in both expansion equations. This is an explicit round-space realization of the effective flat equations used for the remaining motions. They read

$$
 3H^2=\dot\alpha^2+\dot q^2+2W,\quad
 \dot H=-\dot\alpha^2-\dot q^2,\quad
 (a^3\dot q)^{\cdot}=0,\quad \ddot\alpha+3H\dot\alpha+W'(\alpha)=0 .
$$

Require (1) for the hand $q$. Choose the time origin so $a^3\propto t^2$, $H=2/(3t)$, $\dot q=Q/t^2$ with $Q\ne0$. The two expansion equations now **fix** the missing motion and potential along the trajectory,

$$
 \boxed{\dot\alpha^2=\frac{2}{3t^2}-\frac{Q^2}{t^4},\quad W(\alpha(t))=\frac{1}{3t^2}.} \tag{4}
$$

Differentiate the first expansion equation and use the others to verify the remaining field equation wherever $\dot\alpha\ne0$. The central pressure is exactly $-\kappa\dot q^2/2$. Both motions gravitate. The clock energy has not been dropped.

Set $`t_*=\sqrt{3/2}|Q|`$. Real motion needs $`t\ge t_*`$. At equality the rate would vanish while $\dot W$ is nonzero, impossible for smooth $W$. On $`t>t_*`$ integrate (4) to obtain

```math
 q=q_\infty-Q/t,\qquad
 \alpha=\alpha_0\pm A(t/t_*),\qquad
 A(r)=\sqrt{\frac23}\left[\mathrm{arcosh}\,r-\sqrt{1-r^{-2}}\right].
```

On any closed interval there with angular span less than $\pi/2$, the inverse of $A$ defines the required $W$ on the visited arc, up to the displayed constants and orientation. Enlarge the arc slightly and use a smooth cutoff equal to one on the original arc and zero outside the enlarged arc. Blend the local law with a positive constant. This gives a smooth positive single-valued determinant potential. Its extension away from the visited arc is undetermined. We have solved for the interaction needed by a prescribed history, with no evidence that nature selects this extension or the preparation.

### A complete two-window example

Use $`t_1=1.1 t_*`$, $`t_2=\sqrt8\,t_1`$, $t_3=8t_1$. The scale factor doubles twice. The determinant coordinate spans 1.505752 radians, below $\pi/2$. At launch the moving hand supplies **41.32% of the density remaining after the gradient and curvature cancellation**. The hand moves by only 0.64949 radians over the full run, so no turn count is needed after choosing orientation and the starting mark. At the middle event,

```math
 \frac{q(t_2)-q(t_1)}{\dot q(t_2)}
 =t_2^2(1/t_1-1/t_2)=t_3-t_2
 =5.68873016\,t_* .
```

The second motion also supplies an elapsed-time reading. The local quantity $(3W)^{-1/2}$ equals $t$ on this branch. Each drop of $W$ by a factor of eight labels a doubling. This comparison assumes the calibrated law. Both readings are properties of one prepared solution. The phase provides no independent experimental validation of that law. No automatic marking, memory or interpretation circuit has been derived.

## 4. The limit is a consequence of the same construction

The required $W$ decreases strictly. The determinant cannot repeat, so the span of $\alpha$ must be less than $\pi/2$ on a closed working interval. Since $dA/d\log r=\sqrt{2/3}\sqrt{1-r^{-2}}$ increases, the infimum span for time ratio $R>1$ is $A(R)$, approached as the initial $t$ tends to $`t_*`$ from above. It follows that the supremum number of scale doublings is

```math
 N_*=\tfrac23\log_2 R_*,\qquad A(R_*)=\pi/2,\qquad
 \boxed{2.14266164<N_*<2.14266166.}
```

Every smaller positive number is possible by starting close enough to $`t_*`$ and constructing the corresponding smooth potential. No fixed potential is claimed to achieve the entire family. The limit applies to this sector with this target, topology, normalization and field content. It is **not** a bound on cosmic expansion, memory, life or the age of our universe. [Numerical brackets](../../collection/Winding/proof.txt)

Two additional restrictions matter.

* If $W(-\alpha)=W(\alpha)$, the turning points of the reflection split the circle into arcs of length $\pi/4$. A strictly decreasing traverse cannot pass through one. Even the minimum span $A(8)>1.45$ for two doublings is too large. The example has to give up this reflection symmetry.
* If $W$ is globally real analytic, equality to the inverse law on any open arc would extend by analyticity of $W(\alpha_0\pm A(r))$ to every $r>1$. Its argument winds indefinitely while $`1/(3t_*^2r^2)`$ strictly decreases. This is impossible. In particular the original cosine potential cannot give an exact epoch in this sector. The [approximate study](Switch.md) retains that potential, changes the preparation and includes the bath. Its numerical results cannot be transferred to this exact solution.

## 5. What the result changes

A perfect match is a severe demand on an internal model. It links a kinetic law and a volume history, fixes the pressure the rest of the system must supply, and can even conflict with the range of a variable used to supply it. This is where treating a clock as an external label loses physical information.

The [timing-error identity](Clock.md) describes what replaces perfect matching. It connects finite errors to local changes of the flow and, with extra readings, to Ricci curvature. The [gravity converse](Gravity.md) explicitly states the additional calibration law required to recover Einstein gravity. That converse is logically separate from using the Einstein equations in §§2–4. The [survey test](Survey.md) directly challenges exact pressureless scaling over one measured range. Neither an observed cosmic clock of the proposed type nor a unique microscopic substrate has been established.

The decisive next comparison is between laws on **new** histories, with the dynamics, calibration, available memory and allowed preparations fixed beforehand. Reconstructing $W$ from the desired answer is useful for exposing the requirements of a theory. Counting that reconstructed history as an independent successful prediction would count the same information twice.
