[All studies](../../ORDER.md) · [Original source](../../collection/Selection/Vacuum.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does the minimum quantum energy prepare the growing density mode?

[Chapter guide](README.md) · [Classical selection](Attractor.md) · [Field action](../Return-Field/Dynamics.md) · [Linear split](../Structure/Split.md) · [Calculation](../../collection/Selection/vacuum.py) · [Output](../../collection/Selection/vacuum.txt)

**One plausible prescription fails.** In the finite set of scalar modes below, choose the instantaneous ground state of a regular positive oscillator for the phase perturbation. From $1+z=10600$ to today its root mean square density contrast falls below **0.11 times** the initial value. Starting with the same density variance, the classical growing preparation of [Structure](../Structure/Bound.md) gives **more than 5,278 times** the initial value. The reason is a correlation. The quantum state populates almost opposite initial values for the two variables whose sum survives expansion.

There is a sharp price for changing this answer at fixed initial density variance. In units of that oscillator's initial excitation energy, the least mean occupation that recovers the growing preparation's **final variance** lies between $2.00\cdot10^{15}/k_0^4$ and $2.02\cdot10^{15}/k_0^4$ per independent real harmonic. The number depends on the Hamiltonian convention and the specified comparison. It is neither an observed particle count nor a lower bound on the gravitational energy of the universe.

This is a **conditional finite-mode quantization** of the linear perturbations about the specified classical solution. We add canonical commutation relations, a cosmic-time Hamiltonian convention and a state prescription. The [earlier vacuum-stress example](../Quantum-Initial/Vacuum.md) studied a different semiclassical model. The [rotor calculation](../Return-Field/Rotor.md) quantized homogeneous variables only. Neither fixes the states used here.

## 1. Reduce the constraints before choosing a vacuum

Use the [closed background](../Return-Field/Repair.md) with $c_m=2$, hence $\kappa=4K$. Work per real harmonic $Y_n$ normalized by $`\int_{S^3}Y_n^2\,d\mathrm{vol}_\gamma=1`$ on the unit sphere. Put

$$
 \ell=n(n+2),\quad k_0^2=10^{-7}\ell,\qquad k=k_0 y,\quad
 y=a_0/a,\qquad 2\le n\le94867\quad(k_0\le30).
$$

This excludes the exceptional homogeneous and dipole constraints. Use $H=\dot a/a$, $v=\dot\alpha$, $s=m\sin\alpha$, $\omega=m\cos\alpha$, $J=v^2+s^2=2e$ and $m=10^{11}$. The potential per $\kappa$ is $V=s^2/2$. Dots denote cosmic time. The background obeys $\dot H=-v^2$, $\dot v=-3Hv-s\omega$ and $V_{\alpha\alpha}=\omega^2-s^2$.

First use the longitudinal coordinates of [Scalar §1](../Structure/Scalar.md), retaining **both** scalar degrees of freedom. Write $q_0,p_0$ for the raw phase and normal phase-speed perturbations, $r$ for the longitudinal marker displacement potential and $\Psi$ for the spatial metric potential. Subscript 0 here denotes raw data. Apply [Split §2](../Structure/Split.md) and write $q,p,P$ for its hatted, marker-subtracted variables,

$$
 q_0=q+v\tau,\quad p_0=p+\dot v\tau,\quad
 \Psi=P+r-H\tau,\quad \tau=3\dot r/k^2,\quad
 k^2 P=\dot v q-vp .
$$

The calibrated linear phase contrast is $\Delta=-k^2P/e$. On a fixed time slice, let $d$ vary the mode data and set $I=\kappa a^3$. The canonical two-form divided by $I$ is the sum of three terms,

```math
 \underbrace{3(v\,dq_0+d\dot r)\wedge d\Psi}_{\text{metric}}
 +\underbrace{dq_0\wedge(dp_0-3v\,d\Psi)}_{\text{phase}}
 +\underbrace{\ell\,dr\wedge d\dot r}_{\text{markers}}
 =\boxed{dq\wedge dp+(\ell-3)\,dr\wedge d\dot r}. \tag{1}
```

Indeed the mixed extrinsic curvature perturbation is $-(v q_0+\dot r)Y_n$ times the identity. Insert it into $`\pi^{ij}=K\sqrt h(K_{\rm ext}^{ij}-h^{ij}\mathrm{tr}\,K_{\rm ext})`$ and pair with the metric perturbation $-2a^2\Psi Y_n\gamma_{ij}$. This gives the first term using $12K=3\kappa$. The other two come from the volume change of the phase momentum and the norm of $D Y_n$. After the terms involving $`v\,dq_0\wedge d\Psi`$ cancel, the split adds $k^2dP\wedge d\tau=3dP\wedge d\dot r$ to the phase term. This cancels the remaining metric cross term.

Thus the separated phase pair has momentum $Ip$. The marker pair has momentum $I(\ell-3)\dot r$. A quantum marker cannot have both position and momentum exactly zero. Its linear contribution to this calibrated contrast vanishes by the split. We can use the phase marginal without postulating a joint zero-fluctuation marker state.

## 2. Two Hamiltonians for the same dynamics

The exact phase equations are

$$
 \dot q=p+vP,\qquad
 \dot p=-3Hp-(k^2+V_{\alpha\alpha}-3v^2)q+\dot v P .
$$

The quadratic generator for $(q,Ip)$ is therefore

$$
 H_q=\frac I2\left[p^2+(k^2+V_{\alpha\alpha}-3v^2)q^2
                    -\frac{(vp-\dot v q)^2}{k^2}\right].
$$

A first attempt to minimize this generator fails. On the initial slice $y=10600$, it is **indefinite through degree 10,416**, and positive from **10,417 to 94,867**. Section 6 proves the integer boundary with the oscillation phase unresolved.

Now define

$$
 Q=q+vP/H,\qquad U=\dot Q=p+v^2Q/H+\dot v P/H,\qquad
 B=\dot v+v^3/H .
$$

This is the usual type of scalar perturbation on an unperturbed-curvature slicing, applied to the separated pair. Direct substitution gives $dQ\wedge dU=dq\wedge dp$ at fixed time, $k^2 P=BQ-vU$, and

$$
 \ddot Q+3H\dot Q+\Omega^2 Q=0,\qquad
 \Omega^2=k^2+V_{\alpha\alpha}-\frac{2}{a^3}\frac{d}{dt}
 \left(\frac{a^3v^2}{H}\right).
$$

For example differentiating $U$ uses $\ddot v=-3\dot H v-3H\dot v-V_{\alpha\alpha}v$ and $\dot P=-HP+vq$. The terms containing $P$ cancel. The generator in $(Q,IU)$ is

$$
 H_Q=\frac I2(U^2+\Omega^2 Q^2),\qquad
 |\Omega/m-1|<10^{-6}
$$

throughout the entire stated band and interval. This is a regular positive choice even at $v=0$. The map of canonical variables depends on time. An instantaneous energy minimum changes under such a transformation, even though it describes the same trajectories. The first generator's negative direction alone therefore does not establish a physical instability. For related vacuum ambiguities see [Agocs et al.](https://arxiv.org/abs/2002.07042) and [Grain and Vennin](https://arxiv.org/abs/1910.01916).

## 3. The ground state almost cancels the growing combination

Impose $[Q,IU]=i\hbar$ and use symmetric ordering. At $y=Y=10600$ choose the instantaneous ground state of $H_Q$. The two variances are $\hbar/(2I\Omega)$ and $\hbar\Omega/(2I)$ with zero symmetrized covariance. The initial prediction is

$$
 D_0=v^2\Omega+B^2/\Omega,\qquad
 \sigma_P^2=\frac{\hbar D_0}{2I k^4},\qquad
 \mathrm{Var}(\Delta_i)=\frac{\hbar D_0}{2I e^2}
 =\frac{\hbar m}{\kappa a_i^3 e_i}(1+\epsilon_n),\quad |\epsilon_n|<10^{-5}. \tag{2}
$$

All factors on the right are initial. Thus each real harmonic has nearly the same density variance. In an isotropic product of these states, [the sphere addition rule](../Population/Spectrum.md) gives a point variance per spatial degree larger by the factor $(n+1)^2/(2\pi^2)$ because of our volume normalization. Absolute normalization still depends on $\hbar/\kappa$ in the chosen ruler units.

The crucial question is which second initial variable accompanies that density. Use the regular variables of [Scalar §3](../Structure/Scalar.md) and [Attractor](Attractor.md),

$$
 W=\frac HJ(vq-sp/\omega),\quad
 D=1+\frac{3Hvs}{\omega J},\quad T=P+W/D .
$$

In the new canonical variables the exact cancellation is

$$
 T=\frac H{JD}\left[
 \left(v+\frac{sv^2}{\omega H}\right)Q-\frac{s}{\omega}U\right],
 \qquad [P,T]=\frac{i\hbar H}{I k^2}. \tag{3}
$$

The potentially large term proportional to $P$ cancels when one inserts $q=Q-vP/H$ and $p=U-v^2Q/H-\dot vP/H$. This cancellation explains why specifying only the initial density is insufficient.

Rotate the two initial oscillator quadratures, normalized to unit variance in this ground state, so that $P_i=\sigma_P X$. Choose the conjugate $Z$ with $[X,Z]=2i$. Then

```math
 T_i=\sigma_P(cX+dZ),\qquad
 d=\frac{H k^2}{D_0},\qquad c=\mathrm{Cov}_0(P_i,T_i)/\sigma_P^2,
```

where the covariance is symmetrized. The commutator fixes $d$. Section 6 proves

```math
 \sqrt{c^2+d^2}<1.00002\,d<0.0000171,\qquad
 \left|\frac{d}{d_*}-1\right|<10^{-5},\qquad
 d_*=\frac{\sqrt{A+C Y^3}\,Y^2}{3m C Y^3} k_0^2 .
```

Consequently the rms of $T_i$ is tiny compared with the rms of $P_i$. The growing preparation instead takes $W_i=2P_i/3$, so $T_i=g_iP_i$ with $g_i=1+2/(3D_i)$ near $5/3$. This classical comparison is an initial line in phase space. A normalizable quantum state cannot satisfy that line as an exact identity with zero residual uncertainty.

## 4. Propagate the uncertainty, including the nearly canceled direction

Write the exact linear map to today as

```math
 P_o=L P_i+M T_i,\qquad
 |L|<2.2\cdot10^{-9},\qquad 0.299<M<0.601 . \tag{4}
```

Here is a derivation of the constants. Use $N=\log(Y/y)$ and [Attractor §§2–3](Attractor.md). In its notation, renamed to avoid reusing $d$, the first equation is $P'=-(1+\delta_b+b)P+bT$ where $b=-H'/H\ge0$ and $|\delta_b|\le 2.6\cdot10^{-5}$. Its forward integrating factor from the initial slice to today is bounded by $H_o/(YH_i)$ times $\exp(0.00026)$. For $(P_i,T_i)=(1,0)$ the drift bound gives $|T|\le2\cdot10^{-9}$ at every epoch. The integral of $b$ against the integrating factor is at most one since $1+\delta_b>0$. This proves the bound on $L$.

For $M$ use $(P_i,W_i)=(0,D_i)$. The [comparison argument of Bound §3](../Structure/Bound.md) applies to any initial pair of unit sum norm by linearity of the estimates. Its cold end-potential error is below $0.000080001$, including the integrated pressure correction for $k_0\le30$. The cold response to $(0,1)$ is the reference solution $p_o\in(0.30,0.60]$ less $(3/5)H_c(1)/(YH_c(Y))$, where $H_c(y)^2=A+Cy^3$. This follows by subtracting the cold solution with initial sum zero. The ratio is below $2\cdot10^{-10}$. Multiply the resulting enclosure by $D_i$ to obtain (4).

There is a useful check on the quantum normalization. The commutator in (3) scales as $H/(a^3k^2)\propto yH$. Its ratio to the initial commutator is precisely the determinant in [Attractor (2)](Attractor.md). The shrinking area in $(P,T)$ coordinates is compatible with preservation of canonical phase-space area. Also $[P_i,P_o]=i\hbar M H_i/(I_i k_i^2)$, which gives a nonzero two-time uncertainty bound.

Define $u=L+Mc$, $`b_*=Md>0`$ and $R_g=L+Mg_i$. Then

```math
 \frac{P_o}{\sigma_P}=uX+b_*Z,\qquad
 \frac{\mathrm{rms}_0(P_o)}{\sigma_P}
 =\sqrt{u^2+b_*^2}<0.0000103,\qquad R_g>0.498 .
```

Here the initial ground state evolves with the quadratic equations. It is not reset at any later time. For the classical comparison take a centered initial density with the same variance and the growing relation $T_i=g_i P_i$. The conversion factor from a potential ratio to a contrast ratio for both is $YJ_i/(3CY^3)$, since $J_o=3C$. Consequently

```math
 \boxed{
 \frac{\mathrm{rms}_0(\Delta_o)}{\mathrm{rms}_0(\Delta_i)}<0.11,\qquad
 \frac{\mathrm{rms}_{g}(\Delta_o)}{\mathrm{rms}_{g}(\Delta_i)}>5278,\qquad
 \frac{\mathrm{rms}_0(\Delta_o)}{\mathrm{rms}_{g}(\Delta_o)}
 <0.000021 .}
```

The growth of a solution conditional on having a surviving component and the choice of that component are different problems. The initial ground state fails the sufficient endpoint criterion in Attractor when compared in rms. This calculation does not by itself determine the shape of its normalized late evolution.

## 5. How much squeezing would change the result?

Use the chosen oscillator **on the initial slice** as a reference for the cost. At fixed initial variance $\mathrm{Var}(X)=1$, center the state and write

```math
 \mathrm{Cov}\big((X,Z)^{\mathsf T}\big)=
 \begin{pmatrix}1&h\\h&1+4\mathcal N\end{pmatrix},\qquad
 \mathcal N=\frac{\langle H_Q\rangle}{\hbar\Omega}-\frac12 .
```

Nonzero means only add energy for the same covariance. The uncertainty inequality is $h^2\le4\mathcal N$ by $[X,Z]=2i$. This covers mixed and non-Gaussian states as well. The largest possible final potential variance in units $\sigma_P^2$ is

```math
 \max \mathrm{Var}(uX+b_*Z)=
 b_*^2+\big(|u|+2b_*\sqrt{\mathcal N}\big)^2 .
```

Equality holds for a pure Gaussian with $h=\pm2\sqrt{\mathcal N}$ of the favorable sign. For example the wavefunction in the $X$ coordinate is proportional to $\exp[-X^2/4+ihX^2/4]$ with $Z=-2i\partial_X$. Its initial density distribution is unchanged by this phase factor. The sharp minimum needed to match the growing final variance is therefore

```math
 \boxed{\mathcal N_{\min}=
 \frac{(\sqrt{R_g^2-b_*^2}-|u|)^2}{4b_*^2},\qquad
 2.00\cdot10^{15}<k_0^4\mathcal N_{\min}<2.02\cdot10^{15}.} \tag{5}
```

For the enclosure, divide the numerator before squaring by $M$. Using (4), $|c|<0.0000171$, $d<0.000017$ and $`1.666666<g_i<1.666667`$, the result is between 1.6666 and 1.6667. Insert the $`d_*`$ bounds of §3. The [integer checks](../../collection/Selection/vacuum.txt) give these examples.

| Degree | Approximate $k_0$ | Lower and upper bounds for $\mathcal N_{\min}$ |
|---:|---:|---:|
| 2 | 0.000894 | $3.143$ to $3.144$ times $10^{27}$ |
| 3,161 | 0.99991 | $2.012$ to $2.013$ times $10^{15}$ |
| 94,867 | 29.9999 | $2.483$ to $2.485$ times $10^{9}$ |

This is per real harmonic coefficient. A rotationally invariant state can apply the same covariance to each member of the degree, multiplying the cost by $(n+1)^2$. Matching two variances does not impose a classical trajectory, common random phases, or a whole unequal-time spectrum. The construction supplies an explicit family of competing preparations consistent with quantum uncertainty. Its energy is a cost relative to one quadratic Hamiltonian. The linear calculation does not establish the backreaction of these states or their availability from any earlier epoch.

## 6. Error account and the change of sign in the first generator

Use $A=0.00080594$, $C=0.00034124$, $H_c^2=A+Cy^3$, $J_c=3Cy^3$ and the broad [Repair envelope](../Return-Field/Repair.md). On the entire interval $H/m<\delta=2.02\cdot10^{-7}$ and $1-\omega/m\le3\delta^2$. For the degree boundary tighten the energy estimate. The local correction and drift bounds in [Repair §3](../Return-Field/Repair.md) apply pointwise with $H/m$ in place of its supremum. They give correction at most $2.36\delta$ and integrated log drift at most

```math
 8\int_1^Y \frac{H}{m}\,d\log y
 \le \frac8m\left(10\sqrt A+\frac23\sqrt{C(1+0.00003)}\,Y^{3/2}\right)
 <8(1.35\cdot10^{-7}).
```

With the correction zero today, $1-z\le e^{-z}\le e^z\le1/(1-z)$ for small positive $z$ yields $|J/J_c-1|<1.6\cdot10^{-6}$.

For $H_q$ let $G=(k^2+V_{\alpha\alpha}-3v^2)/m^2$. Its form matrix in $(q,p)$, after removing the common factor $I/2$, has determinant with the sign of

$$
 k^2G-\left[v^2G+(\dot v/m)^2\right].
$$

Here $|G-1|<2\cdot10^{-11}$ since $2s^2+3v^2\le3J$. Also $|\dot v/m+s|,\ |B/m+s|\le(3\delta+3\delta^2)\sqrt J<6.1\cdot10^{-7}\sqrt J$. The square bracket differs from $J$ by less than $1.3\cdot10^{-6}J$. At $Y$, compare $k_0^2$ with $3CY=10.851432$ using these margins. For $n=10416$, $k_0^2=10.8513888$ lies below even the lower threshold. For $n=10417$, $k_0^2=10.8534723$ lies above the upper one. Since the margins are uniform, this covers both ranges. Positive determinant here implies $k^2>v^2$ as $G>0$, giving a positive definite form.

For $H_Q$, expand

$$
 \Omega^2=k^2+m^2-2s^2+6v^2-2v^4/H^2+4\omega v s/H .
$$

Using $J\le3H^2$ gives $|\Omega^2/m^2-1|\le(30Y/m)^2+6\delta+6\delta^2$. This yields the frequency bound in §2. The estimate on $B$ then gives $|D_0/(mJ)-1|<3\cdot10^{-6}$. Combining with the $J$ bound proves (2) and the bound on $`d/d_*`$. Finally $|D-1|<3.1\cdot10^{-7}$. In (3) the vector $(v+sv^2/(\omega H),-s\Omega/\omega)$ differs from $(v,-s)$ by less than $3\cdot10^{-6}\sqrt J$ in norm. Thus

$$
 \frac{\sqrt{c^2+d^2}}{d}
 =\frac{\sqrt{D_0}}{JD\sqrt\Omega}
 \sqrt{(v+sv^2/(\omega H))^2+(s\Omega/\omega)^2}<1.00002 .
$$

Run `python vacuum.py` with the Python standard library. The script tests the two-form on independent variations, the equations under the canonical transformation, the initial covariance algebra including turns, and rational bounds on the constants. The analytic arguments use the background and transfer theorems linked above. No many-cycle numerical integration or state measurement is used.

**Conclusion.** A positive instantaneous oscillator, spatial symmetry and the uncertainty principle are insufficient to select the growing distribution. An initial state law would have to specify a physical preparation or a justified energy criterion, including its time and canonical convention. A different earliest history could change all the state comparisons here.
