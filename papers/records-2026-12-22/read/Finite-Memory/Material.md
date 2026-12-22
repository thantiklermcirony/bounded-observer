[All studies](../../ORDER.md) · [Original source](../../collection/Finite-Memory/Material.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A memory carried by the position fields

[Guide](README.md) · [The light and recording equations](../Live-Relay/Equations.md) · [Material motion](../Reading-Law/Dynamics.md) · [Numerical test](../../collection/Finite-Memory/material.py)

A collision can make a recording field $\chi$ positive or negative. A later oscillation can erase that sign. Here a short interaction transfers the sign to a momentum attached to each local position label. **After writing, every such momentum is exactly conserved on its own material line.** This avoids losing the record by radiation through the sides of a lab.

There are two results with different scope. The collision admits a load with a provably nonzero record for a finite delay in a regular patch. A separate homogeneous solution proves persistence for unlimited proper time of the carriers. The latter starts with a prepared recording field. It does not prove a global future for colliding pulses.

## 1. An autonomous addition to the action

Keep the [Einstein, Maxwell, position, clock and detector action](../Live-Relay/Equations.md) with $8\pi G_{\rm N}=1$, plane symmetry and two periodic transverse coordinates. On a region where the position current is future timelike set

```math
 \iota_j dV_4=\eta\,\phi^*d{\rm vol}_G,\qquad
 n=\sqrt{-j^2},\qquad U^\mu=j^\mu/n,\qquad \phi=(z,x,y).
```

Here $\eta>0$ is the amount of memory per calibrated label volume. The current is conserved identically and $U z=0$, where $U$ denotes directional differentiation when applied to a scalar. In the base metric $`-E\,du\,dv`$, write
$$
 P=2p,\qquad f=e^{Pz}/r^2,\qquad
 s=\sqrt{\nabla z\cdot\nabla z}>0,\qquad e=\nabla z/s,\qquad n=\eta f s .
$$
Thus $e$ is the oriented unit spatial direction perpendicular to $U$ in the base. The longitudinal gradient must be spacelike. A null or timelike gradient would invalidate the construction. In particular timelike clock gradient alone is insufficient.

Add a coordinate $q$, momentum $\pi$ and the following Lagrangian per proper four-volume,
$$
 j^\mu\pi\partial_\mu q-n M,\qquad
 M=\frac{\pi^2}{2I}+\frac{\kappa}2 F(T,z)(q-\chi)^2,\qquad I,\kappa>0 . \tag{1}
$$
Take $F\ge0$ smooth with a compact clock window and, for a finite lab, a compact band of $z$. It is a prescribed function of fields in the action. No external time switch is needed. The intensity $\eta$ multiplies the kinetic term as well as the energy. Small $\eta$ provides a weak classical load, with no claim of unchanged quantum precision.

The equations and added stress are

```math
 U q=\pi/I,\qquad U\pi=\kappa F(\chi-q),\qquad
 {\cal T}^{\rm mem}_{\mu\nu}=D U_\mu U_\nu,\qquad D=nM . \tag{2}
```

Indeed $`j\,dV_4`$ as a vector density is independent of the metric, and variation of $`n\,dV_4`$ at fixed current density gives the dust stress. A blank $q=\pi=0$ adds zero stress before activation. During writing the work per label obeys $U M=M_T U T+M_\chi U\chi$ since $U z=0$. After the gate $M=\pi^2/(2I)$ is constant, even though proper density can decrease. On a spacelike cut with future normal $N$, the energy in a tube covering labels once is

```math
 \int_{\rm tube}\eta e^{Pz} M(-N\cdot U)\,dz\,dx\,dy .
```

It is finite on regular compact cuts. The kinetic price per label remains present for as long as the record persists.

## 2. Gravity, recoil and local evolution

For clarity write $U_B=g^2 f^2/(2P^2)$ for the previous magnetic energy, $V$ for the original mass potential and $W=f+U_B+V$. The memory potential is already in $D$. Use one recording channel. In the earlier double-null equations add $-En M_T/4$ to $\mathcal D T$ and $-En M_\chi/4$ to $\mathcal D\chi$. Keep Maxwell evolution unchanged. For the position equation use
$$
 \boxed{\left(g^{\mu\nu}-\frac{D}{s^2}U^\mu U^\nu\right)
           \nabla_\mu\nabla_\nu z
 =P(f+2U_B)-\frac{n}{s}\big(M_T eT+M_\chi e\chi\big).} \tag{3}
$$
Here $g^{\mu\nu}$ denotes the inverse spacetime metric. To derive (3), the clock and detector forces contribute $n(M_T\nabla T+M_\chi\nabla\chi)$ to the old stress divergence. The new stress contributes $D\nabla_U U+n(UM)U$. Their timelike components cancel by (2). Project along $e$ and use $e\cdot\nabla_U U=-\nabla^2 z(U,U)/s$. The old position residual multiplies $\nabla z$. This gives (3), including the absence of an extra $F_z$ force. Equivalently the diffeomorphism identity for (1) determines the three independent position variations from total stress conservation. Both transverse residuals vanish by symmetry.

In $r_{uv}$ replace $W$ by $W+D/2$. Use that updated $r_{uv}$ in $\lambda_{uv}$ and leave its other terms unchanged. The direct trace-reversed $uv$ contribution vanishes since $U_uU_v=E/4$ for covariant components. Add $rD U_i^2/2$ to each old null constraint $C_i$, $i=u,v$. The remaining Einstein residual has only the two null components, equal to $-2C_i/r$ with the updated constraints. Conservation and the contracted Bianchi identity give $\partial_v(rC_u)=\partial_u(rC_v)=0$ as before.

**Local well-posedness is needed here.** Use spacelike Cauchy data after the original characteristic evolution and before writing. On the plane ansatz, (3) in the material frame has longitudinal speed $(1+D/s^2)^{-1/2}$. All other second-order equations have the metric cone. The two first-order equations follow $U$. In conformal base coordinates $u=t-Z,\ v=t+Z$ introduce the two first derivatives of each wave variable. Each wave block then has two distinct real characteristic speeds with a smooth local basis. The memory block is scalar transport twice. The blocks are diagonal at principal order because (3) contains only algebraic memory variables and the other forces contain at most first derivatives of the wave variables. The first-derivative definitions propagate by equality of mixed derivatives. Thus the first-order system has a smooth positive symmetrizer on compact regular state sets with $E,r,s>0$ and timelike $U$. Coincidence of speeds between different blocks causes no defective eigenvectors. Ordinary local symmetric hyperbolic evolution and continuous dependence apply there. No claim about arbitrary transverse perturbations is needed.

## 3. A finite window with sign protection

Choose a regular neighbourhood where $\sigma\chi$ is positive, for $\sigma=\pm1$, and $T$ increases along the material lines. The collision data in [the earlier model](../Live-Relay/Equations.md) start with $T_t=z_Z=1$, $T_Z=z_t=0$ in the normalized frame. Short smooth pulses of bounded incoming field strength preserve strict inequalities near the corner. For example, on a square of side $L$ the bounded mixed sources change first derivatives from their axis values by $O(L)$ by integration along characteristics, closing the bound for sufficiently small $L$. An open pair with nonzero integrals proportional to $L$ and nonzero $h$ gives $\chi=h(\int X_u)(\int Y_v)/(2r_0^2)+O(L^3)$ at the far corner by the same integration. Choose the gate in a smaller sign-definite patch. A neighbourhood extending beyond the corner requires smooth continuation of the incident data.

More precisely, take a compact regular domain up to the desired finite read time on the original solution, with the gate strictly inside it. Initialize the blank on a spacelike segment preceding activation. Equations (2) for $q,\pi$ have a regular passive limit as $\eta\downarrow0$ after division by $n$. At that limit evolve them on the original solution. Continuous dependence on this finite domain then preserves all strict margins for sufficiently small **positive** $\eta$. This argument fixes the smooth gate and the signal first. It supplies no uniform load threshold as the signal or the gate width tends to zero.

Along a carrier let $\tau$ denote proper time, and suppose on the actual loaded gate $[\tau_0,\tau_1]$ that

```math
 0<c_-\le\sigma\chi\le c_+,\qquad
 0<d_-\le UT\le d_+,\qquad 0\le F\le F_{\max}.
```

With clock width $\Delta T$ define

```math
 D_t=\Delta T/d_-,\quad
 A=\int_{\tau_0}^{\tau_1} F\,d\tau,\qquad
 \frac{\int F\,dT}{d_+}\le A\le\frac{\int F\,dT}{d_-},\qquad
 \Omega=\sqrt{\kappa F_{\max}/I}.
```

For $A>0$ and $\Omega D_t<\pi/2$, the stored momentum obeys
$$
 \boxed{\kappa A c_-\cos(\Omega D_t)\le\sigma\pi_{\rm out}
                         \le\kappa A c_+.} \tag{4}
$$
One may replace $D_t$ by the actual proper duration. For the proof, solve $y''+(\kappa F/I)y=0$ backwards with $y(\tau_1)=1$, $y'(\tau_1)=0$. Up to any first zero, reversed-time concavity gives $y\le1$ and the integral formula with constant frequency $\Omega$ gives $y\ge\cos(\Omega(\tau_1-\tau))$ because its forcing $(\Omega^2-\kappa F/I)y$ is nonnegative. This excludes a zero. Integrating the derivative of $I(yq'-y'q)$ gives the exact blank response $`\pi_{\rm out}=\kappa\int F\chi y\,d\tau`$. The same argument on every shorter interval bounds $|\pi|\le\kappa A c_+$ and $|q|\le D_t\kappa A c_+/I$ during writing, bounding (1) as well.

Initial errors contribute $y(\tau_0)\pi_0-Iy'(\tau_0)q_0$, at most $|\pi_0|+\kappa A|q_0|$ in magnitude. The drive bounds must still hold in the perturbed solution, with compatible initial constraints. Dropping the timing condition can spoil the sign. A constant drive and rectangular gate yield $\pi_{\rm out}=I\Omega\chi\sin(\Omega(\tau_1-\tau_0))$ for a blank, and smooth approximations preserve a strictly reversed sign. The exact reversal $(X,\chi,q,\pi)\mapsto(-X,-\chi,-q,-\pi)$ of a complete channel keeps all stress unchanged.

After the gate, provided there is no reentry, $U\pi=0$. It is enough to compare $q$ twice along that carrier with a proper-time separation $R>0$. Errors at most $\epsilon_q$ per sample cost at most $2I\epsilon_q/R$ in inferred momentum for known $R$. The delay can begin arbitrarily later in the regular tube. This finite-difference readout presumes orientation and timing. Its apparatus is not included in (1). The ideal free coordinate grows linearly. A circular coordinate with a smooth periodic potential equal to the quadratic within the entire write excursion gives the same result there, provided the later comparison resolves the winding ambiguity.

## 4. A homogeneous branch with unlimited storage time

A separate exact test starts with a nonzero homogeneous massive field $\chi$ and no incident waves. Take
$$
 ds^2=-dt^2+A^2dZ^2+B^2 e^{PZ}(dx^2+dy^2),\qquad
 z=Z+d(t),\qquad F=F(T).
$$
Here use a gate uniform in the labels. Put $a=\dot A/A$, $b=\dot B/B$, $\theta=a+2b$, $u=1/A$, $v=\dot d$, $y=v/u$, $\gamma=(1-y^2)^{-1/2}$, $f=e^{Pd}/B^2$. Dots refer to normal time. The material velocity is $U=\gamma(\partial_t-v\partial_Z)$, and $s=u/\gamma$. Write $W_g=3p^2$. The constraint and momentum equations are

```math
\begin{aligned}
 2ab+b^2&=W_g u^2+\rho_{\rm old}+D\gamma^2,\\
 P(a-b)&=v+D\gamma^2 y/u,\\
 2\rho_{\rm old}&=\dot T^2+\dot\chi^2+v^2+u^2+2f+2U_B+2V .
\end{aligned} \tag{5}
```

They hold at an expanding isotropic launch with $v=0$ and a blank by setting $3a^2=W_g u^2+\rho_{\rm old}$ and $b=a>0$. A sufficiently early short gate and sufficiently small positive load give a nonzero (4) while $b,\theta,\dot T>0$ by §3. Suppose these strict conditions hold at closure.

After closure $M=\pi_{\rm out}^2/(2I)>0$ and $\dot T\propto1/(AB^2)>0$, so the clock never reopens the gate. The spatial and time equations are

```math
\begin{aligned}
 \dot a+\theta a&=(1+2p^2)u^2-U_B+V+D(\gamma^2 y^2+1/2),\\
 \dot b+\theta b&=pP u^2+f+U_B+V+D/2,\\
 \dot\theta&=-a^2-2b^2-\dot T^2-\dot\chi^2-v^2-U_B+V-D(\gamma^2-1/2).
\end{aligned}
```

By (5), $\theta^2/3\ge W_g u^2+\rho_{\rm old}+D\gamma^2$. Consequently $0<\theta$ and $\dot\theta\le-W_g u^2$. The rates, velocities, field energies and $u$ are bounded, and $b$ stays positive by its equation. On every bounded interval $u$ and $f$ stay bounded away from zero. Since $D\gamma^2=\eta Mfu\gamma$ is bounded, $\gamma$ cannot diverge at finite $t$. Smooth ODE continuation gives all future normal times.

**The carriers also have unlimited proper time.** Post-write, (3) reduces to
$$
 (1+Q)\dot y=P(u^2-f-2U_B)/u-2by-Qa y(1-y^2),
 \qquad Q=\eta M f\gamma^3/u . \tag{6}
$$
The derivative $\dot y$ is bounded. In particular $(f+2U_B)/(u(1+Q))\le(1+g^2 f/P^2)/(\eta M)$, and $f$ is bounded. If $\int^\infty dt/\gamma$ were finite, uniform continuity would force $|y|\to1$, eventually with a fixed sign.

* For eventual $y>0$, (5) gives $a>b>0$ and $\partial_t\log(f/u^2)=Pv+2(a-b)>0$. From (6), $d(\gamma y)/dt\le Pu^2/(\eta M f)$ is bounded above.
* For eventual $y<0$, the same log ratio decreases. Also $\int^\infty u^2dt<\infty$ and $\dot u=-au$ is bounded, hence $u\to0$. Thus $U_B=O(u^4)$ and eventually $\dot a+\theta a>0$. The rate $a$ must become positive since $u\to0$, and remains positive. Now $d(-\gamma y)/dt\le P(1+g^2 f/P^2)/(\eta M)$ is bounded above.

In either case $\gamma$ grows at most linearly, contradicting a finite proper duration. This is a future existence and retention statement in the homogeneous sector with nonzero stored energy. The whole homogeneous slice has infinite energy. No analogous conclusion follows here for inhomogeneous lines that can encounter a singularity, a chart failure or a returning gate.

## 5. Numerical and failed controls

Run [material.py](../../collection/Finite-Memory/material.py) with NumPy and SciPy. It integrates the homogeneous equations including the clock and detector forces, and uses (5) only to monitor the constraints. Set $P=g=m=I=1$, $A=B=\dot T=1$, $d=v=T=\dot\chi=q=\pi=0$ initially, $\chi=\pm0.08$, $\kappa=24$. The gate is $\exp[1-1/(1-x^2)]$ on $|x|<1$, zero outside, with $x=(T-0.09)/0.05$. The table uses sampled extrema and the simulated proper duration in (4).

| Load $\eta$ | Write duration | Peak rest density | Lower check | Stored magnitude | Upper check |
|---:|---:|---:|---:|---:|---:|
| 0, passive limit | 0.13626 | 0 | 0.12175 | 0.15157 | 0.15704 |
| 0.1 | 0.13718 | 0.00559 | 0.12119 | 0.15245 | 0.15841 |
| 1 | 0.14701 | 0.05425 | 0.11419 | 0.16113 | 0.17272 |
| 3 | 0.19022 | 0.15010 | 0.06827 | 0.18574 | 0.23027 |

The heavier memory changes its own write duration through the clock. Through $t=1.5$ both sampled constraint defects were below $10^{-8}$. The delayed coordinate difference recovered the stored momentum and reversing the sign left the geometry unchanged. Omitting only the reciprocal clock force at $\eta=3$ gave a Hamiltonian constraint defect above $0.15$. These runs check the equations numerically. They are neither interval enclosures nor a joint numerical evolution of the collision and memory.
