# What a common moving load does to a clock

**R55 · Conserved classical stress in the quadratic scalar model**  
[Algebra and numerical checks](check.py) · [Results](results.txt)

The same carriers can be present for both input bits and still change a fixed-axis readout. Their stress shifts the reference phase. For a prescribed classical load the shift can be computed in three ways, using the constrained wave, a local equation for the material clock, or one integral along each trajectory. The last form gives a finite smeared phase even for a point load. Section 6 shows why this does **not** automatically give an ordinary vacuum displacement for the point load itself.

## 1. Inputs and normalization

Use the R53 Einstein–fluid scalar action and R54 clock. The comoving volume is $v=b^3$, $h=\dot b/b=1+2/v$, $K=6/v$, $a^2=K/(3hb^2)$ and $z=(v-1+2\log v)/3$. Dots use dimensionless background proper time. The spatial inner product is the mean on the periodic box. The fluid has $\rho=h^2$, $p=-1+4/v^2$, $w=\rho+p=2hK/3$. The extra material density and pressure are $R$ and $P=-R-\dot R/(3h)$, with spatial labels held fixed. Set
$$
 F=R/(2hK),\qquad D=\Delta/(3hb^2).
$$
We keep terms of total degree two in metric perturbations, $R$ and an additional **prescribed**, background-conserved stress. This is the leading coupling to a weak load. If it is part of the zeroth-order matter, its perturbations need their own equations. There is no independently specified direct interaction between the load and $R$.

Use background components in the same density units as $\rho$,

```math
 e=T^{00},\qquad j_i=T^0{}_i=b^2T^{0i},\qquad
 \Pi_{ij}=T^i{}_j,\qquad T=\mathrm{tr}\,\Pi .
```

Here $T$ alone denotes the **spatial** trace. Write bars for means and a subscript $\perp$ for subtraction of the spatial mean. Define
$$
 G=e/(2h),\quad J=\Delta^{-1}\partial_i j_i,\quad
 \mu=3J/2,\quad p_L=\Delta^{-1}\partial_i\partial_j\Pi_{ij}.
$$
The inverse acts only on nonconstant modes and returns zero mean. Conservation on the background reads
$$
 \dot e+3he+hT+b^{-2}\partial_i j_i=0,\qquad
 \dot j_i+3h j_i+\partial_l\Pi_{li}=0.
$$
In particular
$$
 (\partial_t+3h)G=KG-T/2-D\mu,\qquad
 (\partial_t+3h)\mu=-3p_L/2.                                      \tag{1}
$$
The following calculation takes the scalar projection. The total homogeneous momentum must satisfy the compact-space constraint. With the original fluid at rest, a nonzero net momentum needs compensation. Other transverse currents and transverse traceless stresses can excite separate vector and tensor sectors. They have no linear contraction with this scalar clock. Zero net flux alone does not eliminate them.

## 2. Constraints and a local readout equation

Use lapse $1+\phi$, vanishing scalar shift and spatial metric $b^2[(1+2\zeta)\delta_{ij}+2\partial_i\partial_j E]$. Comoving fluid labels give the local log scale $Y=\log b+q$, $q=\zeta+\Delta E/3$. Define $Q=q-F$, $`\chi=(\zeta-F)_\perp`$, $u=\dot q-h\phi$, and the change in expansion at equal material reading $L=u+Kq$. Under a time shift $\xi$, $q$ changes by $-h\xi$ and $u$ by $-\dot h\xi$ so $L$ is invariant.

The fluid Euler equation fixes $h\phi=KQ+\dot F$ on nonconstant modes. Choose this lapse relation also for the mean. The momentum and Hamiltonian constraints are

```math
 (\dot\zeta-h\phi)_\perp=\mu,\qquad
 2hu-\frac{2\Delta\zeta}{3b^2}=-2hKq+R+e .
```

For the momentum sign, the scalar $0i$ Einstein equation is $-2\partial_i(\dot\zeta-h\phi)=-3\partial_i J$ in these units. The constraints imply
$$
 \dot\chi=KQ_\perp+\mu,\qquad
 \dot Q=D\zeta+G,\qquad
 \boxed{L=KF+\dot Q=KF+G+D\zeta.}                              \tag{2}
$$
Thus $\dot{\bar Q}=\bar G$ in this gauge. Imposing the nonconstant momentum relation on the mean as well would generally be inconsistent. The mean has no independent scalar oscillator.

Differentiating (2) gives two useful wave equations,
$$
 \ddot\chi+3h\dot\chi-a^2\Delta\chi
 =a^2\Delta F+K G_\perp-3p_L/2,
$$
$$
 \boxed{\ddot Q+(2h-K)\dot Q-a^2\Delta Q
 =D\dot F-(e+T)/2.}                                              \tag{3}
$$
For the second equation, $\dot D=(K-2h)D$ and $D\dot\zeta=a^2\Delta Q+D\dot F+D\mu$. The $D\mu$ cancels against (1). This is why the material reading can be local despite the spatial projection in the canonical equation. In the absence of $R$ one has $Q=q$ and $L=\dot q$. For a common load present at launch, choose $q_i=\zeta_i=0$ and $F_i=\dot F_i=0$. Then

```math
 \dot Q_i=G_i,\qquad \dot\chi_i=\mu_i,\qquad
 \Delta\dot E_i/3=(G_i-\mu_i)_\perp .
```

Setting all rates to zero would discard a constraint. More generally the initial data in (2) must be included when comparing two loads.

As a reconstruction check, $\Delta\dot E/3=u_\perp-\mu$ and
$$
 \frac{\Delta}{3}(\ddot E+3h\dot E)
 =\frac{\Delta(\zeta+\phi)}{3b^2}+\frac{3p_L-T_\perp}{2}.
$$
This is the scalar shear equation. The trace equation follows by using $u=D\zeta+G-KQ$ and (1),
$$
 \dot u-\phi\dot h=-2hu-\tfrac12[-2hKq+R+e+3\delta p+T]
 +\Delta\phi/(3b^2),\qquad \delta p=-w\phi .
$$
The second equation in (3) propagates at comoving speed $a$. With matched initial clock data and matched stress on its backward acoustic cone, the clock reading agrees. Moving matter can itself carry a disturbance faster than sound. No claim of acoustic support is made for the full metric, for pre-existing constraint data, or for independently specified carrier motion.

## 3. Reduced action, contact and boundary terms

The metric variation of the load contributes $\langle-e\phi+\zeta T+\Pi_{ij}\partial_i\partial_j E\rangle$ per $\mathcal A v$. Spatial integration by parts turns its last two terms into $3p_L q+(T-3p_L)\zeta$ inside the average. The complete quadratic scalar integrand before eliminating constraints is therefore

```math
\begin{aligned}
 \mathcal L_2/(\mathcal A v)=\Big\langle&
 \dot\zeta^2-2\dot\zeta\dot q-h^2\phi^2+2h\phi(\dot q+Kq)-K^2q^2\\
 &+\frac{|\nabla\zeta|^2-2\phi\Delta\zeta}{3b^2}
 -\phi(R+e)+3q(P+p_L)+(T-3p_L)\zeta\Big\rangle .
\end{aligned}
```

The linear matter term $-\mathcal A v\bar R$ is still present separately. A prescribed load's uncoupled action is common to the choices.

For nonconstant modes insert $h\phi=\dot\zeta-\mu$. The term $-2\mu\dot q$ cancels $3p_L q$ after integration by parts. Use $3P=2K(KF-\dot F)$, $vK=6$, and (1) to move the derivative in $-2G\dot\zeta$ and $2\mu\dot F$. The $D\mu$ term cancels $2\mu D\zeta$ by spatial self-adjointness. Completing the square leaves $-(\dot\chi-\mu-KQ_\perp)^2$ in addition to the reduced expression below. Eliminating $Q_\perp$ sets this square to zero. For the constant harmonic $\bar q=\bar\zeta$. The lapse equation gives $h\bar\phi=\dot{\bar q}+K\bar Q-\bar G$, leaving $(K\bar F+\bar G)^2$ up to an endpoint derivative. Combining both pieces,

```math
\boxed{\begin{aligned}
 \mathcal L_{2,\mathrm{red}}/(\mathcal A v)
   ={}&\left\langle\dot\chi^2-a^2|\nabla(\chi+F)|^2+K^2F^2\right\rangle\\
   &+\left\langle (2KG-3p_L)\chi+2KG F+2G\mu\right\rangle
    +\bar G^2 .
\end{aligned}}                                                     \tag{4}
```

The mixed contact $2KG F=eR/(2h^2)$ is **pointwise**, including the mean. A separate product of the means would give an incorrect phase for disjoint profiles. The terms $2\langle G\mu\rangle+\bar G^2$ belong to the scalar load alone. They do not specify the full load self-action.

For clarity, the original action minus the reduced one, after imposing the constraints and removing the square, is the final minus initial value of
$$
 \mathcal A v\left[K\bar Q^2-
 \left\langle KF^2+2\mu Q+2G\zeta+\zeta D\zeta\right\rangle\right].
$$
This uses the same gravitational surface convention as the displayed unreduced Lagrangian. On nonzero modes the original constrained momentum one-form per $\mathcal A v$ is $2\langle(\mu+KQ-G-D\zeta)\delta\zeta-\mu\delta q\rangle$. At fixed sources subtracting the endpoint differential gives $`2\langle\dot\chi\,\delta\chi\rangle`$. Thus the canonical momentum remains $2\mathcal A v\dot\chi$. With persistent loads the endpoint transformation need not vanish. Use a common initial convention and transform the final states or observables consistently. For pulses vanishing at the ends the final transformation is independent of the register setting. Taking the numerical difference of two retarded on-shell actions while ignoring endpoints is not the readout prescription.

## 4. One local phase and two equivalent adjoint formulas

Let $R_A$ be the probe coefficient for one sign or unit control eigenvalue, zero at both endpoints. In (4) vary $F$ at fixed canonical field and evaluate on the solution for the load alone. Since $\delta F=R_A/(2hK)$ this gives the phase

```math
 \Phi=\mathcal A\int\!dt\,v\left\langle\frac{R_A}{h}(G+D\zeta)\right\rangle
      =\mathcal A\int\!dt\,\langle W\dot q\rangle,\qquad W=v R_A/h .    \tag{5}
```

Equivalently, the original probe term is $v(-\phi R_A+3qP_A)$ with $3P_A=-3R_A-\dot R_A/h$. Integrating in time gives $W L$ minus the derivative of $Wq$. The endpoint vanishes. This is the expansion read by a proper-time probe at fixed material clock, and accounts for the lapse. A time change shifts the original integrand by $\partial_t(v\xi R_A)$, also with zero endpoint contribution.

For a second calculation put $B=b^2h$ so $\dot B/B=2h-K$. Solve a **test equation** backwards with zero terminal data,
$$
 (B\dot\psi)^{\cdot}-B a^2\Delta\psi=-\dot W,\qquad \psi_f=\dot\psi_f=0 .
$$
This adjoint computes a functional of the retarded solution. It is not a new physical source. For the launch data in §2, Green's identity yields

```math
 \frac{\Phi}{\mathcal A}
 =B_i\langle G_i\psi_i\rangle-\frac12\int\!dt\,B\langle(e+T)\psi\rangle .
```

At $b_i=1$, $h_i=3$ the launch term is $\langle e_i\psi_i\rangle/2$. For general data replace it by $B_i\langle\dot q_i\psi_i-q_i\dot\psi_i\rangle$. Conservation gives $\partial_t(b^2e)=-B(e+T)-\partial_i j_i$. On integrating once more the boundary term cancels **exactly** for the stated launch. Thus

```math
 \boxed{\Phi=-\frac{\mathcal A}{2}\int\!dt\,
 \left\langle b^2e\,\dot\psi+j_i\partial_i\psi\right\rangle .}         \tag{6}
```

For a particle of energy $E_\lambda$ in units of $H_0$, position $X_\lambda$ and local speed $b|\dot X_\lambda|$, put $e_\lambda=E_\lambda\delta_{X_\lambda}/(\mathcal A v)$, $j_{\lambda i}=b^2 e_\lambda\dot X_\lambda^i$. The delta has **unit mean**. The spatial trace is $T_\lambda=b^2|\dot X_\lambda|^2 e_\lambda$. Consequently,

```math
 \boxed{\displaystyle
 \Phi=-\frac12\sum_\lambda\int\frac{E_\lambda}{b}
      \frac{d}{dt}\psi(t,X_\lambda(t))\,dt .}                        \tag{7}
```

The sum includes blanks, moving and resting hardware. Incoming and outgoing endpoints at an elastic meeting cancel by local energy conservation. A support or actuator changing four-momentum must contribute its own stress. For spatially uniform $W$, $B\dot\psi=-W$. Equation (7) reduces to $`\int E_{\rm tot}R_A/(2h^2)\,dt`$, the homogeneous response. A zero-mean probe eliminates a homogeneous load phase but generally retains a moving, inhomogeneous one.

For $\dot W$ continuous in spatial $H^2$ on a finite interval, the forced wave with zero terminal data gives $\dot\psi\in H^2$, $\psi\in H^3$ by the differentiated energy estimate. In three dimensions these derivatives have continuous spatial representatives. The line integrals therefore make sense for finite-energy trajectories and are limits of smooth stress smearings converging as finite measures. The argument concerns a **mixed phase**. It does not define products of point stresses.

## 5. How the load enters the quantum readout

For smooth stresses the Hamiltonian has a linear load force $2\mathcal A v(K G_\perp-3p_L/2)$ in addition to the probe force $2\mathcal A v a^2\Delta F$. On a normalized real harmonic let $g_k$ obey $(v\dot g_k)^{\cdot}=-k^2va^2g_k$ with $g_k=1$, $\dot g_k=-ik a$ at $z=1$ and $C_0=va$ there. In the corresponding interaction picture the load displacement at time $t$ is

```math
 i\sqrt{\frac{\mathcal A}{C_0 k}}\left[
 v_i\mu_{k,i}\overline{g_k(t_i)}
 +\int_{t_i}^t v(KG_k-3p_{L,k}/2)\overline{g_k}\,dt'\right].
```

The first term supplies the initial canonical momentum in §2. The Wronskian $`v\,\mathrm{Im}(g_k\dot{\bar g}_k)=k C_0`$ fixes its normalization. Factoring out this common evolution shifts the probe's free field by the classical retarded solution. The remaining scalar phase is exactly (5), including the mixed contact. This argument holds at cutoff and for smooth sources with convergent displacements and contacts.

Suppose the receiver signs would otherwise have off-diagonal density entry $V e^{it_B d}/2$ for sender sign $t_B$. For a fixed common load, unchanged covariance, fixed timing and ideal register operations, the entry becomes $V e^{i(t_Bd+\beta)}/2$ with $\beta=2\Phi$. The two-state trace distance stays $V|\sin d|$. With the R54 convention that positive $Y$ guesses positive input for $d<0$, the fair-input success is $(1-V\sin d\cos\beta)/2$. A known rotation can be corrected. An unobserved random shift independent of the input instead multiplies the coherence by $\mathbb E e^{i\beta}$. A sign-dependent trajectory or recoil record requires a different calculation.

**Controls also see the load.** For a unit control profile multiplying a fixed operator $P_g$, the extra factor in that window is $e^{i\Phi_g P_g}$. A conservative additional vector error is $`\sum_g|\Phi_g|\|P_g\|`$ by telescoping, provided the common drive is the same for every branch. A receiver-only phase estimate is insufficient for the physical register protocol.

## 6. A point-load obstruction

Take one permanent rest point mass at the origin. Between $z=1$ and $5$ its contribution to the integral in the displacement is proportional to

```math
 \int_{t(z=1)}^{t(z=5)} vKG_k \bar g_k\,dt
 =-\frac{3E s_k}{2\mathcal A k^2}
    \left[\frac{v\dot{\bar g}_k}{b}\right]_{z=1}^{z=5}+O(k^{-2}) .
```

The integral limits label the corresponding times. Here $s_k$ is the real harmonic evaluated at the origin. Indeed $vKG_k=3E s_k v a^2/(2\mathcal A b)$. Transfer the free equation and integrate the remaining $`\dot{\bar g}_k`$ term once more. Its coefficient is smooth and $|g_k|\le1$ over this interval.

To see that the endpoints cannot cancel, put $C=va$. The variables $(g_k,v\dot g_k/(kC))$ rotate with damping $\dot C/C>0$ on the second coordinate, so every real phase projection has norm at most one from $z=1$ onward. At $z=1$ the endpoint magnitude divided by $k$ is $C_0/b_1>0.89$. At $z=5$ it is at most $C_5/b_5<0.88$, using $`2.30<v_1<2.32`$ and $v_5>11$. The cosine modes have $s_k=\sqrt2$. Their displacement **increments** therefore have magnitude of order $k^{-3/2}$. Squaring and summing in three dimensions diverges logarithmically.

Even if a common phase cancels from a reduced prediction, a literal point mass need not give unitary Weyl displacements on this vacuum space at every time. Equations (5)–(7) still define the smeared relative phase. For point loads that phase should be understood by a regulated relative limit or with a specified common background, not as a construction of the full singular field state.

## Check and scope

Run `python -B check.py` with standard Python. It checks the action reduction with endpoint terms on 400 rational examples, verifies the endpoint inequalities in §6, and integrates the clock, constrained wave and adjoint equations for manufactured conserved scalar stresses. At 1024 time steps the five phase formulas agree to within $4\times10^{-11}$ in these examples. This numerical check is separate from the analytical identities. No microscopic transport law, branch-dependent backreaction, ultraviolet completion or nonlinear Einstein solution has been assumed proved.
