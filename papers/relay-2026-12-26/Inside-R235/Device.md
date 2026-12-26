# A clock that gravitates and a record that can fail

**Daniel John Murray · The Bounded Observer · R235 · Analytical model**

[Guide](README.md) · [Rational and numerical checks](device.py) · [Report](device.txt)

If a clock carries positive energy it changes the geometry it probes. Can two worlds still give it the same elapsed times while their material energies differ?

**Yes.** The example below continuously trades a gravitational wave against a material wave while keeping a gravitating clock fluid. Its elapsed times and longitudinal light timings stay identical. The mean initial material energy changes by $1/8$ in the units of the model. Two pairs of internal rotors can recover the missing share from a single later reading. The precision required by a fixed detector scales as the inverse square of the wave number. Quantizing even an idealized version reveals a further cost.

This is a **separate family** from the plane waves in the main paper. There a pure null source has zero contraction with its own null direction. A positive stiff fluid would contribute strictly positively to that contraction, so adding it while keeping that geometry and other null-energy-respecting sources is impossible. We change the geometry and solve for the detector stress from the outset.

## 1 · Two waves, one clock geometry

Use $8\pi G=c=1$, fixed reference units, $1\le t\le2$, and periodic comoving labels $x,y,z$ of periods $1,1,2\pi$. Take

$$
 ds^2=e^{2\sigma}(dt^2-dz^2)-t(e^{2p}dx^2+e^{-2p}dy^2).
$$

There is a stiff clock fluid with four-velocity $U=e^{-\sigma}\partial_t$, density and pressure $\rho_c=P_c=e^{-2\sigma}/(2t^2)$, and a canonical massless field $\psi$. Section 2 supplies the fluid action. Choose an integer $N\ge8$, let $r\in[0,1]$ be the material share of the wave, and set

$$
 q=Y(t)\cos Nz,\qquad
 Y''+Y'/t+N^2Y=0,\qquad Y(1)=0,\quad Y'(1)=1/2,
$$

```math
 p=\sqrt{1-r}\,q,\qquad \psi=\sqrt{2r}\,q .
```

The same function $\sigma$ works for all $r$ at this $N$. Set $\sigma(1,z)=0$ and

$$
 \sigma_t=\frac1{4t}+t(q_t^2+q_z^2),\qquad
 \sigma_z=2tq_t q_z .
$$

For verification, the scalar and polarization equations are each $w_{tt}+w_t/t-w_{zz}=0$. In the chosen curvature convention the transverse Ricci components vanish by the polarization equation, and

$$
 R_{tt}=-\sigma_{tt}+\sigma_{zz}+\sigma_t/t+1/(2t^2)-2p_t^2,
 \quad R_{zz}=\sigma_{tt}-\sigma_{zz}+\sigma_t/t-2p_z^2,
 \quad R_{tz}=\sigma_z/t-2p_t p_z .
$$

Differentiating the constraints gives equal mixed derivatives and $\sigma_{tt}-\sigma_{zz}=-1/(4t^2)-q_t^2+q_z^2$. Hence $`R_{ab}=\partial_a(\log t)\partial_b(\log t)+\partial_a\psi\,\partial_b\psi`$, exactly the trace-reversed fluid plus scalar equations. The equal quadratic weights of polarization and scalar waves have precedents in [Szybka and Wyrębowski, sections 3 and 6](https://arxiv.org/abs/1509.00346).

Since $E=Y'^2+N^2Y^2$ obeys $E'=-2Y'^2/t$, $|p|\le1/(2N)$ and $0\le\sigma\le(\log 2)/4+3/8$. Thus at each $N$ the worlds have uniformly close metrics as $N$ grows. Their comoving proper times, volume, fluid acceleration, scalar expansion of the fluid and light travel with $dx=dy=0$ agree **exactly**. The transverse expansion rates differ by $2e^{-\sigma}p_t$ between the two axes in each world.

At $t=1$ the spatial metric is identical for every $r$. The initial material density, counting the fluid, and its proper-volume mean are

$$
 \rho(1,z)=\tfrac12+\tfrac r4\cos^2 Nz,\qquad
 \overline\rho(1)=\tfrac12+\tfrac r8 .
$$

Consequently any one estimate based only on the common records has worst-case mean error at least $1/16$. Transverse measurements or direct material sensing are distinct records. These histories agree in shape on the initial slice but differ in its transverse rate, just where a first-derivative record could help.

## 2 · A positive carrier with four internal phases

Use three circle-valued material labels $X,Y_{\rm lab},Z$. The conserved current $J$ is defined by contracting it into the spacetime volume form to obtain $dX\wedge dY_{\rm lab}\wedge dZ$, with future orientation. Write $n=\sqrt{J^aJ_a}$, $U=J/n$. Take labels $x,y,z$ respectively. Then $J^t=e^{-2\sigma}/t$, $n=e^{-\sigma}/t$ and the total carrier charge is $`\int n\,dV=2\pi`$. The medium is a finite-energy continuum.

Use two invariant inputs, calibrated by the labels at preparation. The first measures transverse strain. The second requires direct access to the material field.

```math
 s_g=\frac14\log\!\frac{-g^{-1}(dY_{\rm lab},dY_{\rm lab})}{-g^{-1}(dX,dX)}=p,\qquad
 s_m=\psi/\sqrt2,\qquad f_j=B^2s_j^2,\quad 0<B\le N .
```

For $j=g,m$ and $\epsilon=\pm1$ use an internal angle $\chi_{j\epsilon}$ and action per carrier $I_{j\epsilon}$. The fluid Lagrangian per proper spacetime volume is

$$
 \mathcal L_c=J^a\sum_{j,\epsilon} I_{j\epsilon}\partial_a\chi_{j\epsilon}
             -n^2 e,\qquad
 e=\frac14+\frac14\sum_{j,\epsilon}(1+\epsilon f_j)I_{j\epsilon}^2 .
$$

Work on the open domain $|Bs_j|<1$ with spacelike label gradients and timelike current. Here $0\le f_j\le1/4$ on the displayed solutions, so every quadratic energy coefficient is positive. For variational fluid methods see [Brown (1993)](https://arxiv.org/abs/gr-qc/9304026). The four couplings and initial actions are model choices.

Variation gives $U(I_{j\epsilon})=0$ and $U(\chi_{j\epsilon})=n(1+\epsilon f_j)I_{j\epsilon}/2$. Start all actions at $1/2$ and phases at zero. The actions stay fixed, $e=1/2$, and all terms multiplying variations of either $f_j$ cancel. This cancellation removes both the directional stresses and the extra source for $\psi$. The current term times the volume form is metric independent. With constant actions its label variation is a boundary term. The remaining label equations are those of $-n^2/2$ and hold because $nU^\flat=d\log t$ is exact. Indeed a compactly supported label variation changes the current three-form by an exact form, whose pairing with $d\log t$ integrates to zero. Metric variation gives $T^c_{ab}=n^2 U_a U_b-n^2g_{ab}/2$. Half the positive rest-frame energy comes from the rotors.

**A serious restriction.** Off the balanced branch the strain coupling shifts the two principal pressures by $\mp n^2(\partial e/\partial s_g)/2$ in the aligned frame. Either sign of a nonzero shift makes one exceed the fluid density, which already equals its isotropic pressure. There is no open guarantee of the dominant energy condition for this detector. Setting $f_g=0$ removes that defect and retains direct material sensing with an independently calibrated wave amplitude. The two-channel experiment assumes exact balance. Its mechanical stability is open.

## 3 · One finite readout and its precision

Since $`n\,d\tau=dt/t`$, the sum of all four phases is $\log t$. At a common event set $D_j=2(\chi_{j+}-\chi_{j-})$. Then

```math
 (D_g,D_m)=A(1-r,r),\qquad
 A=B^2\cos^2 Nz\,M_N(t),\qquad M_N(t)=\int_1^t Y(s)^2\frac{ds}{s}.
```

A single reading with $A>0$ recovers $r=D_m/(D_m+D_g)$ and hence the initial mean. It needs no fitted wave number, trigger phase or absolute response scale. The two sensitivities must match. At a node both channels are blind.

A broad trigger interval suffices. For $3/2\le t\le2$,

$$
 \frac{1}{48N^2}\le M_N(t)\le\frac{1}{4N^2}.
$$

The upper bound follows from $E\le1/4$. For the lower bound put $\lambda=1/2$. Since $(t^2 E)'\ge0$, $E\ge\lambda^2/t^2$. Integrate the derivative of $YY'/t$ to get

```math
 2N^2 M_N=\int_1^t E(s)\frac{ds}{s}
  -\frac{Y(t)Y'(t)}{t}-2\int_1^t \frac{Y(s)Y'(s)}{s^2}\,ds .
```

The first term is at least $5\lambda^2/18$. The absolute combined correction is at most $\lambda^2(1-1/(2t))/N\le3\lambda^2/32$ by $2N|YY'|\le E$. Their difference exceeds $\lambda^2/6$.

If each $D$ has absolute error at most $`\delta<A/2`$, the ratio error is at most $\delta/(A-2\delta)$ by subtracting the fractions. At $z=0$, $\delta\le (B/N)^2/384$ is sufficient for initial mean error at most $1/48$ throughout the trigger interval. At other locations multiply this tolerance by $\cos^2 Nz$. Conversely, for $\delta\ge(B/N)^2/8$ the midpoint of the endpoint records $r=0,1$ is compatible with both at **every** gate and location. This applies even to repeated readings under adversarial bounded errors in those two channels.

For a fixed $B$, required accuracy scales as $N^{-2}$. A detector tuned to $B=N$ instead retains a fixed signal at unchanged balanced energy, by giving its response curve unbounded second derivative as $N$ grows. This changes the apparatus across trials. Finite energy alone does not specify its sensitivity in this classical model.

## 4 · What exact cancellation costs quantum mechanically

This section tests a **conditional quantization of the internal variables** on prescribed classical histories. It does not quantize the fluid or geometry. Use cells of carrier charge $Q_l$, one shared rotor per channel and sign in each cell, and $P_{j\epsilon,l}=Q_l I_{j\epsilon,l}$. Let $c_l$ be the comoving cell average of $\cos^2 Nz$. The cell Hamiltonian in coordinate time follows from the action by keeping a common angle and action in each cell and integrating its energy. Omitting the common carrier term it is

$$
 H_l(t)=\frac{1}{4tQ_l}\sum_{j,\epsilon}
 (1+\epsilon c_l B^2Y^2 r_j)P_{j\epsilon,l}^2,\qquad
 r_g=1-r,\quad r_m=r .
$$

This is an ideal coherent cell approximation. Local synchronization has a cost outside this truncation. Consider a common initial state, any entanglement and passive ancillas, free evolution, and a final measurement. All the generators commute. Write $L_{j,l}=P_{j+,l}^2-P_{j-,l}^2$.

* If both $L_{j,l}$ annihilate the state in every cell, the response vanishes exactly. Perfect cancellation as an operator erases the signal.
* With cancellation only in the mean, allow the same initial rotor energy budget $\sum_{j,\epsilon}\langle P_{j\epsilon,l}^2\rangle\le Q_l^2$. The two endpoint unitaries differ by a phase generated up to sign by

$$
 \Theta=\frac{B^2M_N(t)}{4\hbar}
       \sum_l\frac{c_l}{Q_l}(L_{g,l}-L_{m,l}).
$$

Consequently $\langle|\Theta|\rangle\le B^2 M_N Q_{\rm tot}/(4\hbar)$ with $Q_{\rm tot}=\sum_l Q_l$. Use a purification for a mixed input. The squared trace distance of the two pure outputs is $1-|\langle e^{i\Theta}\rangle|^2\le2\langle|\Theta|\rangle$ by $1-\cos x\le |x|$. This trace distance is half the trace norm of the projector difference, whose two possible nonzero eigenvalues are opposite. A two-outcome test has equal-prior success at most half of one plus that distance, also after any subsystem is discarded. Thus success of at least $3/4$ requires

$$
 Q_{\rm tot}\ \ge\ 2\hbar(N/B)^2 .
$$

The available charge is at most $2\pi$ in this normalization. $Q$ and $\hbar$ are expressed in the same action units since the angles are dimensionless. This is a bound for the specified passive channels.

For a formal scaling comparison take one ideal cell with $c_l=1/2$ and the equal superposition of momentum eigenstates $(K,0,0,K)$ and $(0,K,K,0)$, with $K=m\hbar$ and $Q=\sqrt2 K$. The squared momenta have balanced means and saturate the energy budget. The endpoint overlap magnitude is $|\cos(B^2M_N Q/(8\hbar))|$. Choosing the integer nearest $4\pi/(\sqrt2 B^2 M_N)$ makes it at most $\sqrt2 B^2M_N/16$ **if** that charge and cell are available. The state has stress fluctuations. This scaling comparison cannot establish that the classical self-consistent geometry survives its quantum readout.

## 5 · Scope

The classical solution includes positive gravitating carriers and internal phases, across a compact spatial volume. It does not include a controller that prepares the exact balance, exports bits or corrects errors. The scalar coupling assumes knowledge of a material degree of freedom. The strain input requires prepared material axes. The quantum resource estimate exposes a possible cost of enforcing the record while preserving the background. A fully dynamical quantum instrument satisfying these assumptions remains open.

[The code](device.py) reconstructs Ricci directly from metric derivatives on 80 rational jets and checks the phase decoder on 7,344 rational noise cases. Mode integrations and coherent-cell overlaps are numerical illustrations. The all-frequency estimates use the inequalities above.
