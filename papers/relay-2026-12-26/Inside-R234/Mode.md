# Two clocks expose a gravitational state hidden from a spatial snapshot

**Daniel John Murray · The Bounded Observer · R234 · Analytical and computational draft**

[Overview](README.md) · [Interval certificate](mode.py) · [Results](mode.txt)

Two expanding worlds can have the same geometry, expansion rate, instantaneous acceleration and clocks, yet different material energy densities. In the model below the additional information lies in the rate of change of scalar curvature. Each world has a conventional positive-energy gravitational scalar on its allowed branch and can carry a finite internal record. The scalar relaxes in the expanding homogeneous solutions considered here.

**The counterexample matters even when the extra mode is healthy.** The existence of a bounded recorder and the ability to rearrange pressure do not by themselves give R233's rule reading material energy from a spatial snapshot. This conclusion concerns the stated model of a recorder.

**The missing state can have observable consequences.** In a second comparison let the competitor adjust the scalar's initial value anywhere on the entire positive branch. It can exactly mimic either of two selected Einstein elapsed times separately. It cannot match both, even allowing small uncertainties in initial expansion and material content. The result uses a specific action, mass, matter inventory, spatial flatness and expanding branch. All numbers below are theoretical.

## 1 · A concrete extra degree of freedom

Use $+---$, the metric curvature convention $R=-6(\dot H+2H^2)$ in a spatially flat homogeneous expanding metric and $8\pi G=1$. Time is in units of an independently fixed material rate's reciprocal, energies per volume in its squared gravitational units. Put $a(0)=1$, $H=\dot a/a$ and $x=a^{-3}$. Let $M=Dx$ be dust density, counting clock carriers, and $L=B x^{4/3}$ radiation density. The total stress has energy $M+L$, pressure $L/3$ and trace $M$. Its definition includes all material stress and excludes the metric's own curvature terms.

Take the classical metric action with gravitational density $-F(R)/2$, where

$$
 F(R)=R-\frac{R^2}{6m^2},\qquad m=6,\qquad
 s=F_R=1-R/108,\qquad r=s-1,\qquad v=\dot s .
$$

The sign is essential in this convention. [Gorbunov and Tokareva, equations 1 and 5](https://arxiv.org/pdf/1212.4466#page=3) give this sign and the transformation to canonical scalar gravity. [Berry and Gair, equations 27–30](https://arxiv.org/pdf/1104.0819#page=5) give the massive linearized scalar curvature equation in this signature. We choose the mass for the comparison, without fitting cosmological or laboratory data.

The metric equation and scalar relation are

$$
 sG_{ab}-27r^2g_{ab}+(g_{ab}\Box-\nabla_a\nabla_b)s=T_{ab},
 \qquad R=-108r .
$$

The trace gives $\Box r+36r=M/3$. On Minkowski vacuum the linearized scalar dispersion is $\omega^2=|\mathbf k|^2+36$. On the branch $s>0$ the change to $\widetilde g=sg$ gives the Einstein kinetic term and the canonical field $\phi=\sqrt{3/2}\ln s$ with positive kinetic energy and $V=27(1-1/s)^2$. The matter sector acquires a coupling to $\phi$ in this description. Moving the scalar into the definition of material energy would change the question. The clocks used here couple to the original metric.

The homogeneous equations become

```math
 \begin{aligned}
 \dot H&=18r-2H^2,\qquad \dot r=v,\qquad
 \dot v=M/3-3Hv-36r,\\
 \dot M&=-3HM,\qquad \dot L=-4HL,\\
 C&=3sH^2+3Hv-27r^2-M-L=0 .
 \end{aligned} \tag{1}
```

The equations give $\dot C=-4HC$. Thus the initial constraint propagates. The trace and time equations imply all components by isotropy. At $H_0>0$ every choice of $s_0>0,D>0,B>0$ fixes

$$
 v_0=\frac{D+B+27r_0^2-3s_0H_0^2}{3H_0}.
$$

## 2 · What keeps the solutions regular?

Write $`d\widetilde t=\sqrt{s}\,dt`$ and $\widetilde H=(H+v/(2s))/\sqrt s$. Equation (1) gives

```math
 \begin{aligned}
 3\widetilde H^2&=(M+L)/s^2+3v^2/(4s^3)+27(1-1/s)^2,\\
 d\widetilde H/d\widetilde t&=-(M+4L/3)/(2s^2)-3v^2/(4s^3).
 \end{aligned} \tag{2}
```

The expanding initial data have $\widetilde H>0$ by the formula for $v_0$. Neither expansion can change sign at finite regular time since $M,L$ stay positive and $H=0$ would violate (1). Thus $\widetilde H$ decreases, and $s\ge(1+\widetilde H_0/3)^{-1}>0$.

For an upper bound put $W^2=v^2+36r^2$. Then

$$
 \tfrac12(d/dt)W^2=-3Hv^2+Mv/3 .
$$

On any finite interval from zero let $W_{\max}$ be its maximum. Integration by parts in the second term, using $M$ decreasing and $|r|\le W_{\max}/6$, gives

$$
 \tfrac12 W_{\max}^2\le\tfrac12 W_0^2 + D W_{\max}/9 .
$$

In fact $`[Mr]_0^t-\int_0^t \dot M r`$ is bounded above by $(M(t)+D+D-M(t))W_{\max}/6$. These estimates bound $s,v$ and then $H$ by (2). The polynomial evolution therefore exists for all future proper time. If the scale factor stayed bounded then $M+L$ would have a positive lower bound and (1) would bound $H$ away from zero, a contradiction. Every lower positive density threshold is reached.

The bounded state $(H,r,v,M,L)$ tends to $(0,0,0,0,0)$. Indeed $\widetilde H$ has a limit. A subsequential limit of states generates a forward solution with $\widetilde H$ constant by continuous dependence on initial data. Equation (2) then forces $M=L=v=0$ along that solution. The $v$ equation gives $r=0$ and the constraint gives $H=0$. This uniquely identifies every limit point.

This is future regularity and relaxation for homogeneous expanding data. Vacuum linearized positivity and these estimates make no claim about general nonlinear inhomogeneous stability, dust caustics or a quantum completion. At large $s$ the scalar potential can have negative second derivative. The specific ambiguous examples below have $\widetilde H_0<3/2$, so (2) keeps $s<2$ and $V''(\phi)=36(2-s)/s^2>0$.

## 3 · The failed spatial rule and a one-bit witness

Prepare the two histories

| History | $H_0$ | $s_0$ | $v_0$ | Dust $D$ | Radiation $B$ | Time to $x=1/2$ |
|---|---:|---:|---:|---:|---:|---:|
| A | 1 | 1 | 0 | 1 | 2 | $0.292073\pm0.000001$ |
| B | 1 | 1 | $1/6$ | 1 | $5/2$ | $0.281978\pm0.000001$ |

They share the entire spatial germs $h_{ij}=\delta_{ij}$ and $K_{ij}=h_{ij}$ at the initial event. Even $\dot H=-2$, and hence the full curvature tensor, agree there. Yet energy is 3 versus $7/2$. The normal derivative of curvature is 0 versus $-18$. In (1), $\ddot H=18v-4H\dot H$ changes by 3. Thus the same instantaneous curvature also fails to determine the material energy.

The two times in the table have disjoint certified enclosures. As one illustration, initialize a balanced two-level tag at $x=1$ with gap $\pi/0.010095$, and at $x=1/2$ project on the state expected at time $0.292073$. Either assignment error is at most $`(\pi\,10^{-6}/(2\cdot0.010095))^2<2.5\cdot10^{-8}`$ in an ideal binary comparison. Both preparations use exactly the same dust clock. This test assumes the two specified alternatives and precise control.

**Pressure freedom is still available.** Realize the radiation as six pairs of opposite null beams, pointing along the unit directions $(e_i\pm e_j)/\sqrt2$ and their negatives for each $`i<j`$. Equal weights give isotropic pressure. A separate positive dust reserve can hold half the dust density while the clock carriers hold the other half. For a small desired change of pressure matrix $A$, adjust the two pair totals for $i,j$ by $(A_{ii}+A_{jj}-A_{kk})/2\pm A_{ij}$, where $k$ is the third index. Adjust the reserve by $`-\mathrm{tr}\,A`$. The energy and momentum changes cancel. Pair differences provide the other three momentum directions. The full stress span therefore has rank ten and all populations remain positive for small changes.

The rank persists under boosts and on nearby slices in a sufficiently small region. Initial weights can be varied analytically there at fixed $h,K,s$ and its normal derivative since only the four normal source components enter the constraints. For local existence in Gaussian time, the scalar relation sets the trace of $\dot K$, the trace-free spatial equations set its trace-free part with nonzero coefficient $s$, and the spatial trace then fixes $\ddot s$. Geodesic transport and continuity solve for the first time derivatives of beam velocities and weights. Adjoining the first spatial derivatives of the metric and $s$ gives analytic first-order normal form. Local analytic evolution follows by Cauchy–Kovalevskaya. The left side of the metric equation is conserved by the scalar relation, so Bianchi and matter conservation propagate zero normal residuals by uniqueness. These pressure variants concern local families. The homogeneous stability calculation above applies only to the original isotropic data.


## 4 · One elapsed time can be copied. Two cannot.

Take the same material inventory in two gravitational models. Compare (1) with spatially flat expanding Einstein gravity at zero cosmological constant. Assume independent calibration of the material rate, gravitational normalization, densities and expansion. Each model can independently vary its allowed parameters within

$$
 |H_0-1|,\ |D-1|,\ |B-2|\le\eta,\qquad \eta=10^{-6}.
$$

In Einstein gravity $3H_0^2=D+B$. In the quadratic model allow **every** $s_0>0$ with $v_0$ fixed by the constraint. No prior probability distribution is used.

Let $T_j$ be proper time elapsed from preparation until the ratio of local comoving dust density to its initial value reaches $z_j$. Isotropy and expansion make the same ratios available from the number density of the conserved clock carriers. Set

```math
 \begin{aligned}
 z_1&=3/4,\qquad z_2=1/2,\\
 T_1^*&=0.10482107,\qquad T_2^*=0.28737145,\qquad d=1/20000.
 \end{aligned}
```

**Separation theorem.** Every Einstein history above has $`\max_j|T_j-T_j^*|<4\cdot10^{-7}`$. Every quadratic history has $`\max_j|T_j-T_j^*|>d`$. With exact nominal calibration the quadratic model can match either individual Einstein time exactly by choosing its initial scalar state.

**Einstein times.** At $D=1,B=2$ the integral is elementary. With $a=z^{-1/3}$,

```math
 T_G(z)=\sqrt3\int_1^a\frac{y}{\sqrt{y+2}}\,dy
       =6+\tfrac23(a-4)\sqrt{3(a+2)} .
```

Integer bisection encloses both times within $10^{-8}$ of the displayed targets. Varying the densities changes $y+2$ to $Dy+B$ by a fractional amount at most $\eta$. The reciprocal square root changes by at most $\eta$ fractionally, proving the bound.

**Individual fits.** At nominal calibration $v_0=9r_0^2-r_0$. For gate 1, $s_0=1.008$ is late by more than $d$ relative to the target and $1.010$ is early by more than $d$. For gate 2, $1.007$ is late and $1.008$ early by the same margins. These inequalities are certified below. Each crossing time depends continuously on $s_0$ since $x$ has strictly negative derivative. The intermediate value theorem gives the exact individual fits.

**Small initial scalar.** Write $g=1-\eta$, $h=1+\eta$ and

$$
 v_0=9r_0^2/H_0-H_0r_0+c_0,\qquad
 |c_0|\le c=\frac{3\eta+3(h^2-1)}{3g}.
$$

On $`-1<r_0\le-3/8`$, $|v_0|/|r_0|\le 9/g+h+8c/3$ gives $W_0<12|r_0|$. The derivative estimate in section 2 gives $W(t)\le W_0+Dt/3$ by first replacing $W$ with $\sqrt{W^2+\epsilon^2}$ and taking the limit. Consequently $r(t)\le r_0+W_0t+Dt^2/6$. Integrating $\dot H\le18r$ twice, at $`t=T_1^*+d`$ we obtain

```math
 \int_0^t H\,dt'\le ht-|r_0|(9-36t)t^2+Dt^4/4
    <0.09<\tfrac13\ln(4/3).
```

The first crossing is late.

**Large initial scalar.** On $r_0\ge1$ we have $v_0>0$ since $9/h-h-c>0$. Up to $`T_1^*-d<0.105`$, $r>0.8$. Indeed it starts increasing. From any first turning time $t_b$ until a possible first exit down to $0.8$, $v$ stays nonpositive since $\dot v<0$ at any zero there. Then $\ddot r+36r=M/3-3Hv\ge0$. The sine kernel is nonnegative over this interval, giving $r(t)\ge r(t_b)\cos(6(t-t_b))>0.8$ and ruling out the exit. Thus $H\ge g$ since its derivative is positive at $g$. At $`T_1^*-d`$ the integrated expansion is greater than $0.10>\tfrac13\ln(4/3)$. The first crossing is early.

**Remaining compact interval.** The certificate encloses the entire range $-3/8\le r_0\le1$ with full calibration uncertainty. On each closed interval it proves at least one of the following inequalities for all data in the box, using (1) and eliminating $L$ from the evolution after initialization.

```math
 M(T_j^*-d)<D z_j \quad\text{or}\quad M(T_j^*+d)>D z_j .
```

The first implies an early crossing and the second a late crossing. Of 64 covering intervals, 36 certify gate 1 early, 21 gate 1 late, and seven gate 2 early. The counts depend on subdivision. Coverage and strict signs prove separation.

**Finite horizon.** A discrepant gate always occurs before $t=24$. For $|r_0|\le1$, $W_0<12$ by the displayed expression for $v_0$, so section 2 gives $W<13$ and $s<1+13/6$. Until the half-density crossing $M\ge g/2$. If $H\le1/100$, then $`3sH^2+3Hv\le3(1+13/6)/10^4+3\cdot13/100<g/2`$, contradicting (1). Thus $T_2\le100\ln(2)/3<24$. For $r_0\ge1$ the early first gate suffices. The bound concerns the informative crossing. The protocol can simply wait for both events, which occur in finite proper time in every history.

## 5 · How the computational part is checked

Run `python mode.py` with standard Python and assertions enabled. The test uses closed integer intervals in units of $10^{-18}$ with outward rounding, and exact rational arithmetic for parameters. It makes no proof decision from floating-point values.

Each substep has duration $q\le1/64$. For initial box $X$ in $(H,r,v,M)$ and vector field $f$, the code first verifies $`X+[0,q]f(Y)\subset\mathrm{int}\,Y`$ for a trial box $Y$. A solution leaving $Y$ during the step would contradict the integral formula at first exit. The code then encloses the Taylor coefficients through degree six from $X$ using convolution in the polynomial equations, with $(k+1)y_{k+1}=[t^k]f(y(t))$. The seventh normalized derivative evaluated over $Y$ encloses the componentwise Lagrange remainder after multiplication by $q^7$. The endpoint box begins the next step.

When an initial interval gives an inconclusive crossing test, subdivision repeats the calculation with narrower initial data. Assertions check complete adjoining coverage, strict signs, the individual crossing brackets, the exterior inequalities and the error bounds below. The printed integer margins are in units of $10^{-18}$ of density. The 24 substitution checks are additional sanity checks. This is a computer-assisted mathematical argument that depends on the implementation and arithmetic above. No claim of Lean verification is made here.


## 6 · A finite clock readout with an explicit error budget

Continuous time appears in the field equations. It need never be reported as a real number. Here is one finite idealization. Start all tags at $x=1$. At each gate read five independent banks, each with 22 balanced two-level tags of angular gaps $\omega_i=\pi 2^i$ for $i=-5,\ldots,16$ in units with $\hbar=1$. Project each tag onto its nominal state at $`T_j^*`$ and its orthogonal complement. A bank passes when every projection agrees. Accept the Einstein timing pattern if at least three banks pass at each gate.

Assume duration errors from triggering of at most $10^{-7}$ per gate and absolute relative-phase errors of at most $0.001$ radians per tag, including readout. Conditional on these errors take product preparations and independent projective statistics within each gate. No independence between gates is required.

For Einstein data the time mismatch including triggering is at most $5\cdot10^{-7}$. Since the pass probability at relative-phase offset $\theta$ is $\cos^2(\theta/2)$, a union bound gives bank rejection probability at most

$$
 \sum_{i=-5}^{16}\big(\pi 2^i\cdot5\cdot10^{-7}/2+0.0005\big)^2<0.004 .
$$

At the discrepant quadratic gate let $b$ be the absolute time mismatch including triggering, so $49\cdot10^{-6}\le b\le32$. Write $u=\pi b/64$. The ideal absolute pass amplitude is bounded by

$$
 \left|\prod_{j=0}^{21}\cos(2^j u)\right|
 =\frac{|\sin(2^{22}u)|}{2^{22}\sin u}
 \le\frac1{2^{17}b}
$$

by repeated sine doubling and $\sin u\ge2u/\pi$ for $0\le u\le\pi/2$. Telescoping across the 22 factors adds at most $22\cdot0.0005$ to the amplitude. The resulting pass probability is below $0.03$. Taking a union bound over triples of banks, false acceptance of the Einstein pattern is bounded by $10(0.03)^3=0.00027$ in the specified competitor. False rejection in Einstein gravity is bounded by $20(0.004)^3=0.00000128$.

At the highest angular frequency, a constant fractional frequency offset acting alone over 24 time units would need magnitude at most $0.001/(24\pi 2^{16})$, about $2.0\times10^{-10}$. The one-part-per-million allowance in this comparison applies to initial cosmological inputs. The separate phase requirement is much stricter.

**Stress and control assumptions.** Treat the 220 tags as internal variables of a dust carrier of rest energy $m_c\ge10^{10}$ in clock units, with individual Hamiltonians $\omega_i(P_i-I/2)$ for rank-one excited-state projectors $P_i$. The sum of half-gaps is below $0.001m_c$. Both the evolving states and both possible projected states are balanced in the energy basis. The mean internal correction to rest mass is therefore zero in this semiclassical dust model. A number-conserving carrier population can have the assigned density by adjusting its abundance. Preparation, density sensing, the measurement apparatus, feedback on gravity from individual energy branches and the accuracy of real controls are outside this idealization. The bounds are conditional operating requirements, not a demonstrated experiment.

**Implication for the programme.** The spatial rule fails in an expanding model even with regular scalar dynamics and finite material clocks. A pair of historical records tests one specified alternative after allowing all its initial scalar freedom. Changing the gravitational mass parameter, adding undetected matter, allowing spatial curvature, changing the clock coupling or abandoning homogeneity enlarges the comparison class. Neither universal selection of Einstein gravity nor any observation of the real universe follows from this calculation.
