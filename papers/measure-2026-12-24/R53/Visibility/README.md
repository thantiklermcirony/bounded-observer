# How much phase survives an unread wave?

**R53 · A Gaussian calculation for the quadratic scalar model**  
[Field response](../Field/README.md) · [Source phase](../Field/Quantum.md) · [Finite meter](Meter.md) · [Replay](check.py) · [Numbers](results.txt)

The pulse can rotate a probe **and** leave a record of its sign in the wave. Ignoring that record reduces the probe's interference contrast. With the broad slab in a superposition of signs, the predicted visibility is **0.22629**. There is a strong asymmetry between sending a fixed sign and maintaining a coherent receiver.

Take mean-one profiles proportional to $(1-u^2)^6$ for $|u|<1$, zero outside, with $u$ equal to distance from the center divided by the radius. The period is 4. Put a slab of radius $1/4$ at zero and a narrow strip of radius $1/128$ at $0.26$. Their supports are disjoint. The sender has fixed sign $t=\pm1$. The receiver begins in an equal superposition of its two signs. Both use the same temporal pulse.

| Coherent receiver | Fixed sender | Relative angle for $t=+1$ | $-\log V$ | Readout contrast |
|---|---|---:|---:|---:|
| Slab | Narrow | −0.434863 | 1.48593 | 0.09533 |
| Narrow | Slab | −0.434863 | about 537,162 | below $e^{-400}$ in the calculation |

The ideal phase alone would give 0.42129 contrast either way. The narrow receiver's first 32 harmonics already contribute about 449 to $-\log V$. Reducing **only the receiver coupling** by a factor $\lambda$ changes $(d,-\log V)$ to $(\lambda d,-\lambda^2\log V)$. Taking $\lambda=1/\sqrt{2(-\log V)}$ gives contrasts 0.15138 and 0.000254 respectively. A weaker read can convey more.

These are model predictions. Each profile couples to one prescribed label over its full extent. Preparing, maintaining and reading such a label locally would require additional dynamics. The calculation grants those operations, a free initial Gaussian state, one scalar action and no other noise. It does not establish a detection scheme for gravity.

## Coherence from the launch state

Use $\hbar=1$, background proper time $\tau$, spatial mean $\langle\cdot\rangle$, $v=b^3$, $h=1+2/v$, $w=4h/v$, $a^2=2/[(v+2)b^2]$, $K=6/v$. The assumed Lagrangian is
$$
\mathcal L=\mathcal A v\left\langle
 \dot\chi^2-a^2|\nabla(\chi+F)|^2+K^2F^2\right\rangle .
$$
In $1\le z=(v-1+2\log v)/3\le2$, let $s=z-1$, $u=2s-1$, $f=u(1-u^2)^3$, $m=\int_0^1 f^2 ds=1024/45045$ and $\mathcal A\eta^2=2\pi/m$. For a positive sign on profile $S$,
$$
R=\eta h^2 f S/2,\qquad F=R/(3w)=\eta F_0 S,\qquad
F_0=(v+2)f/24,\qquad d\tau/dz=v/(v+2)^2 .
$$

Write $S_n=\langle S e^{-ik_n x}\rangle$, $k_n=n\pi/2$. Only longitudinal harmonics are driven. For a centered even bump the normalized real basis $\sqrt2\cos(k_nx)$ has coefficient $\sqrt2 S_n$ for $n>0$. Translation redistributes power between sine and cosine. The summed squared coefficient remains $2|S_n|^2$. **The homogeneous gravitational scalar is constrained.** The [action reduction](../Field/Action.md) removes it and keeps the full $F^2$ term in the phases. Extending the free wave action to a constant oscillator would give a decoupled free particle with no ground state. We do not include one.

For each normalized real coordinate the mass is $2\mathcal A v$. At launch choose the instantaneous oscillator vacuum for every driven nonzero mode. Let $C_0=v_0 a_0$ at $z=1$. The free interaction-picture coordinate is

```math
\hat x_n=\frac{g_n\hat c_n+g_n^*\hat c_n^\dagger}{\sqrt{4\mathcal A C_0 k_n}},
\qquad (v\dot g_n)^{\cdot}=-v a^2 k_n^2g_n,\quad
(g_n,\dot g_n)_0=(1,-i k_n a_0).
```

For a centered positive profile the force is $j_n=-2\mathcal A v a^2 k_n^2\eta\sqrt2 S_n F_0$. The commutator of two linear drives is scalar. Time ordering therefore gives a displacement $`\alpha_n=i\int j_n g_n^*d\tau/\sqrt{4\mathcal A C_0 k_n}`$ times a phase. Common free squeezing cancels in the overlap. The two signs differ by $2\alpha_n$. Their vacuum overlap has magnitude $\exp(-2|\alpha_n|^2)$ per mode. Hence

```math
 I_n=\int v a^2 F_0 g_n\,d\tau,\qquad
 \boxed{\displaystyle \Gamma=-\log V=
 \frac{4\mathcal A\eta^2}{C_0}\sum_{n>0} k_n^3 |S_n|^2 |I_n|^2 .}
```

The fixed sender displaces both branches equally and leaves this magnitude unchanged. This formula can first be used at finite cutoff and then passed to the convergent relative overlap. It requires no absolute vacuum energy.

## Turning a response into a readout

Displace the field by the fixed sender's classical retarded solution. The remaining receiver drive has the same self-phase for both signs. Its cross phase is the first variation of the action evaluated on that sender solution, doubled for the receiver's two signs. Indeed, writing $\zeta=\chi+F$,
$$
 \delta\mathcal L=\mathcal A v\left\langle
 \frac{\delta R}{h}\left(\frac{R}{2h}+
 \frac{\Delta\zeta}{3hb^2}\right)\right\rangle
$$
at fixed $\chi$. This includes the contact term. For one unit spatial harmonic let $X_n$ solve
$$
(v\dot X_n)^{\cdot}=-v a^2 k_n^2(X_n+F_0),\qquad
 X_n=\dot X_n=0 \text{ at launch}.
$$
With $S,T$ the two centered even profiles and $D$ their separation,
$$
 J_n=\int_1^2\left[f^2-\frac{4 f k_n^2}{3h^2 b^2}(X_n+F_0)\right]dz,
\qquad
 d=\frac{\pi}{2m}\left[m+2\sum_{n>0}S_nT_n\cos(k_nD)J_n\right].
$$
The shared time shape and translation symmetry give equal $d$ under exchange. They do not equate the vacuum costs. A phase convention with receiver coherence $V e^{itd}/2$ gives the two binary laws $(1+t V\sin d)/2$ in a suitable quadrature. Their total variation distance $V|\sin d|$ equals the receiver trace distance. A formal point test at $0.26$ gives $d\simeq-0.41961$ against the slab. It supplies no visibility by itself.

## Numerical checks and omitted harmonics

Run `python -B check.py` with NumPy. RK4 in $z$ uses $p_g=v\dot g/(k C_0)$ and similarly $p_X$. The replay checks $`\mathrm{Im}(g p_g^*)=1`$ and independently recovers the integral at the endpoint from $I=C_0(p_gX-gp_X)/k$. Refinement to 8192 steps and 2048 positive modes gives the [table](results.txt). Time errors are tested by refinement, without interval certification.

For a radius $r$ let $H=\int_{-1}^1(1-u^2)^6du$. Integrating the polynomial by parts at both edges gives, for $n>N$,
$$
 |S_n|\le C_r(N)n^{-7},\quad
 C_r(N)=\frac2H\sum_{j=6}^{12}
 j!\binom6{j-6}2^{12-j}\left(\frac2{\pi r}\right)^{j+1} N^{6-j}.
$$
For every real phase projection of $g$, the vector $(g,\dot g/(ka))$ starts with norm one. Its rotation is damped in the second component at $3h+\dot a/a>0$, so $|g|\le1$. For $(X+F_0,\dot X/(ka))$ the sole additional forcing is $\dot F_0$ in the first component. Hence $|X|\le\int|\dot F_0|d\tau+\sup|F_0|<0.4$.

Two bounds on $I_n$ follow from direct integration and from moving both derivatives of the free equation onto the pulse, whose value and slope vanish at the ends:

```math
 |I_n|\le\min\left\{\frac{4^{4/3}}{12\cdot36\cdot8},\frac{170}{k_n^2}\right\}.
```

Indeed $`v a^2 F_0 d\tau=v^{4/3}f\,dz/[12(v+2)^2]`$, with the weight maximal at $v=4$. Also $`\int |(v\dot F_0)^{\cdot}|d\tau=\int |[(v+2)^2 F_{0,z}]_z|dz<170`$. To verify these estimates use $`2<v<5`$, $|v_z|\le3$, $|v_{zz}|\le1$, $\sup|f|<1/4$ and the integral bounds $(1/8,1,10)$ for $(|f|,|f_z|,|f_{zz}|)$ from polynomial extrema. The same integrations give $`J_n=m+16\int(v\dot F_0)^{\cdot} X_n\,d\tau`$, hence $|J_n|<1100$.

Writing $B_N$ for the bound on $|I|$ at $n=N$, use $C_0>1$ to bound the missing $\Gamma$ by
$$
 4\mathcal A\eta^2(\pi/2)^3 B_N^2 C_r(N)^2/(10N^{10}).
$$
For the missing $d$ use $1100\pi C_r(N) C_{r'}(N)/(13m N^{13})$, or replace the second profile's coefficient bound by one. At 2048 the estimated tail bounds are below $10^{-23}$ for the slab cost, $0.005$ for the narrow cost and $10^{-12}$ radians for the finite pair's angle.
