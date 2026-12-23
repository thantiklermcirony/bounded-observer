# When can a clock tell geometry from matter?

**R71 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [The earlier twin](../../R70/Twin/README.md) · [Calculation](check.py) · [Output](results.txt) · [Lean](Control.lean) · [Compiler](Lean-log.txt)

Two worlds in R70 had identical scalar and longitudinal clock histories. In one of them a gravitational polarization carried half the inferred signal energy. How general is this ambiguity?

**There is a sharp answer for the two-wave model.** A longitudinal tidal reading, the two local signal derivatives and the first derivatives of the metric identify the scalar normalization wherever the two waves have independent gradients. If this fails at every point around a ring throughout half a circuit of light travel, a nonconstant scalar and the polarization must follow one another in a fixed proportion for their entire evolution. A shorter watch can miss two genuinely different directions.

This theorem concerns a spatial network with ideal access to continuous fields. For a single station we give a different test. Two controls may each affect both waves. If the controls act in independent directions and can be superposed, their combined clock response gives the missing information even when neither control is pure.

## 1. What can be measured at one event?

Use the [two-wave metric and material clock](../../R70/Twin/README.md) on $x$ of period $2\pi$, $t\ge1$, with smooth periodic real lifts and no spatial winding. Take

```math
ds^2=e^{2\sigma}(-dt^2+dx^2)+t(e^{2B}dy^2+e^{-2B}dz^2),
\qquad
Y=(\sqrt\kappa\,\theta,\sqrt 2\,B),\qquad \kappa>0.
```

The scalar orientation $\theta$ is measured in calibrated angular units. The unknown is its squared radius $\kappa$ in the action. Each component of $Y$ obeys $Y_{tt}+Y_t/t=Y_{xx}$. The positive inner product on the two components comes from the two kinetic terms in this assumed system. It is not an assumption of Euclidean physical space. In coordinates $t,x$ define the two by two matrix $G_{ij}=Y_i\cdot Y_j$. The constraints are

```math
\sigma_t=\frac{1}{4t}+\frac t2(G_{tt}+G_{xx}),\qquad
\sigma_x=tG_{tx},\qquad
\int_0^{2\pi}t G_{tx}\,dx=0 .
```

As in [the clock calculation](../../R70/Clock/README.md), $N=e^\sigma=d\tau/dt$ follows by comparing proper time with the material reading $\log t$. Its logarithmic derivative gives $\sigma_t$. The signed comoving acceleration times $N$ gives $\sigma_x$. Measuring $\theta_x$ additionally needs a local spatial gradient sensor or nearby stations with calibrated relative positions. A sensor reporting the angle alone on one worldline cannot generally supply this gradient.

**One more scalar.** Let $\mathcal T$ be the instantaneous longitudinal geodesic deviation per unit separation of neighboring freely falling masses momentarily comoving at the event. The convention is $`\ddot\xi^{\hat x}=-R^{\hat x}{}_{\hat t\hat x\hat t}\xi^{\hat x}`$. The component $`R^x{}_{txt}=\sigma_{xx}-\sigma_{tt}`$ is unchanged by the transverse warp. Thus $N^2\mathcal T=\sigma_{tt}-\sigma_{xx}$. Differentiating the constraints and using both wave equations gives

$$
N^2\mathcal T=-\frac{1}{4t^2}+\frac{G_{xx}-G_{tt}}2 .
$$

This includes the known clock contribution. The three measurements now fix the trace, off-diagonal entry and difference of the diagonal entries of $G$.

Write $f=(u,v)=(\theta_t,\theta_x)$, $b=(c,e)=(B_t,B_x)$. Then $G=\kappa ff^\top+2bb^\top$. At once,

$$
W=f^\top\mathrm{adj}(G)f=G_{xx}u^2-2G_{tx}uv+G_{tt}v^2=2(ue-vc)^2,
\qquad \det G=\kappa W .
$$

At any event with $W>0$ the answer is **$\kappa=\det G/W$**. The outer product $bb^\top$ follows and leaves the sign of $b$ unresolved. The denominator becomes quadratically small near alignment. A finite-error analysis must exclude zero from its allowed range before dividing.

The extra scalar reading is minimal in the following event-level sense. Without the tide the two combinations $G_{tt}+G_{xx}\pm2G_{tx}$ are $\kappa(u\pm v)^2+2(c\pm e)^2$. Lowering $\kappa$ permits real replacements of $c+e$ and $c-e$ matching both, by taking square roots of the new residuals. Smooth periodic data can realize these local first derivatives on a slice, with a compensating momentum adjustment away from the event if needed. The metric integration constant matches the local lapse. Thus those first derivatives alone do not determine the coupling at an unrestricted event. A pure field assumption, additional histories or direct polarization measurements change the information available.

For an example with both gradients present use $\theta=J_0(t)\cos x$ and $B=rY_0(2t)\sin(2x)$, where $J_0,Y_0$ are Bessel functions, $r=1/4096$ and $\kappa=r^2/2$. The [interval check](results.txt) at $t=2,x=\pi/6$ recovers $\kappa$ and constructs a first-derivative match at half this coupling. The two scaled tides differ by about $1.39\times10^{-10}$. The tide uses second derivatives. No particular precision is asserted for a physical instrument.

## 2. Why half a circuit is the exact worst case

**Theorem.** Suppose the zero integrated momentum constraint above holds and $\det G$ vanishes for every $x$ and $a\le t\le b=a+\pi$, with $a\ge1$. Then all values of $Y$ lie in one affine line throughout the solution. If $\theta$ is nonconstant, $B=\lambda\theta+B_0$ for fixed real constants. Conversely that affine relation forces $\det G=0$. A constant $\theta$ leaves its own kinetic coefficient untested.

**Proof.** Introduce the two derivative vectors

$$
P=\sqrt t(Y_t+Y_x),\qquad M=\sqrt t(Y_t-Y_x).
$$

Along the two null families they obey

$$
(\partial_t-\partial_x)P=-M/(2t),\qquad
(\partial_t+\partial_x)M=-P/(2t).
$$

Their spatial root mean square norms coincide because $|P|^2-|M|^2=4tG_{tx}$ integrates to zero. Write $H(t)$ for the common norm. If it vanishes on one slice the whole solution is constant by uniqueness. Otherwise let $`t_*=\sqrt{ab}`$ and $`h=H(t_*)`$. The transport equations and translation invariance of the spatial norm give $|H'|\le H/(2t)$, hence $`H(t)\le h\sqrt{\max(t/t_*,t_*/t)}`$.

Label a left-going characteristic by its position $s$ at $`t_*`$. The total variation of $P$ along it is bounded by

```math
V(s)=\int_a^b\frac{|M(t,s-(t-t_*))|}{2t}dt .
```

The triangle inequality in the spatial root mean square norm gives

```math
\|V\|_2\le\int_a^b H(t)\frac{dt}{2t}
\le 2[(b/a)^{1/4}-1]h=(1-\eta)h .
```

Here $\eta=3-2(b/a)^{1/4}\ge0.14686$. Taking the positive part of $`|P(t_*,s)|-V(s)`$ gives a function of norm at least $\eta h$. Somewhere it is at least $\eta h$. That entire left-going line therefore has $|P|\ge\eta h$. The same reasoning finds a right-going line with $|M|\ge\eta h$.

Vanishing determinant means that $P$ and $M$ are parallel wherever both are nonzero. On the persistent left-going line the derivative of $P$ is therefore along $P$ itself and its direction is constant. The persistent right-going line has the same property for $M$. The lines intersect because their relative coordinate speed is two and the interval length is $\pi$. Their directions define a common unoriented line in the two-component space.

Project both vectors perpendicular to this line. Both projections vanish along both persistent characteristics. Every left-going ray intersects the persistent right-going line somewhere in the interval, and conversely. Integrating the projected transport equations from those intersections, forwards or backwards as appropriate, bounds the largest projected magnitude $Z$ by

$$
Z\le L Z,\qquad L=\tfrac12\log(b/a)\le0.71055<1.
$$

Hence $Z=0$ throughout the slab. The perpendicular component of $Y$ has zero time and space derivatives. Uniqueness of the linear wave evolution extends that constant to the full domain. This completes the proof.

**Why a shorter time can fail.** At the midpoint of a slab of length $w<\pi$ put two smooth nonconstant bumps with zero velocity at opposite points of the ring, each supported within radius $\epsilon$ with $2\epsilon+w<\pi$. Evolve them as independent waves $F_1,F_2$. Their supports remain disjoint over the slab by finite propagation in both directions. Take $\theta=F_1+F_2$ and $B=\lambda_1 F_1+\lambda_2 F_2$ for different slopes. Total momentum vanishes. Everywhere in the slab the two gradients are dependent, yet their common direction can differ between the two bumps. One may lower $\kappa$ and adjust the two slopes to preserve both numbers $\kappa+2\lambda_i^2$. This matches every longitudinal constraint there. Match $\sigma$ at one point and the whole longitudinal geometry agrees throughout the slab. No smoothness stronger than that needed for the wave and transport equations is used in the theorem.

The half-circuit time is for **all spatial stations observing a common slab**. Gathering their data requires later communication. The [single-station mean problem](../../R70/Window/README.md) in R70 instead needed a whole circuit. If one samples a finite array, a narrow region of nonzero determinant might be missed.

### A finite defect bound

The same argument limits how badly a nearly singular record can hide two different directions. Define $D=\sup |P\wedge M|=\sup 2t\sqrt{\det G}$ and $A=\max(\sup|P|,\sup|M|)$ over the slab. Take the reference line from $P$ at the crossing of the two persistent rays constructed above. With $Z$ again the maximum perpendicular magnitude and $h>0$,

```math
\frac ZA\le \frac{1+L+\eta}{(1-L)\eta^2}\frac{D}{h^2}
<298\,\frac{D}{h^2}\qquad (D>0).
```

To see this, set $d=D/(\eta h)^2$. On the persistent left-going line the speed of the direction of $P$ is at most $d/(2t)$ by the transport equation. Thus the sine of its angle to the reference is bounded by $Ld$. For $M$ on the persistent right-going line the initial sine at the intersection is at most $d$, giving $(1+L)d$ along that line. On either persistent ray the other vector differs from its projection along the strong vector by at most $D/(\eta h)$. Its perpendicular component relative to the reference is therefore at most $A(1+L)d+D/(\eta h)$. Since $A\ge h$, this is at most $A(1+L+\eta)d$. Repeating the previous integration from each intersection gives $Z\le A(1+L+\eta)d+LZ$ as claimed. The coefficient is worst at $a=1$. The [interval calculation](results.txt) evaluates it there. All of $D,A,h$ are determined by $G$. This is a bound on the underlying gradients from a complete ideal slab. Measurement uncertainty and unsampled spacetime regions still need separate control.

## 3. When the waves remain aligned

If $B=\lambda\theta+B_0$, every longitudinal record reduces to a single coefficient $\gamma=\kappa+2\lambda^2$. For any $0<\kappa'\le\gamma$ the replacement $\lambda'=\pm\sqrt{(\gamma-\kappa')/2}$ gives identical records. Even arbitrarily many experiments fail if the hidden field is driven with the same fixed proportionality across all admissible commands in every preparation. A policy choosing the next control from prior readings has the same transcript by induction. A measurement of the total injected energy already encoded in the constraints leaves this ambiguity intact. Information about the split, or the ability to explore another independent direction, changes the problem.

A separate transverse strain rate gives $2B_t$ from the derivative of the log ratio of two marked transverse lengths. At an event with $\theta_t\ne0$ this gives $\kappa=(G_{tt}-2B_t^2)/\theta_t^2$. An analogous spatial measurement works when $\theta_x\ne0$. Alternatively the scalar's own energy contribution measured independently of the total can calibrate its normalization. Both require an additional observable.

## 4. Two mixed controls can replace a pure pilot

Consider the short, initially uniform patches of [R70](../../R70/Twin/README.md). Assume that two commands superpose linearly in *initial velocity*, that the baseline patch data are matched, and that their only unknown quadratic contribution to the corrected log clock ratio comes from the same scalar and one polarization. Other apparatus effects must have been excluded, subtracted or shown to be affine in the commands. A compensating reservoir with its own unknown quadratic response would invalidate this premise.

For commands $s=(s_1,s_2)$ let the velocity changes be $p\cdot s$ for $\theta$ and $q\cdot s$ for $B$ at $t=1$. There is no prior calibration of these four numbers. Within the early flat core the homogeneous changes are those values times $\log t$. Measure $p$ from the lifted angular changes relative to the background over a known time interval. Normalize the corrected log clock ratio by dividing by $\log(t_{\rm end})$. Its response is then

$$
F(s)=F_0+\ell\cdot s+\tfrac12 s^\top K s,\qquad K=\kappa pp^\top+2qq^\top .
$$

For matched initially quiet cores the constant and linear terms vanish. More generally, six readings at $0,\pm e_1,\pm e_2,e_1+e_2$ give

$$
K_{ii}=F(e_i)+F(-e_i)-2F(0),\qquad
K_{12}=F(e_1+e_2)-F(e_1)-F(e_2)+F(0).
$$

The same determinant identity gives $\kappa=\det K/(p^\top \mathrm{adj}(K)p)$ whenever the two directions are independent. Both commands can drive the unwanted field. The hidden response $qq^\top$ then follows. For a quiet baseline only three nonzero probes are needed. Two commands measured separately do not determine the cross term. For any sufficiently small alternative positive $\kappa'$ one can choose each $`q'_i`$ separately to preserve $K_{ii}$. Even knowing the two total energy inputs cannot resolve this. At least one additional cross measurement or equivalent information is necessary under these assumptions.

**A numerical discriminator.** Choose $r=1/4096$, $p=(3,3)$ and compare

| Case | $\kappa$ | $q$ | Response to either command alone | Response to their sum |
|---|---:|---:|---:|---:|
| Pure scalar | $r^2$ | $(0,0)$ | 1 | 4 |
| Equal-share, aligned | $r^2/2$ | $(3r/2,3r/2)$ | 1 | 4 |
| Equal-share, opposite | $r^2/2$ | $(3r/2,-3r/2)$ | 1 | 2 |

Each unit in the last columns is $9r^2\log(13/10)/2$ in the unnormalized corrected log ratio at $t=1.3$. The sum predicts $2.81486318\times10^{-7}$ or $1.40743159\times10^{-7}$. In the first two rows even the combined reading is ambiguous. In the third the scalar share can be recovered. The quiet three-probe example uses the three separated patch centers of R70 with individual and joint commands in place of the original offsets. In each core both initial spatial gradients vanish. Applying the same cutoffs to *both* velocity offsets leaves initial momentum unchanged. Initial metric time derivatives must track the actual total energy. This realizes the compared data as initial conditions, with no claim that an isolated source can produce the commands without residual stress.

## 5. What forces the answer and what remains free

The common algebra is a rank test. For any positive definite observed response $K$ and nonzero measured scalar response $p$, the largest possible coefficient with a positive semidefinite remainder is

$$
\kappa_{\max}=\min_{p^\top v=1}v^\top K v
=\frac{1}{p^\top K^{-1}p}.
$$

Cauchy in the $K$ inner product gives the minimum at $v=K^{-1}p/(p^\top K^{-1}p)$. At this value $K-\kappa pp^\top$ loses one rank. Below it the remainder is positive definite. In two dimensions one hidden direction forces the rank loss. With two unrestricted hidden directions every value $0<\kappa\le\kappa_{\max}$ is possible at the response-matrix level, by factoring the remainder into a sum of two outer products. This is a bound on the measured response model. Realizability as arbitrary smooth global fields would require further evolution and integrability conditions. For constant mixed controls in initially quiet patches, independent extra massless scalars provide these outer products directly.

Without a calibrated angular observable, the redefinition $p\mapsto cp,\ \kappa\mapsto\kappa/c^2$ also preserves every such energy reading. A known angular period can supply this unit when continuous changes or resolved turns are observable. The identification assumes access to such a scale. Neither the field equations nor the number of hidden components follow from the bounded comparison rule.

## Scope of verification

The [24 Lean statements](Lean-log.txt) check differential reductions, the inversion and rank identities, characteristic transport algebra, crossing time, bounds and the shorter-interval construction's support margin. The continuum argument, existence of persistent lines, uniqueness, equipment assumptions and interpretation are written mathematics. The [Python calculation](check.py) verifies the longitudinal curvature sign from the full metric, interval constants and a Bessel example, exact command matrices and finite characteristic samples. The sampled paths illustrate the proof. They cannot certify a universal continuum theorem. No empirical observation is claimed.
