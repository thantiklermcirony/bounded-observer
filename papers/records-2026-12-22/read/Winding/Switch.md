[All studies](../../ORDER.md) · [Original source](../../collection/Winding/Switch.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One field that makes a forecast and times its own error

[Guide](README.md) · [Clock identity](Clock.md) · [Field equation](Kinetic.md) · [Reproducible bounds](../../collection/Winding/proof.py) · [Numbers](../../collection/Winding/proof.txt)

The [earlier device](../Inside-Forecast/Carrier.md) used a designed drive and a barrier. Here the only potential is the original determinant potential. The gradient energy already present in the field reverses its exchange with the moving hand at a definite location. The same field supplies a second independent way of timing an interval. The two motions are coupled gravitationally. Their errors can be bounded without solving a fast oscillator step by step.

## 1. Specify the physical question before solving

Take the [four-channel winding solution](Kinetic.md), $r$ constant. Use $y=a_{\rm ref}/a$, $Y=y_i$, $b=a/a_i=Y/y$, $a^{-2}=w y^2$, $w=10^{-7}$, $m=10^{11}$. The reference length unit is 147.76460497 Mpc, and the time unit its light travel time. Use [the previous coefficients](../../collection/Whole/check.py) $A,C,B,R$ with $C_c=C-B>0$. The nominal reference is $D^2=A+C y^3+R y^4$. These inputs are fixed for this exercise. No fit is claimed for the winding solution.

Write $v=\dot q$, $\chi=2\alpha$, $e=4e_\alpha=(\dot\chi^2+m^2\sin^2\chi)/2$. The actual expanding solution satisfies

$$
 \ddot\chi+3H\dot\chi+m^2\sin\chi\cos\chi=0,\quad \dot e=-3H\dot\chi^2,\quad
 \dot v+3Hv=-3wy^2\sin q\cos q,
$$
$$
 H^2=A+e/6+B y^3+R y^4+v^2/3-w y^2\cos^2 q,\qquad
 \dot H=-\dot\chi^2/4-\tfrac32 B y^3-2R y^4-v^2+w y^2\cos^2 q.
$$

The Einstein law is used here. The field changes the geometry used to time its own forecast. Prepare

$$
 60\le Y\le100,\quad 0.05\le v_i\le0.2,\quad
 q_i=\pi/2-\ell,\quad 0.03\le\ell/v_i\le0.04,\quad
 \chi_i=0,\quad\dot\chi_i=\sqrt{12 C_cY^3}.
$$

At $b=2$ use $J_h=8(q_2-q_i)/v_i$ to estimate the time $T$ from $b=2$ to $b=4$. The factor eight is the first volume increase. The alternative $M_h=(q_2-q_i)/v_2$ uses the current speed. Without torque they agree. To make a physical binary comparison set $`\tau_*=8\ell/v_i`$. Then $`J_h>\tau_*`$ exactly when $q_2>\pi/2$. This is a calibrated question set by the launch.

The gradient density is $\rho_g=3\kappa wy^2\sin^2q/2$. Remove ordinary gradient dilution to isolate the transfer

```math
 \mathcal P=\dot\rho_g+2H\rho_g=3\kappa wy^2\sin q\cos q\,v
 =-\left[\frac{d}{dt}(\kappa v^2/2)+6H(\kappa v^2/2)\right].
```

While $v>0$ near the summit, positive $\mathcal P$ means the gradient receives energy from the hand. Negative means it returns energy. Hence the **direction of energy exchange** at the milestone reports the side of the comparison. This can be specified by invariant densities in the prepared comoving frame. It requires no measurement of the sign of a frame-dependent trace. The transfer varies continuously, passes through zero and is reversible. There is no latch or claim of an adaptive decision.

## 2. Control the entire coupled solution

Work to $b=4.001$ to cover small displacements of the endpoints. Then $y\ge14.99$. The baryon term alone bounds the curvature residual, giving $H^2\ge0.99 B y^3$ and $\dot H<0$. Initially $H_i<19$. Integration of $dt=-dy/(Hy)$ gives total time below 2. The central energy decreases from $e_i=6C_cY^3<1800$. The oscillator stays in its original well. The momentum bound below keeps the other variables finite, giving continuation through the indicated interval.

**Central energy.** Set $`c_*=(1-3600/m^2)^{-1/2}`$, so $`|\chi|\le c_*|\sin\chi|`$ and $`|\chi\dot\chi|\le c_* e/m`$. As in [the previous estimate](../Whole/Argument.md), set $J=e+3H\chi\dot\chi/2$. Then $`|J/e-1|\le s_*=3(19)c_* /(2m)`$ and

```math
 \dot J+3HJ=\tfrac32\{\dot H\chi\dot\chi+
 Hm^2\sin\chi(\sin\chi-\chi\cos\chi)\}.
```

The last product without $H$, divided by $e$, has magnitude at most $`4 e_i c_*^3/(3m^2)`$ by $|\sin\chi-\chi\cos\chi|\le|\chi|^3/3$. Use $\int|\dot H|dt\le19$ and $\int Hdt\le\log 4.001$. Since $J_i=e_i$,

```math
 |\log(J b^3/e_i)|\le
 \frac{3}{2(1-s_*)}\left(\frac{19c_*}{m}+
 \log(4.001)\frac{4(1800)c_*^3}{3m^2}\right).
```

Converting from $J$ to $e$ gives $|e b^3/e_i-1|<10^{-9}$ throughout. This controls energy, not its derivative.

**Moving hand.** Put $P=b^3v$. Its derivative is $-3wY^2 b\sin q\cos q$. Using $|\sin q\cos q|\le1/2$ and the duration bound first gives $|P-v_i|<0.012$. Thus the motion is forward. From the energy bound and $wy^2/D^2\le w/(14.99C)$ follows $H>0.999D$. Hence

$$
 \int_1^{4.001} b^{-3}dt\le
 \frac{2(1-4.001^{-3/2})}{3(0.999)\sqrt{C Y^3}}.
$$

Here the limits label the values of $b$. The total advance is less than 0.015, and the initial distance from the summit is at most 0.008. Thus $|q-\pi/2|<0.015$. Substitute this in the torque and integrate $`b\,dt`$ to obtain, up to any $`b_*`$,

```math
 |P-v_i|\le 3w(0.015)\sqrt{Y}\,
 \frac{2(b_*^{5/2}-1)}{5(0.999)\sqrt C}.
```

Consequently $|P/v_i-1|<10^{-4}$ to $b=2.001$, and below 0.00061 throughout. Using the smaller residual $wy^2(0.015)^2$ and $v^2/(3D^2)\le(\max|P|)^2/(3C Y^3)$ yields

$$
 l=0.99999999 < H/D < 1.0001=h.
$$

**Intervention.** Reverse $v$ at the decision while keeping the other data fixed. All instantaneous stresses and $H$ agree. The energy exchange reverses unless zero. The drift bounds apply to $||P|-v_i|$ by total variation of the magnitude. Before the flip the hand advances and afterwards it retreats. To check the angle bound after the flip, its extra retreat from the apex of the trajectory is at most
$(0.2+0.012)2(1.99^{-3/2}-4.001^{-3/2})/(3(0.999)\sqrt{C60^3})<0.004$.
Thus the initial 0.008 plus any retreat still lies below 0.015. The future duration stays within the same bounds. The change is a comparison of two possible states at one instant. No mechanism to perform or repair a reversal is assumed.

## 3. Mark and time the interval with the same field

No knowledge of $a$ is needed to label the following two events given the launch energy. Mark the first times $e=e_i/8$ and $e=e_i/64$. Each is unique since the central energy is strictly decreasing apart from isolated stationary points. By the preceding bounds their log-scale positions differ from $\log 2$ and $\log 4$ respectively by less than $4\times10^{-10}$. Since $H>0.4$, each time shifts by less than $10^{-9}$. Thus the shift in $J_h$ is below $9\times10^{-9}$.

The central field also gives an **independent phase clock**. Unwrap $\phi=\mathrm{atan2}(m\sin\chi,\dot\chi)$. Direct differentiation gives

```math
 \dot\phi=m\cos\chi+\tfrac32H\sin(2\phi),\qquad
 |\dot\phi/m-1|\le1-1/c_*+3(19)/(2m)<3\times10^{-10}.
```

The phase duration $(\phi_2-\phi_1)/m$ between energy marks differs from the original doubling duration by less than $3\times10^{-9}$ including endpoint shifts. The unwrapped phase is independent of the forecast formula, with gravitational coupling to the hand. This estimate concerns elapsed time. A small rate error does not control higher derivatives in a Schwarzian test.

The field supplies the signals. Storing the initial energy, counting cycles, comparing the signals, identifying the comoving frame and reading the transfer have costs. This model contains no device that automatically counts the very large number of cycles or records the answer permanently. It also assumes the start and the calibration of the question.

## 4. Forecast and an unavoidable wrong answer in this family

With $d=\log2$ define

```math
 M_0=\int_0^d\frac{8e^{-3u}}{D(Y e^{-u})}\,du,\qquad
 T_0=\int_d^{2d}\frac{du}{D(Y e^{-u})}.
```

For the scale milestones, $J_h/M_0$ lies between $(1-10^{-4})/h$ and $(1+10^{-4})/l$. Likewise $T/T_0$ lies between $1/h$ and $1/l$. For the energy milestones enlarge these ranges in absolute time by the shifts in §3. At the first energy mark $M_h/J_h=(b^3/8)v_i/P$ with $|b^3/8-1|<10^{-9}$ before reversal.

The [clock theorem](Clock.md) makes $T_0/M_0$ increasing with $Y$. Each integral alone decreases with $Y$. It suffices to enclose endpoints. The [interval calculation](../../collection/Winding/proof.py) uses 2,048 midpoint panels per integral. For each positive integrand $f$, the log slope has magnitude at most 3 and its derivative has magnitude at most 2 by the exponent variance bound. Thus $|f''|\le11f$ and a step of width $\Delta$ incurs relative error at most $11\Delta^2 e^{3\Delta}/24$ against its midpoint term. All bound comparisons use interval arithmetic.

**Uniform result.** On the full preparation family, both $T/J_h$ and $T/M_h$ before reversal lie strictly between 1.003 and 1.007. This includes both choices of milestones and the phase duration. These are conservative error bounds for mathematical solutions. They are not measurements of our universe.

Fix $v_i=0.125,\ell=0.004375$, giving $`\tau_*=0.28`$. In the table the hand uses $J_h$. Values are rounded outwards.

| Initial $Y$ | Hand | Subsequent duration | Energy at decision | Is the later duration over 0.28? |
|---:|---:|---:|---|---|
| 60 | 0.399571–0.399692 | 0.401056–0.401097 | Gradient returns energy | Yes |
| 75 | 0.285430–0.285517 | 0.286779–0.286809 | Gradient returns energy | Yes |
| 76 | 0.279784–0.279869 | 0.281125–0.281154 | Gradient receives energy | **Yes, wrong indication** |
| 77 | 0.274321–0.274404 | 0.275653–0.275682 | Gradient receives energy | No |
| 100 | 0.184875–0.184932 | 0.186044–0.186063 | Gradient receives energy | No |

For **every** $76\le Y\le76.10$, the upper forecast bound at the left end is below 0.279869 and the lower duration bound at the right end is above 0.280569. Thus the incorrect sign survives a continuum of preparations. This is a constructed stress test chosen after examining the equations. The sign is not a universal consequence of observation. A different calibration can move this band.
