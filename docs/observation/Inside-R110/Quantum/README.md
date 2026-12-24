[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R110/Quantum/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# One quantum bit that stops counting by itself

[R110](../README.md) · [Arithmetic](../../../../papers/observation-2026-12-24/Inside-R110/Quantum/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R110/Quantum/results.txt)

**A clock inspected on its own schedule cannot distinguish two reparametrizations of its worldline.** Here a second physical quantity enables the test. A comoving two-state system accumulates phase only between two calibrated transverse areas. The phase remains as a memory. No pulse has to arrive at a chosen coordinate time to freeze it.

We give a finite readout for prescribed histories and couple the same design to an expanding region through its mean stress. The latter step changes the geometry. Section 4 shows why keeping the area exactly linear in conformal time can prevent a whole class of readers from working.

## 1. Compare a material stretch to proper time

Use $\hbar=c=1$ and, on a homogeneous region containing the experiment,

$$
 ds^2=L(T)^2(-dT^2+dx^2)+A(T)(dy^2+dz^2),\qquad L=e^B .
$$

For comoving material $`d\tau=L\,dT`$. The area $A$ is the transverse stretch per unit coordinate area. For example, given two comoving material labels $y,z$ we have $A=[(\nabla y)^2(\nabla z)^2-(\nabla y\cdot\nabla z)^2]^{-1/2}$. This uses local gradients of a calibrated medium. A metric component without those labels would lack this operational meaning.

Let $A$ increase through 4 and 5 in the chosen units, and $L_0=e^{B_0}$ at 4 be common to both histories. Write

```math
 J=\int_4^5 \frac{d\tau}{L_0\,dA}\,dA,\qquad
 J_g=\int_4^5 g(A)\frac{d\tau}{L_0\,dA}\,dA .
```

Here $L_0$ converts one fixed coordinate time unit to proper time. For $\epsilon=10^{-8}$ set

$$
 g(A)=S((A-4)/\epsilon)S((5-A)/\epsilon),\qquad
 S(r)=10r^3-15r^4+6r^5\quad(0\le r\le1),
$$

extending $S$ by 0 and 1 on the respective sides. If the normalized proper lapse per area unit is bounded by $b$, then $0\le J-J_g\le2b\epsilon$. Also $0\le g\le1$ and $|g'|\le15/(8\epsilon)$.

The proper Hamiltonian of one internal bit is $H(A)=m I+\Omega g(A)Z/2$, where $X,Y,Z$ are Pauli matrices. Prepare $+X$ at any earlier stage with $A<4$ until the gate starts. Even an uncertain common prehistory produces no relative phase. All generators commute. From area 5 onward the state up to scalar phase is

$$
 (|0\rangle+e^{i\theta}|1\rangle)/\sqrt2,\qquad \theta=\Omega L_0 J_g.
$$

This remains true as long as $A\ge5$ and isolation persists. An ideal measurement of $\cos\theta_+ X+\sin\theta_+Y$ assigns the positive eigenvalue to the plus history. Preparation and readout require a common phase convention. The time of inspection is free.

For known central predictions $j_\pm$ of $J$ with absolute errors at most $r$, put $\Delta=|j_+-j_-|>0$. Choose

$$
 \Omega L_0=\pi/\Delta,\qquad \theta_+=\pi j_+/\Delta.
$$

The two predicted phases are antipodal. In either history, with $r+2b\epsilon\le\Delta$,

$$
 P_{\rm err}\le \sin^2\left(\frac{\pi(r+2b\epsilon)}{2\Delta}\right)
 \le \left(\frac{\pi(r+2b\epsilon)}{2\Delta}\right)^2 .
$$

A fractional calibration error at most $u$ in $\Omega L_0$ adds at most $u(\max|j_\pm|+r)$ to the duration error if the metric is otherwise unchanged. This matters because the absolute durations greatly exceed their difference.

**An exact lower bound in this class.** For evolution $e^{-iG L_0 J_g}$ up to scalar phases, let $w$ be the spectral width of any finite $G$. If $w L_0 |\Delta J_g|<\pi$, the two possible states cannot be perfectly distinguished, even with an inert reference. After a scalar phase rotation, the overlap is a convex combination of phases in an arc shorter than a semicircle with strictly positive real part. Purifying any mixed input gives the same obstruction. The balanced two-level state attains the first possible zero for exact gated durations.

## 2. Let the reader gravitate

Use homogeneous material with $n$ units per comoving coordinate volume. Each carries this finite state and follows its local proper Hamiltonian. Take stress **in expectation**. Varying length and area at fixed spin state in the proper work law gives

$$
 \rho=\frac{n\langle H\rangle}{LA},\qquad
 p_x=-\frac nA\langle\partial_L H\rangle,\qquad
 p_y=p_z=-\frac nL\langle\partial_A H\rangle.
$$

The transverse log strains add to the log area change. There is no flux. This stress is conserved in the homogeneous geometry. In fact $d\langle H\rangle/dT=\langle\partial_T H\rangle$ since the generator is $LH$, so $\rho'+(L'/L)(\rho+p_x)+(A'/A)(\rho+p_y)=0$.

The balanced preparation keeps $\langle Z\rangle=0$ exactly. Thus the mean stress is precisely pressureless with density $nm/(LA)$. Even for a different spin state the proper energy is positive and dominates the pressures if

$$
 m L_0>\tfrac12\Omega L_0\left(1+\frac{75}{8\epsilon}\right).
$$

Choose $m L_0=10^{14}$, sufficient for all rows below. This large mass pays for a sharp mechanical switch. Positivity does not establish dynamical stability of an underlying solid.

Take $\kappa=3/2$ and $\kappa n m L_0=1/64$. Kinetic wave-map matter has zero trace-reversed transverse source. The added stress gives

```math
 \mathrm{Ric}_{yy}=\frac{A''}{2L^2}=\frac{\kappa A}{2}(\rho-p_x),\qquad A''=\kappa n m L ,
```

with primes in $T$. Thus the clock fits the pressureless evolution with $A(4)=4$, $A'(4)=1$. Its metric and wave-map solution apply directly since every component of the added mean stress agrees. Inspection is terminal. No post-measurement evolution is inferred.

The medium contains a continuum of representative internal states. The measured state of one element has dimension two. Replacing its smooth mean source by finitely many point masses is another Einstein problem. Here $n\simeq1.04\cdot10^{-16}$ per coordinate volume. Even one unit per mean cell requires a large transverse region if the longitudinal patch is short. The microscopic medium, stress fluctuations, decoherence and final detector remain open.

## 3. Solve the response again with this bit in place

In this section $H$ denotes a kinetic coefficient and $\theta$ a field coordinate, distinct from the spin Hamiltonian and phase. Take target coordinates $(\phi,\xi,w,\theta)$ with kinetic line element

$$
 d\phi^2+e^{-\phi}d\xi^2+dw^2+H d\theta^2,\quad
 H=\tfrac15+f(z)\xi(\xi^2-1)e^w,\qquad z=\frac{\phi-\log4}{3/20}.
$$

Here $f(z)=(3/10)[4z(1-z)]^3$ on $[0,1]$, zero elsewhere. Only this local profile is required. Take $\theta=x$ up to translation and all other fields homogeneous. Initialize at $T=4$ with $A=4$, $A'=1$, $\phi=\log4$, $\phi'=1/4$, $\xi=\pm1$, $w=\xi'=w'=0$. The two signs use the same $B_0$. Write $p=\phi'$, $v=\xi'$, $b_w=w'$, $R=A'$, $\ell=L/L_0$, $\lambda=\kappa n m L_0$. The longitudinal Einstein constraint and the transverse equation give

$$
 R'=\lambda\ell,\qquad
 B'=\frac{3A}{4R}(p^2+e^{-\phi}v^2+b_w^2+H)
       +\frac{\lambda\ell}{R}-\frac R{4A},\qquad
 \ell'=B'\ell,\quad J'=\ell .
$$

Indeed the time-time Einstein tensor is $A' B'/A+(A')^2/(4A^2)$, and the matter right side is $\kappa$ times half the parenthesis plus $\lambda\ell/A$. Momentum vanishes. Conservation and $A'>0$ propagate the remaining spatial equation. The wave equations have the area damping $D=R/A$,

$$
 p'=-Dp-\tfrac12 e^{-\phi}v^2-\tfrac12 H_\phi,\quad
 v'=(p-D)v-\tfrac12 e^\phi H_\xi,\quad
 b_w'=-D b_w-\tfrac12 H_w .
$$

These follow by varying the kinetic action with the volume factor $A$ after the longitudinal conformal factors cancel. Start $J=0$. The identity $R=1+\lambda J$ gives $T\le5$ at $A=5$. The central calculation therefore needs at most one unit of longitudinal coordinate radius in its initial homogeneous data. The initial constraint changes $B'$ by $\lambda$ in the loaded case. These are fresh admissible data in a homogeneous patch.

There is a common preparation interval. Integrate these regular equations backwards a short time from 4. Since $p>0$ and $R>0$ initially, this gives $z<0$ and $A<4$. Then $f=0$, $A p=1$, $\xi=\pm1$, $w=v=b_w=0$. The metric evolution agrees exactly between signs. The bit can be initialized anywhere in that interval, with no need to hit the activation instant. Likewise $R\ge1$ beyond the readout area on any forward homogeneous continuation. A sufficiently wide patch permits a later inspection without reopening the gate. This local construction assumes no global earlier solution with this load or attachment to an exterior.

After the active stage the conserved charge $A b_w$ remains below 0.010 for the plus input and above 0.010 for the minus input in both direct runs. This follows from $(A b_w)'=0$ when $H_w=0$ and an enclosure at the end of the active stage. The clock couples only to the area stretch and proper time, so it does not read this charge directly.

The replay adapts the main interval calculation, retaining $R$ as another dynamical variable and using **area** as the final integration coordinate. On the active interval divide the equations by $z'=p/(3/20)$, then divide by $R$ up to $A=5$. The variables for $e^{\phi},e^{-\phi},e^w$ start at $4,1/4,1$ and satisfy the corresponding first-order linear equations. Integer intervals in units of $2^{-112}$ round outwards. A trial box contains an entire step when its initial box plus the interval of elapsed times times the trial vector field lies strictly inside it. The script checks this inclusion and positivity of $p,R,\ell$, bounds $\ell/R<3$ and checks $|H-1/5|<3/20$ on the active stage. It evaluates normalized Taylor coefficients through degree nine at the initial interval and bounds the tenth-order remainder using the whole trial box. The inverse series recurrence divides only by positive constant coefficients. The test and loaded runs share code.

| History | $j_+$ | $j_-$ | $r$ | $b$ | Upper error |
|---|---:|---:|---:|---:|---:|
| Test clock, $\lambda=0$ | 1.50283004906 | 1.50239817935 | $10^{-8}$ | 3 | $8\cdot10^{-8}$ |
| Gravitating clock, $\lambda=1/64$ | 1.49332091282 | 1.49290518539 | $10^{-8}$ | 3 | $8\cdot10^{-8}$ |
| Earlier curvature probe, pressureless control | 1.06047499295 | 1.06043492975 | $5\cdot10^{-11}$ | 2 | $2.5\cdot10^{-6}$ |

The last row uses separate duration enclosures from the pressureless clock calculation listed in the [overview](../README.md), with the same load and a different wave map. Only its bit arithmetic is replayed here. Each row uses its **own** calibrated gap and equatorial basis. In the second row $\Omega L_0$ is about 7557. Even a relative gap error of $10^{-8}$ leaves its conditional error below $1.1\cdot10^{-7}$ with all other inputs fixed. This tiny tolerance is a real cost. None of the probabilities assigns odds to a theory of gravity.

## 4. Why holding the area fixed can erase the signal

For this argument allow any smooth finite Hamiltonian $H(L,A)$ of the two stretches, with the same proper work law. Assume no other trace-reversed transverse source. If we impose $A=T$ even after including the reader, then $\rho=p_x$ on the actual state. Ordinary positive dust is already excluded. More generally suppose that at fixed area and **every frozen internal state** the deficit $\rho-p_x$ is nonnegative and nonincreasing with $L$ over the range between the two histories. This is an additional material hypothesis. For example it follows if a frozen longitudinal equation of state satisfies $|p_x|\le\rho$, $0\le dp_x/d\rho\le1$, since $\partial_L\rho=-(\rho+p_x)/L$.

Define the operator $D$ by $\langle D\rangle=\rho-p_x$. Then

$$
 D\ge0,\qquad \partial_L(L H)=\frac{LA}{n}D.
$$

At any time take the history with the smaller stretch. Its state has zero expectation of $D$ at that stretch, hence throughout the intervening interval by monotonicity and positivity. A positive operator with zero expectation annihilates that vector. Integrating the last identity shows that the difference of the two conformal generators annihilates the smaller-stretch state. The derivative of the overlap of the two solutions is $i\langle\psi_1|(L_1H_1-L_2H_2)|\psi_2\rangle=0$ regardless of which stretch is smaller. Identical initial states remain identical. This obstruction uses neither a weak-field expansion nor commuting generators.

Requiring the inequality on the occupied mean alone would leave a loophole. For example $H=\mu I/L+\Omega g(A)Z/2$ on an equatorial state gives mean $\rho=p_x=n\mu/(L^2 A)$ and still accumulates phase. One eigenstate violates $p_x\le\rho$ wherever $g>0$. The loaded example instead keeps statewise pressure dominance and permits the area to respond.
