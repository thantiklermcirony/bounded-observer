[All studies](../../ORDER.md) · [Original source](../../collection/Origin/Ceiling.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can an earlier vacuum make enough structure?

[Guide](README.md) · [Background](Basin.md) · [Quantum variables](../Selection/Vacuum.md) · [Projection](../Selection/Attractor.md) · [Numbers](../../collection/Origin/ceiling.txt) · [Checks](../../collection/Origin/ceiling.py) · [Algebra](../../collection/Origin/Origin.lean)

**Moving the start arbitrarily early has a calculable limit in this example.** The limits below allow each spatial frequency to start at a different time. They cover a past spent close to the maximum of the potential as well as a past dominated by the field's motion. The reason is an exact cancellation between the mass term, the gravitational constraint and the homogeneous equation. The rate at which a fluctuation can gain amplitude stays bounded even when the background speed becomes enormous.

## 1. Statement and assumptions

Use [Repair](../Return-Field/Repair.md) with $y=a_0/a$, $A=0.00080594$, $C=0.00034124$, $m=10^{11}$, $a_0^{-2}=10^{-7}$ and $Y=10600$. The proof tolerates $C$ changes of relative size $10^{-10}$ with today's phase still zero. It uses the same inequalities as [Attractor](../Selection/Attractor.md) with that value of $C$ throughout. For the separated phase disturbance write $Q$ for the canonical coordinate and $U=\dot Q$. For each degree $n$ set

$$
 \ell=n(n+2),\quad b=k_0=\sqrt{\ell}/a_0,\quad k=by,\quad
 X=k/m,\quad \sigma=\sqrt{k^2+m^2},\qquad 1\le b\le30.
$$

Take the mean square of one real harmonic, averaged over the degree if necessary. Multiply by $(n+1)^3/(2\pi^2)$ to obtain the contribution per unit $\log(n+1)$ in the sphere sum, using spacing $1/(n+1)$. This is a definition of the displayed dimensionless power and also gives the isotropic point convention. The square root is called rms below. There is no replacement of the evolution equations by flat-space equations.

Assume Einstein normalization $K=1/(16\pi G)$ with light speed one, so $\kappa=4K$ and $`\sqrt{\hbar/\kappa}=2\sqrt\pi\,\ell_{\rm Pl}/r_d`$ in ruler units. Use $\ell_{\rm Pl}\le1.62\cdot10^{-35}$ m and $r_d\ge4.5\cdot10^{24}$ m. See [NIST CODATA](https://physics.nist.gov/cuu/Constants/Table/allascii.txt). A trial ruler of 147 Mpc is comparable to the sound horizon inferred under [standard cosmological assumptions](https://arxiv.org/pdf/1807.06209). This model has not derived a sound horizon. Both the conversion and the gravitational normalization are physical inputs.

At a start $y_s\ge Y$, count mean excitations $\mathcal N_s$ in the **reference** oscillator of positive frequency $\sigma_s$ and momentum $\kappa a_s^3 U$. Equivalently define $2\mathcal N_s+1$ by the ratio of the total second moment of $U^2+\sigma_s^2Q^2$ to its reference ground value. Include coherent displacement. Entanglement with other modes and squeezing are allowed. This is a measure of the initial data in a specified basis, not an invariant number of particles. The frequency in the actual equation can have either sign of its square.

Let $\mathcal A$ be the rms of the exact late growing coefficient $A_g=T_o$ of [Attractor §4](../Selection/Attractor.md) in the same convention. Under linear evolution,

```math
 \boxed{\frac{b^2\mathcal A}{\sqrt{2\mathcal N_s+1}}<
 \begin{cases}
 1.1\cdot10^{-30} & H_s\le m,\\
 1.9\cdot10^{-14} & H_s\le3\cdot10^{59}.
 \end{cases}}
 \tag{1}
```

The second cap, in inverse rulers, is approximately the inverse Planck length for the trial conversion. It is a deliberately generous mathematical cutoff. We do not assert that classical gravity applies so far back. The first line also bounds the remote conformal vacuum limit on a past hilltop. For an instantaneous $Q$ ground state at positive actual frequency $\Omega$, replace $2\mathcal N_s+1$ by $(\Omega/\sigma+\sigma/\Omega)/2$. A choice arbitrarily close to $\Omega=0$ can be very large. Equation (1) does not silently call such a state low energy in both conventions.

## 2. A cancellation valid at arbitrarily high energy

Let $v=\dot\alpha$, $s=m\sin\alpha$, $\omega=m\cos\alpha$, $J=v^2+s^2=3(H^2-A)$. From [Vacuum §2](../Selection/Vacuum.md),

$$
 \ddot Q+3H\dot Q+(\sigma^2+D)Q=0,\qquad
 D=-2s^2+6v^2-2v^4/H^2+4\omega vs/H .
$$

Naively the two middle terms can be of order $H^2$. Put $x=v/H$, $z=s/H$, $S=s/m$, $W=\omega/m$. Eliminate $3-x^2$ before estimating,

$$
 \frac{D}{mH}= 2z[(x^2-1)S+2xW]+\frac{6x^2 A}{mH}.
$$

Since $S^2+W^2=1$, the square of the bracket is at most $(1+x^2)^2$. Write $t=x^2\in[0,3]$. Then

$$
 \frac{1024}{27}-4(3-t)(1+t)^2=4(t-5/3)^2(t+7/3).
$$

The final term containing $A$ is at most $18\sqrt A/m$. Consequently $|D|<6.2mH$ at **all** times. This step uses the exact first-harmonic potential.

Use the positive norm $E^2=U^2+\sigma^2Q^2$ and $N=\log a$. With $p=U$, $q=\sigma Q$, $r=1/(1+X^2)$,

```math
 \frac12\frac{d E^2}{dN}
 =-3p^2-(1-r)q^2-\frac{D}{H\sigma}pq
 \le -3p^2-(1-r)q^2+6.2\sqrt r\,|pq| .
```

The right side is at most $2E^2$ because $5\cdot2>3.1^2$. It is also at most $(-1+6r)E^2$ because $(2+6r)5r\ge 3.1^2r$. The comparisons hold on symmetrized quantum second moments by positivity of every real squared quadrature. They give two forward gains from $X_i$ to $X_f\le X_i$,

$$
 \frac{E_f}{E_i}\le (X_i/X_f)^2,\qquad
 \frac{E_f}{E_i}\le 1.04 X_f/X_i\quad(X_f\ge10). \tag{2}
$$

The latter uses $`\int6r\,dN\le3/X_f^2`$.

## 3. No gain from a long past at high physical frequency

For $X\ge10$ and $H\le m$, first note $H>0.05m$. Otherwise $H/m\le0.05$ all the way to today. In [Repair §3](../Return-Field/Repair.md), the corrected energy $B_e=e+3H\alpha v/2$ then satisfies $|B_e/e-1|\le2.36(0.05)$, $|d\log(B_e/y^3)/d\log y|<0.5$. Indeed the unrounded bound there is at most $1.5(3\pi/2+12.5\epsilon)\epsilon/(1-2.36\epsilon)$ with $\epsilon=0.05$. This uses the first well, guaranteed by the small energy. But $y\ge10m/30>10^{10}$ would imply $e\ge(3C/2)y^{2.5}/1.118>1.5(0.05m)^2$.

Let $d\eta=dt/a$, $u=aQ$ and $\mathcal L^2=|du/d\eta|^2+\ell |u|^2$. The conformal frequency squared is $\ell+a^2(m^2+D-2H^2+v^2)$. Thus
$$
 \left|\frac{d\log\mathcal L}{dN}\right|
 \le\frac{m/H+6.2+2H/m}{2X}\le14.1/X.
$$
Here $|-2H^2+v^2|\le2H^2$. Since $\mathcal L/a^2$ is the norm of $(U+HQ,kQ)$, it lies between $0.89 E$ and $1.1 E$ using $H/\sigma<0.1$ and $k/\sigma>0.99$. Integration gives
$$
 E_f/E_i<6(X_f/X_i)^2 \quad\text{through this region}. \tag{3}
$$
The bound uses $e^{1.41}<4.2$. For a hilltop past this integral converges back to infinite conformal time. The incoming plane-wave vacuum, defined by $u\sim e^{-i\sqrt\ell\eta}\sqrt{\hbar/(2\kappa\sqrt\ell)}$ with the corresponding first derivative, has reference ratio approaching one. Applying the finite bounds and taking the limit proves the first line for this prescription. The integrable perturbation also gives this incoming solution by successive iteration of the free sine-kernel integral. Taking a formal past limit does not guarantee the effective theory is valid there.

For $H\ge m$, put $R=H^2-A-m^2/3$. Then $dR/d\log y=2v^2\ge6R$ and $R>0.66m^2$. Consequently the ratio of the earlier to later $X$ **while $H\ge m$** is below $1.6\cdot10^{16}$ under the second cutoff. The loss of one power of $X_f/X_i$ in (2) compared with (3) costs at most this factor. Monotonicity of $H$ permits only one such interval.

## 4. Absolute normalization and projection to today

Use $F$ for the rms norm $E/m$ including the degree factor. In the reference ground state the single real harmonic has $\langle E_s^2\rangle=\hbar\sigma_s/(\kappa a_s^3)$. Thus
$$
 F_s =\beta_n\sqrt{2X_s^3\sqrt{1+X_s^2}}\sqrt{2\mathcal N_s+1},\qquad
 \beta_n=\frac{m}{2\pi}\sqrt{\frac{\hbar}{\kappa}}
 \left(\frac{n+1}{\sqrt\ell}\right)^{3/2}<2.1\cdot10^{-49}.
$$
The square root before the excitation factor is below $1.5\max(100,X_s^2)$. From the start down to $X=10$ first apply the high-$`H`$ bound if needed and then (3) if needed. From $X=10$ or any later start use the first inequality in (2). This gives

```math
 F_Y \le 1.5(2.1\cdot10^{-49})\,100\cdot6\left(\frac{10m}{bY}\right)^2
 \sqrt{2\mathcal N_s+1}\,L,\quad
 L=\begin{cases}1&H_s\le m,\\ 1.04(1.6\cdot10^{16})&\text{otherwise under the cap}.\end{cases}
```

To project, write $P_i$ for the separated gravitational potential, $T_i=P_i+V_i$ for the regular sum at $Y$. From [Vacuum (3) and §6](../Selection/Vacuum.md), $\sqrt J<35000$, $H/\sqrt J<0.578$, $H/m<2.02\cdot10^{-7}$. In the coordinates $(Q,U/m)$ the vector multiplying $H/(J\mathcal D)$ for $T_i$ is $(v+sv^2/(\omega H),-sm/\omega)$, whose norm is below $(1+3\cdot10^{-6})\sqrt J$, with $|\mathcal D-1|<10^{-6}$. For $k^2 P_i$ the vector is $(\dot v+v^3/H,-mv)$ of norm below $(1+10^{-6})m\sqrt J$. Consequently, in rms,

```math
 \|T_i\|\le0.58F_Y,\quad \|P_i\|\le3.2\cdot10^7 F_Y/b^2,\quad
 \mathcal A\le[0.58+10^{-9}(0.58+6.4\cdot10^7/b^2)]F_Y<0.65F_Y
```

for nonzero $F_Y$. The last step uses the $10^{-9}$ sum drift in [Attractor (3)](../Selection/Attractor.md). These linear estimates apply to rms by the triangle inequality, including arbitrary covariance. This proves (1).

## 5. A measurable consequence even if the growing coefficient nearly cancels

Use negligible freely falling tracers, with no independent marker contribution to the measured velocities. Allow arbitrary starting tracer density. Suppose only that the rms initial velocity potential difference $`\|W_{ti}-V_i\|\le F_Y`$. This allows the common initial velocity and the entire range $`\|W_{ti}-V_i\|\le\mathcal A`$. In [Motion (1)](../Selection/Motion.md), the estimates **before** dividing by $A_g$ hold for arbitrary $A_g,B_d$ by that equation's integral proof. Here $`\|B_d\|=\|P_i-0.6T_i\|\le3.21\cdot10^7F_Y`$, and $`\|c\|\le1.03 F_Y`$ by the sum drift. At $1\le y\le3$,

```math
 \|W_t\|/F_Y \le (0.7+8.5\cdot10^{-6})0.65+
 (1.42\cdot10^{-9}+3\cdot10^{-9}(5.1\cdot10^{-6}))3.21\cdot10^7+
 1.03(5.1\cdot10^{-6})<0.51.
```

Express the motion in the cold calibration used by [Power (1)](Power.md), $`\mathcal A_{\rm vel}=\|W_t\|H_c^2/[(1-p)H^2]`$. This is a unit conversion even when the true decaying mode dominates. Since $1-p\ge0.4$ and $H_c^2/H^2\le1.000004$, $\mathcal A_{\rm vel}<1.28 F_Y$. Thus (1) applies to $\mathcal A_{\rm vel}$ with the two constants replaced by $2.3\cdot10^{-30}$ and $4\cdot10^{-14}$ respectively.

At the eight [survey nodes](Power.md) $b>2.5$. Take the same local large-degree approximation, interpolation, angular model, physical conversion and distance calibration. A squared covariance distance at most 36 requires $\mathcal A_{\rm vel}>2.63\cdot10^{-6}$ somewhere in each region. Inserting that lower bound requires, for at least one contributing node in each region,
$$
 \mathcal N_s > 2\cdot10^{49}\quad(H_s\le m\text{ for every mode}),\qquad
 \mathcal N_s > 8\cdot10^{16}\quad(H_s\le3\cdot10^{59}).
$$
Here a node represents the corresponding smooth local spectrum or a positive normalized band average within the stated range. A discretized fit to eight nodes alone cannot establish a bound for an arbitrary continuous spectrum outside that measurement model. The nodes need not coincide. The number 36 is a declared tolerance, not a significance level.

This rejects a low-reference-occupation origin of the motions under the stated assumptions. Large occupation in a macroscopic mode need not cost large gravitational energy. A different state preparation, additional species, different conversion factors, large initial velocity differences or a different mapping from measured anisotropy to motion must be evaluated separately. The result does not exclude all versions of the observer programme.

Run `python ceiling.py` with the standard library. It checks the numerical inequalities and gives conservative values at the indicated continuous comparison frequencies. The differential inequalities and transfer arguments are given above.
