# A finite quantum accuracy bound

**R71 · Daniel John Murray · Bounded Observer programme**  
[Result](README.md) · [Equations of motion](Dynamics.md) · [Enclosures](results.txt) · [Code](check.py)

The memory is dynamical. Replacing its force by zero could give a persuasive picture even if the actual quantum experiment failed. We bound the difference at finite mass. The operator proof is written mathematics. The [Lean file](Signal.lean) verifies selected algebraic reductions.

## 1. A common physical preparation

Use $M=2^{88},V=2^{112},r_0^2=M/V=2^{-24}$. These are very large dimensionless resources. The classical comparison trajectory is $x(0)=0$, $v(0)=6$, $x'=v$, $v'=-W_u(s,x)$ with $W=e^{2s}S_q^2/2$. Here $x$ denotes radial position in field space. It replaces the spatial use of the letter in [Dynamics](Dynamics.md). On $0\le s\le1/4$ we have

```math
0\le x\le 1.5,\qquad 0<v\le6,\qquad
W(s,x)\le 7.5,\quad |W_u(s,x)|\le22,\quad |W_{uu}(s,x)|<62.
```

Indeed $S_q C_q\ge0$ on this interval in $x$, where $`C_q=S'_q`$, and the largest $S_q^2$ and $S_q C_q$ are below 9 and 13 at the hyperbolic extreme. Then $v\ge 6-(5/3)13/4>0$ by continuation. Use $C_q^2=1-q S_q^2$.

In the $p_\sigma,p_T$ representation take independent real, normalized cosine envelopes centered at $-V,V$, respectively, each supported on half-width $V2^{-68}$. A cosine envelope of half-width $d$ is $d^{-1/2}\cos(\pi y/(2d))$ for $|y|\le d$, zero outside. Let $\eta=2^{-67}$. Then $|1/\lambda-1|<\eta$ on the support. Since $T(s)=T(0)+s p_T/(V\lambda)$, the rms deviation from $s$ is at most $\pi/(2V2^{-68})+\eta<10^{-13}$. The error estimate below concerns a reading at a specified **area time**. A clock-triggered measurement with its own dynamics is a further experiment.

Put $L=\pi/\sqrt M$. Define

```math
a(u)=\sqrt{4/(3L)}\cos^2(\pi u/(2L))\,\mathbf1_{|u|\le L},\qquad
\psi_\pm=a(u)e^{\pm i6Mu}.
```

Their overlap vanishes because $\cos^4$ has harmonics at indices 0, 1, 2 on the support and $12ML/\pi=12\sqrt M$ is an integer greater than 2. Use the even normalized sum $(\psi_++\psi_-)/\sqrt2$ in each memory sector. This prepares an outward motion with the redundant meridian sign removed. The initial support lies inside the common chart. Put $P=-i\partial_u/M$.

## 2. Bound the radial motion including memory recoil

Work first with $\psi_+$ in one sector $\gamma$ with $|\gamma|\le G<16000$. The opposite branch follows by reflection. Below $\langle\cdot\rangle$ denotes expectation in this evolving branch. Write $A=P-v$, $y=u-x$. For $q\le0$ put

```math
D=W(s,u)-W(s,x)-W_u(s,x)y,\qquad
E=\tfrac12\|A\psi\|^2+\langle D\rangle+2\|y\psi\|^2 .
```

Convexity gives $D\ge0$. Since $|W_{uuu}|\le3 W_{uu}$ on the **whole line**, integration of the Taylor remainders gives
$|W_u(s,u)-W_u(s,x)-W_{uu}(s,x)y|\le3D$.

Write $\Delta W'=W_u(s,u)-W_u(s,x)$ and take subscripts $x$ on derivatives to indicate evaluation at the center. With $d=1/\lambda-1$ and $`\mathrm{Re}\,\langle A,y\rangle=\mathrm{Re}\,\langle A\psi,y\psi\rangle`$ one obtains

```math
\begin{aligned}
E'={}&2\langle D\rangle+v\langle\Delta W'-W''_x y\rangle
+vd\langle\Delta W'\rangle-dW'_x\langle A\rangle\\
&+4\lambda^{-1}\mathrm{Re}\,\langle A,y\rangle+4vd\langle y\rangle
-\frac{\gamma}{M\lambda}\mathrm{Re}\,\langle A,F'\rangle .
\end{aligned}
```

Expand $E$ into total energy, linear momentum, position, squared position and the bounded response. Use the energy identity, $d\langle P\rangle/ds=-\langle W_u+\gamma F'/M\rangle/\lambda$ and the symmetrized velocity rule for multiplication operators. This avoids a separate expectation of $P W_u$. For unbounded cases one may truncate $y,y^2$ smoothly outside growing intervals and take limits in their velocity identities by Cauchy and the form bound. The momentum identity follows by testing with symmetric translation differences and sending their spacing to zero. For shifts below one, the translated $|W_u|$ is bounded by a constant times $1+W$, so the multiplicative commutator converges in form pairings. The truncated initial envelopes are in the operator domain.

Now $`|\mathrm{Re}\,\langle A,y\rangle|\le E/2`$ and $`\|y\psi\|\le\sqrt{E/2}`$. The terms proportional to $E$ have total coefficient at most $2+18(1+\eta)+2(1+\eta)<24$. Including the remaining terms yields

$$
E'\le24E+(400\eta+400000/M)\sqrt E .
$$

For $q=1$ take the circle and replace $y$ by the chord $Y=e^{i(u-x)}-1$, omitting $D$ from $E$. The force difference is bounded by $e^{2s}|Y|$ because $\sin(2u)-\sin(2x)=2\cos(u+x)\sin(u-x)$. The derivative of $2|Y|^2$ uses $4\sin(u-x)$, bounded by $4|Y|$. The kinetic cross term is at most $e^{2s}E/(2\lambda)$ and the chord cross term at most $2E/\lambda$. The same looser inequality holds.

Initially $`\|a'\|^2=\pi^2/(3L^2)`$ and $W(0,u)\le u^2$ throughout the tiny support. Thus $E(0)\le36/M$. Integrating the inequality for $\sqrt E$, or regularizing first at zero, gives the uniform bound

$$
\sqrt{E(s)}\le r=e^3\left[\frac{6}{\sqrt M}+\frac{400\eta+400000/M}{8}\right]<7\times10^{-12}.
$$

## 3. From motion to a quantum record

Let $J_q(s)=\int_0^s F(x(t))dt$. For comparison keep the common quantum motion with $\gamma=0$ and multiply each memory amplitude by $\exp(-i\gamma J_q(s))$. The baseline $2G$ is retained. On the line, $F$ is 13-Lipschitz. On the circle the same constant works for chord distance. For angular separation $d_0\le 0.1$, the ratio $d_0/(2\sin(d_0/2))$ is below 1.001, leaving room in $16/R<13$. For larger shortest separation $|F(u)-F(x)|\le1$ suffices.

The norm of $(F-F(x))\psi$ on either traveling branch is thus at most $13r/\sqrt2$. Their normalized even sum costs at most a factor $\sqrt2$. The comparison state residual in a sector is $\gamma(F/\lambda-F(x))$ applied to that state. By unitarity and the integral evolution identity, its distance from the actual joint state, uniformly in clock and geometry momenta, is at most

$$
\delta=\frac{G}{4}\big[(1+\eta)13r+\eta\big]<3.36\times10^{-7}.
$$

The orthogonal sector weights sum to one in squared norm, so there is no further factor of 64. With the [six calibrated comparisons](README.md) the ideal error amplitude is bounded by $`\sqrt3\,10^{-8}`$. The actual probability is at most $`(\delta+\sqrt3\,10^{-8})^2<1.25\times10^{-13}`$ per label. This concerns the specified ideal final measurement, excluding external readout noise.

## 4. What happens to the geometry?

This part uses the estimate on each **actual** sector. The two incident branches remain orthogonal because they obey the same unitary within a sector. Thus $`\|P\psi_{\rm even}\|`$ differs from $v$ by at most $2r$, comparing $P\psi_{\rm even}$ with $v(\psi_+-\psi_-)/\sqrt2$. For the potential,

$$
|\sqrt{W(s,u)}-\sqrt{W(s,x)}|^2\le D\qquad (q\le0).
$$

For the quadratic potential this is the reverse triangle inequality. For negative curvature write $a=\sqrt{-q}$, $W=e^{2s}(e^{2au}+e^{-2au}-2)/(8a^2)$. The difference of the absolute hyperbolic sines is bounded by the absolute difference of the sines. The square of that difference is at most twice the sum of the two squared exponential differences, with their common prefactor. In fact the factor two can be removed as follows. With $X=ax$, $Y=a(u-x)$ the dimensionless remainder of $\sinh^2$ minus $(\sinh(X+Y)-\sinh X)^2$ equals

```math
2\sinh X\,[\sinh(X+Y)-\sinh X-Y\cosh X].
```

It is nonnegative on a common half-line by convexity for nonnegative arguments and reflection on the negative half-line. Across the origin, first reflect the endpoint to the center's half-line. The absolute sine is unchanged and the remainder $D$ can only decrease under this reflection.

On the sphere $\sqrt W$ is 1-Lipschitz for chord distance. Thus $`\|\sqrt W\psi_{\rm even}\|`$ differs from $\sqrt{W(s,x)}$ by at most $2r$ in all cases. Including the rotor energy gives the dimensionless signal error

$$
\left|\frac{\langle H_m-p_T^2/(2V)\rangle}{M}-(v^2/2+W(s,x))\right|
\le r(12+2r)+2r(6+2r)+3G/M<2\times10^{-10}.
$$

Inserting this in $\sigma'$ and bounding both conserved momenta over their supports yields the [calculated bound](results.txt) below $3\times10^{-17}$ on the deviation of the **mean** three-time comparison from the classical value. Specifically the rate error is bounded by $`4\eta+2^{-24}[(1+\eta)^2\,\mathrm{error}+78\eta]`$. Multiply by $1/4+A/8+(2A-4)/16$ for $A=e^{1/4}+2e^{1/8}+3$. This comparison concerns expectations in the same evolving model. It assumes no sequence of disturbing projective measurements of the metric.

## 5. Numerical certification

The comparison center obeys a polynomial system after adjoining $b=e^{2s},h=S_q^2,w=S_q C_q$. Its derivatives are $u'=p$, $p'=-bw$, $b'=2b$, $h'=2wp$, $w'=(1-2qh)p$. Add the integrals of $p^2/2+bh/2$ and the response polynomial. The script recurs on Taylor coefficients through order 15. It bounds the order-16 remainder on the full trajectory box from section 1 with outward-rounded ball arithmetic. Each of 128 steps updates the center and both integrals. At the single crossing of $R$ it bisects on the bounded polynomial solution, charges the entire uncertain time to the interval remainder and stops adding response. All four trajectories have crossed by $15/64$ and are increasing through $1/4$.

The analytic state estimate plus interval arithmetic certify the quoted bound for this Hamiltonian. The floating integration is an independent numerical diagnostic. Neither implements a laboratory detector or quantizes the omitted field modes.
