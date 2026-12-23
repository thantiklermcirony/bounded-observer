# What else moves when one stretch returns?

**R64 · A finite obstruction for a single driven axis**  
[R63 launch](../../R63/Memory/README.md) · [R63 oscillator](../../R63/Echo/README.md) · [Calculation](check.py) · [Enclosures](results.txt) · [Lean algebra](Transfer.lean) · [Compiler log](Lean-log.txt)

In the R63 Echo experiment the reader pushes one stretch of the universe and then undoes that push. The reduced oscillator can return exactly. Here we let the volume respond to that push and restore the second stretch of R63 Memory. We compare a driven branch with a blank one in the **flat target, zero material bias** trial. A failure there already rules out a universal return to the blank using that interaction.

* **At finite strength** every nontrivial pulse in the range below leaves a strictly negative second stretch and velocity when the winding is nonzero. This holds for either polarity and even if we redesign the pulse for the actual winding.
* If the first stretch or its momentum returns, the driven branch also reaches the final volume earlier, in two different time variables. We give a lower bound on the time difference.
* For the specific R63 weight we enclose the first displacement and phase corrections. The two leading corrections to the calibrated phase have the **same sign** for every nontrivial fixed weight that returned the oscillator at zero strength.

These are classical branch histories and a classical reduced action. A branch means that the chosen memory level sources the geometry on its own. Evolving a coherent superposition with its mean stress is a different prescription. This calculation gives no quantum decoherence probability. In particular comparing two equally loaded, permuted drives is outside the blank comparison.

## 1. Exact model with volume as clock

Use dimensionless quantities per unit initial volume. Write $x=\epsilon^2$, $0\le x\le1/64$, and $V\in[1,2]$. The time $\tau$ has $d\tau=dt/V$ for proper time $t$. A dot here means $d/d\tau$. The winding strength and conserved scalar momentum are both $\epsilon$, so $\dot\sigma=\epsilon$. For log stretches $u,r$ use
$$
 q=(u/2,r/\sqrt3),\qquad v=\dot q=(p,H/\sqrt3),\qquad
 p=U/2,\quad U=\dot u,\quad H=\dot r.
$$
Start with $q=v=0$ at $V=1$. All radii in these two coordinates use the ordinary norm fixed by the kinetic energy. The two branches have material energy
$$
 E_0=15/16+(2-V)^3/16,\quad A=3V(2-V)^3/16,\qquad
 E=E_0+A|q|^2/V+c(V)u/V
$$
with $c=0$ or a real smooth pulse $c=aw$, $|c|\le1/16$. Take it zero at both endpoints with zero first derivative for matched launch stress and an unforced continuation. The estimates below only require its size in the equations. The R63 material bias $d_x=\beta\epsilon^4$ and target curvature $K$ are both set to zero. In particular the result does not attribute an imperfect return to either of these unknowns.

Define
$$
 B=V^{4/3},\qquad (\alpha_1,\alpha_2,\alpha_3)=(2r/3-u,2r/3+u,-4r/3),
 \qquad F=B\sum_i(e^{\alpha_i}-1).
$$
Here $F$ denotes the excess winding sum. The material gate $(2-V)^3$ is already included in $A,E_0$.
Thus the three squared winding factors are $B e^{\alpha_i}$. With $G_x$ the blank rate, the positive Einstein constraint and the shape equations are

```math
\begin{aligned}
 D&=3V^3E_0,\quad G_x^2=D+\tfrac32 xV^2(1+3B),\quad
 \psi_x=\frac{3V^2}{2G_x^2},\\
 J_*&=|v|^2+A|q|^2+c u+xF/2,\qquad
 \dot V=G=G_x\sqrt{1+2\psi_x J_*},\\
 \dot v&=-Aq-(c,0)-x\nabla_qF/4.
\end{aligned} \tag{1}
```

These follow from R63 Memory (2)–(3) by eliminating the expansion with its constraint. For example $\dot p=xB(e^{\alpha_1}-e^{\alpha_2})/2-Au/2-c$. The $c'(V)$ contribution to the expansion is included by differentiating the constraint. In volume time, $(u,p),(r,2H/3)$ obey Hamilton's equations with generator $2G/(3V^2)$, verified by differentiation. Scalar momentum is fixed and its coordinate is cyclic. The reduced action below omits the endpoint term $\epsilon\Delta\sigma$ appropriate to a coordinate rather than momentum boundary condition.

## 2. A finite result independent of pulse shape

**Continuation.** Work up to a first $|q|$ or $|v|=0.1$. Since $\sum\alpha_i=0$ and $\sum\alpha_i^2=8|q|^2$, the three $B e^{\alpha_i}$ are below 4 on this box. Thus $0\le\nabla^2 F\le32I$ as forms and $F(0)=\nabla F(0)=0$. Write $b=1/5+8x\le0.325$. We have

```math
 |\dot v|\le b|q|+1/16<0.1,\qquad
 |J_*|\le0.1|v|+0.16|q|<0.03.
```

Here $A\le3/16$ and $2\psi_x=[VE_0+x(1+3B)/2]^{-1}$. In particular $0.24<\psi_x\le V\psi_x\le8/15$, and $h=G/G_x$ lies between $0.98$ and $1.02$. The time to any volume through two is at most $2(1-1/\sqrt2)/(0.98\sqrt{45/16})<0.4$. Integration excludes either first exit. Denote the driven duration by $T$.

**The second axis.** Its equation has the exact form
$$
 \ddot r+(A+xC)r=-xB e^{2r/3}(\cosh u-1),\qquad
 C=B\frac{e^{2r/3}-e^{-4r/3}}{r},
$$
with the continuous value at zero. Along this solution $`0<C\le8`$ by the mean value theorem. The impulse kernel for this scalar linear equation with coefficients frozen along the solution has positive value and positive derivative for any positive lag $s\le0.4$. Indeed while positive it is concave and at most $s$, so its derivative is at least $1-bs^2/2>0$. This also excludes a first zero. The drive has one sign, strictly so somewhere for $x>0$ and any nonzero pulse since $u\equiv0$ would require $c\equiv0$. Consequently **$r(T)<0$ and $H(T)<0$**. For $x=0$ both vanish identically. In either case, putting $Q=\int_0^T|q|^2d\tau$,
$$
 |H(T)|\le Q/4,\qquad |r(T)|\le TQ/4
$$
since $\cosh u-1\le u^2$ here and $4x u^2\le |q|^2/4$.

**A clock discrepancy even on return.** Let $f=1$ or $V$, $\Psi=f\psi_x$. Write $\Delta_f$ for the blank duration minus the driven duration in $\tau$ or proper time, respectively. If $u(T)p(T)\le0$ then for every nonzero pulse
$$
 \boxed{\quad \Delta_f>0.049\int_0^T|v|^2d\tau .\quad} \tag{2}
$$
In particular at a return of $u$ or $p$ the scalar offset at fixed volume is $-\epsilon\Delta_1$. For the bound, $|\dot\Psi|\le3\Psi$. Indeed $\psi_x^{-1}=2VE_0+x(1+3B)$ has logarithmic derivative with respect to $V$ (i.e. $d/d\log V$) between zero and $1.02$, since $`E_0+VE'_0>0`$ and $x(B-1)/(2VE_0)<0.02$. Also $G/V\le1.02(5/2)$.

At equal volumes $`d\tau_{\rm blank}=h\,d\tau`$. Thus

```math
 \Delta_f=\int_0^T f(h-1)d\tau
 =\int_0^T\left[\Psi J_*-\tfrac f2(h-1)^2\right]d\tau .
```

The square loss is at most $`2f\psi_x^2 J_*^2<0.025(|q|^2+|v|^2)`$ away from zero, using $`h-1=2\psi_xJ_* /(1+h)`$. Differentiating $q\cdot v$ in (1) eliminates the applied force and gives

```math
 J_*=3|v|^2-A|q|^2+\tfrac x2(F-q\cdot\nabla F)-2(q\cdot v)^{\cdot}.
```

The Hessian bound gives $F-q\cdot\nabla F\ge-16|q|^2$. Integrating by parts, the cross term is bounded below by $-\Psi(|v|^2+9|q|^2)$. Since $2(0.24)-0.025>0.45$ and $(8/15)(9+b)+0.025<5$, this gives
$$
 \Delta_f\ge0.45\int_0^T|v|^2d\tau-5Q-2\Psi(T)q(T)\cdot v(T).
$$
The unfavorable endpoint term is at worst $2(8/15)TQ^2/48\le0.01Q$ by the second-axis estimate and $Q<1$. Use $Q\le(T^2/2)\int|v|^2$ from the zero initial value to obtain (2). If $q(T)=0$, integrating the same bound from the closer endpoint yields $Q\le(T^2/4)\int |v|^2$ and the constant improves to $0.25$.

## 3. What the original weight leaves behind

From now on $G_0=\sqrt D$, $d\tau_0=dV/G_0$, and a prime denotes $d/d\tau_0$. For any smooth $z$ with $z=z'=0$ at both ends let $w=z''+Az$. Keep this volume function fixed as $x,a$ change. The R63 choice is

```math
 s=V-1,\quad h_0=s^4(1-s)^4,\quad b_0=\tfrac32 V(2-V)^3s^2,\quad
 c_*=\frac{\int s h_0 b_0\,d\tau_0}{\int h_0 b_0\,d\tau_0},\qquad z=h_0\cdot(s-c_*).
```

Use the exact center here. In volume derivatives $w=D z_{VV}+D_V z_V/2+Az$.

**Material check for this weight.** The intervals give $|w|<1$, $|w_V|<9$. For $|a|\le1/16$ the material energy exceeds $15/16-0.2/16>0.92$ on the box of §2. Each pressure $p_i$ satisfies $V|p_i|=|\partial_{\log a_i}E|$ for the physical scale factor $a_i$. The volume part costs at most $3(1.03)/16+0.2(9+1)/16$, since $V(2-V)^2\le1$. The shape part costs at most $6(0.1)/16+1/16$ because the changes in $q$ and $u$ per unit log length each have norm at most one. Thus $V|p_i|<0.42$ for these pulses. The obstruction in §2 itself does not bound the pressure of arbitrarily rapid switches.

**Response coefficients.** Define
$$
 \psi=\psi_0,\quad \rho=\frac{\psi(1+3B)}2,\quad
 J=(z')^2+A z^2-2wz,\qquad \eta=\psi J.
$$
At $x=0$ the first response is $(u,p)=a(-2z,-z')+O(a^3)$. In particular $G/G_0=1+x\rho+a^2\eta+O((x+a^2)^2)$. Put

```math
 \begin{aligned}
 (u,p)&=a[(-2z,-z')+x(y,l)+a^2(m,n)+O((x+a^2)^2)],\\
 (r,H)&=x a^2[(R,S)+O(x+a^2)].
 \end{aligned}
```

Taylor expansion is uniform by smooth parameter dependence of the volume equations on the compact interval, using the positive square root near zero. The first pair is odd under $a\mapsto-a$, the second even and zero on either coordinate axis in parameter space. Dividing (1) by $G/G_0$ yields the following zero-initial-data system:

```math
\begin{array}{ll}
 y'=2l+2\rho z', & l'=-Ay/2+2Bz+\rho(w-Az),\\
 m'=2n+2\eta z', & n'=-Am/2+\eta(w-Az),\\
 R'=S, & S'=-AR-2Bz^2.
\end{array} \tag{3}
```

For example $`y''+Ay=2[B_1 z_{VV}+(B_1)_V z_V/2+2Bz]`$ with $B_1=2D\rho$. The clock changes driven minus blank are

```math
 \sigma_{\rm driven}-\sigma_{\rm blank}
 =-\epsilon a^2\left[\int\eta\,d\tau_0+O(x+a^2)\right],\qquad
 t_{\rm driven}-t_{\rm blank}
 =-a^2\left[\int V\eta\,d\tau_0+O(x+a^2)\right].
```

## 4. A second correction even when there is no winding

Use the following centered action relative to the blank, with fixed scalar momentum:

```math
 C=\int_1^2\left[p u_V+\tfrac23 H r_V-\frac{2(G-G_x)}{3V^2}\right]dV
      -\tfrac12[pu+\tfrac23Hr]_{V=2}.
```

The last term uses the symmetric displacement convention. It first enters at order $a^2(x+a^2)^2$. The **classical** action agrees at quadratic order with the R63 oscillator phase before multiplication by initial volume divided by the action unit. Higher terms are action corrections, without an assumption that propagators of the full nonlinear quantum system are displacements.

For a first-order trajectory $u=-2az,p=-az',r=H=0$, the $a$-dependent part of $G^2$ is $3V^2 a^2(J+2xBz^2)+O(xa^4)$, in addition to $G_x^2$. Expanding the square root and the action gives
$$
 \boxed{\quad C=a^2[C_0+x C_1+a^2 C_4+O((x+a^2)^2)]\quad}
$$

```math
 C_0=\int wz\,d\tau_0,\qquad
 C_1=\int(\rho J-2Bz^2)\,d\tau_0,\qquad
 C_4=\tfrac12\int\psi J^2\,d\tau_0 .
```

The omitted trajectory corrections at these orders multiply the first variation of the leading action. This vanishes by the leading Hamilton equations and zero endpoint momentum. Concretely the linear terms in $\delta p$ cancel, and those in $\delta u$ integrate to $`[p\,\delta u]`$. At leading order $`\int (2(z')^2-J)d\tau_0=\int wz\,d\tau_0`$ by integration by parts. As a second check, differentiating the action with respect to $a$ gives $`-\int wu\,dV/G`$ up to endpoint terms of order $a(x+a^2)^2$. Thus

```math
 2C_1=-\int w(y+2\rho z)\,d\tau_0,\qquad
 4C_4=-\int w(m+2\eta z)\,d\tau_0.
```

**No cancellation of the leading corrections.** For any nonzero fixed return profile let $E_z=\int(z')^2d\tau_0>0$. Then $\int z^2d\tau_0\le0.04 E_z$ by the two endpoints. Integration by parts with any positive smooth weight $\gamma$ gives

```math
 \int \gamma J\,d\tau_0
 =\int \gamma\,[3(z')^2+2(\log\gamma)'zz'-Az^2]\,d\tau_0
 \ \ge\int \gamma\,[2(z')^2-(A+((\log\gamma)')^2)z^2]\,d\tau_0 .
```

In particular $`\int J\,d\tau_0>0`$, so $C_4>0$. For $\rho=(1+3B)/(4VE_0)$ we have $1\le\rho\le4/3$ by $1+3V^{4/3}\ge4V$ and $V^{1/3}<4/3$. Its log derivative is
$$
 (\log\rho)'=\sqrt{3VE_0}
 \left[\frac{B-1}{1+3B}+\frac{3LV(2-V)^2}{E_0}\right],\quad L=1/16,
$$
with square below $2$. Hence $C_1>[2-0.04((4/3)(2+1/5)+6)]E_z>1.6E_z$. Likewise $1/4\le\psi\le8/15$ and $((\log\psi)')^2\le6$ give $`\int\eta\,d\tau_0>0.36 E_z`$. Thus the old subtraction $a^2 C_0$ underestimates the reduced action for all sufficiently small nonzero $a$ and small nonnegative $x$. This result permits a new calibrated subtraction. It does not prove that a correction is impossible.

## 5. Numerical certificates

The [transcript](results.txt) encloses each value. Selected rounded coefficients at doubling are

| Coefficient | First component | Second component |
|---|---:|---:|
| $(u,p)$ per $a\epsilon^2$ | $`-3.50923103\,10^{-5}`$ | $`+6.14573205\,10^{-5}`$ |
| $(u,p)$ per $a^3$ | $`-1.25447461\,10^{-7}`$ | $`-1.88933105\,10^{-6}`$ |
| $(r,H)$ per $a^2\epsilon^2$ | $`-8.40373300\,10^{-9}`$ | $`-7.37000250\,10^{-8}`$ |
| $(\sigma/\epsilon,t)$ change per $a^2$ at zero strength by continuity | $`-1.33449287\,10^{-5}`$ | $`-2.06098204\,10^{-5}`$ |

The action coefficients are $`C_0\simeq-1.29804492\,10^{-5}`$, $`C_1\simeq4.24105471\,10^{-5}`$, $`C_4\simeq1.76631882\,10^{-9}`$. Direct interval evolution of (1) with $a=1/16$ and $\epsilon=1/8$ gives $C-a^2 C_0$ between $`2.4825\,10^{-9}`$ and $`2.4827\,10^{-9}`$. This is about 96% of the two leading corrections. At the same load with $\epsilon=0$ the residual is still positive, about $`2.695\,10^{-14}`$.

Run [check.py](check.py) with Python and python-flint 0.9.0, assertions enabled. It encloses $`c_*`$ first and uses that ball in both the coefficient and finite experiments. Each of 64 equal volume steps uses 192-bit Arb arithmetic. The incoming state box enlarged by the step length in each direction strictly contains the incoming state plus the entire right side over this enlarged box times the interval from zero to the step length. This rules out a first exit. The code uses Taylor coefficients through degree 16 at the incoming state and degree 17 evaluated on the full box for the remainder. It checks $|w|<1$ over every step. The transcript reports rounded balls, which can be wider than the internal enclosures.

[Seven Lean statements](Transfer.lean) verify the scalar virial and volume identities, margins for the integral and clock comparison, and the square completion and final chirp bound. The differential equations, variational argument and kernel estimates are written proofs. The interval implementation is separate from Lean.
