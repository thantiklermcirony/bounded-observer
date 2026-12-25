[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R134/Forward/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can the clock drive the writer by going forward?

**Daniel John Murray · Bounded Observer R134 · Conditional construction and limits**

[Reproduce the calculations](../../../../papers/signal-2026-12-25/Inside-R134/Forward/check.py) · [Numerical and rational checks](../../../../papers/signal-2026-12-25/Inside-R134/Forward/check.txt)

A clock hand crosses a short marked interval. While it crosses, a potential falls by a fixed amount. A slower hand spends longer there and delivers more charge. In the following models that extra time supplies exactly the factor needed to turn charge into a prescribed momentum step. The controller needs no velocity table and never runs a drift backwards.

## 1. The forward interaction

Use the R133 reduced cell, increasing scale $a$ as time, radiation clock $R$ conjugate to $q$ and dust clock $Y$ conjugate to $d$. Put $s>0$, $x=a/s$. The free Hamiltonian $H_0=-p_0$ solves

$$
K(a,p_0)=q+x d+V(a)+f+(1-f)x,\qquad K_p<0.
$$

At $a=s$ put $C=V(s)+1$, $k(w)=K(s,-w/s)$ and $W(q,d)=k^{-1}(q+d+C)$. Write $X_a=\partial_d H_0>0$. Then $X_s=1/(s k'(W))$ and $W_d=s X_s$. Here $W$ means the crossing coordinate predicted from the current charges. The actual momentum earlier may differ. Two continuous populations $n,m$ with relative masses $1,\beta$ give $d=n+\beta m$ and fixed stock $E=n+m$. Keep $`\beta E<d<E`$. At the landmark remaining conversion capacity $E-d$ pays the opposite change to $k$ at fixed $q,E$. This section balance excludes the costs of control and phase reference.

Choose a monotone ramp $b$ rising from zero to one over $[Y_-,Y_+]$, constant outside. Use $b=10u^3-15u^4+6u^5$ with $u=(Y-Y_-)/(Y_+-Y_-)$. During $s-\delta\le a\le s$ use

$$
H=H_0-\frac{h}{s}b(Y).
$$

The controlled constraint is $p+H=0$. Switch on before all allowed inputs reach the ramp, switch off on the upper plateau. In the piecewise protocol the reduced state is continuous when switching at fixed scale. Read on the free side. A plateau can impart a branch phase even where its force vanishes.

Hamilton's equations give $\dot q=0$, $\dot Y=X_a$, $\dot d=(h/s)b'(Y)$, with dot denoting differentiation in $a$. Hence

```math
\boxed{\mathrm dW=h\frac{X_s(q,d)}{X_a(q,d)}\,\mathrm db(Y).}
```

If $X_a=X_s$ the completed step is exact. More generally assume $|\partial_a\log X_a|\le L$ at fixed charges throughout the strip. Integrate in $a$ at fixed charges, then substitute the moving charges. The ratio lies between $e^{-L\delta}$ and $e^{L\delta}$. Since the traversed $b$ increases by one,

$$
|W_{\rm out}-W_{\rm in}-h|\le |h|(e^{L\delta}-1).
$$

Require $X_a\ge m_0>0$, launch below $Y_-$ and $Y_0+m_0\delta>Y_+$. Guard the momentum segment up to $|h|e^{L\delta}$ on the appropriate side of the launch. The partial-crossing version of the bound then prevents premature escape. For width $\ell$ the peak conversion rate is $15|h|/(8s\ell)$. A shorter strip costs force and tighter initial alignment. The bound controls displacement, leaving its derivative across launches open.

## 2. A finite exact operation in a moving background

Grant an additional common control independent of $h$ and the kinetic shape. Define

$$
I(a)=V(a)-V(s)+(1-f)(x-1),\qquad D=x d+I,\qquad Z=Y/x .
$$

The pair $(Z,D)$ is canonical at fixed scale. At output $D=d$ and $Z=Y$. Suppose $H_0=\alpha(a) W(q,D)/s+\gamma(a)$ with known profiles, $\alpha>0,\alpha(s)=1,\gamma(s)=0$. This includes every $K(a,p)=k(-sp)$ on a regular branch with $\alpha=1,\gamma=0$. Use

$$
H=H_0+Y\frac{x'd+I'}{x}-\alpha(a)\frac{h}{s}b(Z).
$$

The common term cancels $x'd+I'$ in $\dot D$ and $-Yx'/x^2$ in $\dot Z$. Thus

$$
\dot D=\alpha h b'(Z)/s,\qquad
\dot Z=\dot R=\alpha X_s(q,D),\qquad \dot q=0.
$$

Consequently $W(q,D)-h b(Z)$ is constant. **Every completed crossing gives the prescribed step exactly.** Start from effective charge $D_0=x_0d_0+I(a_0)$, calibrated by a no-step run with the same common control. At exit $d_{\rm out}-D_0=k(w+h)-k(w)$, where $w=W(q,D_0)$. The common control also consumes stock.

Let $`A=\int_{a_0}^s\alpha(a)\,\mathrm da`$ and $v_j=k'(w+j)$. The time to traverse the ramp in units of $A$ is $`s\int_{Z_-}^{Z_+} k'(w+h b(z))\,\mathrm dz`$, independent of launch origin. Approach and departure require $s v_0(Z_--Z_0)$ and $s v_h(Z_{\rm out}-Z_+)$ respectively. Adding to $A$ and varying only $Z_0$ gives

$$
\Delta Y_{\rm out}/\Delta Z_0=v_0/v_h,\qquad
\Delta R_{\rm out}/\Delta Z_0=v_0/v_h-1.
$$

The initial physical dust separation is $x_0\Delta Z_0$. The second formula uses $\dot R=\dot Z$. Scale timing, a physical reference, the affine frame correction and conversion of actual constituents remain physical assumptions.

## 3. Why an arbitrary evolving law can defeat an exact claim

Take $s=1,q=0,d_0=1,f=1,V=0$. Assume a blind controller stops changing charges strictly before the landmark. Compare $K_0(a,p)=2+2(w-2)$, $w=-p$, with $`K_1=K_0+\chi(a)(w-2)_+^4`$. Here $\chi$ is zero until the last control, then rises to one at the landmark. The laws agree through the controller's entire history. Even the unforced launch stays at $w=2+(a-1)/2\le2$ and has identical clock history. Both branches have positive slope in $w$. The perturbation is three times continuously differentiable. A smooth positive bump away from the unforced path gives the same obstruction.

The output dust charge is common. To realize $h=2/5$ the required charges differ by $h^4=16/625$. In $[1.5,2.5]$ the two slopes are bounded by 2 and $5/2$. By the mean value theorem at least one displacement error is at least $32/5625$. Outside the interval an error already exceeds this. No device using just that early history can be exact for both. Earlier calibration of the competing final laws could distinguish them.

## 4. A quantum clock cannot be made arbitrarily fast at fixed stock

Use a reduced quantum model on $L^2(J)$, a fixed interval of effective charges $D$ of width $B$. Keep physical stock valid for all $D\in J$ at each scale. In the uncorrected model instead use $D=d,Z=Y,\alpha=1$. Take a fixed $q$ sector. On the line use the Fourier convention $\exp(i D Z/\hbar)/\sqrt{2\pi\hbar}$. The gate is the **compression** $P b(Z)P$ to the band $J$. This specifies a Hamiltonian, with no repeated measurements. It does not assume a self-adjoint canonical clock in a bounded band.

For any charge-diagonal free generator and the gate coefficient $-\alpha(a)h/s$, suppose $W$ is continuously differentiable with $\sup_J |W'|\le sM$. Then

$$
\boxed{|\Delta\langle W\rangle|\le |h|\frac{ABM}{2\pi\hbar}.}
$$

Indeed $[P bP,D]=i\hbar P b'(Z)P$ by integration by parts on interior test functions. Its kernel in charge variables has magnitude at most $1/(2\pi)$ since $\int |b'|=1$. For $[P bP,W(D)]$ multiply the kernel by the divided difference of $W$. This follows first by telescoping powers, then by approximating $W'$ uniformly by polynomials and integrating. The divided differences converge uniformly, giving a kernel bound $sM/(2\pi)$. Cauchy–Schwarz bounds the operator norm by $B$ times this supremum. Integrate the Heisenberg equation for the expectation. The bound requires no trajectory interpretation.

For example $B=2$, $M=4/5$, $A=0.01$ and $\hbar=0.01$ in common units permit **less than $4/15$ of the requested mean displacement**. This applies to any monotone unit-rise gate with this amplitude and duration. An arbitrary larger interaction or extra control would need its own budget. The charge interval still contains a continuum. A finite matrix commutator has zero trace, so it cannot exactly represent the nonzero positive operator $P b'P$ in this identity on its whole space.

## 5. A coherent benchmark that does approach the step

Specialize section 2 to $k(w)=\nu w$, $\nu>0$. On the full charge line the free drift translates $Z$ at rate $1/(s\nu)$ in time $`t=\int\alpha\,\mathrm da`$. Relative to the same outgoing free drift in every branch, the gate acts as multiplication by

```math
\exp(i F_t(Z)/\hbar),\qquad
F_t(Z)=\frac{h}{s}\int_0^t b(Z+u/(s\nu))\,\mathrm du .
```

The shifted potentials commute on this line. Factoring the common drift is an identity for comparing outputs, with no physical reversal. The derivative $F_t'=h\nu[b(Z+t/(s\nu))-b(Z)]$ reaches $h\nu$ for completed crossings. The full-line phases compose additively in $h$. Projection need not preserve this exact group property.

Here is an error bound for the **strictly projected** evolution. Start with a normalized real charge envelope $g$ supported in $J$, modulated by $\exp(-i D Z_c/\hbar)$ so its clock centre is $Z_c$. Require the support shifted by every intermediate amount from 0 to $h\nu$ to remain inside $J$. Take $`Z_c<Z_-`$ and $Z_c+A/(s\nu)>Z_+$. Assume four square-integrable weak derivatives of the extended envelope. Put

```math
H_2=15|h|\nu/(8\ell),\qquad H_3=12|h|\nu/\ell^2,\qquad
C_*=\frac{H_3}{6}\|g^{(3)}\|_2+\frac{H_2^2}{8}\|g^{(4)}\|_2 .
```

These bound $|F_t''|$ and $|F_t'''|$ respectively by the ramp derivative estimates. With $z=Z-Z_c$ approximate the phase multiplier by

$$
e^{i(F_t(Z_c)+F_t'(Z_c)z)/\hbar}\left(1+\frac{iF_t''(Z_c)z^2}{2\hbar}\right).
$$

Taylor's theorem bounds the pointwise error by $H_3|z|^3/(6\hbar)+H_2^2 |z|^4/(8\hbar^2)$. The norm of $z^j$ times the packet is $`\hbar^j\|g^{(j)}\|_2`$. Hence the state discrepancy is at most $`C_*\hbar^2`$ uniformly in $t$. The approximation has charge support inside $J$ because derivatives preserve support and the linear phase translates by $F_t'(Z_c)$. The common drift also preserves charge support. Thus the full-line norm **outside** $J$ never exceeds $`C_*\hbar^2`$.

Project the full evolution equation onto $J$ and compare with the band evolution. Only the gate couples to the exterior and its norm is at most $|h|/s$ in time $t$. Integrating the forcing with the unitary band propagator adds at most $`C_*|h|A\hbar/s`$ in norm. At the exit $F_A''(Z_c)=0$. Up to a known-form scalar phase and common free drift the result differs from a charge translation by $h\nu$ by at most

```math
\epsilon=C_*(\hbar^2+|h|A\hbar/s).
```

Scalar phases matter in a coherent comparison and must be included or calibrated. Centering the charge observable on $J$ bounds the mean-charge error by $B\epsilon$ for normalized states. This estimate concerns the specified smooth packets and band Hamiltonian.

Choose $s=\nu=\alpha=1$, $f=1$, $V=0$, $a_0=3/4$, $J=[4,16]$, $E=24$, $\beta=1/16$. Then $4\le d\le64/3$ throughout, inside the physical stock limits. Use $Z_c=0$, ramp $[0.025,0.225]$, $h=\pm0.4$ and $\hbar=10^{-4}$ in the chosen units. The normalized envelope proportional to $\cos^4(\pi(D-10)/8)$ on $[6,14]$ vanishes with its first three derivatives at the endpoints. Its finite Fourier series on that interval gives $`\|g^{(j)}\|_2\le (4\pi/8)^j`$ for $j\le4$. Thus $`C_*<89`$, $\epsilon<0.0009$ and relative mean error below 2.7%. Small numerical $\hbar$ means large available action in its units. This affine benchmark proves compatibility in a specified reduced model. Extending the coherent estimate to nonlinear dispersions remains open.

## 6. Reproduction and scope

Run **python -B check.py**. The [transcript](../../../../papers/signal-2026-12-25/Inside-R134/Forward/check.txt) covers 288 classical trajectories, the late-law obstruction and two rational quantum budgets. The quantum checks evaluate inequalities. No quantum experiment or numerical Schrödinger solver is involved. The analytical proofs are written mathematics.

For the classical checks set $s=1,q=0,V=0,E=3,\beta=1/32$. Use $K=k(-p)$ for $k(w)=w^2/2$, $w^3/6+2/3$ or $2e^{w-2}$, with launches at $W=2$ and settings $\pm0.2,\pm0.4$. The script integrates the physical variables $d,Y,R$ with 2,048 fourth-order Runge–Kutta steps for $f=0,1/2,1$.

* **Corrected.** Use $a_0=0.8$, $D_0=1$, $Z_0=0$ or $0.01$, ramp $[0.015,0.06]$. Across the swept $W$ interval, $X_s\ge1/3$ and $0.28\le D<2$. Thus $0.28\le d<2.75$ and every launch crosses. All displacement and origin-slope errors in the replay are below $10^{-6}$.
* **Uncorrected.** Use $\delta=0.02,0.01,0.005$, $d_0=1$, $Y_0=0$ or $0.025\delta$, ramp $[0.05\delta,0.20\delta]$. On $0.15\le d\le2.4$, set $U=a d+f+(1-f)a$ so $1.127\le U\le3.4$. Then $X_a=a/k'(k^{-1}(U))>0.28$. The logarithmic derivative is $1/a-(d+1-f)k''/(k')^2$. The last ratio is $1/(2U)$, $2/[3(U-2/3)]$ or $1/U$ respectively. Since $d+1-f\le U/a$, $L=1.1$ suffices. The enlarged displacement is below $0.41$ and keeps $d$ inside the guard for all three laws. At width 0.02 the largest numerical relative error was about 1.33% against a bound of 2.23%.

The exact corrected and approximate uncorrected constructions have different control requirements. Neither establishes a universal kinetic law. The apparatus, blank, switching resources, coupling to real matter and physical quantization require further evidence.
