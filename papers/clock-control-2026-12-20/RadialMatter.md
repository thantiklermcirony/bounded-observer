# Can a breathing quantum system run the spherical switch?

[Live test](LiveTest.md) · [Spherical source](Charge.md) · [Units](CausalMeter.md) · [Checks](RadialMatter.py) · [Output](RadialMatter.txt)

A pair of particles bound to each other really does produce a spherical transition. Its binding force supplies **half** the integrated stress of the transition. The pair uses up the entire available transition strength of its ground state for a change in mean square radius.

Even this best use of the strength falls short of a literal mass redistribution of the size corresponding to the live test’s scalar charge. For a whole class of weakly gravitating devices the allowed transition is below **0.00149** where the literal redistribution would need **0.5**. There is a second question. Could the *scalar signal alone* still be big enough? We give a necessary budget for that signal, including an explicit place where extra material stress could enter.

## 1. Two different requirements

Measure length in $cT$, time in $T$, mass in Planck masses, energy in $\hbar/T$ and momentum in $\hbar/(cT)$. Put $\epsilon=t_{\rm P}/T$. A rest mass $m$ contributes $m/\epsilon$ to the Hamiltonian. The switch in [LiveTest §2](LiveTest.md) has $K=\pi(1-X)$ and $P=|1\rangle\langle1|$ in the position basis. Its ground and excited states are

$$
 |g\rangle=(|0\rangle+|1\rangle)/\sqrt2,\qquad
 |e\rangle=(|0\rangle-|1\rangle)/\sqrt2,\qquad
 \omega=E_e-E_g=2\pi,\quad P_{eg}=-1/2 .
$$

Test an implementation with these two states stationary under the bare material Hamiltonian, with $g$ a ground state. The dynamics during a run can include backreaction. Preparing $|0\rangle$ costs mean energy $\omega/2$ above the ground before coupling. A passive material transition still needs this preparation for the live test.

* **Moving mass.** In [Charge, equation (1)](Charge.md), the change in the raw second moment per axis is $Q(t)$. A literal realization of $Q=zP$ with rest mass, $z=\pm1$, would need $|Q_{eg}|=1/2$. Here $Q$ is the spherical part of the second moment. The traceless quadrupole of a spherical transition vanishes.
* **Making the scalar source.** The live test actually specifies the charge $-zP\Delta W$ plus a background and an error budget. $W$ convolves six uniform spherical shells of radius $1/120$. Its support ends at $1/20$. The trace of the material stress and this derivative charge can differ by a wave operator in a prescribed pulse. The equivalence outside a completed pulse does not identify these operators at open endpoints. For the comparison in this note assume the device is centred, with no laboratory recoil in these form factors. The mass moment requirement alone cannot rule out every way of making the charge.

## 2. A sharp bound on the mass motion

Take positive masses $m_a$, including any moving supports, with $M=\sum_a m_a$, centre $X_c=\sum_a m_a x_a/M$ and $y_a=x_a-X_c$. Use an isolated nonrelativistic Hamiltonian

```math
 H=\sum_a\frac{\epsilon p_a^2}{2m_a}+V(\{y_a\}),\qquad
 Q=\frac13\sum_a m_a|y_a|^2,\qquad
 \sum_a m_a\langle |y_a|^2\rangle_g\le M d^2.
```

Work internally, with free centre motion removed. The potential acts by coordinate multiplication. Assume the commutators below are valid as quadratic forms and the indicated moments exist. There is no rigid external trap with an omitted mass in this accounting. The radius $d$ is a bound on the ground state's mass weighted root mean square radius. Taking $d=1/20$ is an additional size hypothesis on the entire device.

For a real translation invariant coordinate observable $A$ the energy weighted sum rule is

$$
 \sum_n (E_n-E_g)|A_{ng}|^2
 =\tfrac12\langle [A,[H,A]]\rangle_g
 =\frac{\epsilon}{2}\sum_a\frac{\langle|\nabla_a A|^2\rangle_g}{m_a}.
$$

Insert a spectral resolution for the first equality, with an integral for any continuum. For the second use $[p_{ai},A]=-i\partial_{ai}A$. The centre kinetic term commutes with $A$. This is the usual double commutator argument for an isoscalar monopole sum rule, see [Hinohara](https://arxiv.org/abs/1902.11005) for a broader treatment of energy weighted sums.

Since $\nabla_a Q=2m_a y_a/3$ and every spectral weight is nonnegative,

$$
 \omega |Q_{eg}|^2\le\frac{2\epsilon M d^2}{9},\qquad
 |Q_{eg}|\le\sqrt{\frac{\mathcal C d^3}{9\omega}},\qquad
 \mathcal C=\frac{2\epsilon M}{d}. \tag{1}
$$

This includes coherent excitation of many particles and any normalized target within a degenerate eigenspace. $\mathcal C$ is a compactness diagnostic at scale $d$. Weak gravity there requires $\mathcal C\ll1$. A small value does not guarantee local weakness everywhere.

| Radius bound | Upper bound on $\lvert Q_{eg}\rvert$ even allowing $\mathcal C=1$ | Minimum $\mathcal C$ for $\lvert Q_{eg}\rvert=1/2$ |
| --- | ---: | ---: |
| $1/20$ | 0.00149 | over 113,000 |
| $11/160$ | 0.00240 | over 43,500 |

At $d=1/20$ the necessary mass is $9\omega/(8\epsilon d^2)$ or more, over 28 million Planck masses already at $\epsilon=10^{-4}$. Lengthening the period while keeping the size in units of $cT$ fixed leaves the compactness requirement unchanged. The table diagnoses incompatibility with weak gravity. We have made no extrapolation of the material dynamics into strong gravity.

An excited lower state can have downward transitions. In that case the sum of downward energy weighted strengths must be at least $\omega|Q_{eg}|^2-2\epsilon M d^2/9$ if the lower state obeys the same size bound. This follows by moving all negative terms to the other side. Momentum dependent interactions and independent internal charges require their own commutators.

## 3. A direct test on the frequency band

Use the spherical average of each Fourier transition matrix element at $r=|k|$, set $s=r^2$, and suppress hats except on $W$. For a radial form factor $h(s)$ define its mode norm on $1\le r\le2$ by

```math
 B(h)^2=\frac1\pi\int_1^2 r|h(r^2)|^2\,dr
       =\frac{3}{2\pi}\mathbb E|h(s)|^2,\qquad s\ \text{uniform on }[1,4].
```

Averaging over directions can only reduce this norm. Let $J$ denote the actual scalar source in mass units with the same normalization as [LiveTest §3](LiveTest.md). Assume a time independent source operator in the Schrödinger picture, with it and the comparison $P$ conjugated by the **same** full branch unitary. Then the operator norm of their difference after removing the numerical background is invariant in time. Its band norm must fit 0.02 for a unit duration run. Take an $eg$ matrix element, with the same other degrees of freedom on both sides. Numerical backgrounds and diagonal clock energy give no such element. A necessary condition in either branch is

$$
 B(J_{eg}+z s\widehat W/2)\le0.02,\qquad
 B(J_{eg})>0.88 . \tag{2}
$$

The second bound follows from $B(s\widehat W)>1.8$. The interval lies below the bare gap $\omega$. This is a check on the spatial source operator, independent of a resonant transition rate. Different comparison evolutions, explicit drives and a time dependent cancellation of errors require a new argument.

The rest density average is $`\rho(s)=\sum_a m_a\,\mathrm{sinc}(\sqrt{s}|y_a|)`$. Its off-diagonal element vanishes at zero. For $u=|y|$ use $`\mathrm{sinc}(\sqrt{s}u)=\int_0^1\cos(\sqrt{s}uv)\,dv`$. Differentiating first in $s$ and then in $u$ gives absolute value at most $u/3$ by $|\sin x|\le|x|$. For $A=\partial_s\rho$, the centre correction to its gradients subtracts a mass weighted mean, reducing their weighted sum of squares. Applying the sum rule yields

$$
 |\partial_s\rho_{eg}|\le L=\sqrt{\frac{\epsilon M d^2}{18\omega}}
 =\sqrt{\frac{\mathcal C d^3}{36\omega}},\qquad
 |\rho_{eg}(s)|\le s L . \tag{3}
$$

Use $d=1/20$ and $\mathcal C\le1$ below, giving $L<0.000744$.

### What an isotropic pressure can supply

Suppose the rest density, mass current and symmetric momentum flux $\sigma$ satisfy both local balances $\dot\rho+\partial_i j_i=0$ and $\dot j_i+\partial_j\sigma_{ij}=0$. Write $\sigma_L$ for the $eg$ longitudinal component and $\sigma_T$ for half its transverse trace, averaged over directions. Taking two time derivatives gives $s\sigma_L=\omega^2\rho_{eg}$. Thus a scalar trace with all other corrections $E$ obeys

$$
 J_{eg}=(1-3\omega^2/s)\rho_{eg}+2(\sigma_L-\sigma_T)+E .
$$

The first term has $B\le(3\omega^2-1)L\sqrt{3/(2\pi)}<0.061$. The remaining terms together need **more than 0.819** by (2). A pressure proportional to the identity, as in the prescribed spherical source, has $\sigma_L=\sigma_T$. Spherical symmetry alone permits different longitudinal and transverse stresses. Relativistic energy and momentum corrections must also be counted if relevant.

### A bound even without a pressure law

Let $Y=J_{eg}-\rho_{eg}$ come from a finite complex spatial measure with $`Y_2=\int |x|^2\,d|Y|(x)`$ in the material centre frame. Then $|\partial_sY|\le Y_2/6$ by the same cosine representation. To remove any constant term, fit a slope on the band,

```math
 D(h)=\frac{\mathbb E[(s-5/2)h(s)]}{3/4},\qquad
 |D(h)|\le\sup|h'|,\qquad
 |D(h)|\le\sqrt{8\pi/9}\,B(h).
```

The first inequality follows by subtracting $h(5/2)$ and the second from Cauchy–Schwarz. The shell sum has mean square radius $6/120^2=1/2400$, so $|\partial_s\widehat W|\le1/14400$ and $|\widehat W-1|\le s/14400$. Throughout the band the derivative of $s\widehat W/2$ is at least $(1-8/14400)/2$. Its fitted slope obeys the same lower bound by subtracting its value at the midpoint. Consequently (2) and (3) require

$$
 Y_2\ge6\left[\frac{1-8/14400}{2}-0.02\sqrt{8\pi/9}-L\right]>2.79 . \tag{4}
$$

If confined to $|x|\le1/20$, the **non-rest-density transition** needs total variation greater than 1,116 in Planck mass units. This measures absolute strength including cancellations. It is neither net transported mass nor a universal lower bound on battery energy.

Conservation by itself permits an extra stress $(\partial_i\partial_j-\delta_{ij}\Delta)(-zPW/2)$ of zero divergence. Its negative spatial trace supplies exactly $-zP\Delta W$. Writing this term down freely would put the desired source into the model by hand. Equation (4) quantifies what a microscopic explanation of such a correction must supply.

## 4. A microscopic transition with no fixed trap

Take two equal point masses $M/2$ bound by their separation vector $y$, endpoints $x_\pm=\pm y/2$ in the centre frame. Both masses respond. Let $\mu=M/4$ be the reduced mass and $\nu=\omega/2$. The relative Hamiltonian and oscillator length convention are

$$
 H=\frac{\epsilon p^2}{2\mu}+\frac{\mu\nu^2 y^2}{2\epsilon},
 \qquad y_i=b(a_i+a_i^\dagger),\qquad
 b^2=\frac{\epsilon}{2\mu\nu}.
$$

Use its ground state and $|e\rangle=\sum_i(a_i^\dagger)^2|g\rangle/\sqrt6$. Both states are rotational scalars. The excited state is one radial quantum above the ground. Since $Q=\mu y^2/3$,

```math
 q=Q_{eg}=\sqrt{2/3}\,\epsilon/\omega,\qquad
 Q_{gg}=\epsilon/\omega,\qquad
 Q_{ee}=7\epsilon/(3\omega),\qquad
 d_g^2=3\epsilon/(M\omega).
```

Here $d_g$ is the exact ground state mass radius in (1). Each endpoint has ground state mean square speed $3\epsilon\omega/(4M)$. The energy weighted strength $\omega q^2$ **equals** $2\epsilon M d_g^2/9$. There is no unused strength from the ground. The radial transition is a genuine oscillation of the mass density in a freely evolving superposition.

The two chosen levels do not form a closed switch under this observable. Their diagonal moments differ. Further, $Q$ couples $e$ to the next radial level by $\sqrt{20}\epsilon/(3\omega)$. This follows from $[A,A^\dagger]=4\sum_i a_i^\dagger a_i+6$ for $A=\sum_i a_i^2$. The Gaussian tails also preclude strict compact support.

### Where the reaction force goes

Use spatial Fourier convention $e^{-ik\cdot x}$, $D_\pm=e^{-ik\cdot x_\pm}$, $v_\pm=\pm\epsilon p/(2\mu)$, and anticommutators. Before taking matrix elements set

```math
 \rho=\sum_\pm (M/2)D_\pm,\quad
 j_i=\sum_\pm (M/2)\{v_{\pm i},D_\pm\}/2,\quad
 \sigma^K_{ij}=\sum_\pm (M/2)\{v_{\pm i},\{v_{\pm j},D_\pm\}\}/4 .
```

The force on the positive endpoint in mass units is $-\mu\nu^2 y$. The momentum equation for these kinetic terms has the residual $2i\mu\nu^2 y_i\sin(k\cdot y/2)$. Transmit the force along the straight segment joining the particles,

```math
 \sigma^V_{ij}=-\mu\nu^2 y_i y_j
 \int_{-1/2}^{1/2}e^{-i\lambda k\cdot y}\,d\lambda .
```

Contracting with $ik_j$ cancels that residual exactly. Together with $`\dot D_\pm=-ik_i\{v_{\pm i},D_\pm\}/2`$ this proves both mass and momentum balances. The straight segment specifies a stress convention for an instantaneous central interaction. Its divergence is fixed by the force. An independent divergence free addition is not fixed.

### Finite wavelength calculation

Put $u=b^2 r^2/4$, $h=e^{-u/2}$ and $`I(u)=\int_0^1 e^{-ut^2/2}\,dt`$. The oscillator gives the characteristic matrix element

$$
 D(c)=\langle e|e^{-ic\cdot y}|g\rangle
     =-b^2 |c|^2 e^{-b^2 |c|^2/2}/\sqrt6 .
$$

This follows by normal ordering the exponential. For the potential stress integrate $\mu\nu^2\partial_{c_i}\partial_{c_j}D(c)$ at $c=\lambda k$. For the kinetic term the ordered pair of momenta acts as $e^{-ic\cdot y}(p_i-c_i/2)(p_j-c_j/2)$ at $c=\pm k/2$. Use $p_i g=i y_i g/(2b^2)$ and differentiate $D$ again. The result for the transition is

```math
 \begin{aligned}
 \rho_{eg}&=-q r^2 h/2,\\
 \sigma^K_L=\sigma^K_T&=-\nu^2 q(1+u/2)h,\\
 \sigma^V_L&=-\nu^2 q(1-u/2)h,\qquad
 \sigma^V_T=-\nu^2 q(h+I(u))/2 .
 \end{aligned}
```

In particular $r^2\sigma_L=\omega^2\rho_{eg}$, and at zero momentum the kinetic and binding terms each contribute $-\nu^2q\delta_{ij}$. Omitting the bond loses half the integrated transition pressure. Every stress here has the form of an identity plus a longitudinal tensor, so the transverse traceless projection of **this transition** vanishes.

For a leading scalar trace using rest mass and this flux the result is

```math
 J^{(0)}_{eg}(r)=-q r^2 h/2+\nu^2 q[(5+u)h+I(u)]. \tag{5}
```

Its zero momentum value is $3\omega^2q/2$, whereas the derivative port vanishes there. At $r=\omega$ it approaches $\omega^2q$ to relative order $\epsilon\omega/M$ for slow motion. Agreement with a small spherical moment on the light cone does not fix the live band operator.

The mass balance here transports rest mass. Internal energy has a separate accounting. For example, assigning half of $H$ to each endpoint with symmetric ordering adds $`\epsilon\{H,\cos(k\cdot y/2)\}/2`$ to the energy density in mass units. Since $E_g=3\omega/4$ and $E_e=7\omega/4$ this adds $(5\epsilon\omega/4M)\rho_{eg}$ to (5). It integrates to zero in the transition. This illustrates one allocation of binding and kinetic energy. We have not constructed a symmetric relativistic stress tensor or a finite speed binding field. In particular the balances above apply to the rest mass convention, and additional energy transport and corrections to the momentum flux would need their own derivation.

## 5. Size of the effect

Take $\epsilon=10^{-8}$, $M=10^{-3}$ and $\omega=2\pi$. This is a dimensionless calculation with an ideal spring. The ground state mass radius is about 0.00219 and the endpoint root mean square speed is $0.00686c$. The compactness diagnostic at that radius is about $9.15\times10^{-9}$. The transition moment is $1.30\times10^{-9}$, and the band norm of (5) is about $5.2\times10^{-8}$ against a required value over 0.88. Even selecting the favorable sign leaves essentially the entire target matrix element unmatched.

The [check](RadialMatter.py) uses rational bounds for the inequalities, oscillator matrix elements and independent quadratures for the bond and band examples. No experimental data enter. The central result is the conditional obstruction (1) with a saturating example and the separate requirements (2)–(4) on an actual scalar source. This excludes a weak, compact ground state implementation by the specified rest mass transfer. It leaves open a microscopic source of transverse stresses, an active controller with a different spectrum, or a redesigned test sensitive to much smaller charges.
