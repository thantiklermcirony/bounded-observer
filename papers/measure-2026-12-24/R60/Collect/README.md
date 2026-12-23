# One receiver, two arrivals

**R60 · Causal collection of a signed quantum record**  
[Wave energy](../Work.md) · [Original two cubes](../../R59/Probe.md) · [Late laboratory](../../R59/Volume.md) · [Checks](check.py) · [Results](results.txt)

A single small receiver hears the two opposite signals at different times. It records their difference in local pointers. The signals travel as waves. No quantum pointer spans the two transmitting regions.

For the [specified writer](../../R59/Writer.md) with $\eta=10^{-8}$, the loop background gives a limiting error **below $4.3\times10^{-7}$** at gain four. The same receiver in the winding background tends to a coin flip. On the loop, both the energy added by the switch and the final energy added by the receiver stay bounded as the delay grows. The receiver also has a uniform bound on its field disturbance during collection.

The result uses a **wider switch** in two directions, an independent massless probe, calibrated local couplings, a prearranged Gaussian array, and ideal final readings of commuting smeared quadratures. Preparation, final read electronics and gravitational backreaction are outside this calculation.

## 1. Where and when to listen

Use the chart of [Work](../Work.md), with $s=0$ the end of the switch at area time $\tau$, $H=\log(\tau/T)$ and $\theta=g/H$. The spatial direction between the two transmitters is $X_2$. Keep the two unit cubes centered at $(0,\pm2,0)$ and the rotation of memory $M$ and probe $B$ from [Probe](../../R59/Probe.md). Take the smooth nonnegative unit pulse $p$ supported in $(-1/8,0)$. Set
$$
 h(X)=h_2(X_2)c(X_1)c(X_3).
$$
Here $c$ is one on $[-4,4]$ and zero outside $[-5,5]$. The smooth odd $h_2$ is one on $[1.3,2.7]$ and vanishes for positive arguments outside $(1.2,2.8)$. Take magnitudes at most one. This produces two finite, nearly planar wave fronts in the relevant causal region. The switch extends beyond the original cubes. We recover their common signed contrast under this preparation. Reconstructing an arbitrary difference of cube observables would require a different argument.

The receiver $D$ is a cube of side $1/16$ centered at $(0,1,0)$, fixed in chart coordinates. Write $V=|D|$, $d\mu=d^3X/V$ on $D$, and $w(X)=\chi(X)/V$ for a smooth nonnegative aperture supported strictly inside $D$ with $`\int_D\chi\,d\mu=1`$. Use

```math
 j(s)=\rho(s-15/16)-\rho(s-47/16),\qquad
 J(s)=\int_0^s j(v)\,dv .
```

Start $\rho$ with the unit profile $`15(1-u^2/a^2)_+^2/(16a)`$, $a=3/8$, then convolve with any nonnegative smooth unit mollifier supported in $(-1/50,1/50)$. Both $j,J$ vanish near $s=0,4$. The two windows have opposite unit integrals. At $s=0$ the receiver has yet to receive any influence from the switch. Its clearance is at least $1.2-1-1/32>1/8$, longer than the pulse, while the plateau margin around each transmitting cube is $0.2>1/8$. At $s=4$ the whole receiver lies in the causal future of both unit cubes at $s=0$. Even the greatest spatial distance is strictly less than four. These strict margins persist at sufficiently late finite trials since the metric converges to flat on this chart.

Let $B^{\rm ext}$ denote the probe after the switch **without** the receiver's response. We will collect

```math
 D_B=\int ds\, j(s)\int_D w(X) B^{\rm ext}(s,X)\,d^3X. \tag{1}
```

The use of time windows at one location is important. A spatially uniform constant in the probe cancels, even if its variance grows with the delay.

### Retarded response

In the flat chart limit the probe's first variation in $\theta$ from a unit constant memory and zero probe solves $\Box W=p'(s)h(X)$ with zero past, $\Box=\partial_s^2-\Delta$. This follows by expanding the covariant time derivative $`\partial_s-\theta p h\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)`$ in the quadratic action. The entire relevant domain back to the pulse is in the region $c=1$. Uniqueness and the one-dimensional wave integral, integrating $p'$ by parts, give

```math
 W(s,X)=\tfrac12\int p(v)
   \big[h_2(X_2+s-v)+h_2(X_2-s+v)\big]\,dv .
```

| Window center | Centered arguments of $h_2$ | Values | $W$ throughout aperture and window |
|---:|---|---|---:|
| $15/16$ | $2,0$ | $1,0$ | $1/2$ |
| $47/16$ | $4,-2$ | $0,-1$ | $-1/2$ |

The maximum deviation of either argument is $3/8+1/50+1/16+1/32=391/800<1/2$. The nonzero branches hit the two original cube projections along $X_2$ exactly in the flat calculation. Thus $`\int j\,w W\,ds\,d^3X=1`$. This is the propagation factor after the two half-amplitude arrivals.

## 2. A local array without a shared pointer

Put at each material label $X\in D$ a canonical field pair $q,P$ with $`[q(f),P(l)]=i\eta\int fl\,d\mu`$. Here $P$ without a subscript is **array momentum**. All pairings in this section use $d\mu$ unless specified. There is no spatial derivative in the array action, hence no motion of information between labels by the array. Use a smooth interaction with the **time derivative** of $B$. In the chart let $`\alpha=t/\tau,\ \gamma=(a(t)/a_*)^2`$. From $s=0$ to $4$ use

```math
 \int ds\left[
 \tfrac12\int\left\{\alpha (B_s^2-B_1^2)-\gamma|\nabla_\perp B|^2\right\}d^3X
 +\int_D\{P q_s-P^2/2+\chi J P B_s\}\,d\mu\right].
```

Here $B_1=\partial_{X_1}B$. The external timing uses $s$. The chart generator has nonnegative classical kinetic terms $(\pi_B-wJP)^2/(2\alpha)$ per $d^3X$ and $P^2/2$ per $d\mu$, with $\pi_B=\alpha B_s+wJP$. There is no negative static potential for a large field offset. The equations are
$$
 P_s=0,\qquad q_s=P-\chi J B_s,\qquad
 {\cal L}B=-w j P,\qquad
 {\cal L}=\partial_s(\alpha\partial_s)-\alpha\partial_1^2-\gamma\Delta_\perp .
$$
The array can influence another site only through a retarded field. Its initial correlations are specified below. This choice of kinetic coupling also avoids asking the pointers to follow a large static value of $B$ during the two samples.

With $G$ the retarded inverse of $\mathcal L$, the full probe is $B=B^{\rm ext}-G(wjP)$. Integrating the $q$ equation by parts gives

```math
 q_4=q_0+4P+\chi\int j B^{\rm ext}\,ds-KP,\qquad
 Kl=\chi\int j G(wjl)\,ds .
```

The real deterministic map $K$ is bounded on $L^2(D,d\mu)$ by the finite-time wave energy estimate. Its adjoint acting on one is smooth and supported inside $D$, as is seen by solving the adjoint wave equation backwards with smooth source. Define the precomputed local setting $`b(X)=4-(K^*1)(X)`$. At $s=4$ measure
$$
 R(f)=q_4(f)-P(bf).
$$
All these quadratures commute because multiplication by $b$ is symmetric. The sum from any finite smooth partition of unity $f_i$ is precisely
$$
 \boxed{\quad\sum_i R(f_i)=q_0(1)+D_B.\quad} \tag{2}
$$
The retarded response to the array's own momenta cancels in this one combination. The setting uses the known wave operator and pulse, never the realized momenta or the message. It does not require $K$ to be symmetric. Each patch reads only its own quadrature. Ordinary classical communication can bring the numbers together later. The patches can be arbitrarily small at fixed finite subdivision. We use neither field point values nor simultaneous readings of both members of a canonical pair.

### Preparation and quantum meaning

Take an independent centered Gaussian state for the array. In the normalized real Neumann cosine basis on the cube, with indices $n\in\mathbb N_0^3$, set

```math
 \lambda_n=(1+|n|^2)^{-4},\quad
 \mathrm{Var}\,P_n=\eta\lambda_n/2,\qquad
 \mathrm{Var}\,q_n=\eta/(2\lambda_n)
```

with independent modes and zero symmetrized cross covariance. The constant mode is the function one. Thus the added variance in (2) is exactly $\eta/2$. The array is spatially correlated before use. These are many local degrees of freedom, with the delta canonical commutator, even though the final decision uses a single linear statistic.

The pointer position is a distribution. Smooth patches can be chosen even across the cube faces so $q(f_i)$ has finite variance, by smooth even partitions on the doubled cube. In contrast $P$ is square integrable in mean square. Its covariance diagonal is bounded by $\eta C/2$ with
$$
 C=\sum_{n\in\mathbb Z^3}(1+|n|^2)^{-4}
 \le1+26/16+26(2^{-6}+2^{-5}/5)<3.2.
$$
Indeed each nonzero Neumann index doubles the squared basis bound in that dimension. Count the doubled lattice by shells $`\|n\|_\infty=l`$ with at most $26l^2$ points and use an integral tail after $l=2$.

All output statements refer to linear smeared observables. For fixed trials the retarded expressions follow first for smooth canonical data. They preserve the symplectic pairing by the action, equivalently by differentiating the pairing of two solutions including the shifted $\pi_B$. For the smeared outputs the array source converges in mean-square $L^2$ under mode truncation and the wave response converges in the energy norm. The remaining free-field tests have smooth Cauchy smearings. This defines the corresponding Weyl observables in the input representation. No assertion about a vacuum unitary for all instantaneous canonical variables is needed.

## 3. The decision law

Use the [regular launch states](../../R59/Regular.md). On the loop branch, writing $B^0$ for the entirely free probe, the collected test obeys

```math
 D_B=g P_M+\int j(s)w(X)B^0(s,X)\,ds\,d^3X+o(1) \tag{3}
```

in mean square. Here $P_M$ is the memory momentum after the writer. The error estimate is at fixed $g$.

To justify (3), pull the smooth spacetime test in (1) back to $s=-1/3$. Its compact Cauchy profiles are smooth, uniformly bounded in each fixed derivative order, and admit a Taylor expansion through first order in $\theta$ with remainder $O(\theta^2)$ in the same norms. Indeed the adjoint equations have uniformly smooth coefficients with a uniformly hyperbolic principal part independent of $\theta$. Differentiate in $\theta$ up to twice. The extra terms are first order or lower on previous solutions, so the usual wave energy inequality applied also to spatial derivatives bounds each derivative in turn on this fixed time interval. Finite propagation fixes a common support. The same estimate on differences gives convergence of the first variation to its flat version. The zeroth term uses only $B^0$ and the first derivative only $M$ by the off-diagonal generator.

For either incident field $\Phi$, such a smooth Cauchy test on the loop has the form $H P_\Phi$ times its response to constant position, plus a remainder uniformly bounded in root mean square. The uniform pair gives this immediately. For the other modes use [Volume §§2–3](../../R59/Volume.md). The squared position-test bound is $`O((1+\log a_*+\tau)/\tau)=O(1)`$ before dividing by $H^2$. For chart velocities the frequency weight $\Omega^{-1}$ in that estimate is replaced by $`\Omega/a_*^2`$, apart from the small derivative of $1/\sqrt t$. In chart frequencies $`k=2\pi(n/a_*,m/\sqrt\tau)`$ the resulting sum is bounded by

```math
 \frac{C_N}{a_*\tau}\sum_{n,m}(1+|k|)^{-N}
```

for arbitrary fixed large $N$ by smoothness. Bounded backward transport through the writer preserves these bounds. For the first variation the response to constant memory is $1+o(1)$ by §1. The higher terms contribute $O(\theta^2 H)$ in root mean square. This proves (3).

### Independent probe noise

Use Fourier transforms without a prefactor and with exponential $e^{-ik\cdot X}$ or $e^{-i\omega s}$. Put

```math
 N_j=\frac1{2(2\pi)^3}\int_{\mathbb R^3}
        \frac{|\widehat w(k)|^2|\widehat j(|k|)|^2}{|k|}\,d^3k .
```

The free term in (3) is centered Gaussian and its variance tends to $\eta N_j$. Here are details for the low frequencies, where a growing common displacement could otherwise invalidate this claim.

* The spatial constant position cancels exactly. The residual uniform momentum coefficient is $`O(1/(a_*\tau))`$ from $\log(t/\tau)$.
* For the other modes the scaled free transfer of [Probe §2](../../R59/Probe.md) is uniformly bounded. Away from zero and infinity in chart frequency it tends to a rotation in the scaled quadratures as the index diverges, including the longitudinal sector by the $1/(4t^2)$ perturbation estimate. On this fixed time chart the additional phase is $s|k|+o(1)$ uniformly on annuli. The regular initial covariance correction tends to zero. Thus the variance on each annulus tends to the indicated integral by the mesh volume $`(2\pi)^3/(a_*\tau)`$.
* For $0<|k|\le1$, subtract each mode's value at $s=0$ since $\int j=0$. The scaled position bound in root mean square is $`O(\sqrt{\eta/(a_*\tau |k|)})`$. Its chart derivative gains a factor $`O(|k|+1/(a_*\tau))=O(|k|)`$ by the velocity estimate. Hence the variance summands are bounded by $`C\eta |k|/(a_*\tau)`$, including longitudinal modes. Above unit frequency, rapid decay of $\widehat w$ bounds them by $`C_N\eta(1+|k|)^{-N}/(a_*\tau)`$. These bounds control both tails even for the anisotropic mesh.

The probe is independent of the incoming memory. For the specified Gaussian inputs, (2)–(3) therefore give

```math
 \boxed{\quad R(1)/g\ \Longrightarrow\
 {\cal N}\!\left(\pm m,\ s_M^2+\frac{\eta}{g^2}(N_j+1/2)\right).\quad}
```

Here $m\ge0.000854$ and $s_M^2\le2.4^2\eta/2$. Since $|\widehat w|\le1$, radial integration, Cauchy–Schwarz and Plancherel imply

```math
 N_j\le\frac1{4\pi^2}\int_0^\infty\omega|\widehat j(\omega)|^2d\omega
 \le\frac{\|j\|_2\|j'\|_2}{4\pi}<1.41 .
```

The squared norms are bounded by $80/21$ and $5120/63$ by integrating the two disjoint polynomial profiles before smoothing. At $g=4$, $\eta=10^{-8}$, the separation from zero exceeds $4.93$ standard deviations. The Gaussian tail estimate $e^{-z^2/2}/(z\sqrt{2\pi})$ gives the stated error. Removing the switch leaves (2) independent of the message. Removing one arrival destroys the zero-integral cancellation for that single sample.

On the winding branch the entire causal input from the memory lies in a fixed enlarged proper box just before switching. The independent probe and pointers can be traced out to give a local memory effect. [Volume](../../R59/Volume.md) therefore forces optimal success to $1/2$ for these data. This upper bound does not need (3).

## 4. Disturbance of the collection step

Compare the same switched experiment with and without the array coupling. The extra classical wave for a given array momentum is $-G(wjP)$. Its field cross term has zero expectation because the initial $P$ is centered and independent. The extra expected free-field energy is the expected positive energy of this wave. This difference can be taken in a common regulator and then in the energy norm. The initial and final array kinetic energies are identical and below $0.8\eta$ in expectation. Its kinetic energy is constant during the read as well.

At every intermediate time the wave energy is bounded uniformly in the delay. In fact the square root of twice the chart wave energy obeys the differential inequality $`U'\le C_0 U+|j|\|wP\|_2`$ by multiplication by the time derivative and integration by parts. The metric coefficients and their inverses and first derivatives are uniformly bounded, and $`\mathbb E\|wP\|_2^2\le\eta C\|w\|_2^2/2`$. The chart and normal energies have ratio tending to one. Keeping a smooth aperture of fixed positive size matters for this argument.

For the sharper final cost the chart solution converges in energy to the flat retarded wave. This follows first for smooth sources by applying the difference estimate to the coefficient errors, then by density and the uniform energy bound for the mean-square $L^2$ source. For each array momentum the flat oscillator formula after the pulse gives

```math
 E_{\rm add}(P)=\frac1{2(2\pi)^3}\int |\widehat{wP}(k)|^2|\widehat j(|k|)|^2\,d^3 k.
```

By the covariance diagonal bound and $\int w=1$, $\mathbb E|\widehat{wP}(k)|^2\le\eta C/2$. Radial integration and Plancherel give

```math
 0\le\lim_{\tau\to\infty}\Delta E_{\rm collect}
 \le\frac{\eta C\|j'\|_2^2}{8\pi}<10.4\eta .
```

This last bound holds on either background. It is additional to the switch energy in [Work](../Work.md). For the loop the combined final field-energy increase over no switch and no coupling is at most $g^2 C_P E_h+10.4\eta$ in the limit. On the winding branch the switch itself can cost a diverging amount for no limiting advantage.

These are energies of the specified fields. The model uses scheduled controls and an ultralocal array with no restoring force, storage penalty or charged stress source for its support. It assumes a calibrated quadrature read at the end. It does not budget the cost of preparing the correlated pointers, digitizing, communicating, or resetting them. The point-aperture limit and a dynamical observer satisfying the gravitational constraints throughout are separate problems.

[Three Lean statements](Collect.lean) check the finite weighted array cancellation with arbitrary retarded matrix, commutation pairing and partition identity. [Compiler log](Lean-log.txt). The continuum propagation, Gaussian law and energy estimates are analytical arguments. Run `python check.py` for the exact rational inequalities in [results.txt](results.txt).
