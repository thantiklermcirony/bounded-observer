[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R131/Flow/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A random dial sweep can count crossings without following a line

**Daniel John Murray · Bounded Observer R131 · 25 December 2026 · Conditional measurement theorem**

[Finite clock variant](Clock.md) · [Exact arithmetic](../../../../papers/signal-2026-12-25/Inside-R131/Flow/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R131/Flow/check.txt) · [Formal steps](../../../../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R131/Flow/Flow-log.txt)

A weak line can be difficult to find in an energy histogram. But the less a mode overlaps a local load, the slower its energy moves as that load increases. With the right launch, **the time it spends in the energy bin cancels its low probability of detection**. Here “time” means range of settings. Each trial uses a static cell.

This gives a way to read a boundary phase from a random sweep. For a scalar monotone interior a finite grid can count crossings and enclose the first return. The example is intentionally expensive. Its sufficient budget is $10^{23}$ energy readings and two sets of $10^{19}$ calibration readings. No claim is made that this is necessary or practical.

## The measurement contract

Use $`W\ge2^{20},\ L=9W,\ P=W^4,\ c=1/(4P),\ b=1/2,\ k_*=2P\sqrt2,\ \beta=1/\sqrt2`$. Assume the R130 cell on $[0,L]$ with Dirichlet walls,
$$
 H_t=c\partial_r^2+2P g(r)+t f(r) vv^T,\qquad
 f(r)=\tfrac{35}{8}(1-(4r-1)^2)^3\quad(0\le r\le b),
$$
with $f=0$ elsewhere. Here $v$ is a fixed real unit internal direction, $g=I$ on $[0,1]$ and the remaining bounded real symmetric potential is fixed. The knob is $s\in[0,1]$, $t=\gamma s$. A prior scale bound $7\le\gamma\le8$ ensures coverage and limits the load. It does not tell us the return setting. Require regular bright matching in the band of interest. In particular the scalar case has no dark solutions. A decoupled orthogonal sector can simply be omitted.

For each launch $\psi$ assume independent energy samples from its spectral measure in $|E|\le1024$, normalized after band selection. In the stationary clock model this is the distribution of $-q$ for a band-projected launch when $q+H_t=0$. Readout error is bounded by $\sigma$ in energy. We do not assume access to level names, individual intensities, or the prepared spectrum in advance. We **do** assume this sampling law, the absolute energy scale, the two launch envelopes, exact finite knob settings and independent repetitions. The construction does not supply the clock hardware or prove that it can realize this law. Selective loss inside the band is outside the contract.

## 1. Calibrate with a first moment

Both launches have unit normalization and shape $`a(r)e^{ik_*r}v/\sqrt B`$, with $a=\sin^{24}(2\pi r)$ on one half-unit interval and zero elsewhere. Use $[0,b]$ for calibration and $[b,1]$ for the sweep. The integrals are
$$
 A=\int a=\binom{24}{12}2^{-25},\qquad
 B=\int a^2=\binom{48}{24}2^{-49},\qquad
 \rho=A^2/(2B)\simeq0.05669 .
$$
The **full** calibration means at 1 and 0 differ by $\gamma F_a$ with $F_a=\int a^2 f/B>1.8$. On $[1/8,3/8]$ the profile is at least $(35/8)(3/4)^3$ and the integral of $a^2$ outside is at most $2^{-25}$. The replay certifies $F_a=4.26907736$ within $10^{-7}$ by expanding the sine power into cosines. With $x=2r$ and $j\ge1$, integrating the sextic against the cosine by parts gives

```math
 \int_0^1 140x^3(1-x)^3\cos(2\pi jx)\,dx
 =140\left(\frac{12}{(2\pi j)^4}-\frac{720}{(2\pi j)^6}\right).
```

The integral at zero frequency is one.

### Band error

Conjugating by the carrier on either open interval gives $`T=i\sqrt2\,\partial_r+c\partial_r^2+t f`$. Extension by zero makes no boundary distributions through power 12 because the envelope vanishes to order 24. The trigonometric polynomial has maximum frequency $48\pi<151$ and orthogonal Fourier modes on that interval. Within the interval $|f^{(j)}|\le(35/8)18^j$ by the elementary derivative bounds in the replay. On the open unloaded half these derivatives vanish.

Put $b_n=151+18n$, $C_0=1$ and $C_{n+1}=C_n(\sqrt2 b_n+c b_n^2+35)$. Then $`\|\partial^j T^n a\|_2\le C_n b_n^j\sqrt B`$ for interior derivatives by induction. The product term uses the binomial sum $(b_n+18)^j$. Hence the excluded probability is bounded by $p=(C_{12}/1024^{12})^2<5\cdot10^{-11}$ and the excluded absolute first moment by $1024p$, using the spectral moment of order 24. Conditioning adds at most another $1024p$ to the mean error.

Estimate $\gamma$ from the difference of the two sample means divided by the known shape factor. If each sample mean differs from its expectation by at most $m$, the shape error is at most $d$, and each reading has error at most $\sigma$, then
$$
 |\hat\gamma-\gamma|\le G=\frac{2(m+\sigma+2048p)+8d}{1.8-d}.
$$
For the numerical bound use $d=10^{-7}$, $m=6\cdot10^{-6}$ and $\sigma=10^{-14}$. The result is below $10^{-5}$. These shape and readout tolerances are specified inputs.

## 2. Why the sweep works

Let $y$ solve the left scalar equation with $`y(0)=0,\ y'(0)=k_*`$. At $b$ write $(y,cy')=a_0(\sin\theta_L,\beta\cos\theta_L)$. The remainder, with all spectator components still joined, supplies the analogous right angle $\theta_R(E)$ in the same direction of derivative. A bright energy satisfies
$$
 \Phi(E)-u(E,t)\in\mathbb Z,\quad
 \Phi(E)=[\theta_R(E)-\theta_L(E,0)]/\pi,\quad
 u(E,t)=[\theta_L(E,t)-\theta_L(E,0)]/\pi.
$$
Green's identity gives $`\theta'_R>0,\ \partial_E\theta_L<0,\ \partial_t\theta_L>0`$. For example the three derivatives are respectively the right squared norm, the negative left squared norm and the left integral $\int f y^2$, each divided by $\beta$ times its own squared boundary amplitude. On $|E|\le10^{-4}$ the left approximation is
$$
 |u(E,t)-t/(\pi\sqrt2)|\le2D/\pi,\qquad D=10^6/P .
$$
Thus at full scale $`1.5<u<2`$. Define a taper on nonnegative turns by $h(u)=\max(0,\min(2u,1,3-2u))$. For $z\in[0,1)$ the possible crossings occur at $u=z,z+1$ where $z$ is the fractional part of $\Phi$. The weights sum to one. A second crossing outside the scan has zero weight. At either crossing $e^{2\pi i u}=e^{2\pi i\Phi}$.

For a normalized eigenfunction let its active component on $[0,1]$ be $\lambda y$, and define

```math
 I=\int f y^2,\qquad J=\left|\int_b^1 a(r)e^{-ik_*r}y(r)\,dr\right|^2/B .
```

Differentiating the eigenvalue equation against the eigenfunction gives $dE/dt=|\lambda|^2 I$. The probability of the energy under the full sweep launch is $|\lambda|^2 J$. Consequently its probability times $dt$ equals $(J/I)dE$ on the moving branch. This is the change of variables behind [spectral averaging](https://arxiv.org/abs/2010.02679). On a compact band only finitely many branches enter, by bounded perturbation of a compact-resolvent problem. Integrate over them and then sum the crossings at each energy.

### Local overlap estimate

On the free and loaded halves put $`k=k_*\sqrt{1+(t f-E)/(2P)}`$. The real vector $`(\sqrt{k/k_*}y,y'/\sqrt{kk_*})`$ evolves by a rotation at rate $k$ plus a diagonal perturbation $(k'/2k)\mathrm{diag}(1,-1)$. The latter has integral norm below $9/P$ by the single rise and fall of $f$. Removing the rotation and summing the ordered series costs below $10/P$. The endpoint scalings differ from one by less than $600/P$. Taylor's formula gives $`|k-k_*-(t f-E)/\sqrt2|\le(t f-E)^2/(2P)`$. Thus $y$ and $`y'/k_*`$ differ from the sine and cosine at phase

```math
 \chi=k_*r+(t\int_0^r f- Er)/\sqrt2
```

by less than $D$ in pair norm, and the lifted angle error is also below $D$ using the same bounds before rounding up. This proves the estimate for $u$.

Integration by parts against $e^{2i\chi}$ bounds $|\int f e^{2i\chi}|$ by $10/P$, since $\chi'>2P$, $\int|f'|=35/4$ and $\int|\chi''|\le70$. Therefore $|2I-1|<5D$. In the integral for $J$ the forward sine term leaves $\int a e^{-iEr/\sqrt2}$ up to the common phase. Its squared modulus divided by $A^2$ lies between $1-E^2/16$ and one, by averaging the cosine of pairwise phase differences on width $1/2$. The backward oscillation contributes an integral at most $1/P$ by parts using $\int |a'|=2$ and frequency $`2k_*-E/\sqrt2`$. After dividing the amplitude by $A/(2\sqrt B)$ the combined error is below $3D$. With $p_t$ the excluded sweep probability,
$$
 \left|\frac{J}{I\rho(1-p_t)}-1\right|\le\eta,\qquad \eta=10^{-8}.
$$

### A phase estimate from each bin

Let $`\varphi_x(E)=(1-|E-x|/w)_+/w`$ with the enlarged support $|E-x|\le w+\sigma$ inside $|E|\le10^{-4}$. Draw $s$ uniformly on $[0,1]$ and measure energy. The ideal complex score is $Y=h(u)e^{2\pi i u}\varphi_x(E)$. The change of variables, taper and overlap bound imply

```math
 \left|\frac\gamma\rho\mathbb E Y-\int\varphi_x(E)e^{2\pi i\Phi(E)}\,dE\right|\le\eta.
```

Without taper, the marginal energy probability on this band is bounded by $2(1+\eta)\rho/\gamma$ times interval length because there are at most two crossings. This upper bound needs no derivative bound on the hidden region.

### Finite knob settings

The continuous uniform setting is an integration device. For the numerical contract take the midpoint $s'$ of a uniformly random dyadic cell of width $d_s=2^{-192}$. Couple it to $s$ in that cell. The operator difference has norm at most $`a_*=35d_s`$. Even if levels are arbitrarily close, the difference in **unconditioned** mean triangular scores between the two settings is at most

```math
 \frac1\pi\int_0^\infty\min(1,4/(w\xi)^2)\sqrt{2a_*\xi}\,d\xi
 <4\sqrt{a_*}/w^{3/2}.
```

Indeed the triangle is a convolution of two uniform densities of width $w$, so its Fourier transform has the indicated squared-sinc bound. Integrating the derivative of the product of one forward and one backward propagator bounds their difference by $`a_*\xi`$. Unitarity also bounds it by 2. Use the geometric mean, then split at $2/w$. This argument applies before conditioning since the triangle is inside the clock band. At the numerical values below even after multiplying by $\gamma/\rho$ the bound is below $10^{-9}$. The same holds for a triangle of width parameter $2w$. Require its support inside the stated narrow band too.

For clarity, first compare with the ideal moment **without** band conditioning. Its overlap bound holds with the same $\eta$. Replacing the spectral measure by the grid version, while keeping the ideal local phase factor evaluated at continuous $s$ and true energy, needs care since that factor depends on energy. Instead first replace it by $h(\hat u)e^{2\pi i\hat u}$ with $\hat u=\hat\gamma s'/(\pi\sqrt2)$, independent of energy. On successful independent calibration its turn error is at most $d_u+2d_s$ with $d_u=G/(\pi\sqrt2)+2D/\pi$. The complex taper has Lipschitz constant at most 9. The bias in the scaled mean from this step is below $19(d_u+2d_s)$ by the continuous marginal bound. Now apply the grid estimate.

The scaled expected triangular score on the grid for either width, without a phase factor and conditioned on the band, is at most $(2(1+\eta)+10^{-9})/(1-p)<2.01$. Conditioning thus costs at most another $2.01p<10^{-9}$ in the scaled complex mean. With $r=\sigma/w=10^{-4}$, the indicator of $|E-x|\le w+\sigma$ is bounded by $4.4w$ times the triangle of width parameter $2w$. The scaled expectation of this indicator is below $9w$. Thus readout error costs at most $9r$ by the triangle's Lipschitz constant $1/w^2$. In total the bias is bounded by

```math
 B_*=\eta+19(d_u+2d_s)+9r+2\cdot10^{-9}.
```

For $N$ independent trials the expected squared fluctuation of the scaled complex mean is bounded by
$$
 V=\frac{9\gamma}{\rho w N},
$$
using the enlarged interval probability and maximum score $1/w$. With $M$ bins from the same trials, all scaled sample errors around their means are at most $\delta$ and both calibration errors around their means are at most $m$, except with probability at most
$$
 M V/\delta^2 + 2\cdot1024^2/(N_0 m^2)
$$
by the second moment inequality and union bound. Here $N_0$ is the number of independent samples per calibration endpoint. Apply the calibration fluctuation bound to the exact band energies before bounded readout error. Independence for the sweep includes its measurement errors across trials.

## 3. Counting turns needs a bound on hidden delay

In a scalar cell with $g$ continuous, piecewise smooth, monotone and $1\le g\le4$, the right wave number ratio belongs to $[0.99,2.01]$. Starting with squared trace amplitude one at the cut, the scaled real vector above has squared norm at most $1/0.99$. Monotonicity and the diagonal perturbation bound multiply this by at most $2.01/0.99$ along the remainder. Converting to the squared wave costs another $1/0.99$. Thus $`\theta'_R<3L`$ by the norm formula. The free left half contributes less than two, so $0<\pi\Phi'<4L$. This is a scalar prior. The sweep moment itself requires no such prior.

The triangular energy average differs from the central unit phasor by at most $8Lw/3$. After replacing the gain in the final scale factor too, the complex error is at most

```math
 e+(1+e)G/7,\qquad e=8Lw/3+B_*+\delta .
```

For $W=2^{20},\ w=10^{-10},\ M=129,\ N=10^{23},\ N_0=10^{19},\ \delta=0.00235$ the bound is below 0.006 with simultaneous confidence above 99%. The argument error in turns is below 0.001 by the ratio of imaginary displacement to minimum real projection.

Use centers $i/(8L)$ for $-64\le i\le64$. Adjacent true increments are less than $1/6$ turn, so the estimated increments have unique lifts in $(-1/2,1/2)$. The 0.001 error remains absolute at every grid point up to one common integer. It does not accumulate from increment to increment. If the two endpoint intervals avoid all integers, the difference of the floors counts every bright line at zero load. If an endpoint straddles an integer, that test must report uncertainty.

For a fixed setting $s$, subtract $\hat u$ from the lifted estimates and widen the errors by $d_u$. The exact function $\Phi(E)-u(E,\gamma s)$ is strictly increasing in energy, so a strict bracket on an integer encloses a unique line. The same integer at different settings follows one branch. For any such baseline energy the first positive return occurs at $u=1$, hence

```math
 \frac{\sqrt2(\pi-2D)}{\hat\gamma+G}\le s_*\le
 \frac{\sqrt2(\pi+2D)}{\hat\gamma-G}.
```

This is an inference from the calibrated load law. It does not require that a detector saw the second arrival. As in R130, on a rising line up to this return the relative right angle is positive and less than $\pi$ since the left angle decreases with energy. This verifies the gap of the right problem with its boundary rotated to the starting line.

### Worked synthetic case

In a free scalar interior the right solution is proportional to $\sin k(E)(L-r)$ with constant $`k(E)=k_*\sqrt{1-E/(2P)}`$. The ratios $`k(E)/k_*`$ at both traces differ from one by less than $1/P$ on the grid. Taylor's formula and the two angle errors therefore put $\Phi(E)$ within $10/P$ turns of $`(-k_*L+LE/\sqrt2)/\pi`$ up to a common integer. The [script](../../../../papers/signal-2026-12-25/Inside-R131/Flow/check.py) encloses the large carrier phase with Machin's formula and integer square roots. It constructs wrapped estimates alternating near the two edges of the allowed error. These are synthetic input boxes, not a simulation of $10^{23}$ trials.

The grid endpoint estimates lift to 0.968366 and 4.569631 turns. Their error intervals force **four crossings**. With a true full-scale load of 7.5 and an estimate high by 0.000007 the inferred return setting lies between 0.59238326 and 0.59238441. The same integer 2 gives these energy brackets.

| Setting | Lower grid index | Upper grid index |
|---|---:|---:|
| 0 | −28 | −27 |
| 1/3 | −8 | −7 |
| 1/2 | 2 | 3 |

Multiply grid indices by $1/(8L)$. These brackets are much wider than the precision needed for the strongest R130 pole count. The example establishes a finite sufficient budget under an explicit reader contract. It gives no guarantee for a sparse practical experiment.

## What survives if the delay bound fails?

The bin-averaged phasor remains accessible under the regular measurement assumptions. A narrow extra rotation can change the integer count while changing a bounded average very little. For instance a phase difference of exactly one turn after a short interval has no effect on either complex phasor outside the interval. To convert the average to an exact count one needs a delay or equivalent resolution guarantee. The scalar propagation argument does not apply unchanged to several coupled channels, where a normalized active boundary trace can hide a large spectator amplitude.

The [11 Lean statements](../../../../papers/signal-2026-12-25/Inside-R131/Flow/Flow.lean) verify the taper partition, change-of-variable algebra, calibration and conditioning bounds, an error product, lift uniqueness and bracket steps. The differential equation, spectral averaging, sampling analysis and physical assumptions are written arguments. Run **python -B check.py** and **lean -j4 -DwarningAsError=true Flow.lean** with the project Mathlib environment. The arithmetic replay checks constants and synthetic boxes. No physical measurements were made.
