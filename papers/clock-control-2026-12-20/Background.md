# Does the clock's own mass hide its signal?

[Guide](Clocks-That-Weigh.pdf) · [Local medium](LocalSignal.md) · [Pressure receiver](PressurePort.md) · [Moving matter](Mobile.md) · [Radio comparison](LightTest.md) · [Calculation](Background.py) · [Output](Background.txt)

A sign-independent mass can reverse the sign of a measurement. It shifts the operating point of the receiving tags. In the two-shell design a change of about 138 Planck masses produces a half turn even as the metric can be arbitrarily weak.

**[P] Three results in the effective model.** A third shell cancels the entire static phase from any interior mass. A finite-energy preparation implements the required static background for the duration of the experiment, despite an infrared obstruction to an infinite-range ground state in the original Fock space. Finally a freely recoiling quantum mass coupled to the same field changes the expected sign score by less than $1.1\times10^{-7}$ for one set of scales. This last estimate includes the reciprocal force, sign-dependent motion and possible entanglement.

The mass in the recoil estimate is an additional translating density. The clock susceptibility remains fixed in the laboratory. This distinction matters for [Mobile](Mobile.md). Section 6 gives a separate conditional classical estimate with moving clock material. Section 7 identifies what remains for gravity.

## 1. Add the mass before loading the clocks

Use time in periods, length in light travel distances per period, energy in $\hbar/T$, mass in Planck masses and $\epsilon=t_{\rm P}/T$. Start with the scalar endpoint of [LightTest](LightTest.md), $\kappa=\sqrt{4\pi}$. A static density $\rho$ of total mass $m$ has rest energy $m/\epsilon$ and interaction **energy** $+\kappa\int\rho\phi$ in the convention of [PressurePort](PressurePort.md). The exterior potential energy of a unit test mass is then $-m/R$.

In the rotated coordinates of [LocalSignal](LocalSignal.md), let $X=(\psi,u)$, $y=\lambda\psi+b u$, $b^2=1-\lambda^2$, $\phi=\psi-\lambda y$ and $\omega=2\pi$. For comparison allow both possible choices of field for the added mass,

$$
 P_\chi X=\psi-\chi\lambda y,\qquad
 P_\chi=(1-\chi\lambda^2,-\chi\lambda b),\qquad \chi=0,1 .
$$

Use $\chi=1$ for the scalar that couples to the pressure port. The choice $\chi=0$ adds a direct mass source to the wave variable of Mobile. The two choices have different contact energies. Both have pointwise $`\|P_\chi\|\le1`$. The static part of the Hamiltonian, omitting rest energy, is

$$
 \tfrac12\langle X,VX\rangle+\kappa\langle \rho,P_\chi X\rangle
 =\tfrac12\int (|\nabla\psi|^2+\omega^2 y^2)+
       \kappa\int \rho(\psi-\chi\lambda y).
$$

Vary $\psi$ and $y$ independently, which is possible since $b$ stays away from zero. With $G_0=(-\Delta)^{-1}$ the stationary solution and its energy are

```math
 \psi_*=-\kappa G_0\rho,\quad y_*=\chi\kappa\lambda\rho/\omega^2,\quad
 u_*=(y_*-\lambda\psi_*)/b,\quad
 E_*=-\frac{\kappa^2}{2}
 \left(\langle\rho,G_0\rho\rangle+
       \frac{\chi^2}{\omega^2}\|\lambda\rho\|_2^2\right).
 \tag{1}
```

These are finite energy statements for bounded compact densities. In particular it is insufficient to add only the exterior Coulomb field while retaining the old oscillator coordinates. Load the sign-dependent displacement of LocalSignal **relative to (1)**. In the central region $\delta\psi_i=0$, $\lambda\delta y_i=-z\sqrt\pi W$ and both initial velocities are zero. The potentially large cross energy $-\chi\kappa\int\rho\lambda\delta y_i$ cancels $`\omega^2\int y_* \delta y_i`$. The total loading energy above equilibrium is exactly that of LocalSignal. All linear terms about (1) cancel. Consequently both the time-dependent difference and the quantum covariance are the original ones, including clock backreaction.

The absolute fields and the stress tensor have lost the original sign symmetry. For example $`|\nabla(\psi_*+z\delta\psi)|^2`$ has a term $`2z\nabla\psi_*\cdot\nabla\delta\psi`$. A mobile mass also feels the force of the sign-dependent field. Subtracting a mean from an instrument cannot remove either effect.

## 2. A finite preparation in the actual vacuum representation

Take a spherical density inside radius $d\le0.06$. Outside it $`\psi_*=-m/(\kappa r)`$. Keep the equilibrium mean to $L=6$ and $`u=u_*`$ everywhere, with zero initial velocities. On $`L<r<2L`$ multiply $`\psi_*`$ by $2-r/L$, then set it to zero. This piece is harmonic on the annulus. The complete initial position $X_L$ is square integrable and in the energy form domain. Thus $`\|V^{1/4}X_L\|<\infty`$ and a finite coherent displacement of the coupled vacuum exists. The common background is a preparation choice. It need not be made by a compact operation on a single point clock.

The squared gradient energy outside $L$ changes from $m^2/(2L)$ to $m^2/L$, giving

```math
 E[X_L]-E_*=\frac{m^2}{2L},\qquad
 \tfrac12\langle X_L,VX_L\rangle=-E_*+\frac{m^2}{2L}.
 \tag{2}
```

The first expression uses the Hamiltonian with mass coupling and the second counts the positive field and clock energy before adding that coupling. There is no compensating material shell. The taper starts moving. However, the largest detector radius plus the read end time is $4.04+1.51<6$. By the energy cone of LocalSignal, the entire measurement has exactly its stationary-background statistics. A larger apparatus or longer waiting time requires a larger preparation. The energy in (2) does not account for the controller, matter preparation or reset.

**Why a cutoff matters.** With $\rho=m w$ of integral $m$, and $w$ smooth or the ball of section 5, the mean number in this common displacement alone is

```math
 N_L=\tfrac12\langle X_L,\sqrt V X_L\rangle
     =\frac{m^2}{\pi}\log(L/d)+O(1)
     \qquad (L\to\infty,\;m,d\text{ fixed}).
 \tag{3}
```

First replace $V$ by $V_0=\mathrm{diag}(-\Delta,0)$. The jumps in the radial derivative give $-\Delta\psi_L=-\kappa m(w+\nu_L-2\nu_{2L})$ with $\nu_R$ the uniform probability shell. With Fourier transform $`\int e^{-ik\cdot x} w(x)\,d^3x`$, the number for $V_0$ is

$$
 \frac{m^2}{\pi}\int_0^\infty
 \left|\widehat w(k)+\mathrm{sinc}(kL)-2\mathrm{sinc}(2kL)\right|^2\frac{dk}{k}.
$$

Below $1/L$ the bracket is $O((kL)^2)$. Between $1/L$ and $1/d$ it is $1+O((kd)^2+1/(kL))$. The high frequency remainder is uniformly integrable in $dk/k$.

To bound the difference, write $`V=V_0+C^*C`$ with $CX=\omega y$. The positive form $\sqrt V-\sqrt{V_0}$ on $(\psi_L,0)$ is at most

```math
 \frac{\omega^2}{\pi}\int_0^\infty t^{1/2}
      \|\lambda(-\Delta+t)^{-1}\psi_L\|_2^2\,dt.
```

This follows from the square-root resolvent integral and
$`R_0-(V+t)^{-1}=R_0 C^*(1+C R_0 C^*)^{-1}C R_0`$, $R_0=(V_0+t)^{-1}$. The Yukawa kernel acting on $|\psi_L|\le m/(\kappa r)$ is bounded by $m/(\kappa\sqrt t)$, using $(1-e^{-\sqrt t r})/(tr)$ for the convolution with $1/r$. At large $t$ use $`\|\psi_*\|_\infty/t`$. Both integrals converge since $\lambda$ is compact. The $`u_*`$ part is fixed and its cross term is bounded by Cauchy–Schwarz in the same positive form. This proves (3).

In the infinite stationary solution the $1/k^2$ tail at small momentum gives an infinite displacement norm already for $V_0$, hence for $V$ by the same lower comparison. Indeed the comparison embeds the displacement form domain continuously into the homogeneous spatial half-derivative norm on the wave component. This extends by completion to finite-norm displacements. Equivalently, if the linear-source Hamiltonian attained its completed-square minimum on a Fock vector, on every spectral interval away from zero the annihilators would have the equilibrium coherent eigenvalues. Such a Fock vector requires a square-integrable eigenvalue function. There is no such ground vector for $m\ne0$. This is the familiar [infrared issue for a linear source](https://doi.org/10.1007/s00023-003-0145-5). Equation (2) and finite propagation give a finite alternative for this observation.

## 3. A static phase and its exact removal

Let $a=0.1$, $h\ge0$ of unit integral supported in $[1.49,1.51]$, $F=(f,0)$ with the receiver outside the material. Add $aZh(t)\langle F,X\rangle$ to the Hamiltonian. Write the two means of the spacetime average as $C-z\mu$, with $4<\mu<6$, variance $v$, and average the recorded sign score over fair choices of $z$. The tag reads the sine of the **total** phase. Consequently

$$
 \mathbb E S=e^{-2a^2v}\sin(2a\mu)\cos(2a C).
 \tag{4}
$$

Thus a perfectly repeatable common field can make the mean sign score zero or negative. Translating the output signs after the run does not implement an analog subtraction inside the sine. A calibrated tag rotation through the negative common phase does.

For a normalized volume shell $f_j$ set $`v_j=\int f_j(x)/|x|\,d^3x`$. With the two shells of LocalSignal, $`2a C=-2am(v_1-v_2)/\kappa=-0.0228125\,m`$ radians. The uncalibrated factor in (4) has period $275.43$ Planck masses. This uses ordinary mass units, independent of the small metric scale $\epsilon m/d$. With a bare field preparation the phase can differ even more. For a free wave field with a compact spherical mass switched on from zero at time zero, only the inner shell is behind the whole initial front at the read time. The phase is then $-2am v_1/\kappa$. This last illustration omits any clock loading of the propagator.

For the three shells of [PressurePort](PressurePort.md) choose

$$
 f=f_1-w_f f_2+(w_f-1)f_3,\qquad
 w_f=(v_1-v_3)/(v_2-v_3)=2.17154887\ldots .
$$

Now $\int f=\int f/R=0$. The radial Newton kernel gives $G_0 f=0$ on the entire central hole. Hence $C=0$ for **every interior static mass distribution**, even one displaced from the centre. Exterior static mass beyond the third shell also drops out. A mass in the receiver annulus, such as a support for a tag, still needs calibration. The covariance bound $v<0.39$ and the unchanged signal imply
$\mathbb E S>e^{-0.0078}\sin(0.8)>0.71178$.

There is a further rejection of slow backgrounds. For any outgoing spherical mean $B(t-R)/R$, its constant and linear retarded histories both vanish in this reading. Define the signed measure $d\nu(R)=4\pi R f(R)dR$ and $`H(s)=\int(R-s)_+\,d\nu(R)`$. Both zeroth and first moments vanish. Since the three disjoint lobes have signs $+,-,+$, $H$ starts at zero with zero slope, is convex on the first and last lobes, and concave between them including the middle lobe. It is nonnegative everywhere. Integrating twice and averaging in time gives the sharp bound

```math
 \left|\int h(t) B(t-R)\,d\nu(R)\,dt\right|
 \le \tfrac12\left(\int R f(x)\,d^3x\right)\sup|B''|
 <1.019\,\sup|B''| .
```

Equality in the first inequality is possible for constant second derivative. This statement concerns smooth outgoing backgrounds, excluding a wave front crossing the shells. A common random phase also needs control. For a residual rms phase $\delta$ in radians, independent of the preparation sign with fixed $\mu,v$, the score loss is at most $\delta^2/2$ by $1-\cos x\le x^2/2$.

## 4. A moving quantum mass and a bounded measurement

Keep the clocks and their susceptibility fixed. Give a separate spherical mass profile $mw_Y(x)=m w(x-Y)$ a free centre with momentum $p$, and let it feel the entire measured scalar. Include its reaction on that field. Assume $w$ is normalized, nonnegative, compact and in $H^1$. Write $\Phi(G)=\langle G,X\rangle$ for the position field of the coupled medium, $H_L=d\Gamma(\sqrt V)$ for its vacuum-subtracted energy, and use the following effective Hamiltonian on centre, medium and tag,

```math
 H(t)=H_{\rm lab}+aZh(t)\Phi(F),\quad
 H_{\rm lab}=H_L+D(p)+\kappa m\Phi(P_\chi^* w_Y),\qquad
 D(p)=\sqrt{(m/\epsilon)^2+p^2}-m/\epsilon .
 \tag{5}
```

This extended density is simultaneous in a chosen frame. Its charge is prescribed by rest mass. Velocity corrections to the relativistic trace and the motion of the susceptibility are separate physical issues. We prove an estimate for (5), including its sign-dependent forces. There is no use of sign symmetry of the full motion.

Prepare a product of the centred packet, the tagged read state, and the finite coherent state of sections 1–2 loaded for $\rho=m w$ with the sign displacement. Use the same initial state in a reference dynamics replacing $w_Y$ by $w$, still evolving $D(p)$. The reference has exactly the statistics of section 3. Let $T_f=1.51$, $`s(t)=\||Y|\Psi_t\|`$ in the **actual** dynamics, and $S_0$ denote the reference score. Then

```math
 \boxed{|\mathbb E S-\mathbb E S_0|
 \le 2a\kappa m\,\|V^{-1/2}F\|\,\|\nabla w\|_2
                       \int_0^{T_f}s(t)\,dt .}
 \tag{6}
```

The three-shell geometry gives $`\|V^{-1/2}F\|^2=\langle f,G_0 f\rangle<0.17`$.

**Proof.** Propagate the final tag Pauli observable backwards under the reference Hamiltonian from $T_f$ to $t$, calling the result $O_t$. Its off-diagonal blocks are adjoint Weyl operators up to numerical phases, since the two conditional kicks have opposite signs and all linear field commutators are central. Commuting a time-$`t`$ position field with either block uses only the coefficient of its conjugate momentum in the Weyl exponent. Up to a sign the resulting scalar multiplier for smear $G$ is $2a\langle G,\xi_t\rangle$, where

```math
 \xi_t=\int_t^{T_f} h(r)
       \frac{\sin((r-t)\sqrt V)}{\sqrt V}F\,dr,\qquad
 \|\xi_t\|_2\le\|V^{-1/2}F\| .
```

The reference centre factors out of $O_t$. Thus $`G=P_\chi^*(w_Y-w)`$ is admissible as a multiplication operator in $Y$. At fixed $Y$, $`\|G\|_2\le |Y|\|\nabla w\|_2`$. Differentiate $\langle\Psi_t,O_t\Psi_t\rangle$. The only term is the commutator with the difference between the two mass couplings. The off-diagonal matrix norm uses the larger block norm, with no factor from the two blocks. Cauchy–Schwarz on the actual centre distribution and time integration prove (6). The argument works on either preparation, even when the centre becomes correlated with the field and tag.

This choice of observable avoids bounding the full state difference by a large common interaction energy. More generally, for any additional centre or material density error $\delta\rho$ commuting with the reference field and tag, the same estimate replaces $`m\|\nabla w\|_2 s(t)`$ by $`(\int\|\delta\rho(t,x)\Psi_t\|^2d^3x)^{1/2}`$. The statement assumes the extra interaction is $`\kappa\Phi(P_\chi^*\delta\rho)`$, and that the reference evolution of the other material coordinates factors out of $O_t$. A density built from the very clocks in $X$ need not commute.

## 5. A finite recoil and energy bound

Here are bounds for the right side of (6) without any assumption about the packet after the start. Let $l=10^{-4}$ bound $|\lambda|$ and define

```math
 D_w=\langle w,G_0 w\rangle+l^2\|w\|_2^2/\omega^2,\quad
 A_w^2=\|w\|_2^2+l^2\|\nabla w\|_2^2/\omega^2,\quad
 B_w^2=\tfrac12\|\nabla w\|_2 A_w,\quad
 U=\kappa m\sqrt{D_w}.
```

Completing the static square in (1) gives $`\|V^{-1/2} P_\chi^* w_Y\|^2\le D_w`$ uniformly in $Y$. The sum of the corresponding squares for the three derivatives of $w_Y$ is at most $A_w^2$ since $`\sum_j\langle\partial_j w,G_0\partial_j w\rangle=\|w\|^2`$. Also $`\sum_j\|V^{-1/4}P_\chi^*\partial_j w_Y\|^2/2\le B_w^2`$ by spectral Cauchy–Schwarz.

For a real smear $G$, write $\Phi(G)$ as annihilator plus creator with one-particle vector $V^{-1/4}G/\sqrt2$. Its absolute expectation is at most $`\sqrt2\,\|V^{-1/2}G\|\sqrt{\langle H_L\rangle}`$ and its norm on the state is bounded by the same expression plus $`\|V^{-1/4}G\|/\sqrt2`$. Apply at fixed $Y$ and integrate. In particular the linear couplings are infinitesimally operator bounded relative to $H_L+D(p)$, and

$$
 \mathcal E(t)=\langle H_{\rm lab}\rangle_t+U^2
           \ge \tfrac12\langle H_L\rangle_t+\langle D(p)\rangle_t .
$$

The derivative of $\mathcal E$ is just the work of the detector. The tag drive commutes with all the position couplings. The absolute mean of the momentum field smeared by $ZF$ is bounded by $`\sqrt2\|F\|\sqrt{\langle H_L\rangle}`$. Thus $`|\mathcal E'|\le2a h(t)\|F\|\sqrt{\mathcal E}`$. Use $s_0=s(0)$, $`p_0=\||p|\Psi_0\|`$, $E_i<2.15\times10^{14}$ from LocalSignal, and $E_b=U^2/2+m^2/(2L)$ from (2). The initial field energy is at most $(\sqrt{E_b}+\sqrt{E_i})^2$ by the triangle inequality. It follows that

```math
 \sqrt{\mathcal E(t)}
 \le E_c:=\sqrt{\frac{\epsilon p_0^2}{2m}+
                    (\sqrt{E_b}+\sqrt{E_i}+U)^2}+a\|F\|.
```

The force is the derivative of the mass coupling with respect to $Y$ with reversed sign. The vector field norm bound above gives an rms force at most
$F_c=\kappa m(2A_w E_c+B_w)$. Integrating the Heisenberg equations for momentum and position, using $|\partial_p D|\le\epsilon |p|/m$, gives

```math
 \||p|\Psi_t\|\le p_0+F_c t,\qquad
 s(t)\le s_0+\frac{\epsilon}{m}\left(p_0 t+\tfrac12 F_c t^2\right).
 \tag{7}
```

For domain control one can start with smooth smears and smooth temporal weights, use the common free domain and differentiate as forms. The centre derivatives follow also by finite differences of translations in momentum or position with the same uniform bounds. The estimates extend by approximation in $H^1$ for $w$ and in the field and inverse energy norms for $F$. For the step-edged shells the momentum-field **mean** estimate is a form limit. It does not require a finite momentum-field vacuum variance. Smooth approximations of the compact time weights with unit integral give the same bounds.

**Example.** Take the parabolic ball
$`w=15(1-r^2/d^2)_+/(8\pi d^3)`$ with $d=0.06$. Direct radial integration gives

```math
 \|w\|^2=\frac{15}{14\pi d^3},\quad
 \|\nabla w\|^2=\frac{45}{4\pi d^5},\quad
 \langle w,G_0 w\rangle=\frac{10}{7\cdot4\pi d}.
```

Use $m=10^8$, $\epsilon=10^{-30}$, and an isotropic minimum-uncertainty Gaussian with $s_0=10^{-18}$ and $p_0=3/(2s_0)$. The [numbers](Background.txt) give $E_b<1.20\times10^{17}$, $F_c<2.40\times10^{19}$, $s(T_f)<1.30\times10^{-18}$ and, integrating (7) in (6),

$$
 |\mathbb E S-\mathbb E S_0|<1.1\times10^{-7},\qquad
 \mathbb E S>0.71 .
$$

The rest energy is $10^{38}$ in these units. The static dimensionless potential obeys
$`\kappa\epsilon\|P_\chi X_*\|_\infty\le\epsilon m[15/(8d)+\kappa^2 l^2\|w\|_\infty/\omega^2]<3.13\times10^{-21}`$. These are illustrative scales, with no claim of practical construction or of a pointwise bound on the full quantum metric.

With fixed profiles, $m\ge1$, and $s_0=\sqrt{\epsilon/m}$, (6)–(7) give a sufficient error scaling
$O(\sqrt{\epsilon m}+\epsilon m^2)$ at fixed read time. Taking $\epsilon m^2\to0$ works even for some increasing masses. Small compactness $\epsilon m/d$ alone need not make this particular bound small. The scaling is sufficient, with no converse claimed.

## 6. If the clocks ride on the common mass

Here is a separate **classical conditional estimate** with co-moving labels. Use the spherical stream, annular clock preparation and notation of [Mobile](Mobile.md). Add $-g_a\psi(X_a)$ to the proper-time integrand, $g_a=\kappa\epsilon M_a$, where $M_a$ is rest energy per initial label volume. Then in the source and force equations replace $q_a$ by $q_a+g_a$, and in the material inertia replace $m_a$ by $m_a+g_a\psi$. These changes follow by varying the same added action. They preserve stress exchange. The oscillator equation is unchanged. This choice is $\chi=0$ for the rest coupling.

Set $\rho_0=\epsilon M_a$, $`m=\int\rho_0\,d^3a`$. Prepare $`\psi_*`$ of (1) with density $\rho_0$ and offset $`u_{*,a}=-\lambda_a\psi_*(a)/b_a`$. Add the Mobile displacement of $u$, with the same $Q_i$ and zero velocities. The offsets are a static solution only for fixed positions. A free label now feels the initial force including both $`-g_a\nabla\psi_*`$ and $`-q_a\nabla\psi_*`$. The second changes sign.

Assume smooth radial evolution on $0\le t\le1$ with speed at most $v=10^{-7}$ and spatial inverse volume Jacobian at most two. Take $\epsilon=10^{-30}$, $m=10^6$, $`r_*=0.061`$, $V_a=4\pi(0.05)^3/3$. As in Mobile the density is constant to $0.05$ and tapers outside, so $`\|\rho_0\|_\infty\le m/V_a`$. Support remains inside $`r_*`$. **These trajectory bounds are hypotheses for the new force law.** The no-crossing estimate for the uncharged model does not prove them.

For a source supported in the ball, the absolute retarded potential through unit time is at most $`r_*^2/2`$ times its spacetime sup norm, by integrating $1/(4\pi|x-y|)$ over the ball. Write the field as the static solution plus retarded waves of the change in rest source and the oscillator source. Put

```math
 U_0=\frac{\kappa r_*^2 m}{2V_a},\qquad
 C_q=\omega^2 r_*^2,\qquad Q_0=2\times10^4 .
```

The static term is at most $U_0$. The change in the rest source produces at most $3U_0$ by the Jacobian bound and $d\tau/dt\le1$. The oscillator wave is at most $C_q\sup|Q|$. In the co-moving oscillator equation the driving field is $`\psi(X_a)-\psi_*(a)`$, bounded by $5U_0+C_q\sup|Q|$. For
$D_Q=\sup|Q(t,a)-Q_i(a)\cos(\omega t)|$ the proper-time solution gives

$$
 D_Q\le Q_0\omega(l^2+v^2)
     +l^2(1+\omega)[5U_0+C_q(Q_0+D_Q)] .
$$

Indeed $`Q=\lambda^2(\psi(X)-\psi_*(a))+\lambda b(u-u_*)`$. The free cosine uses $\omega b\tau$, with $|b\tau-t|\le l^2+v^2$, and the driven oscillator has sine kernel of absolute integral at most $\omega\lambda^2$ after multiplication by $\lambda b$. Thus $D_Q<4.7$. Also $\kappa\epsilon\sup|\psi|<1.8\times10^{-22}$, so the added potential cannot change the sign of the material rest inertia in this calculation.

On the inner receiving shell the retarded root for label radius $a$ and direction cosine $w$ obeys $s-wR(s,a)=t-r$, where $R$ is the actual label radius. This root lies in $(0,1)$ and differs from $t-r+wa$ by at most $v$. The proper-time weight $\sqrt{1-\dot R^2}/(1-w\dot R)$ differs from one by at most $2v$. Apply [Mobile, equation (7)](Mobile.md) to both source terms. Relative to the static mass plus the fixed free cosines, the errors of the inner reading satisfy

$$
 |\delta Y_m|\le\frac{2vm}{0.96\kappa},\qquad
 |\delta Y_q|\le\frac{\pi V_a}{0.96}
       [D_Q+Q_0(2+\omega)v] .
$$

The outer shells see only the initial static mean. Their combination removes the complete static phase as before. The sum of the two errors is below $0.068$ using the unrounded $D_Q$ bound. This is a conditional tolerance for a classical pressure signal with a co-moving rest charge. Neither the regularity and motion hypotheses nor a quantum noise estimate for this stream follow from (5).

## 7. How far a gravity inference can go

**The coupling matters twice.** For illustration take a scalar Newton fraction $\sigma\in(0,1]$ with universally scaled linear scalar coupling $\kappa\sqrt\sigma$. Hold the stipulated physical pressure and receiver stress scales fixed. One consistent family of test media uses $\lambda_\sigma=\sqrt\sigma\lambda$, $Q_{i,\sigma}=\sqrt\sigma Q_i$, $a_\sigma=\sqrt\sigma a$ and retunes the kinetic coefficient to $(1-\sigma\lambda^2)^{-1}$. The oscillator loading energy is unchanged. The relative error bound of LocalSignal only decreases as $\sqrt\sigma l$ decreases, so $4\sqrt\sigma<\mu_\sigma<6\sqrt\sigma$. The variance bound is unchanged. For the stationary calibrated model

$$
 e^{-0.0078\sigma}\sin(0.8\sigma)
 \le \mathbb E S_\sigma \le \sin(1.2\sigma).
$$

If the same unscreened massless response applies at solar and device scales, [LightTest](LightTest.md) gives the conditional radio window $0\le\sigma\le1/80000$. At its upper edge the score here is roughly $10^{-5}$ to $1.5\times10^{-5}$. The 256-run protocol designed for the pure scalar endpoint loses its stated guarantee. As a scale comparison, for this edge value alone, a threshold of $5\times10^{-6}$ and $1.6\times10^{12}$ independent binary trials give either Hoeffding error below $3.1\times10^{-6}$ against a zero mean if total absolute bias is below $10^{-6}$ in both models. No such bias control or data are available. Arbitrarily smaller fractions remain possible. A fixed unretuned material or a different response of the tensor sector requires another analysis.

**What remains.** Equations (1)–(7) establish background control in a scalar field model. The following changes have independent physical content.

* The pressure port is a specified extra stress response. Adding the rest charge to the wave does not turn the even material stress of Mobile into its odd oscillator source. A universal coupling needs the metric variation of the full action.
* Translating a common density is weaker than translating, deforming and timing the entire clock medium. In (5) the fixed susceptibility can exchange momentum with its support. A moving susceptibility can change both the measured mean and the quantum covariance.
* The rest charge in (5) omits the trace of the support, kinetic corrections, the changing internal energy and any nonlinear field contribution. An energy in units of $\hbar/T$ enters a mass budget multiplied by $\epsilon$. This suppresses some integrated charges in the example. A small integrated energy alone gives no bound on a local operator, its derivatives or its commutator with the detector.
* A detector with its own moving masses, fluctuating phase or other sign channel needs a bound on those effects. Calibration of a static phase and cancellation of its first time derivative do not establish a null in an interacting tensor theory.

[MetricBody](MetricBody.md) takes the full variation for a different action. The useful conclusion is that a common long-range field need not erase a pressure signal. The preparation, the choice of receiver and an explicit estimate of the motion all enter that statement.
