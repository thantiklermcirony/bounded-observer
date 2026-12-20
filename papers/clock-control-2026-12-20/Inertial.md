# What free fall and a local split can tell us

[When movers agree](MoversAgree.md) · [Route comparison](Diamond.md) · [Checks](Inertial.py) · [Output](Inertial.txt)

Two bodies can follow exactly the same tracks and still disagree about what happened between meetings. What extra observation would make a common clock law necessary?

**[P] A conditional selection rule.** In the action model below, two tests force a quadratic clock law throughout the accessible region. Compare the **timed accelerations** of free carriers. At **one** reference event also ask whether a single standard carrier can capture weak probes from different directions without handing an unexplained impulse to the surroundings. These tests concern motion and collisions. Neither asks for agreement about curvature. With an additional transverse sign condition the resulting metric has Lorentz signature. In linear response about a flat metric, even the timed acceleration test alone suffices for the [finite path comparisons](MoversAgree.md), subject to the stated action and vertex assumptions.

**[P] A counterexample with a local reaction.** Straight tracks alone are insufficient. Two openings in a specified family give normalized stationary action changes of $-5/9$ and $-5/8$. A local clock at each conversion can produce the discrepancy while conserving total energy and momentum. It then carries part of the reaction. The comparison is a classical action derivative. Since an extra clock directly participates at the vertices, its response falls outside the positive selection rule. Realizing interference between all these histories is a separate question.

## 1. Two operational premises

In a coordinate region let the forward velocities at each event form an open convex cone. Use units in which the action of a free carrier of mass $m>0$ is

```math
 S=-m\int F(x,q)\,d\lambda,\qquad q=dx/d\lambda,\qquad
 F(x,a q)=a F(x,q)>0\quad(a>0).
```

Take $F$ smooth. Its integral is the carrier's ideal clock reading. Assume the same function for all the masses used. Write

$$
 E=-F^2/2,\quad p_i=\partial_{q^i} E,\quad H_{ij}=\partial_{q^j}p_i .
$$

Assume $H$ is nonsingular. Here $E$ is the auxiliary function generating timed free motion. We have supplied a continuous cone and a variational clock. Neither comes from the finite record law alone.

Parametrize each free leg by a constant clock rate $F$. Its Euler equation is then that of $`\int E\,d\lambda`$, since the derivatives of $E$ equal $-F$ times the corresponding derivatives of $F$. Conversely, solutions for $E$ have constant $F$ by conservation of $p_i q^i-E=E$. Label a ray carrying mass $m$ by its tangent $q$ at rate $F(q)=m$. The actual canonical momentum of $-m F$ is then $p(q)$. Equivalently at tangent $q$ a fraction $\alpha$ of this mass carries $\alpha p(q)$. The labels live in the tangent space and the momenta in its dual. We have made no identification of these spaces.

**Test A, timed free motion.** At an event let $G(q)=-\ddot x$ be the observed acceleration with reversed sign in this affine parametrization. For any two base velocities $q,r$ compare the two second differences

$$
 G(q+w)+G(q-w)-2G(q),\qquad
 G(r+w)+G(r-w)-2G(r). \tag{1}
$$

Require equality for every sufficiently small $w$, at every event. A new coordinate chart adds a term quadratic in velocity to the transformed acceleration. Its second difference is independent of the base. Thus passing this test is chart independent. Changing the clock along the trajectory need not preserve it.

**Test B, local release or capture.** At one reference event consider whether we can allow a full carrier at $u$ to turn into half carriers at $u+w$ and $u-w$ for every allowed pair, or the reverse. This uses the calibrated masses above, including adjustable internal rest energy. Require that the vertex is stationary under moving its position, that it has no independent position-dependent action, and that any other participants take zero net momentum. A vertex of free legs has first variation equal to the incoming minus outgoing canonical momenta contracted with its displacement. Hence a release with these velocities and no residual impulse requires

$$
 p(u)=\tfrac12\big[p(u+w)+p(u-w)\big]. \tag{2}
$$

This is a test of **which velocities a local collision can connect**. Merely stipulating that the tangent labels add up would not give (2). Conservation with unspecified recoil cannot give it either. There is a weaker version with one standard carrier. Fix a single forward $a$. For any forward $q$ send in a probe with label $\delta q$ and attempt a merger to $a+\delta q$. Require the momentum needed from the rest of the laboratory to be negligible even compared with that of the probe,

$$
 r_\delta(q)=p(a+\delta q)-p(a)-\delta p(q)=o(\delta)
 \quad\text{as }\delta\downarrow0 . \tag{2a}
$$

The balance (2) implies (2a) by choosing the two incoming half labels to be $a,\delta q$ and rescaling by homogeneity. We will need only (2a) for each requested direction. An absolute impulse that vanishes with the probe energy would say little. Its ratio to the probe scale is essential.

## 2. How one launch calibration travels

Use $D_i$ for position differentiation and $\partial_i$ for velocity differentiation. The Euler equation gives

$$
 P_i=q^a D_a p_i-D_i E=H_{ij}G^j .
$$

Thus $G$ is homogeneous of degree two. By taking the second derivatives in (1), the velocity Hessian of $G$ is independent of the base. Homogeneity now gives $G^k=\Gamma^k_{ij}(x)q^i q^j$, where $\Gamma$ is symmetric on its lower indices. This rule defines a torsion-free affine connection by the transformation law of accelerations. Equivalently a single change of coordinates at the event can set the acceleration of every such timed track to zero there.

Euler homogeneity gives $q^iP_i=q^aD_a E$. Differentiate in the carrier direction $j$ and subtract $P_j$. The result is

```math
 2D_j E=q^i\partial_j P_i
       =q^i\partial_j(H_{ik}\Gamma^k_{ab}q^a q^b)
       =2p_k\Gamma^k_{jb}q^b . \tag{3}
```

Indeed $q^iH_{ik}=p_k$ and $q^i\partial_jH_{ik}=0$. Consequently, along any curve with a transported velocity obeying $\dot q^k=-\Gamma^k_{jb}\dot x^j q^b$, the total derivative of $E(x,q)$ vanishes. This is a linear transport preserving the clock function, even if the latter is not quadratic.

At the reference event divide (2a) by $\delta$ and take the limit. This gives

$$
 \boxed{p(q)=H(a)q,\qquad E(q)=\tfrac12 q^t H(a)q.}
$$

The second equality is Euler homogeneity. The derivative of the momentum of the **single standard carrier** fixes the whole clock function probed there. Put $g=H(a)$, a symmetric nonsingular matrix.

Assume every target event can be joined to the reference by a curve along which this transport takes the reference cone onto the target cone, remaining admissible throughout. For local statements it is enough to cover a smaller cone of interest by such transports. On transport by the linear map $B$, the new clock matrix is $B^{-t}gB^{-1}$. If two paths give matrices agreeing on an open cone they are equal by polynomial identity. Thus the same quadratic law holds throughout the specified region. Equation (3) gives metric compatibility by matching the coefficients of $q^a q^b$. Together with vanishing torsion it identifies the connection as the Levi-Civita connection of the recovered matrix field.

**Signature costs one more observation.** The radial direction has $H(q,q)=-F^2<0$. If the clock function is strictly concave to second order on the transverse subspace $\ker \partial F$, then $H=-\partial F\otimes\partial F-F\partial^2 F$ is positive there. This subspace is $H$-orthogonal to $q$. In four dimensions this gives one negative and three positive signs. No such concavity was needed for the preceding transport argument.

Conversely a regular quadratic $E$ with the stated clock interpretation gives (1) and the momentum identity (2). It cannot guarantee that a particular material implements the desired reaction. The distinction between an affine acceleration law and an actual clock metric matters in the wider theory of Berwald spacetimes, as discussed by [Fuster, Heefer, Pfeifer and Voicu](https://arxiv.org/abs/2003.02300). The single-event calibration here is extra.

**At finite probe strength.** In a chosen norm and its dual, suppose $`\|r_\delta(q)\|\le\delta\epsilon`$ and the Hessian $H$ has Lipschitz constant $M$ on the segment from $a$ to $a+\delta q$. Integrate the derivative of $p$ on the segment. Then

```math
 \|p(q)-H(a)q\|\le\epsilon+M\delta\|q\|^2/2 .
```

Multiply this bound by $`\|q\|/2`$ to control the scalar clock energy error. Ordinary fixed absolute impulse uncertainty becomes large after division by $\delta$. Shrinking the pulse alone is inadequate.

**A finite calibration without the Lipschitz bound.** Take four independent forward reference vectors $e_i$. For a requested $u=\sum x_i e_i$ with nonnegative coefficients summing to one, combine the nonzero $x_i e_i$ successively. This requires at most three applications of the additive momentum test. If each mismatch has dual norm at most $\epsilon$, then $p(u)$ differs from $\sum x_i p(e_i)$ by at most $3\epsilon$. Normalize the reference vectors to norm one in any bookkeeping norm, for example the coefficient sum norm in that basis. Euler's identity gives error at most $3\epsilon/2$ for $E(u)$ relative to the quadratic obtained by symmetrizing the interpolated linear map. Exact transport preserves this scalar estimate for the transported labels. This bound concerns a requested direction, not all untested directions or errors in the transport.

## 3. A weaker conclusion that needs no split calibration

Work on a connected flat chart, about a *known* constant quadratic unloaded $E_0=g_0(q,q)/2$. Let the same action govern propagation and the measured phase, with $E=E_0+\epsilon L+O(\epsilon^2)$ smoothly. On an unloaded leg of tangent $q$ and mass $\alpha F_0(q)$, the action derivative per parameter equals $\alpha L(x,q)$. This is the edge convention of [MoversAgree](MoversAgree.md). Assume stationary vertices with no explicit first-order vertex action, fixed common exterior data and no additional differential phase from controls. Under these conditions, first-order shifts of stationary paths do not change the action derivative.

Suppose (1) holds through first order, with acceleration coefficient $\Gamma_1(q,q)$. Linearizing (3) gives

```math
 D_j L=(g_0)_{ik} q^i(\Gamma_1)^k_{jb}q^b .
```

Every position derivative is quadratic in the velocity. Integrating in position shows, for common admissible velocities along the integration paths,

```math
 L(x,q)=\tfrac12 h_x(q,q)+L(x_*,q).
```

For example $h_x$ is the velocity Hessian of $`L(x,q)-L(x_*,q)`$ at any available velocity. The second summand can be nonquadratic. Each type of leg in [Diamond, equation (1)](Diamond.md) has zero total signed multiplicity. A position-independent response therefore cancels at **every** opening and step length. The surviving quadratic term has both exchange symmetry and the required opening dependence by direct substitution into MoversAgree (1). This argument says nothing about spatially constant phases in comparisons with different signed leg counts.

**Why keep test B?** In two coordinates with $q^0=a>0$, $q^1=b$, take

$$
 E=(-a^2+b^2)/2+k b^4/a^2,\qquad |b|<2a/3,\qquad k=1/8 .
$$

This law is regular with negative radial value and positive second derivative in $b$. The free acceleration vanishes. At $u=(1,0)$, $w=(0,1/2)$ the right side of (2) minus its left is $(-1/64,0)$. Thus timed free motion alone does not fix the full local clock law. The [checks](Inertial.py) also transform the example by $y^1=x^1+(x^0)^2/2$. The nonzero acceleration in the new description is still the same at $k=0$ and $k=1/8$.

## 4. Why seeing straight tracks is insufficient

Return to a supplied Minkowski plane for a counterexample. Use $F_0=\sqrt{(q^0)^2-(q^1)^2}$ on a forward subcone away from the null rays. Set

```math
 \chi(t)=t^3/6,\qquad F=F_0-\epsilon\,d\chi(q),\qquad
 L=F_0\,d\chi(q).
```

The last expression is the variation of $-F^2/2$. On a bounded patch with velocities bounded away from light speed this clock remains positive and regular for sufficiently small $\epsilon$. On each fixed-mass leg the action changes by $\epsilon m(\chi_{\rm end}-\chi_{\rm start})$. Hence every unparametrized free track is unchanged. This exact differential would cancel at every vertex if rest mass itself were additive there. The same boundary-term mechanism appears for positive definite length functions in [Matveev, section 1](https://arxiv.org/pdf/1112.6143#page=2). We use it here on the timelike cone.

At $t=0$ the velocity function is unchanged, so (2) holds there. In contrast, for the clock-affine parameter at nonzero $t$ the velocity obeys

```math
 \ddot x=\epsilon\,\frac{t(q^0)^2}{F_0(q)}q+O(\epsilon^2).
```

This follows by differentiating $F=\mathrm{constant}$ along a straight track. The extra acceleration is tangent to the track and fails (1).

Use the three-step comparison with $u=(1,0)$, $w=(0,s)$, $`0<s<1`$. Each store has mass one. Each flight has energy $1/2$, speed $s$ and mass $r/2$ with $r=\sqrt{1-s^2}$. This is the generalized circuit with **massive** flights. A pair has the same total momentum as the store in the unloaded experiment. Sum the changes over all legs. At each conversion the coefficient of $\chi$ is the sum of incoming rest masses minus outgoing rest masses. An early release at zero, two captures at $d$, two releases at $2d$ and a capture at $3d$ are compared with a late release at $d$ and capture at $2d$. Thus

```math
 \delta\Phi=(1-r)[\chi(0)-3\chi(d)+3\chi(2d)-\chi(3d)]
            =-(1-r)d^3 . \tag{4}
```

The normalized result $\delta\Phi/(d^3s^2)=-1/(1+r)$ depends on opening even as $d$ tends to zero. At speeds $3/5$ and $4/5$ the two values differ by $5/72$. A smooth common quadratic law gives equal values in the short-leg limit for these two openings. At finite $d$ it would also be necessary to bound variations of the geometry.

This calculation alone uses an external function of time. It would be wrong to say that the original velocities keep balancing canonical momenta in that field. A vertex gains the gradient of the new phase weighted by the rest mass change. Also, a redefinition which cancels the term by an opposite vertex phase removes the effect. The next construction gives the same slope from a local interaction with a dynamical source.

## 5. Supply the reaction locally

Use ordinary free actions $-m\int d\tau$ on all carriers. At each potential conversion send an extra particle carrying an internal clock with coordinate $\theta$ on the real line, conjugate momentum $j$ and action

```math
 \int [j\,d\theta-H(j)d\tau],\qquad
 H(j)=2+\gamma j+j^2/2,\quad b=5/13,\quad \gamma=13/12 .
```

Here $\tau$ is Minkowski proper time, $\gamma=1/\sqrt{1-b^2}$ and $H>0$. On the unloaded trajectory give it speed $b$, $j=0$ and $\theta=t$ by initial synchronization. For a conversion only, add to the action **at the meeting**

```math
 \epsilon\,\Delta m\,\theta^3/6,\qquad
 \Delta m=\sum_{\rm incoming}m-\sum_{\rm outgoing}m
```

where the sums refer to the carriers. There is no spacetime coordinate in this vertex rule. Varying the clock mark gives $`j_{\rm out}-j_{\rm in}=\epsilon\Delta m\,\theta^2/2`$. Varying the common spacetime event gives exact energy and momentum balance of the carriers **and** the particle of mass $H(j)$, since the potential at fixed $\theta$ has no position dependence. Each segment is inertial. The clocks can change their momenta, velocities and masses. This is a different model from the prescribed function in section 4. Its first variation reproduces (4).

**Why do the meetings still exist?** Fix the positions and clock marks at exterior endpoints as boundary data. Each clock has two anchors on its unloaded line at times $d/4$ before and after its intended event. If the conversion is absent the clock travels straight through between its anchors. Take the central store endpoints at $(-d,0)$ and $(4d,0)$ and the two side inputs and outputs at $(0,\pm 2sd)$ and $(3d,\pm 2sd)$. Retain only actual conversions as variable events. Pass-through flights extend along a single straight segment. Use the same external data in both histories. Species and allowed vertices are programmed. Additional crossings carry no interaction.

The stationary clock segment action at fixed $\Delta\theta$ and proper duration $\tau$ is

$$
 -2\tau+(\Delta\theta-\gamma\tau)^2/(2\tau).
$$

At zero loading the prescribed paths solve all vertex equations. The second variation of any free segment of mass $m$, speed $v$, duration $\Delta t$ and Lorentz factor $\gamma_v$ contributes

```math
 \frac{m\gamma_v^3}{\Delta t}
   [\delta\Delta x-v\,\delta\Delta t]^2 .
```

For the clocks use $m=2$, and add $`(\delta\Delta\theta-\gamma\,\delta\tau)^2/\tau`$. A null variation must therefore have $`\delta x=b\,\delta t`$ at each vertex by the anchored clocks. Every carrier has speed different from $b$ at the two specified openings. Thus $\delta t$ is the same at both ends of every carrier leg. Every vertex is connected to a fixed exterior endpoint by such legs, forcing $\delta t=\delta x=0$ and then $\delta\theta=0$. The Hessian is positive definite. The implicit function theorem gives neighboring stationary histories at small positive and negative loading, with timelike legs. This proof applies at each fixed duration. It does not require a uniform finite loading range as the duration shrinks.

The derivative of each stationary value is its explicit vertex derivative. On the unloaded path $\theta=t$ at every conversion, giving (4) with the same sign. Total spacetime momentum is conserved even at the deformed vertices. Treating the carrier momentum as separately conserved there would omit the clock reaction.

[Inertial.py](Inertial.py) verifies exact balance, positivity of the 18 and 6 Hessian pivots and the linearized vertex displacements at $d=1$. It then solves the nonlinear stationary equations at two pairs of small loadings. The [numerical slopes](Inertial.txt) approach the rational predictions. These checks use constructed histories only.

The boundary-value calculation compares classical actions with common positions and clock readings at the ends. Their conjugate momenta can differ. It does not prepare one sharp incoming phase-space state that executes both classical paths. A coherent measurement needs overlapping input and output packets, control of all marker records and an actual interaction that realizes the assumed amplitudes. The contact rule is an explicit extra coupling, excluded in section 3. Its purpose is to show why local energy conservation and straight tracks alone cannot replace the extra tests. The common clock, tunable masses, timed acceleration test and admissible transport in sections 1–3 still require a physical explanation. None of them derives a gravitational field equation.
