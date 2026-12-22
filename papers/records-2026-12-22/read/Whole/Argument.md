[All studies](../../ORDER.md) · [Original source](../../collection/Whole/Argument.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One clock, one density, one expansion

[Main argument in plain language](README.md) · [Checks](Checks.md) · [Numbers](../../collection/Whole/check.txt)

**Result.** In a restricted class, a contribution that supplies freely variable positive density at zero pressure has the local form of a material clock with a density multiplier. The rapidly oscillating comparison field of [Repair](../Return-Field/Repair.md) leads to this same action in a slow, single-phase approximation. For the homogeneous expanding solution we can separately bound the actual error with gravity included, from $y=10^6$ to $y=1$. Exact instantaneous equivalence to cold matter fails. The distinction between an instantaneous equation and what an observer can resolve is essential.

## 1. Start with the required physical behaviour

Use signature $(-+++)$ and speed of light one. The [cosmological calculation](../Departure/Evolution.md) uses cold matter with zero pressure, a density that can differ between cells initially at rest and a velocity driven by gravity. The [reduced quantum calculation](../Quantum-Initial/Radial.md) used an ideal material clock with a momentum linear in the constraint. Can the same effective matter supply both?

Let a local scalar action have density $P(q,X,\lambda)$ with $X=-\partial_\mu q\partial^\mu q/2>0$ and at most one algebraic auxiliary variable $\lambda$. Assume smoothness, minimal coupling, no derivatives of $\lambda$ and one smooth flow before trajectories cross. In its rest frame the pressure is $P$ and density is $2XP_X-P$, by metric variation. The auxiliary equation is $P_\lambda=0$.

**Inverse result.** Require an open regular family of zero-pressure states with freely varying positive density at each fixed clock value $q$. On the family $P_X>0$. Along any fixed-$`q`$ variation,

```math
0=dP=P_X\,dX+P_\lambda\,d\lambda=P_X\,dX.
```

So $X=f(q)>0$ locally. With no auxiliary variable this would also fix the density. With the auxiliary variable, take a regular interval with nonzero derivative of density along $\lambda$. There $P(q,f(q),\lambda)=0$ throughout an open set of $(q,\lambda)$. Integrating $P_X$ from $f$ to $X$ factors the action as
$$
 P=(X-f)F(q,X,\lambda).
$$
The density on the branch is $2fF>0$ and $F_\lambda\ne0$. Define $dT=dq/\sqrt{2f(q)}$, $Z=-\partial_\mu T\partial^\mu T/2$ and $n=2fF$. This gives the local form
$$
 \boxed{P_{\rm clock}=n(Z-\tfrac12).}
$$
The substitution for the multiplier can involve $X$. Equivalence on this branch follows directly. Its equation enforces $Z=1/2$, so the extra terms from varying the multiplier definition vanish, including after integration by parts. Conversely solve for $\lambda$ locally by $F_\lambda\ne0$. This is a local classification in the given class. It does not select that class from boundedness or forbid other descriptions of matter.

Set $u_\mu=-\partial_\mu T$ future directed. The equations give
$$
 u^2=-1,\qquad u^\mu\partial_\mu T=1,\qquad
 \nabla_\mu(nu^\mu)=0,\qquad T_{\mu\nu}^{\rm clock}=n u_\mu u_\nu.
$$
The gradient and unit norm imply geodesic flow. A small comoving volume carries constant $`n\,dV`$ until a caustic. Consequently $\log(n_1/n_2)$ measures integrated expansion $`\int\nabla_\mu u^\mu\,dT`$ along that flow. It is necessary to know the starting density. A fixed marker cell need not move with the flow.

For spatial metric $h_{ij}$ and future hypersurface normal $N$, the conjugate momentum is $`p_T=\sqrt{\det h}\, n\,N^\mu\partial_\mu T`$. Eliminating $n$ on the positive branch gives the normal Hamiltonian density

```math
 {\cal H}_{\rm clock}=p_T\sqrt{1+h^{ij}\partial_iT\partial_jT}.
```

Indeed the unit norm gives the square root as the normal derivative and the Lagrangian vanishes on the constraint. On rest slices $T=t$ the contribution is $p_T$ itself, precisely the time dependence used in the reduced model. An independent density variation can leave that clock rate fixed. This links the clock premise to the pressureless scalar sector. Quantization and an actual reader remain separate tasks.

## 2. Now run the proposed law forwards

Keep the [project's conditional gravity and derivative law](../Return-Field/Dynamics.md) and its [added potential](../Return-Field/Repair.md). Write $U=e^{i\alpha}S$, $S\in SU(2)$ and $B_\mu=-iS^\dagger\partial_\mu S$. The proposed Lagrangian per metric volume is

```math
 K({\cal R}-2\Lambda)-\frac\kappa2\tau(B_\mu B^\mu)
 -\frac\kappa2\left[\partial_\mu\alpha\partial^\mu\alpha+m^2\sin^2\alpha\right]
 +{\cal L}_{\rm other}.
```

Here $\tau$ is normalized trace. The other sectors include baryons and radiation. They are supplied. The potential breaks the earlier full calibration symmetry. The derivative cost alone does not fix the potential or mass.

In a patch with slowly varying amplitude $D>0$ and phase time $T$, put
$$
 \alpha=(D/m)\cos(mT).
$$
Hold the slow fields and their gradients fixed when averaging over a cycle. The mixed sine-cosine term integrates to zero. The derivative term contributes $-\kappa[D^2(\partial T)^2+(\partial D)^2/m^2]/4$. Since $\sin^2\alpha=\alpha^2+O(\alpha^4)$, the averaged potential contributes $-\kappa D^2/4+O(\kappa D^4/m^2)$. Thus

```math
 \langle{\cal L}_{\alpha}\rangle=
 \underbrace{\frac{\kappa D^2}{2}}_{n}\,(Z-\tfrac12)
 +O\!\left(\kappa(|(\partial D)^2|+D^4)/m^2\right).
```

This is the action from §1. The leading field equation gives the same test independently. In $\Box\alpha-m^2\sin\alpha\cos\alpha=0$, the order-$`m`$ cosine term requires $(\partial T)^2=-1$ and the order-one sine term requires $\nabla_\mu(D^2\partial^\mu T)=0$. The averaged stress is $n u_\mu u_\nu$ at that order.

This calculation uses a single smooth rapid phase, nonvanishing amplitude and a separation of scales. A cycle average at fixed slow variables is a calculation of an effective action. It supplies no uniform estimate for arbitrary spacetime-dependent solutions, caustics or metric oscillations. $T$ is a locally unwrapped phase. One instantaneous angle does not supply the turn count. The following estimate avoids phase averaging for the homogeneous problem.

## 3. An actual bound with gravitational feedback

Use the round identity marker, $\kappa/(2K)=2$ so that its gradient contribution cancels spatial curvature in the expansion equation, $\Lambda/3=A$, and [the chapter 35 inputs](../../collection/Departure/evolve.py) in units of 147.76460497 Mpc. Set $A=0.00080594$, $C=0.00033987793462$, $B$ equal to the baryon coefficient and $R$ to the radiation coefficient in [the calculation](../../collection/Whole/check.py). Put $C_c=C-B$, $Y=10^6$, $m=10^{11}$ and $y=a_{\rm today}/a$. These are choices, including the split into components. Use the [homogeneous system](../Departure/Phase.md) with $v=\dot\alpha$,
$$
 e=\tfrac12(v^2+m^2\sin^2\alpha),\quad
 \dot v=-3Hv-m^2\sin\alpha\cos\alpha,\quad \dot e=-3Hv^2,\quad
 H^2=A+\tfrac23e+B y^3+R y^4,\qquad \dot y=-Hy.
$$
Choose expansion, $\alpha(Y)=0$, $v(Y)=\sqrt{3C_cY^3}$. Thus $e_i=3C_cY^3/2$. The reference is $H_d^2=A+C y^3+R y^4$. Every comparison is at the **same scale factor**. The reference does not drive the oscillator.

Adapt the [earlier energy correction](../Return-Field/Repair.md) to include radiation and the earlier start. Let $h=H(Y)/m$, $d=(1-3h^2)^{-1/2}$, $s=3hd/2$. Differentiating gives $-\dot H=v^2+3B y^3/2+2R y^4\le3H^2$. Thus $H$ decreases and $e\le3H^2/2$. Since $h<0.0032$, the phase remains in its original well, $|\alpha|\le d|\sin\alpha|$ and $|\alpha v|\le de/m$. These bounds and $H\ge\sqrt A$ give continuation to $y=1$.

For $J=e+3H\alpha v/2$, $|J/e-1|\le s<0.0048$ and
$$
 \dot J+3HJ=\tfrac32\big[\dot H\alpha v+
 Hm^2\sin\alpha(\sin\alpha-\alpha\cos\alpha)\big].
$$
Use $|\sin\alpha-\alpha\cos\alpha|\le|\alpha|^3/3$ by integration. The absolute second term inside the brackets is at most $`2He\,d^3(H/m)^2`$. In particular $|\dot J/(HJ)+3|<0.015$, so this corrected local quantity decreases even through reversals of the underlying phase. It uses $H$ as well as the field. The simpler estimator below needs only $e$ and its calibration.

Because $e\le e_i$, integrating $(H/m)^2$ against $|d\log y|$ gives an upper bound
$$
 I=\frac{(A+C_cY^3)\log Y+B Y^3/3+R Y^4/4}{m^2}.
$$
Integrate the logarithmic derivative of $J/y^3$, using $`\int|\dot H|\,dt\le H(Y)`$ and $J(Y)=e_i$. This gives
$$
 L=\frac{3(hd+2Id^3)}{2(1-s)}<0.0049,\qquad
 \frac{e^{-L}}{1+s}\le\frac{e}{e_i(y/Y)^3}\le\frac{e^L}{1-s}.
$$
Here exponentials use the usual mathematical constant. [Outward-rounded evaluation](../../collection/Whole/check.txt) places this energy ratio between 0.9902 and 1.0098. The squared Hubble ratio is a convex combination of this ratio and one. Hence
$$
 \boxed{\left|H/H_d-1\right|<0.005,\qquad
 \widehat y=Y(e/e_i)^{1/3},\qquad
 \left|\widehat y/y-1\right|<0.0033 .}
$$
Only the ratio $\widehat y/Y$ is meaningful without today's reference. This assumes access to the field, its rate relative to the material frame, the mass and the starting calibration. It bounds the model contribution to error for ideal measurements. A physical apparatus would add error. The field does not have to store a numeral for the state to carry this information.


## 4. Give the observer a forecast

Suppose the system wants to predict the proper time until the scale factor doubles, with $2\le y\le Y$ so that the entire prediction lies in the bounded interval. Give it $e/e_i$ and the common calibration. With $\ell=\log 2$, define
$
 t_{\rm true}=\int_0^\ell\frac{du}{H(ye^{-u})},\qquad
 t_{\rm forecast}(z)=\int_0^\ell\frac{du}{H_d(ze^{-u})}.
$
Only the comparison uses the first integral. The second uses $z=\widehat y$ from the current local reading. No future measurement or actual value of $y$ enters the predictor.

The logarithmic slope of $H_d$ is between zero and two since twice that slope is a weighted mean of $0,3,4$. At every integration point we therefore have
$
 \frac{0.995}{1.0033^2}\le\frac{H(ye^{-u})}{H_d(\widehat y e^{-u})}
 \le\frac{1.005}{0.9967^2}.
$
The same bounds hold for the ratio of integrals with the forecast in the numerator. The relative timing error is below **1.2%**. This deduction compares with the actual oscillator's expansion, including its backreaction. The target shape and all constants were supplied in advance.

### A finite internal model

Here is a concrete way to stop assuming a real-valued number can be kept in a bounded record. Clip $\log\widehat y$ to $[0,\log Y]$ and retain only its bin among 8,192 equal bins. Use the midpoint for the prediction. Clipping can only reduce the logarithmic error relative to the true $y$. The maximum extra log error is $a=\log Y/16384$ in the input and $2a$ in the predicted time.

The [offline reader](../../collection/Whole/index.html) includes a fixed table. For each midpoint calculate the forecast with 32 equal midpoint panels, and keep the bin of its natural logarithm among 65,536 equal bins on $[-24,4]$. Decode at the bin centre. Time is in units of one ruler divided by light speed. This adds at most $q=28/131072$ in log time. All table entries are certified to lie inside their assigned bins for the numerical midpoint sum.

For completeness put $f(u)=1/H_d(ze^{-u})$ and $b=\ell/32$. Then $(\log f)'$ is the above weighted mean divided by two and $(\log f)''$ is minus half the corresponding variance. The variance is at most four by comparison with the mean squared distance from two. Thus $|f''|\le4f$. On one panel the maximum of $f$ is at most $\exp(2b)$ times the minimum. Midpoint error is bounded by $b^3\sup|f''|/24$ from Taylor's formula. The relative integration error is at most $r=b^2\exp(2b)/6$. Multiply the previous lower and upper bounds by $\exp(\mp(2a+q))(1\mp r)$ respectively. The [result](../../collection/Whole/check.txt) gives
$
 0.986 < t_{\rm table}/t_{\rm true} < 1.014 .
$

The retained reading costs 13 bits. The table requires an additional 16 KiB in packed form and implements the prior model. The sensor, initial reference, quantizer, output scale, storage, power and means of checking the forecast have not been constructed out of the field. The bound allows ideal encoding of the measured energy ratio into its bin. It supplies no tolerance for a damaged calibration. Repeated output codes near the present epoch are harmless. The table need not distinguish every input.

**What this says about an observer.** The same process can leave a physical trace, change its surroundings and support a forecast about them. An actual reader would have to use the trace in its own dynamics. The result is a design for that function. A lookup calculated outside the model cannot establish the existence of such a body inside it.

## 5. Why exact identification fails

**First test, the background.** Instead of averaging, require $H=H_d$ instant by instant in this ansatz. Allow any smooth potential $V(\alpha)$ in place of the sine potential. Keeping the baryons and radiation, the expansion and its derivative force
$$
 \dot\alpha^2=\tfrac32C_c y^3,\qquad V/\kappa=\tfrac34 C_c y^3 .
$$
The field cannot reverse because the first expression stays positive. The second is strictly monotone. The magnitude of the phase excursion is

```math
 \int_1^Y\frac{\sqrt{3 C_c y^3/2}}{\sqrt{A+C y^3+R y^4}}\,d\log y
 \ \in\ (3.269,3.273)\pi .
```

A potential of $\det U=e^{2i\alpha}$ repeats after $\pi$. It would have to take different values at the same argument. If the phase supplies all material including radiation instead, the kinetic term becomes $3C y^3/2+2R y^4$ and $V/\kappa=3C y^3/4+R y^4/2$. The excursion grows to between $5.641\pi$ and $5.646\pi$. These are alternative model assignments. Neither count measures a property of our universe. Enlarging the phase range can avoid this repetition on a finite interval. Reconstructing a potential from a prescribed expansion would encode the target history in the potential.

**Second test, density fluctuations.** Allow an unwrapped field and even a general smooth $P(q,X)$ with finite derivatives. For exact positive-density dust, $2XP_X=\rho>0$. In the rest gauge $\delta q=0$, a pressureless perturbation requires $0=\delta p=P_X\delta X$. Thus $\delta X=0$ and $\delta\rho=(P_X+2XP_{XX})\delta X=0$. This contradicts the required independent variation of density. For example [the chapter 35 initial data](../Departure/Evolution.md) have zero velocity and nonzero cold contrast $3m_b$ where $m_b=2b^2/(2b^2+3J_{\rm seed})$ and $b>0$. This comparison holds the other sources and the geometry fixed between descriptions and asks the replacement component to have the same stress. An auxiliary density in §1 or an averaged amplitude in §2 changes the premise.

## 6. What remains of the proposed identification

The inverse and forward arguments meet at the classical effective action. The finite-mass estimate covers homogeneous expansion. The [earlier fluctuation bound](../Departure/Phase.md) uses a common driving geometry and a later starting epoch. It cannot certify a full coupled perturbation history beginning at $10^6$. A calibrated estimate available to a hypothetical reader establishes neither that such a reader forms nor that it understands what it reads.

The background reconstruction method has precedent in [Padmanabhan](https://arxiv.org/abs/hep-th/0204150). Constrained scalar fluids and time from dust are established constructions, as in [Lim, Sawicki and Vikman](https://arxiv.org/abs/1003.5751) and [Husain and Pawłowski](https://arxiv.org/abs/1108.1145). The oscillating scalar approximation and its small-scale qualifications are discussed by [Hwang and Noh](https://arxiv.org/abs/2109.05436). The point here is the consistency test across this project's particular clock, action, initial data and expansion history. No priority claim is made.
