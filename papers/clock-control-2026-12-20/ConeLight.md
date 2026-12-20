# Can every moving laboratory send two light waves against a field?

[Charge paths](ChargeRoutes.md) · [Matter cone](Reversal.md) · [Mass calibration](Drift.md) · [Checks](ConeLight.py) · [Results](ConeLight.txt)

Two polarizations can travel together and **both** fall behind the speed set by matter. There is a second way to test this. A sufficiently fast laboratory could overtake the waves. In the model here, requiring two forward phase modes to remain available against a crossed field for arbitrarily large boosts selects Maxwell's law, even without specifying either speed in advance.

**[P] Conditional selection in three spatial dimensions.** Use a single electromagnetic field with the local response below. At a nonzero background one propagation direction suffices. Two independent modes travelling at the matter speed in that direction force all second derivatives of the field Lagrangian with respect to the invariants to vanish there. Alternatively, one can ask only whether two finite positive phase indices exist, allowing an unbounded family of moving laboratories at fixed invariants. If either test passes at every invariant pair in a connected open region, Maxwell's bulk field equations follow there up to constants. Neither unrestricted access nor exact optical agreement follows from the bounded observer law.

## 1. Where the field law enters

Take a local inertial frame of the common massive shells in [Reversal](Reversal.md), with limiting speed one. All spatial lengths and scalar products below use its calibrated rest space. The identification of observed light with a field attached to **one** of the conserved offsets is extra. Assume an oriented spacetime, fixed geometry for the wave test, and $F=dA$ as in the [charge triangle](ChargeRoutes.md). In local variables write $E=-\nabla\varphi-\partial_t\mathbf A$, $B=\nabla\times\mathbf A$ and

$$
 X=(E^2-B^2)/2,\qquad Y=E\cdot B.
$$

Take a position-independent $C^2$ density $L(X,Y)$ per metric volume, with $a=L_X>0$, $b=L_Y$. Use source coupling $\mathbf j\cdot\mathbf A-\rho\varphi$ for a conserved current. Varying the potential and integrating by parts gives

$$
 D=aE+bB,\qquad H=aB-bE,\qquad
 \nabla\cdot D=\rho,\qquad \nabla\times H=\mathbf j+\partial_tD .
$$

In addition $\nabla\cdot B=0$ and $\partial_tB=-\nabla\times E$. The source rule, restriction to the two invariants, absence of derivatives of $F$, absence of media or extra propagating fields, and smoothness are assumptions. We compare the local principal part about constant backgrounds. A curved, changing or finite apparatus requires controlled errors before the comparison applies. Sections 2–4 use **source-free perturbations**. For those results one can assume just this homogeneous propagation rule. A separate argument must then supply the coupling to matter before drawing any sourced conclusion.

**An energy check can replace the local action assumption.** Suppose instead the displayed field and source equations with the same response form are given with independent $C^1$ functions $a,b$. Demand zero net work on every small closed cycle of spatially uniform $E$ at fixed $B$, with no hidden storage or loss. Uniform driving requires $\mathbf j=-\partial_t D$. If the matter power density is $\mathbf j\cdot E$, the work supplied to the field around a cycle is

```math
 \oint E\cdot dD=-\oint D\cdot dE=-\oint(a\,dX+b\,dY).
```

Assume access to these cycles in a homogeneous region with boundary work controlled. When $E,B$ are not parallel the map from changes of $E$ to changes of $(X,Y)$ has rank two. Every invariant pair admits such a realization. Choose $|B|$ large enough that $2X+B^2>Y^2/B^2$, then prescribe the parallel projection and the remaining nonzero perpendicular length of $E$. Hence $a_Y=b_X$ by small rectangles in invariant space, giving a local $L$. For example the response $a=1,b=X$ would incur work minus the signed area of the rectangle. For a density $L$ the full power identity is

$$
 \partial_t(E\cdot D-L)+\nabla\cdot(E\times H)=-\mathbf j\cdot E .
$$

This check connects field storage to the same charges that read the field. The restriction to an algebraic response remains. For broader constitutive classes see [Duplij, Goldin and Shtelen](https://arxiv.org/abs/0711.0404). For optical metrics and causality in this action class see [Schellstede, Perlick and Lämmerzahl](https://arxiv.org/abs/1604.02545). We give a direct test on normal modes below.

## 2. One direction that sees both invariants

Choose a unit wave normal $s$ perpendicular to both background vectors, **opposite** to $E\times B$ when this is nonzero. For parallel fields either perpendicular sense works. Use a transverse basis with $Jv=s\times v$ a positive quarter turn. Let $q=|k|/\omega>0$ for a plane wave of positive frequency with spatial wave vector $k=|k|s$. This is an index of the phase fronts. We do not identify it with the speed of a finite packet in a dispersive medium.

Write $e$ for the electric perturbation. The magnetic perturbation is $qJe$. Gauss's law gives $`a\,s\cdot e=0`$ since the background vectors are transverse. On the transverse plane define

```math
 U(q)=[\,E+qJB,\ B-qJE\,],\qquad
 K=\frac{1}{a}\begin{pmatrix}a_X&a_Y\\b_X&b_Y\end{pmatrix}.
```

Then $(\delta X,\delta Y)^t=U(q)^te$. Substitute in $\delta D+qJ\delta H=0$. The undifferentiated $b$ terms cancel, leaving

$$
 [(1-q^2)I+U(q)K U(q)^t]e=0 . \tag{1}
$$

Let $M=[E,B]$, and let $u\ge v\ge0$ be its singular values. These are field strengths, not velocities. The chosen sense gives $\det M=-uv$. Direct multiplication yields

$$
 U(q)^t U(q)=(1-q^2) M^t M+[2quv+q^2(u^2+v^2)]I .
$$

The eigenvalues in the fixed axes of $M^tM$ are $(u+qv)^2,(v+qu)^2$. For any nonzero field and $q>0$ both are positive. At $q=1$ two independent amplitudes force $K=0$ by (1). This implication alone needs no symmetry of $K$. A repeated root with only one physical amplitude would not suffice.

**The two zero cases differ.** With no field, (1) always passes at $q=1$. A nonzero null background has $X=Y=0$ but $|E|=|B|=u=v>0$ and $E\perp B$. Our opposite direction has $U(1)^tU(1)=4u^2 I$. Along the flux, instead, $U(1)=0$ and that direction misses every nonlinearity. Continuity at the origin can substitute for a null-field trial if nearby invariants have already been settled. A singular or non-differentiable zero-field theory is outside this result.

## 3. A test that need not specify a speed

Now use symmetry of $K$ from the action or the work condition. Multiply (1) on the left by $U(q)^{-1}$ and use polarization variable $U(q)^te$. The matrix to test is $K-R(q)$, where in the invariant axes just found

$$
 R(q)=(q^2-1)(U(q)^tU(q))^{-1}
 =\mathrm{diag}\left(\frac{q^2-1}{(u+qv)^2},\frac{q^2-1}{(v+qu)^2}\right).
$$

Each entry is strictly increasing for $q>0$. The first derivative is $2(qu+v)/(u+qv)^3$, and swapping $u,v$ gives the other. Thus both ordered eigenvalues of $K-R(q)$ decrease strictly, by the minimum and maximum of its quadratic form on unit vectors. Each crosses zero at most once. At an equal index count the dimension of the kernel. In particular, **two** positive finite indices occur for $v>0$ exactly when

$$
 -\mathrm{diag}(1/u^2,1/v^2) \prec K \prec \mathrm{diag}(1/v^2,1/u^2) . \tag{2}
$$

The strict signs mean positive definite differences. These are the two endpoint tests at zero and infinite index. A zero at an excluded endpoint does not count. This proves the bound $`\|K\|_{\rm op}<1/v^2`$ just from availability, without timing a wave.

At fixed invariants, $u^2-v^2=2\sqrt{X^2+Y^2}$. One can take $v$ arbitrarily large while preserving both invariants. For example start with parallel or antiparallel $E,B$ at a nonzero invariant pair and boost perpendicular to them. The measured sum of squared strengths grows by the factor $\gamma^2(1+\beta^2)$ at speed $\beta$ and Lorentz factor $\gamma$. For a null field boost against its flux. Equivalently prepare the crossed backgrounds directly. In either interpretation we assume these controls are available and the same invariant response applies to them. The norm of $K$ at those fixed invariants cannot depend on the boost. Equation (2) for unbounded $v$ forces $K=0$. Conversely a proposed nonzero $K$ has a finite loss condition. If its norm is at least $\kappa>0$, two modes at a single calibrated setting with $v^2\ge 1/\kappa$ rule that proposal out.

**What has been assumed physically?** The two forward phase modes must exist relative to matter time even when a moving laboratory tries to send both against the background flux. This is stronger than a prohibition of faster-than-matter signals. A subluminal wave may cease to advance in a chosen direction in a fast frame. Counting phase modes is also stronger than observing a single returning pulse. For example any $L(X)$ with $a>0$ has at least one matter-speed mode by (1), since $K$ has rank at most one. No claim of unbounded laboratory resources is made.

On a connected open invariant domain, $K=0$ everywhere makes $a,b$ constants. Therefore

$$
 L=a_0 X+b_0Y+c_0,\qquad
 a_0\nabla\cdot E=\rho,\qquad
 a_0(\nabla\times B-\partial_t E)=\mathbf j .
$$

Indeed the $b_0$ terms vanish by the homogeneous equations. Conversely this response has precisely two transverse modes at $q=1$ for every wave normal and background. Neither the charge normalization, the constant topological term nor the additive density is determined by the speeds. The last can matter in gravity. Position-dependent coefficients can also leave the principal symbol unchanged while altering the sourced equations. The matter cone alone does not rule them out.

## 4. A finite decision

**[P]** Both positive indices lie in $[q_-,q_+]$, $`0<q_-\le1\le q_+`$, exactly when

$$
 R(q_-)\preceq K\preceq R(q_+) . \tag{3}
$$

The same monotonicity proof includes $v=0$ for finite positive endpoints. Thus the observed window imposes

```math
 \|K\|_{\rm op}
 \le\max\left(\frac{1-q_-^2}{(v+q_-u)^2},\frac{q_+^2-1}{(u+q_+v)^2}\right)
 \le\frac{\max(q_-^{-2}-1,q_+^2-1)}{(u+v)^2}.
```

The first norm estimate is sharp at a single background. A diagonal $K$ in the indicated axes can attain its limiting entries with roots at the endpoints. For example, $E=(3,0),B=(0,-1)$ and indices in $[0.99,1.01]$ bound the norm by $199/157609$ in inverse squared field units. These are designed numbers.

**[H] Proposed loss test.** Calibrate the matter cone independently. Establish a constant background and the normal specified above. Resolve both forward phase modes by coherent transverse launch and readout, including independent amplitudes at a common index. Compare each index to one in a simultaneous error budget covering field variation, orientation, bandwidth, reference clocks and the conversion from phase to index. A resolved exclusion of one by either interval rejects exact agreement in this model. A missing detector response is inconclusive without independent control of mode access. If both intervals include one, take their outer envelope in (3), allowing for uncertainty in the measured strengths. An independent constitutive measurement outside this matrix envelope would contradict the joint model.

A finite mesh only covers untested invariant pairs if there is extra regularity information. If $K$ has known Lipschitz constant $C$ in calibrated invariant coordinates and every target is within $h$ of a tested point, add $Ch$ to the largest norm bound. Call the total $m$. Along a segment of length $l$ inside this covered region, $`\|\nabla\log a\|\le m`$. Hence the gradient of $L$ differs from its starting value by at most $a_{\rm start}(e^{ml}-1)$, by integrating the Hessian norm bound $am$. A smoothness assumption without a supplied modulus does not give this numerical guarantee.

## 5. What can pass a weaker test?

**Equal speeds alone.** For the Born–Infeld density
$L=T(1-\sqrt{1-2X/T-Y^2/T^2})$ with $T>0$ and positive radicand, the two optical metrics coincide. See [Schellstede et al., section 8.2](https://arxiv.org/pdf/1604.02545#page=14) and [Russo and Townsend on absence of birefringence](https://arxiv.org/abs/2211.10689). In a parallel background with signed components $E_0,B_0$, $U(1)KU(1)^t$ has diagonal entries $(z-1,1-1/z)$ and zero off-diagonal entry, where $z=(T+B_0^2)/(T-E_0^2)$. Since $U(q)=\mathrm{diag}(1,q)U(1)$ here, (1) gives $q^2=z$ for both polarizations.

Take $T=16$ and a purely magnetic field of strength three. The normal phase speed is $4/5$ for both modes. Boost the laboratory along the normal at $3/5$, so the crossed fields have components $(9/4,0)$ and $(0,-15/4)$ in a suitably oriented transverse basis. Both indices become $13/5$. At boost $4/5$ the components are $(4,0)$ and $(0,-5)$. In the original $X,Y$ coordinates $K=\mathrm{diag}(1/25,1/16)$, which is exactly the excluded upper endpoint of (2) after exchanging the axes into descending singular-value order. The phase fronts are stationary in this direction. The two invariant values and the response law stayed fixed. This loss concerns a direction and a moving frame. It does not mean the field stopped propagating in all directions.

**Fixed finite settings alone.** For any finite list of sampled $X_i$, set $b=0$, $a(0)=1$ and $a'(X)=\epsilon\prod_i (X-X_i)^2$. Integrate twice to get the density from its second derivative. For sufficiently small positive $\epsilon$ on a compact range, $a>0$. Every listed setting has $K=0$, even with arbitrary $Y$ and boosts. An omitted setting need not agree. For $X_i=-2,0,2$ and $\epsilon=1/100$, a pure electric background at $X=1$ gives squared indices $1$ and $12797/10907$. This is an analytic counterexample to extrapolating a finite list. The construction does not claim stability on unrestricted backgrounds.

**A measurement of the difference.** At 2.5 tesla the [PVLAS collaboration](https://arxiv.org/abs/2005.12913) reported magnetic birefringence $\Delta n=(12\pm17)\times10^{-23}$. The zero prediction and the quoted low-energy QED prediction of $2.5\times10^{-23}$ are respectively 0.706 and 0.559 quoted uncertainties from that estimate. This differential measurement cannot recover a common shift of the two indices. In particular it does not supply (3). The predicted QED correction is a reason to separate a proposed classical field law from frequency-dependent measurements of the interacting quantum vacuum. Exact equality at every background and frequency would be an additional physical bet.

[ConeLight.py](ConeLight.py) checks the reduced matrix against the three-component constitutive equations, finite bounds, both zero cases and the counterexamples using exact rational arithmetic. [Saved output](ConeLight.txt). The general proofs above are written arguments. No new measurements were taken.
