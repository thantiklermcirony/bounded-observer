[All studies](../../ORDER.md) · [Original source](../../collection/Departure/Memory.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What does the universe remember about an initially motionless pattern?

[Guide](README.md) · [Seed constraint](../Imprint/Seed.md) · [Closed streaming hierarchy](../Imprint/Angular.md) · [Radiation assumptions](../Imprint/Bath.md) · [Checks](../../collection/Departure/memory.py) · [Output](../../collection/Departure/memory.txt)

**A sufficiently early motionless preparation approaches the regular growing adiabatic solution.** At the preparation instant the potentials still differ by a finite fraction of the supplied curvature. The motions and directional stresses build up quickly enough that the difference tends to zero at a fixed later time.

There is a more specific result. With a fixed fraction of freely travelling neutrinos as specified below, the leading surviving correction at a common later time is a **marker perturbation**. Its coefficient relative to the supplied curvature is $-\xi_i^2/2$ in the normalization $\ell r$, where $`\xi_i=b/(\sqrt{R_0}\,y_i)`$. At that order the independent radiation and cold curvature coefficients cancel. Omitting the neutrino quadrupole changes which field keeps the correction.

This is a linear initial-value theorem. The input spectrum, the start time, the species and their interactions are assumptions. Nothing in the result generates a nonzero spectrum.

## 1. Assumptions and statement

Take the pressureless cold component of [Bath](../Imprint/Bath.md), photons and baryons in exact tight coupling with zero relative entropy, and a massless collisionless species with constant fraction $f_\nu$ of radiation. Use

```math
 H^2=A+Cy^3+R_0 y^4,\quad a=a_0/y,\quad a_0^{-2}=w,\quad
 \ell=n(n+2),\quad n\ge2,\quad b=\sqrt{w\ell},\quad
 x=\frac{\sqrt\ell}{\mathcal H}=\frac{by}{H},\qquad
 \xi=\frac b{\sqrt{R_0}\,y}.
```

Here $\mathcal H=aH$. At fixed degree $x=\xi[1+O(\xi)]$ as $\xi\to0$. Require $`5/32<f_\nu<1`$, including the numerical example $f_\nu\simeq0.40874$. The early regime needs to last to some fixed positive $\xi_f$. After that one can propagate with any common bounded linear transfer, including a change of collision law. Extending the idealized early regime arbitrarily far back defines a mathematical limit. Actual species transitions and the validity of a pressureless description of the periodic phase need separate treatment.

Use the **raw** longitudinal variables of [Angular](../Imprint/Angular.md), with $h_j=\rho_j+p_j$, and define

$$
 z_j=\frac{\delta\rho_j}{3h_j}-\Psi,\qquad u_j=\frac{H U_j}{h_j},\qquad
 B=\ell r,\quad V=-\mathcal H r',\quad W=\Psi-r .
$$

The prime denotes conformal time. The indices $\nu,g,c$ stand for neutrinos, the coupled photon-baryon fluid and cold matter. Tight coupling gives $z_b=z_\gamma=z_g$. Let $\mathcal T(z_\nu,z_g,z_c,B)$ be the regular solution specified by these four limiting values at $\xi=0$, with all other variables regular in the normalization of §2. Evaluate the solution at a fixed positive time. Define $\mathcal T_{\rm ad}=\mathcal T(1,1,1,0)$ and $\mathcal T_{\rm rod}=\mathcal T(0,0,0,1)$.

Let $\zeta$ be the linear $\zeta_L=\delta\log L/3$ in [Seed](../Imprint/Seed.md). Use the seed data at $\xi_i$ with zero relative velocities, isotropic radiation and zero marker coordinate perturbation and rate. For each fixed harmonic the entire linear state obeys

$$
 \boxed{\mathcal T_{\rm seed}(\xi_i)
 =\zeta\left[\mathcal T_{\rm ad}
 -\frac{\xi_i^2}{2}\mathcal T_{\rm rod}+O(\xi_i^{5/2})\right].} \tag{1}
$$

The error constant can depend on degree, background and final time. For a fixed finite spectrum the convergence holds simultaneously in all harmonics. Power converges at fixed input variance. For a scalar readout with transfer values $`a_*,r_*`$ on the two unit solutions its power divided by input power is
$`|a_*|^2-\xi_i^2\mathrm{Re}(a_*^*r_*)+O(\xi_i^{5/2})`$.
A readout blind to the marker mode need not see the leading correction.

## 2. Equations on the sphere

Let $N=\log\xi$ increase with expansion. Write $D_j=h_j/H^2$, $D=\sum D_j=-\dot H/H^2$, and use bars for $D_j$-weighted averages. Write $b_\gamma=3\rho_b/(4\rho_\gamma)$. In the units of Angular,
$D_\nu=2f_\nu R_0 y^4/H^2$,
$D_c=3(C-C_b)y^3/(2H^2)$ and
$D_g=[2(1-f_\nu)R_0 y^4+3 C_b y^3/2]/H^2$.
Set $\alpha_j=d_j/\sqrt\ell$ with $d_j$ from [Angular §3](../Imprint/Angular.md), $\lambda=d_1d_2/\ell$ and $Y_j=X_j/(\lambda x^j)$ for $2\le j\le n$. Call $Y_2=Q$. The quadrupole and higher moments are unchanged by the hat transformation. The actual dipole in the sign convention of Angular is $-x u_\nu/\sqrt3$. The adjusted dipole uses $u_\nu+3V/\ell$. Some implementations reverse the signs of all odd coefficients.

The exact algebraic constraints become

$$
 P=W-3V/\ell,\qquad \Psi=W+r,\qquad
 \pi=\frac45D_\nu Q,\qquad \Phi=W-3r-\pi ,
$$
$$
 \bar u=-W-r-\bar z-\frac{x^2P}{3D}.
$$

To get the last equation use $H\tau=-3V/\ell$, so $\widehat z_j=\widehat{\delta\rho_j}/(3h_j)-P=z_j+r$ and $\widehat u_j=u_j+3V/\ell$. Put $d=u_\nu-u_g$, $c=u_c-u_\nu$, whence $u_\nu=\bar u+(D_g d-D_c c)/D$.

Energy conservation, both Euler differences and the angular hierarchy now give

```math
 \begin{aligned}
 (z_j)_N&=-x^2u_j/3,\qquad B_N=-x^2 V,\\
 d_N&=(1-D)d+z_\nu-z_g+
        \frac{b_\gamma}{1+b_\gamma}(u_g+z_g+\Psi)-J,\\
 c_N&=-Dc-(u_\nu+z_\nu+\Psi)+J,\qquad
 J=\frac4{15}x^2(1-3/\ell)Q,\\
 W_N&=-(1+D)W-D\bar z+(3-D)r+\pi-x^2 P/3,\\
 Q_N&=-2(D-1)Q+u_\nu+\alpha_3 x^2Y_3,\\
 V_N&=-(1+D)V+B+\pi,\\
 (Y_j)_N&=-j(D-1)Y_j-\alpha_jY_{j-1}+\alpha_{j+1}x^2 Y_{j+1}
 \quad(3\le j\le n).
 \end{aligned} \tag{2}
```

Terms above $n$ vanish exactly. In the photon-baryon momentum equation the pressure perturbation divided by total enthalpy is $(z_g+\Psi)/(1+b_\gamma)$. The collisionless stress changes the neutrino momentum derivative by $-J$. The $W$ equation follows from the momentum constraint after eliminating $\bar u$. In the $Q$ equation streaming from the adjusted dipole contributes $u_\nu+3V/\ell$, and the reference-map term contributes $-3V/\ell$. Retaining only one gives an erroneous curvature dependence even at the earliest times.

An exact identity explains one cancellation,

```math
 (3 z_\nu+x^2Q)_N=\alpha_3 x^4 Y_3 . \tag{3}
```

In particular $3z_\nu+X_2/\lambda$ is conserved for **degree two** while the neutrinos stream freely. The octupole is the first route for this combination to change at higher degree. This is a statement about spatial degree on the closed sphere, distinct from angular order on the observer's sky.

The seed has all $z_j=\zeta$, all velocities and all $Y_j$ zero, $B=V=0$, and
$W_i=-\zeta/(1+x_i^2/(3D_i))$.
Indeed the conformal spatial metric and isotropic extrinsic curvature of Seed give zero scalar spatial shear and shear rate on that slice. The normal frame there can be taken as longitudinal, all matter momenta vanish, and the zero anisotropic stress gives $\Psi_i=\Phi_i$. The constraint then fixes $W_i$ as above. This preparation is stronger than zero *total* momentum.


## 3. The regular modes and the fast transient

Set $\xi=0$ in the coefficient matrix. Then $D=2$, $D_\nu=2 f_\nu$, $b_\gamma=0$. Write $a_\nu=8f_\nu/5$ and $K=6+a_\nu$. The first four variables $(z_j,B)$ have zero derivative. With those held fixed, the velocity differences have homogeneous eigenvalues $-1,-2$, since $u_\nu+z_\nu+\Psi$ at this order depends on $z_\nu-z_g$ and $d$ alone. The $(W,Q)$ block has matrix

```math
 \begin{pmatrix}-3&a_\nu\\-1&-2\end{pmatrix},\qquad
 p_\pm=-5/2\pm i\sqrt{a_\nu-1/4}.
```

The remaining diagonal entries are $-3$ for $V$ and $-j$ for $Y_j$, $j\ge3$. The familiar collisionless decaying oscillation is discussed by [Amendola and Finelli](https://arxiv.org/abs/astro-ph/0411273). For standard regular adiabatic initial conditions see [Ma and Bertschinger §7](https://arxiv.org/pdf/astro-ph/9506072#page=29). The preparation and the finite-sphere projection below use the full equations (2).

The four zero eigenvalues are semisimple. For each choice of the four limiting constants, solve the remaining triangular blocks at zero derivative. This determines a unique regular solution. In detail the matrix is analytic in $\xi$ at zero. For a power series the equation for each successive coefficient of order $j\ge1$ uses $jI-M(0)$, which is invertible and has inverse norm $O(1/j)$. The recursion converges by majorizing the analytic coefficients by a geometric sequence and using this inverse bound. The other independent directions grow toward $\xi=0$ in the scaled variables. This classification expressly assumes regular angular moments $X_j=O(x^j)$. It excludes arbitrary pre-existing high multipoles and singular relative velocities.

For common limiting $z_j=z$, limiting $B=B_0$ and $r_0=B_0/\ell$, the leading values are

```math
 W_*=\frac{(2-a_\nu)r_0-(4+a_\nu)z}{K},\quad
 Q_*=-\frac{z+4r_0}{K},\quad
 V_*=\frac{B_0+a_\nu Q_*}{3},\quad
 u_{j*}=2Q_*,
```

```math
 d_*=c_*=0,\qquad Y_{j*}=-\alpha_jY_{j-1,*}/j\quad (j\ge3).
```

For unit adiabatic data the raw potentials therefore tend to $-(4+a_\nu)/K$ and $-4/K$. The finite seed starts arbitrarily close to $(-1,-1)$ as $\xi_i$ decreases. Physical speeds are of order $x u_j$ and the free-streaming quadrupole is of order $x^2Q$. Setting those small quantities exactly to zero still produces an order-one **relative** change in the potentials on the starting surface.

## 4. The coefficient left behind

Normalize $\zeta=1$. Use $t=\log(\xi/\xi_i)$. First compute the limiting fast transient by subtracting the regular adiabatic solution at the same time. For fixed $t$ the limiting differences $w,q,v$ in $W,Q,V$ solve

$$
 w_t=-3w+a_\nu q,\qquad q_t=-w-2q,\qquad v_t=-3v+a_\nu q,\qquad
 (w,q,v)(0)=(-2,1,a_\nu/3)/K. \tag{4}
$$

The leading velocity differences between species vanish. The common change in $u_j$ is $-w$. All three functions in (4) are $O(e^{-5t/2})$. Write $`I_g=\int_0^\infty e^{2t}g(t)\,dt`$. Integrating (4) gives

$$
 I_w=1/K,\qquad a_\nu I_q=3/K,\qquad I_v=(3+a_\nu/3)/K .
$$

The regular adiabatic solution already accumulated changes in $z_j,B$ before the seed starts. By (2) their values at the starting surface are $`1-\xi_i^2 u_*/6+O(\xi_i^3)`$ and $`-\xi_i^2 V_*/2+O(\xi_i^3)`$. Subtract these, then integrate the transient from the start. The respective changes in regular coefficients divided by $\xi_i^2$ are

```math
 \boxed{\frac{u_*}{6}+\frac{I_w}{3}=0,\qquad
        \frac{V_*}{2}-I_v=-\frac12.} \tag{5}
```

In particular there is no independent cold, neutrino or photon relative entropy at this order. The physical record per marker cell changes. Its linear perturbation for each adiabatic number or entropy density is $3(z_j+\Psi)-(3\Psi-B)=3z_j+B$. The initial common material assignment is no guarantee of a constant amount per cell once material can move through the map.

For the adjusted curvature variables $\widehat z_j=z_j+r$, the induced change of the limiting regular coefficient is $-\xi_i^2/(2\ell)=-w_{\rm bg}/(2R_0 y_i^2)$ with $w_{\rm bg}=a_0^{-2}$. This particular coefficient is scale independent at a common starting time. It is not the full observable change. In particular $\mathcal T_{\rm rod}$ drives metric and radiation evolution, and the remainder in (1) can dominate a coefficient suppressed by $1/\ell$.

### Controlling the projection to a fixed later time

The weighted integrals above need justification because $t$ grows without bound when the start recedes. Split the state into $m=(z_\nu,z_g,z_c,B)$, $l=(d,c)$ and $f=(W,Q,V,Y_3,\ldots)$. Let the four regular solutions with unit initial columns have matrices $C(\xi),L(\xi),F(\xi)$ in these blocks. Since $C=I+O(\xi^2)$, on a fixed small interval write **the difference** from adiabatic as

$$
 m=C h,\qquad l=Lh+\tilde l,\qquad f=Fh+\tilde f.
$$

All coefficient bounds here may depend on the fixed degree. Subtract the regular columns' evolution. By (2),

$$
 h_t=\xi^2(B_l\tilde l+B_f\tilde f),\qquad
 \tilde l_t=[A_l+O(\xi)]\tilde l+O(\xi^2)\tilde f,\qquad
 \tilde f_t=[A_f+O(\xi)]\tilde f+O(1)\tilde l
$$

with analytic $B_l,B_f$. The small coupling into $\tilde l$ follows from the cancellation of $W+r$ in $u_\nu+z_\nu+\Psi$ and its photon analogue. The constant stable blocks have forward bounds $C_1 e^{-t}$ and $C_1 e^{-5t/2}$, respectively. The possible repetition of $-3$ is harmless for the latter bound. The same exponents apply to the two separate diagonal propagators with $O(\xi)$ corrections by variation of constants and $`\int_0^t \xi(s)\,ds\le\xi(t)`$.

Initially $h=O(\xi_i^2)$, $\tilde l=O(\xi_i^2)$ and $\tilde f$ has the limiting fast data plus $O(\xi_i)$. For $\tilde l$ use that the regular common solution has differences $d,c=O(\xi^2)$ by the two Euler equations. Up to $\xi\le\xi_0$ put

```math
 L_*=\sup e^{5t/2}\|\tilde l\|/\xi^2,\qquad
 F_*=\sup e^{5t/2}\|\tilde f\|.
```

The two propagator estimates give $`L_*\le C_2(1+F_*)`$ and $`F_*\le C_2(1+\xi_0^2 L_*)`$. In the first integral the remaining kernel is $e^{-(t-s)/2}$, and the second uses $\int_0^t\xi(s)^2ds\le\xi_0^2/2$. Taking $\xi_0$ sufficiently small bounds both uniformly in the start. Comparing again with the constant fast block gives
$\tilde f=e^{A_f t}\tilde f_{\rm lim}+O(\xi e^{-5t/2})$.

Thus in $h_t$ one can replace $B_f$ by $B_f(0)$ and $\tilde f$ by its limiting transient. The total error is $`O(\int_0^{\log(\xi_0/\xi_i)}\xi^3 e^{-5t/2}\,dt)=O(\xi_i^{5/2})`$. Extending the limiting integral to infinity costs the same order. The leftover stable parts at $\xi_0$ are $O(\xi_i^{5/2})$. Equation (5) is precisely this regular projection since $C(0)=I$ and $x/\xi\to1$. Any subsequent fixed finite transfer preserves the order. This proves (1).


## 5. When can the difference matter?

The asymptotic theorem does not give a universal observational threshold. It does locate the regimes. With [Plasma case 1](../Imprint/Plasma.md), $R_0=1.01609\cdot10^{-7}$ and $C=0.00033987793462$. A mode crosses $k/H=1$ at a starting frequency $b=H(y_i)/y_i$. At $y_i=10600$ this is about 3.88 in inverse rulers. Most of the comparison band has already crossed at this start. At $y_i=10^6$ even $b=30$ is outside the horizon in this convention.

| Start $y_i$ | $x_i$ at $b=2.5$ | $x_i$ at $b=9.6$ | $x_i$ at $b=30$ |
|---:|---:|---:|---:|
| 10,600 | 0.6451 | 2.4771 | 7.7409 |
| 100,000 | 0.0771 | 0.2963 | 0.9258 |
| 1,000,000 | 0.00783 | 0.03007 | 0.09396 |
| 2,000,000 | 0.00393 | 0.01505 | 0.04711 |

Frequencies here are continuous scale labels. The closed model allows only $b=\sqrt{w\ell}$. At any sufficiently small nonzero $\xi_i$ the full states differ, initially by §3 and subsequently by invertibility on a finite interval. A particular projected observation can hide the difference. A late preparation that resets acoustic velocities can also change the oscillation phase directly.

**A soluble failure of extrapolation.** Set cold and baryon densities, $A$ and the freely travelling fraction to zero. Keep perfect radiation and initially undisturbed markers. The markers then stay undisturbed. Equation (2) reduces to $P_{tt}+4P_t/t+P=0$ with $t=\xi/\sqrt3$ here only. The two basis functions are $(\sin t-t\cos t)/t^3$ and $(\cos t+t\sin t)/t^3$. The regular coefficient pair is $(-2\zeta,0)$. The finite seed has $P_i=-2\zeta/(2+t_i^2)$ and $t_iP_{t,i}=-P_i$. Its two coefficients divided by $-2\zeta$ are

$$
 C_1=\frac{2t_i\sin t_i+(2-t_i^2)\cos t_i}{2+t_i^2},\qquad
 C_2=\frac{2t_i\cos t_i+(t_i^2-2)\sin t_i}{2+t_i^2}.
$$

The late oscillation amplitude ratio is $\sqrt{4+t_i^4}/(2+t_i^2)$, strictly below one at any finite positive $t_i$, with minimum $1/\sqrt2$ at $\xi_i=\sqrt6$. Even far outside the horizon $C_1=1-\xi_i^2/6+O(\xi_i^4)$. Here the leading correction stays in the fluid. With freely travelling radiation the weighted moment calculation instead requires $a_\nu I_q=3/K$. It is singular as $a_\nu\to0$. The perfect-radiation example cannot substitute for the mixture. The repeated-root case $f_\nu=5/32$ and smaller fractions also require a different remainder estimate.

**Checks.** Run `python memory.py` with NumPy and SciPy. Exact rational checks verify the limiting coefficients and moments. The numerical check evolves every angular order of the finite hierarchies $n=2,8,18$ with cold matter, baryon loading and neutrino stress. It approximates the regular solution by starting at $10^{-9}$ times the target $\xi$ with the leading regular data. It evolves the small differences directly to $\xi_f=0.001$. For the residual of $(\mathcal T_{\rm seed}-\mathcal T_{\rm ad})/\xi_i^2+\mathcal T_{\rm rod}/2$ at unit input it uses the maximum norm, weighting the stable variables by the fixed $\xi_f^2$ to put velocities and counts on comparable scales. At $\xi_i/\xi_f=10^{-8}$ the three values of $(B_{\rm seed}-B_{\rm ad})/\xi_i^2$ range from $-0.500065$ to $-0.500040$. The [output](../../collection/Departure/memory.txt) also checks the degree-two invariant. These very early mathematical starts test convergence. No physical extrapolation of the particle content to those epochs is needed to interpret them as numerical checks.
