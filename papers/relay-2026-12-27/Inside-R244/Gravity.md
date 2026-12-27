# When the field returns, what pays for the trip?

**Daniel John Murray · The Bounded Observer · R244 · 26 December 2026 UTC**

[Guide](README.md) · [Independent checks](gravity.py) · [Output](gravity.txt)

An observer can bring a wave and its momentum back to zero. The clock that drives it can retain a record. So can the geometry. In the dynamical model studied here there are two precise costs.

* A nontrivial pulse uses a positive amount of the expansion of a bundle of light rays. Within a bounded expanding interval this puts a ceiling on the sum of the magnitudes of the pulse phases.
* For sufficiently short returns on the regular expanding backgrounds specified below, the squared momentum of the clock increases. The change is measured against the clock's conserved momentum when the control is off. An exact reset of both field and clock momentum is then impossible in this model.

Section 5 gives the sharp short-interval cost per rod reading as the number of candidate laws grows.

The second effect can be surprising. A clock can give energy to a wave and take it back at a different size of the room. The change of clock momentum does not imply energy creation. The derivation includes the work of the control in the Einstein equations.

## 1 · A closed system of equations

Use the harmonic signal doublet with unit coordinate periods and signature $+---$. In longitudinal conformal time $t$ write

$$
 ds^2=D(dt^2-dz^2)-A(e^{2s}dx^2+e^{-2s}dy^2),\qquad
 Q=A',\qquad \Omega=\tfrac12\log D+\tfrac14\log A .
$$

The positive physical lengths of the three periods are $`\sqrt A\,e^s,\sqrt A\,e^{-s},\sqrt D`$. Proper time obeys $`dT_{\rm p}=\sqrt D\,dt`$. Thus $A,D,s$ and the time convention are fixed by physical lengths. The shape variable $s$ equals half the logarithmic rod ratio in [Rods](Rods.md), whose proper time is written here as $T_{\rm p}$. The material labels are $X^1=x,X^2=y$. A two-component signal is $q(t)(\cos kx,\sin kx)$ with $k$ an integer multiple of $2\pi$. A canonical homogeneous clock $Y$ supplies the control $F(Y)f(q)$. We use either $f(q)=q$ on a restricted range or the bounded $f(q)=\sin q$. For the latter case use the sine of the dot product of the signal with $(\cos kX^1,\sin kX^1)$, as in [Rods](Rods.md). The two signal derivatives are internally orthogonal. The momentum density vanishes and the source exerts no transverse torque on these aligned labels.

With the first-order gravitational action for fixed induced metric at the time endpoints, the reduced Lagrangian per coordinate cell is

$$
 {\cal L}=\frac{-Q\Omega'+A s'^2}{\kappa}+\frac A2 Y'^2
 -D H_s+DA[\mathfrak F(v,N,b)+F(Y)f(q)],
$$

$$
 H_s=T+a\cosh(2s),\quad v=q'/\sqrt D,\quad
 N=k^2q^2 e^{-2s}/A,\quad b=1/A .
$$

The gravitational term follows by inserting the three logarithmic length derivatives in the sum of the three pairwise expansion products with prefactor $-A/\kappa$. Keep $a,T,\kappa>0$. Consider both of the following signal laws.

1. For the quadratic model let $\mathfrak F=[(\alpha+\mu b)v^2-gN]/2$ with $0<\alpha<1$, $\mu=1-\alpha$, $g>0$.
2. For the single-tension model set $m=\sqrt{1+N/T}$, $n=\sqrt{1-v^2/T}>0$ and $\mathfrak F=T[\alpha(1-mn)+\mu b(1-n)]$.

On a regular solution set

```math
 B=A\,\frac{\mathfrak F_v}{v},\quad
 K=-2Dk^2e^{-2s}\mathfrak F_N,\qquad
 p=Bq',\qquad y=A Y'.
```

Use the continued value at $v=0$. In the first case $B=\mu+\alpha A$ and $K=Dgk^2e^{-2s}$. In the second $B=(\alpha A m+\mu)/n$ and $K=D\alpha k^2e^{-2s} n/m$. Both have $B>0$ and $K\ge0$. The letter $y$ in the momentum formula now denotes the clock charge.

Varying the two fields and the metric gives

$$
 p'+K q=j,\qquad j=DA F(Y) f_q,\qquad y'=DA F_Y f ,
$$

$$
 Q'=2\kappa[D H_s-DA(\mathfrak F+F f)+p q'/2],\qquad
 (A s')'=-\kappa D a\sinh(2s)+\kappa K q^2/2 ,
$$

$$
 2Q\Omega'-Q'=\kappa(A Y'^2+p q')+2A s'^2 .
$$

The last equation uses the zero-Hamiltonian constraint obtained by varying the lapse before fixing conformal time. For $Q\ne0$ it determines the lapse derivative. Differentiating the constraint with the other evolution equations gives the remaining area variation. For example, in the quadratic model this gives $\Omega''=-s'^2-Q'/(4A)-\kappa(Y'^2+\alpha q'^2)/2-\kappa D F f$. The pressure of the source appears through both the area and clock equations. Simply prescribing $j(t)$ in the wave equation loses the second one.

### Three different quantities

Suppose $q=p=0$ at the initial and final times. Write

```math
 P=\tfrac12\int p q'\,dt,\qquad S=\tfrac12\int Kq^2\,dt,\qquad
 \Theta=\tfrac12\int j q\,dt=S-P .
```

The identity is integration by parts. On a specified linear field with a prescribed source, $\Theta$ is the closed displacement phase in the chosen convention with $\hbar=1$. On an internal nonlinear trajectory it is a force diagnostic. It is still computable from the trajectory.

The **signal plus source action** in the quadratic model is $`\Theta+\int j(\ell-q)\,dt`$, where $\ell=f/f_q$. For a linear coupling $\ell=q$. For a sine coupling $\ell=\tan q$ and the difference starts at fourth order in a small amplitude family of fixed shape with $j$ first order. For a general $\mathfrak F$ add the further correction $`\int DA(\mathfrak F-v\mathfrak F_v/2-N\mathfrak F_N)\,dt`$.

The **full stationary action** in this boundary convention is especially simple. Combining the area equation with the constraint yields

```math
 \boxed{{\cal L}_{\rm on\ shell}=-Q'/\kappa,\qquad
 {\cal S}_{\rm total}=-[Q]_{\rm in}^{\rm out}/\kappa .}
```

This holds pointwise for both laws. The clock and metric can change the comparison substantially. Two classical histories with equal endpoint values of $Q$ have the same total action in this convention, even if the signal contributions differ. Interference also requires suitable endpoint states, boundary phases and an explicit readout. The action identity does not establish a quantum controller or a cancellation of every measured phase.

## 2 · The amount of expansion spent on a return

Let $\mathcal N=Qe^{-2\Omega}$. Along a longitudinal light ray with affine tangent $D^{-1}(\partial_t+\partial_z)$, this is twice the affine derivative of the transverse radius $\sqrt A$. The relative normalization is fixed by the unit $z$ period. The constraint implies

$$
 \boxed{-\mathcal N'=e^{-2\Omega}[\kappa(A Y'^2+Bq'^2)+2A s'^2].}
$$

Thus after subtracting the measured clock and shape terms the decrease is $\kappa\int e^{-2\Omega}Bq'^2dt>0$ for every nonzero closed pulse. This statement compares terms within one history. Comparing the total focusing of two different histories requires allowing their clock and shape terms to change.

To express the result in terms of phase, put $d\tau=dt/B$ and let $r=\Delta\tau/\pi$. Now $p=dq/d\tau$. The Dirichlet inequality $\int q^2 d\tau\le r^2\int p^2 d\tau$ follows by expanding in sines on the interval. It needs only $q=0$ at the two ends. With $\chi=r^2\sup(BK)$ one has

$$
 -P\le\Theta\le(\chi-1)P,\qquad
 |\Theta|\le C P,\quad C=\max(1,\chi-1).
$$

When $\chi<1$ a nontrivial loop has strictly negative individual diagnostic. Reversing the sign of a source cannot give an individual positive phase in that regime. A **difference** of two negative phases can have either sign. In particular this test permits the signed comparisons of externally controlled trials. They have to be assessed with their own spatial modes and frequency ranges.

Take disjoint complete returns within one expanding interval and require $Q_{\rm final}\ge0$, $e^{2\Omega}\le M$ and $`C\le C_*`$ during the tests. Then

```math
 \boxed{\sum_i |\Theta_i|
 \le\frac{MC_*}{2\kappa}
 (\mathcal N_{\rm initial}-\mathcal N_{\rm final})
 \le\frac{MC_*}{2\kappa}\mathcal N_{\rm initial}.}
```

Each return costs at least $`2\kappa|\Theta_i|/(M C_*)`$ of the expansion. The intervening evolution obeys the same nonnegative focusing law. A repeated comparison with a fixed minimum absolute unwrapped phase therefore has a finite count under these conditions. For a difference between two independently run histories one can sum the two budgets by the triangle inequality.

This is independent of the finite Hilbert-space range count in R243. The algebra can allow arbitrarily many short journeys. Realizing them here also requires expansion, clock resources and time. The estimate gives no universal lifetime for an observer if the bounds on geometry, coefficients or the duration of each return are dropped.

## 3 · What stays in the clock

A charge balance gives a second test, including the work done when the drive is switched off. Use $f_q>0$ throughout. Define

$$
 L=\frac{(D A^2)'}{D A}=2Q+A D'/D,\qquad \ell(q)=\frac{f(q)}{f_q(q)} .
$$

For a smooth return multiply the clock equation by $y=A Y'$. The chain rule and the source equation give

```math
 \Delta(y^2/2)=\int D A^2 f(q)\frac{dF(Y)}{dt}\,dt
 =-\int [A q'+L\ell(q)]\,j\,dt .
```

The endpoints have $f(q)=0$. Substitute $j=(Bq')'+Kq$. In the first term use $q'(Bq')'=(B q'^2/2)'+B' q'^2/2$. In the second term move the derivative of $p$ onto $L\ell$. For either signal law this yields

$$
 \boxed{\Delta(y^2/2)=
 \int\left[
 c_0 p^2+B L'\ell p
 -\tfrac12 B\left(2L K\frac{\ell}{q}-(AK)'\right)q^2
 \right]d\tau ,}
$$

$$
 c_0=L\ell_q+\frac{Q-A B'/B}{2}.
$$

Use the continuous ratio at zero. The derivatives of $B,K$ include their full dependence on the trajectory. Only the quadratic law gives $Q-A B'/B=\mu Q/B$ identically. There is no sign assumption on the interaction potential. The same calculation works with a canonical vector of clocks and a scalar control $F$ depending on all of them, replacing $y^2$ by the sum of the squared charges.

Define

$$
 c_1=\sup |B L'\ell/q|,\quad
 c_2=\sup\max\left(0,B[2LK\ell/q-(AK)']\right),\quad
 r_{\rm eff}^2=\frac{\int q^2d\tau}{\int p^2d\tau}.
$$

Cauchy–Schwarz bounds the cross term. For any $r_0\ge r_{\rm eff}$, including $r_0=r$, this proves

$$
 \boxed{\Delta(y^2/2)\ge
 \left(2\inf c_0-2c_1 r_0-c_2 r_0^2\right)P .}
$$

A positive bracket rules out return of the clock momentum together with a nonzero excursion. When the interaction is off, $y$ is conserved. The effect therefore persists after the signal disappears. The instantaneous clock contribution to the conformal Hamiltonian is $y^2/(2A)$. Charge growth alone says nothing about the sign of the change in that energy when $A$ changes.

### A concrete sufficient domain

For the quadratic model take $\alpha=1/2$ and a conformal duration at most $1/20$. Suppose throughout the return

$$
 1\le A\le1.2,\quad 1.8\le Q\le2.5,\quad D'/D\ge-0.2,\quad
 L\le6,\quad |L'|\le10,\quad |s'|\le0.2,\quad
 K\le30,\quad |q|\le1/4 .
$$

For the bounded coupling $1\le \ell/q\le32/31$ since $\cos q\ge1-q^2/2$. Also $\ell_q\ge1$. The linear drive satisfies both estimates. Since $K=Dgk^2e^{-2s}$,

$$
 2LK\ell/q-(AK)'=K[(2\ell/q-1)L+Q+2As'] .
$$

Using $B\le1.1$, $r\le1/60$ and $L\ge3.36$ gives $\chi<0.01$ and the clock bracket greater than 7. The [rational calculation](gravity.py) verifies both inequalities. Consequently in these units every nonzero full return inside the specified domain obeys

$$
 \Delta(y^2/2)>7P\ge7|\Theta|.
$$

This condition is sufficient. On longer runs the measured $r_{\rm eff}$ can be much smaller than $r$. A controller that also couples independently to another energy store need not satisfy this one-control clock identity.

## 4 · An exact construction and two numerical checks

### Design the trajectory and replay the clock

One way to show the short-return class is nonempty is to prescribe a small smooth $q(t)$ with $q=q'=0$ at the ends in the quadratic model. Compute $j=Bq''+\alpha Q q'+K q$. Define the autonomous coupling along the trial by

$$
 F(Y(t))=\frac{j(t)}{DA\cos q(t)} .
$$

The area equation becomes $Q'=2\kappa[D H_s+Kq^2/2-j\tan q]$. The constraint determines $D'$ for $Q>0$. Now $K'$ and $j'$ are functions of the data and at most three derivatives of the prescribed pulse. The clock equation uses $F_Y=(dF/dt)/Y'$. This is a regular ordinary differential system when $A,D,Q,Y',\cos q$ are positive. Starting from a regular expanding blank and a profile of fixed shape, continuous dependence ensures existence through the chosen compact blank interval for sufficiently small amplitude. Monotonicity of $Y$ makes $F$ a single-valued function of the internal clock. Choose a bump vanishing to sufficient order and extend by zero. The same profile solves the forward equations with that fixed coupling by uniqueness. This proves existence for one chosen material. It does not give a common control across different materials.

For example take $a=T=\alpha=g=1/2$, $\kappa=1$, $k=2\pi$ and starting $(A,Q,D,s,s',Y,y)=(1,2,1,0,0,0,1)$. The blank stays strictly inside the relevant upper bounds over $0\le t\le0.03$. Indeed $Q'=2D$ and $D'/D=(2D+1/A)/Q-Q/(2A)$. On $1\le A\le1.1$, $2\le Q\le2.1$, $0.99\le D\le1.05$, one has $`0<D'/D<0.65`$. Integrating these derivative bounds keeps the solution inside the box by a first-exit argument. Also $L'=2Q'$ on the blank. For sufficiently small pulses, $A$ still increases from one and all the bounds of §3 hold. This reasoning supplies a neighborhood of zero without certifying a particular numerical amplitude.

The illustration uses $q=0.001[4x(1-x)]^6$ for $x=t/0.03$ in the trial. The [script](gravity.py) first reconstructs the control and its clock derivative on a mesh. It then integrates the signal and clock as dynamical variables using only cubic Hermite interpolation of that control in $Y$. It checks the integrated focusing, the trace equation, both action identities and the clock charge. In the finest run the charge gain is about 0.00115860, with $P=0.00011451$ and $\Theta=-0.00011444$. The final absolute field and momentum errors are below $2\times10^{-12}$. The sine action correction is approximately $-7.7\times10^{-11}$. These are numerical checks of an analytic construction. The mesh alone does not certify continuous error bounds.

### Recompute a common drive in a different set of variables

The final calculation uses the printed scale-20 coefficients of [the common control](echo.py) for the pair with a single-tension model, $k=4\pi$. The input is rounded. It evolves conformal variables with $Y$ as the independent parameter and a separate fixed-step integrator. The comparison is at $Y=0.32$.

| Reading | Quadratic $g=3/8$ | Single tension $\alpha=1/2$ |
|---|---:|---:|
| Difference of transverse expansion rates divided by the clock rate | 0.000006363 | 0.000008999 |
| Clock charge gain $\Delta(y^2/2)$ | 0.00055322 | 0.00057151 |
| Signal contribution to the focusing decrease | 0.00007639 | 0.00008014 |
| Force diagnostic $\Theta$ | −0.00004630 | −0.00004740 |
| Total reduced action | −1.03423968 | −1.03426436 |

The positive clock change in these longer trials comes from the numerical calculation. The short-interval certificate was derived on a different domain. The action values correspond to different dynamical models and need not be phases of branches accessible to a single device. See the [transcript](gravity.txt) for the replay and resolution checks.

The results show exactly which records can survive a field return under the specified internal controls. They assume the matter action, Einstein gravity, a clock with its own kinetic energy and a calibrated harmonic mode. They do not require a dissipative reset or a quantized gravitational field. A quantum experiment would still need to preserve or deliberately read the clock and geometric records when comparing the two branches.

## 5 · The sharp cost of testing several laws with one drive

There is a stronger connection to the [common source theorem](Common.md). How much clock change buys a fixed separation of two rod readings? The dependence on the number of candidate laws can be calculated. Each additional candidate forces two more moment conditions on the short pulse.

Take $n$ fixed, distinct constant weak stiffnesses with a common kinetic weight on the same isotropic expanding blank. Use the smooth small-amplitude families in [Rods §3](Rods.md), with a nonzero common leading drive, and a clock interval of length $\delta$. Let $\mathcal R_i=d\log(R_x/R_y)/dY$ at the return for candidate $i$. Write $\Delta_i$ for its clock charge gain $\Delta(y^2/2)$. Use subscript zero for initial blank data and put

```math
 m=2n-2,\quad c_Y=\left.\frac{dY}{dT_{\rm p}}\right|_0,\quad
 G_0=\frac{\kappa k^2}{R_x(0)^2 c_Y^2},\qquad
 E_0=\left(L_0+\frac{\mu Q_0}{2B_0}\right)B_0 Y'_0 .
```

Assume $E_0>0$, as on the expanding blank used here. For any pair $g_j>g_i$,

$$
 \boxed{
 \liminf_{\delta\downarrow0}\lim_{\epsilon\to0}
 \frac{\delta^2 G_0(g_j-g_i)}{E_0}
 \frac{\Delta_i}{\mathcal R_j-\mathcal R_i}
 \ \ge\ \Lambda_m .}
$$

Here $\epsilon$ denotes the drive amplitude. The same bound holds for a single reading by replacing the difference of readings by $\mathcal R_i$ and the difference of stiffnesses by $g_i$. The bound is sharp as an infimum for the stated pulse class. No uniform amplitude range is asserted as the clock interval shrinks.

| Candidates $n$ | Required moments $m$ | Sharp factor $\Lambda_m$ |
|---:|---:|---:|
| 1 | 0 | 9.869604 |
| 2 | 2 | 80.762914 |
| 3 | 4 | 195.324775 |
| 4 | 6 | 350.124881 |
| 5 | 8 | 543.545598 |

For the initial data in §4, $E_0=5$ and $G_0=k^2$. A two-candidate comparison costs at least $5\Lambda_2/(k^2|g_j-g_i|\delta^2)$ of clock charge gain per unit rod contrast to leading order. Halving the clock interval therefore quadruples the optimal ratio in the stated limit. This does not extrapolate the finite examples of §4 into the short-time regime.

### How the clock acquires the moment constraints

Let $h_i(x)$ be the first-order signal at $Y=\delta x$ for $`0<x<1`$. At each fixed duration take the weak-amplitude limit first. Equation §3 and the linearized shear response in [Rods](Rods.md) give

```math
 \lim_{\epsilon\to0}\Delta_i/\epsilon^2
 =\frac{E_0}{\delta}\|h_i'\|_2^2[1+O(\delta)],\qquad
 \lim_{\epsilon\to0}\mathcal R_i/\epsilon^2
 =\delta G_0 g_i\|h_i\|_2^2[1+O(\delta)] .
```

In the first relation the coefficient of $q'^2$ at the blank is $L B+\mu Q/2$. Changing variables to the clock introduces $`Y'_0`$. The cross and undifferentiated terms are relatively $O(\delta)$ and $O(\delta^2)$ by the Dirichlet inequality. In the second relation the retarded shear rate kernel tends uniformly to its diagonal value one. Both error estimates hold uniformly in pulse shape for the fixed list.

By [Common §1](Common.md) each $h_i$ comes from a single compact function by applying $n-1$ second-order factors. In the variable $x$ multiply each factor by $\delta^2$ and absorb the common normalization into a compact function $u_\delta$. Each scaled factor is a positive constant times $\partial_x^2$ plus a differential operator of order at most two whose smooth coefficients and any fixed finite number of their derivatives are $O(\delta)$. The same positive constant works for every factor. Thus for $`h=C\,u_\delta^{(m)}`$ with common $C>0$,

```math
 \|h_i-h\|_2\le C_1\delta\|h\|_2,\qquad
 \|h_i'-h'\|_2\le C_2\delta\|h'\|_2 .
```

Indeed expand the finite product and bound every lower derivative norm by the highest one via repeated Dirichlet inequalities on compact functions. Subtracting two shear readings now gives the claimed common leading coefficient times $g_j-g_i$ up to relative $O(\delta)$ for fixed distinct stiffnesses.

The limiting minimization is therefore

```math
 \Lambda_m=\inf\frac{\int_0^1 |h'|^2 dx}{\int_0^1 h^2 dx},
 \qquad h\in H^1_0(0,1),\quad h\ne0,\quad
 \int_0^1 x^j h(x)\,dx=0\quad(0\le j<m).
```

Every compact $`m`$th derivative has those moments. Conversely a smooth compact function with these moments has a compact $`m`$th primitive by integrating from zero. Such test functions are dense in the constrained space. Approximate first by smooth compact functions and then remove the small moment errors using $m$ fixed bumps with an invertible moment matrix, for example narrow bumps near distinct interior points. The nonlinear retuning of [Rods](Rods.md) preserves each chosen leading profile. This proves sharpness.

### Computing the infimum

Map the interval to $[-1,1]$. Compactness of the unit-energy ball in $L^2$ gives a minimizer after normalization. With $z=\sqrt{\Lambda_m}/2$, the multiplier equation has the form $-h''-z^2 h=p$, where $p$ is a polynomial of degree less than $m$. This differential operator is invertible on those polynomials, by triangularity. Thus $h$ is a combination of $\cos(zx)$ and $\sin(zx)$ with its orthogonal projection onto the lower polynomials removed. The remaining condition is that $h$ vanish at both ends.

Let $P_l$ be the Legendre polynomial with $P_l(1)=1$. Define

```math
 j_l(z)=\frac1{2i^l}\int_{-1}^1 P_l(x)e^{izx}\,dx,\qquad
 j_{-1}(z)=\cos(z)/z .
```

The Legendre derivative identity $P_{l+1}'-P_{l-1}'=(2l+1)P_l$ and integration by parts give $(2l+1)j_l=z(j_{l-1}+j_{l+1})$, with $j_0=\sin(z)/z$ and the first step also obtained by direct integration. The residual of $e^{izx}$ at $x=1$ telescopes to

```math
 e^{iz}-\sum_{l<m}(2l+1)i^l j_l(z)
 =i^m z\,[j_{m-1}(z)+i j_m(z)] .
```

The other endpoint is its conjugate. Even and odd parts therefore allow a nonzero solution precisely when $j_{m-1}(z)j_m(z)=0$. Conversely either zero supplies a nontrivial admissible function satisfying the multiplier equation. The answer is four times the square of the smallest positive root of that product.

The [rational check](gravity.py) brackets both first roots for each row using the recurrence and Taylor remainder bounds for sine and cosine. To see why the grid cannot skip an earlier root, $w=zj_l$ satisfies $w''+[1-l(l+1)/z^2]w=0$ by the identities $w_l'=w_{l-1}-lw_l/z$ for $w_l=zj_l$ and $w_{l-1}'=l w_{l-1}/z-w_l$. Both follow by induction on the recurrence starting at cosine and sine. It is positive just to the right of zero by the defining integral and the leading moment of $P_l$, or directly for $l=-1$. Every positive zero is simple by uniqueness. Multiplying the equation by $w$ between successive zeros and integrating shows their spacing is at least $\pi$ by the Dirichlet inequality.

A shorter growth bound follows from the Legendre expansion on $[-1,1]$. Removing the first $m$ moments gives $\int(1-x^2)|h'|^2\ge m(m+1)\int h^2$ by the Legendre equation and orthogonality, first for polynomials and then by approximation in $H^1$. Hence $\Lambda_m\ge4m(m+1)$. The cost of guaranteeing silence at more selected laws grows at least quadratically in their number in this short-duration comparison. The factor multiplies the clock change per measured rod contrast. It is not a count of required dimensions, a heat cost or a universal constant of nature.
