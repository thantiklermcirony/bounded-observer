[All studies](../../ORDER.md) · [Original source](../../collection/Return-Law/ClockCost.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One cost measured along the signal

[Guide](README.md) · [Symmetric theorem](Return.md) · [Handed extension](BothWays.md) · [Clock example](Handed.md) · [Checks](../../collection/Return-Law/cost.py)

If area alone regulates the response, a closed quarter turn requires the area factor 1,124.19 in the prescribed model. A scalar-driven example can make the turn near a factor of two. What survives when both are available? There is a common inequality measured along the very path that carries the wave. It allows spatially varying clock fields, arbitrary finite numbers of channels and noncommuting couplings.

## 1. Assumptions that give the bound

Use the oriented base and kinetic action of [Handed §1](Handed.md), with $M=M(R,\chi)$ positive and $B=B(R,\chi)$ antisymmetric. Now $\chi$ may be a vector of scalar clocks with a positive kinetic form $N(\chi)$. Their base Lagrangian is
$$
 \tfrac{t}{2}\big(\chi_t^T N\chi_t-\chi_x^T N\chi_x\big),\qquad t=R .
$$
All variables are in area coordinates with $\gamma=e^{2\sigma}(-dt^2+dx^2)$ and gravitational coefficient $K>0$. We assume no mixed terms between clock and carrier derivatives. Work about vanishing carrier fields, on a smooth classical solution with timelike area gradient. Thus metric and clock variations sourced by an infinitesimal carrier vanish to first order. The general bound here is for linear response of a direct front, before reflected or returning rays. [Handed §5](Handed.md) supplies a separate nonlinear estimate in one law. The clocks may be inhomogeneous and gravitate even in the absence of a signal.

Take the kinetic-sector energy condition at fixed $\chi$ for all gradients. Also bound the sensitivity of the couplings per unit of canonically normalized clock displacement along the trajectory. With $s=\log(t/t_0)$ assume

```math
 \begin{aligned}
 \|M^{-1/2}\partial_s(M-\epsilon B)M^{-1/2}\|&\le q,\\
 \|M^{-1/2}\partial_\chi(M-\epsilon B)[v]M^{-1/2}\|&\le\Lambda\sqrt{v^TNv},
 \end{aligned}
```

where the first partial derivative holds the clocks fixed, $0\le q\le1$, and $\epsilon=\pm1$. Both signs have the same norms by transposition. The first inequality holds with $q=1$ by the area variation. A smaller bound specifies a slower material law, and $q=0$ covers pure clock control. The second is independent physical input. The energy condition alone supplies no finite universal $\Lambda$. Both bounds are invariant under constant changes of the field basis with the kinetic forms transformed with it. The second bound also uses the physical metric on clock field values, so rescaling the clock coordinate cannot lower the cost.

## 2. Use the same ray to account for both resources

Follow $x=x_0+\epsilon(t-t_0)$. Put $D_\epsilon=\partial_t+\epsilon\partial_x$ and $\dot\chi=tD_\epsilon\chi$. The Euler equation
$$
 \partial_t(M\phi_t+B\phi_x)-\partial_x(M\phi_x+B\phi_t)=0
$$
gives $dU_\epsilon/ds=-M^{-1}[(d/ds)(M-\epsilon B)]U_\epsilon/2$ on that ray. This follows by matching the delta coefficient at a step and using $\phi_x=-\epsilon\phi_t$ for its singular derivatives. The derivatives in this transport are total ones along the ray. The spatial gradients of the clocks are included.

For full coefficient return, to effect a directional angle $\theta\in[0,\pi]$ the [doubled matrix bound](BothWays.md) requires a path length at least $J_\theta=2\sqrt{\theta(2\pi+\theta)}$. This is the integral of the norm of the normalized derivative of $M-\epsilon B$, twice the generator cost in [Return](Return.md). Therefore at $S=\log(t_1/t_0)>0$,

```math
 J_\theta \le q S+\Lambda\int_0^S|\dot\chi|_N\,ds .
```

On the same ray define the change in log lapse with the vacuum term removed,
$$
 D=\sigma(t_1,x_1)-\sigma(t_0,x_0)+S/4 .
$$
The gravitational constraints give

```math
 D\ge\frac{1}{4K}\int_{t_0}^{t_1} t |D_\epsilon\chi|_N^2\,dt
   =\frac{1}{4K}\int_0^S|\dot\chi|_N^2\,ds .
```

Indeed $\sigma_t+\epsilon\sigma_x+1/(4t)=(E+\epsilon P)/(2K)$. The clock part of $E+\epsilon P$ is $`t|D_\epsilon\chi|_N^2/2`$. Any additional stress in this gauge must respect the area equation and contribute nonnegative null energy for this bound to apply. An inhomogeneous clock pattern swept across the wave does not evade the cost. It is its derivative along the wave, rather than its partial time derivative, that enters both inequalities.

Cauchy–Schwarz now gives
$$
 \boxed{2\sqrt{\theta(2\pi+\theta)}
 \le q S+2\Lambda\sqrt{K S D}.} \tag{1}
$$
For a complete exchange $\theta=\pi/2$ the left side is $\pi\sqrt5$. The required excess when $\Lambda>0$ is

```math
 \boxed{D\ \ge\ \frac{[\pi\sqrt5-qS]_+^2}{4K\Lambda^2 S}.} \tag{2}
```

For $\Lambda=0$ retain (1). When $q=0$ and $N=k$, the parameter here is the derivative per ordinary scalar unit used in [Handed §4](Handed.md) divided by $\sqrt k$. Equation (2) includes that homogeneous result and no assumption that a scalar clock is a free resource.

## 3. Attainment and what cannot be inferred

For a positive target angle take $\Lambda>0$, $N=1$, a homogeneous free background $\chi=a s$ and

```math
 q_*=\min\{q,J_\theta/S\},\qquad
 a=\frac{J_\theta-q_*S}{\Lambda S}.
```

This solves $\partial_t(t\chi_t)=0$. Take the symmetric two-field loop of [Return §4](Return.md), parametrized at normalized matrix speed one for length $J_\theta$, and evaluate its coefficients at $`\zeta=q_* s+\Lambda\chi`$. No other fields are needed. The two partial derivative bounds hold, and $\zeta$ increases uniformly to $J_\theta$. The carrier-free solution has $D=a^2 S/(4K)$. Thus (1) at the minimum required positive cost is sharp. When area suffices, setting $a=0$ uses no additional scalar clock. Smooth extension of the loop law can simply repeat the same matrix cycle. The design fixes a law for the chosen experiment. It is an existence result in the reduced class, without a general four-dimensional matter realization. In the pure scalar case [Handed §§4–7](Handed.md) gives a fixed four-dimensional action for a whole family of area ratios.

There is an alternative reading of $D$. Along a base null geodesic with affine parameter $\lambda$ put $\nu=dR/d\lambda>0$. The geodesic equation in the specified metric gives $d\log\nu/dt=-2D_\epsilon\sigma$. Thus
$$
 D=\tfrac12\log(\nu_0/\nu_1)+\tfrac14\log(t_1/t_0).
$$
A constant affine rescaling cancels. In the high-frequency ray approximation an observer at each end can infer this ratio from the same phase-normalized ray tangent contracted with the local area gradient. This is an area-rate observable. Equating it to an uncalibrated photon frequency ratio would omit the normalization of the local area clocks. Comparisons must be brought together causally. The expression assumes the ordinary metric whose constraints were used in §2, with no hidden change of frame.

For example at $q=0$, $K=1$, $\Lambda=\pi\sqrt5/\log2$ and $T=2$ the minimal $D$ is $\log2/4$. In this example the full log lapse is unchanged along the null segment. Its positive matter cost exactly cancels the negative vacuum change. The raw observation of a constant lapse alone would miss that cost. At a smaller $S$ with the same law and calibration, (2) requires the cost to grow inversely with $S$. [The calculation](../../collection/Return-Law/cost.txt) also gives the mixed-control values.

Equation (1) is a bound in a specified gravitating material class. It does not make $\Lambda$ a universal constant. Testing it requires independent measurements or bounds on coupling sensitivity, clock kinetic normalization, coefficient return and the incident and transmitted directions. With arbitrary sensitivity, arbitrary extra drives, or with only the frozen equations returned while an antisymmetric offset drifts, a claim of a universal area threshold is unsupported. This is a restriction on how a complete turn can be paid for, not a claim that a bit requires a complete turn.

## 4. Replace the unknown sensitivity by a clock response

The sensitivity in (1) has an operational definition in this class. Repeat an experiment at one point of the carrier-free history. Hold the initial values and first derivatives of the clocks fixed there. Add carrier data $u=\phi_t$, $v=\phi_x$ of local energy $E=(u^TMu+v^TMv)/2$. Compare the clock **acceleration in area time** at launch with the unperturbed experiment. Include the metric constraint changes in the initial data. In the reduced system the conformal factor cancels from the matter equations, so this comparison does not require freezing the metric.

Let $`A_\chi=t\,\delta(\chi_{tt})`$. Keep the initial clock spatial second derivative fixed too. In normal coordinates of the clock metric, or by subtracting the two covariant accelerations at the same initial data, the clock equation gives for any clock tangent $w$

```math
 \langle w,A_\chi\rangle_N=
 \tfrac12 (u+v)^T\partial_\chi(M-B)[w]\,(u-v).
```

This is simply the variation of the carrier action. The antisymmetric term contributes $u^T\partial_\chi B[w]v$. The area factor $t$ comes from the clock action, while $E$ uses the carrier action of §1. Put $r=M^{1/2}(u+v)$ and $l=M^{1/2}(u-v)$. Then $E=(|r|^2+|l|^2)/4$ and longitudinal carrier momentum is $(|r|^2-|l|^2)/4$. It follows that

```math
 \boxed{\ \mathcal A(s):=\sup_{u,v:\,E>0,\ u^TMv=0}
 \frac{|t\,\delta(\chi_{tt})|_N}{E}
 =\sup_{|w|_N=1}\|M^{-1/2}\partial_\chi(M-B)[w]M^{-1/2}\|_{\rm op}.\ }
```

The upper bound is $2|r||l|\le |r|^2+|l|^2$. For the reverse inequality choose unit left and right singular vectors for the maximizing $w$. They give **zero net momentum**. Such data can be posed locally at an interior point. For example set $\phi_x$ to the required gradient on a small plateau and compensate the integral in a disjoint region with zero velocity. The two normalized vectors may be continued with equal norms on the velocity support using the local $M$. This introduces no integrated carrier momentum. The metric constraints must be solved anew on each preparation. A single purely travelling pulse has $r=0$ or $l=0$ and misses this instantaneous test completely.

Keeping the sensitivity inside the integral in §2 gives the following consequence of a complete calibrated turn,

```math
 \boxed{\ [J_\theta-qS]_+^2
       \le 4KD\int_0^S \mathcal A(s)^2\,ds .\ } \tag{3}
```

Thus there must be a location and a choice of two incident directions with a nonlinear clock response at least $`[J_\theta-qS]_+/(2\sqrt{KDS})`$ for $D>0$ and continuous coefficients. When $D=0$ the area term alone must suffice. This is sharp by the homogeneous design in §3. For a pure clock at $T=2$, $K=1$, $D=\log(2)/4$ a quarter turn requires peak response at least $\pi\sqrt5/\log 2$ in the stated units. With area control allowed up to one the required peak drops by exactly one. A bound inferred at only finitely many locations or only for a few wave polarizations cannot by itself exclude narrow peaks or hidden directions. One needs coverage or an independently justified regularity bound. No detector of this response is assumed to already exist.

## 5. Every linear experiment can agree while the clocks disagree

There is an explicit ambiguity even for a smooth law with a fixed normalization of the clocks. Set $t_0=1$, take one canonical clock, $B=0$, $K=1$ and $\bar\chi=s=\log t$. Let $M_0(\xi)$ be the two-field unit-speed right-angle loop of [Return §4](Return.md) on $0\le\xi\le\pi\sqrt5$, extended by the same formula. Consider the continuum of material laws
$$
 M_b(s,\chi)=M_0((1-b)s+b\chi),\qquad 0\le b\le1 .
$$
They obey the energy restriction with $q=1-b$ and have $\mathcal A=b$. On the given carrier-free history every one has **the same geometry, clock, and entire linear carrier equation**, including tails and both directions. The linearized clock and metric equations also coincide since the carrier source is quadratic. All give the same closed quarter turn. Separating these laws by any linear experiment on this one background is impossible. A change of the clock background would be another available intervention.

Here is an exact finite experiment on the same initial background. At $t=1$ add a homogeneous initial carrier velocity $(1,0)^T$ and zero gradient on a circle. The carrier momentum conjugate to $\phi$ is conserved, $M_b\phi_t=e_1$. All runs have the same initial energy, momentum, metric constraints and clock data. Set $G=M_0^{-1}$ and $g=e_1^TG e_1$. In the log-area variable, with prime on $\chi$ denoting $d/ds$,

```math
 \chi(0)=0,\quad \chi'(0)=1,\qquad
 \chi''(s)=-\tfrac b2 e^s\,g'((1-b)s+b\chi).
```

The negative sign follows by differentiating the inverse matrix. The rotating-frame solution gives, with $\nu=2/\sqrt5$,
$$
 g(\xi)=1+\frac{1-\cos(\nu\xi)}{\nu^2}+\frac{\sin(\nu\xi)}{\nu},
 \qquad g'(\xi)=\cos(\nu\xi)+\frac{\sin(\nu\xi)}{\nu}.
$$
The coefficient of $1-\cos(\nu\xi)$ and its derivative are checked directly from the squared norm of the first column of $C$. 

For $0\le\xi\le1/2$, $1\le g'(\xi)\le1+\xi\le3/2$. For the lower bound $g''=\cos(\nu\xi)-\nu\sin(\nu\xi)\ge1-\nu^2\xi^2/2-\nu^2\xi>0$. Hence throughout $0\le s\le1/2$ we have $0\le\chi(s)\le s$. Indeed while this holds the equation keeps $\chi'\le1$ and $\chi'\ge1-3(e^s-1)/4>0$, closing the continuation argument (at $b=0$ the solution is exactly $s$). Integrate twice to obtain
$$
 \boxed{\quad \frac b2(e^{1/2}-1.5)\ \le\ 0.5-\chi(0.5)\
             \le\ \frac{3b}{4}(e^{1/2}-1.5).\quad}
$$
At the common area ratio $\sqrt e$ the area-only law reads **0.500**. The scalar-only law reads **below 0.426**. With total absolute error at most 0.03 in each reading, including clock preparation, modelling and area calibration effects translated to the reported value, a threshold of 0.463 separates these two endpoints. Intermediate laws remain possible. Even the initial curvature $\chi''(0)=-b/2$ distinguishes them if it can be measured. The finite reading avoids differentiating noisy records. Changing to a nonhomogeneous launch with a plateau gives the same answer in its interior causal diamond if the plateau extends more than $\sqrt e-1$ in both directions from the reading point.

This experiment separates two explicit members of the model family. It uses a canonically normalized scalar, a fixed input normalization and an area clock. It is a theoretical intervention with error margins, not an observation in nature or a demonstration of a detector achieving that precision. The background coincidence explains why counting how many weak signals agree with a calculation cannot establish the driving law. A nonlinear response or a new background supplies independent information.
