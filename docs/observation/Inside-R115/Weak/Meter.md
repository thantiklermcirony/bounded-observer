[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R115/Weak/Meter.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Putting the wave comparison into the material

[R115](../README.md) · [Field identity](README.md) · [Rational check](../../../../papers/observation-2026-12-24/Inside-R115/Weak/bounds.py) · [Bounds](../../../../papers/observation-2026-12-24/Inside-R115/Weak/bounds.txt) · [Packet proof](../../Inside-R113/Read/README.md)

**Result.** In the homogeneous paired solutions below, two phase registers suffice for absolute coupling error less than 0.0015, with ideal read failure below $1.5\cdot10^{-11}$. The observer does not need the isotropic equation of state or the spectrum. The measurement directly couples to the local wave, scalar and gradient fields. Its known contribution to the wave equation is included. The bound uses classical fields driven by mean quantum sources, a continuum of material and a postulated sensor response. Laboratory feasibility is open.

## 1. What the registers do

Use the [comoving current and internal action](../../Inside-R113/Material/README.md). Put $M=2^{36}-1$, $m_c=4096\pi M$, $c=1/4000$, and use number per coordinate cell $N_c=c/m_c$ and proper number density $n=N_c/V$. The rest term is part of the specified initial material energy $\mu=1/1000$. Write $`s=-\log(n/n_*)`$ with $`n_*=N_c/6`$. Set

```math
 d=0.015,\quad x=(\phi-\phi_0)/d,\quad
 \chi=(1-x)_+^3,\quad b_*=\frac{2\pi N_c}6,\quad
 G_A=32,\quad G_B=8192,\quad \gamma=3b_* G_B M=1/2000.
```

Operate from launch. Multiply both responses by a smooth gate $j(s)$ equal to one up to $s=0.065$ and zero from $0.067$ on, with values between zero and one. Section 3 proves that the field response has already become zero before the density gate changes. This second gate prevents reactivation if $\phi$ later turns around while the volume keeps growing.

With $R,S,T$ as in [the identity](README.md), and number operators $N_A,N_B$ on $0,\ldots,M$, use the proper-time internal generator
$$
 H_c=m_c I+2\pi e^s j(s)
 \left[G_A(N_A-M/2)(\chi R+\chi_\phi T-\gamma\chi^2 S)
       -G_B(N_B+M)\chi S\right].
$$

Identity operators multiplying scalar offsets are implicit. This expression specifies an interaction in an action. $R,S,T$ contain derivatives of physical fields. Consequently one must vary the full action to get stress and energy. Treating $nH_c$ as a separate energy density in addition to the altered wave energy would give an incorrect result.

Choose symmetric occupations in each register, including the coherent packet below. All internal generators commute, and the occupations stay fixed. Variation of the material action with the internal ket held fixed at its solution gives the extra classical Lagrangian
$$
 -n\langle H_c-m_c I\rangle
    =\tfrac12\gamma j(s)\chi S.
$$

Indeed $ne^s=N_c/6$ identically from the local definition, including under variation of the labels or the metric. The mean of $N_A-M/2$ is zero and that of $N_B+M$ is $3M/2$. The gate has no active transition where $\chi$ or $\chi_\phi$ is nonzero. Thus on the path the effect on the fields and stress is exactly to replace $\eta$ by
$$
 \eta_{\rm eff}=\eta+\gamma\chi .
$$
In the homogeneous equations this changes $m=(1+\eta_{\rm eff}W/a^2)P$ and adds $\gamma\chi_\phi S/2$ to its proper-time equation. The spatial gravitational source in the third direction is $\eta_{\rm eff} S$. These changes are in the [nonlinear replay](../../../../papers/observation-2026-12-24/Inside-R115/Weak/drive.py). The current variation in the ket kinetic term is consistent with the material equations by diffeomorphism invariance on shell. The rest material has no direct coupling to the waves.

The observable signed phases in cycles are $J_A=G_A A$ and $J_B=-G_B B$ for the integrals per initial volume. Identity offsets give common phases. The term $-\gamma\chi^2 S$ in the first rate removes the added coefficient via the integral identity. All occurrences of $\gamma$ are specified by the sensor design. No unknown $\eta$ appears in its calibration. The response can use a passive complementary charge ladder as in [R114](../../Inside-R114/Relative/README.md), with its mass included in the rest budget if needed.

## 2. Launch class and the scale of the signals

Take the [R114 launch variables](../../Inside-R114/Replay/README.md), $|\xi|\le0.00005$, $0\le\eta\le12$, $F=e^{-\phi}$ and
$$
 \sum_i v_i^2=K_0\le0.02,\qquad M_1=\sum_i k_i^2v_i^2\ge0.5,\qquad |k_i|\le12.
$$
Assume a regular isotropic material with total launch energy $\mu$ per coordinate volume including the reader and $0\le p\le r$ for pressure and energy density throughout the interval. It must admit the comoving homogeneous evolution, with no other direct scalar interactions. Its law is otherwise unspecified. The constraint gives $`0.14<P_0<0.17`$. The following bounds use the R112 Einstein equations to guarantee a signal size. The identity itself requires no gravitational equation.

## 3. A fixed early recording window

Work up to proper time $`t_*=0.15`$. First assume $`0.115<P<0.18`$ and that the density gate remains one until $\chi=0$. We verify continuation. The spatial Einstein sources are nonnegative, so $V H_i$ are nondecreasing. The total energy density is nonincreasing by conservation and the principal null energy inequalities, as in [R112](../../Inside-R112/Equations/README.md). The isotropic contribution to the time equation is $-\kappa(r+3p)/2$. Derivatives of $\eta_{\rm eff}$ in the matter equations ensure conservation and do not enter metric variation. Thus
$$
 \rho\le\rho_0<0.04,\quad 0<\theta\le\theta_0<0.484,\quad
 1\le V/6<1.09,\quad F>0.32.
$$
The reciprocal squared scales exceed 0.85 times their initial values since $H_i<1/2$. The force coefficient in $\ddot X_i=-(\theta-P)\dot X_i-(1-\eta_{\rm eff}P^2/(Fa^2))(k_i/b)^2 X_i$ lies between zero and 48, where $X_i$ here is a mode normalized to unit initial velocity. The constraint gives $P\le2\theta/3$. Until the first zero of its velocity, $0\le X_i\le t$ and $0\le\dot X_i\le1$. Integrating $\ddot X_i\ge-1/2-48t$ gives
$$
 \dot X_i\ge1-t/2-24t^2>0,\qquad X_i\ge t(1-t/4-8t^2)\ge0.78t.
$$
This rules out that zero and bounds $K\le K_0$, $`W\le48K_0t_*^2\le0.0216`$.

In the scalar momentum equation $\dot m+\theta m$ the ordinary term has absolute value at most $\rho$. The extra term lies between $-e$ and zero, with $e=\gamma(3/d)0.18^2(0.0216)/8$. The integrating factor $V$ gives

```math
 \frac{0.14(1-t_*/2)-t_*(0.04+e)}{1+(12+\gamma)0.0216/4}
 \ \le P\le 0.17+t_*0.04 .
```

Both bounds lie strictly inside the assumed interval. The field reaches its stop by $d/0.115$, when $s\le0.484d/0.115<0.065$. A first violation of the gate assumption before the stop would therefore be impossible. Finally $V/6\ge 1+\theta_0 t$ and $\theta_0>0.482$ imply $`s(t_*)>0.067`$. Thus the gate is closed by $`t_*`$.

On $[0,U]$ with $U=d/0.18$, $\chi\ge(1-t/U)^3$. Using both reciprocal squared scales and the normalized amplitudes yields

```math
 B\ge B_*=\frac{0.115^2(0.85)^2(0.78)^2}{12}\cdot0.5\cdot\frac{U^3}{60}
 >2.336\cdot10^{-9}.
```

The last time factor integrates $t^2(1-t/U)^3$. Neither a known frequency nor a reading of the initial pressure has entered the estimator.

## 4. What a finite reader can infer

We have $`S\le S_*=(0.18)^2 0.0216/4`$ and $`|\chi R+\chi_\phi T|\le(0.02+0.0216+200\cdot0.18\cdot0.02 t_*)/3`$. The two signed phase rates have magnitudes below 1.74 and 1.57 cycles per unit time. The internal generator is positive on the indicated fields and all its levels. The absolute accumulated phases are below 0.30, so the signed unit interval is unambiguous. Use the [R113 shaped packet](../../Inside-R113/Read/README.md) with dimension $2^{36}$ on each register and the same final Fourier read. The packet result uses only the accumulated signed phases, their separation from the wrap boundary and the diagonal evolution. It gives absolute error at most $\delta=10^{-10}$ cycles on both except for joint failure below $1.5\cdot10^{-11}$, including an allowed displacement of $2.5\cdot10^{-11}$ per phase.

Set $\widehat A=\widehat J_A/G_A$, $\widehat B=-\widehat J_B/G_B$. Clip their ratio to $[0,12]$, declaring a read failure for nonpositive denominator. On the good event,

```math
 |\widehat\eta-\eta|\le
 \frac{\delta/G_A+12\delta/G_B}{B_*-\delta/G_B}<0.0015.
```

The two labels are integers, and the ratio and comparisons can be performed with rational arithmetic. This is an error bound for the stated constant-coefficient family. A small inferred value does not prove absence of a coupling in other actions.

## 5. What was paid for

A centred denominator ladder alone could make an extra wedge coefficient negative on one of its levels at $\eta=0$. Our offset in $N_B+M$ avoids that. With occupations $n_A,n_B$ fixed, let $`\beta=b_*G_A(n_A-M/2)`$. During the active window the combined scalar action has wedge coefficient

```math
 \eta+2 b_* G_B(n_B+M)\chi+2\beta\gamma\chi^2
```

between 0 and 12.001. The ordinary $X$ metric becomes $F(1+2\beta\chi)$ and the mixed $\phi,X$ row is $\beta\chi_\phi F X$. Relative to the original kinetic normalization the diagonal perturbation is below $2\cdot10^{-5}$ and the mixed norm below $10^{-5}$ as $`\|X\|\le t_*\sqrt{K_0}<0.022`$.

At the **mean background fields**, the normalized spatial blocks in [R112 section 5](../../Inside-R112/Equations/README.md) have parameters $\alpha<0.31$, $\beta_{\rm wedge}<0.043$, $\gamma_{\rm wave}<0.061$ even using the largest coefficient. Their off-diagonal magnitudes are below 0.14 and 0.232. The diagonal entries are at least 0.69. The stated metric perturbations cannot close this positive gap. The time block remains positive since the nonnegative wedge adds a positive semidefinite form. This checks scalar principal forms at frozen occupations. It does not propagate arbitrary differently loaded histories or prove stability of the full coupled fluid, gravity and quantum system under fluctuations.

The prescription uses the mean quantum source. It does not give a branch-resolved theory of gravity. The high rest term reduces the proper number of readers at fixed mean density. The [R113 scaling caveat](../../Inside-R113/Material/README.md) applies. Initialization, field calibration, finite spacetime sampling, a terminal pointer, and control of real fluctuations remain necessary. A density-only clock cannot implement this device by reprocessing its old answers.

## Replay

Run **python -B bounds.py** for the exact inequalities. Run **python -B drive.py** for independent forward trajectories in scalar displacement. The latter uses fourth-order Runge–Kutta, checks the Hamiltonian residual in the Einstein examples, recovers a quadratic coupling and tests an extra mass against a third unused moment. These trajectories are numerical checks. The extra-mass and variable-law tests use exact moment definitions and do not inherit the two-register error guarantee.
