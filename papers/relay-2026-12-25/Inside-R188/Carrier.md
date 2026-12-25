# A local wave network can reproduce the clock phase

**Daniel John Murray · Bounded Observer · R188 · Constructive alternative**

[Guide](README.md) · [Lower bounds](Rigidity.md) · [Numerical checks](carrier.py)

A wave on a ring can reset exactly while leaving a quadratic phase. Adding a single oscillator at a junction lets three such rings pass both of R187's preferred tests. A frequency comb at the junction can reproduce the **entire** reduced middle-window phase on a continuous interval. The cost of the exact result includes an unbounded coupling to the incident waves.

With bounded source operators one can approach the same square-root phase to joint state error $\epsilon$ with integrated source norm $O(\log(1/\epsilon))$. The design uses finite propagation speed in the links. Its controls and spectrum are prescribed. These are countermodels to an inference from an endpoint experiment, without any claim that the specified mechanisms occur in nature.

## 1. A controlled rotation from a wave

Take three independent periodic strings of length $L$, density $\rho$ and wave speed $c$, meeting at a junction. On ring $i$ a conserved source $x_i\in[-1,1]$ occupies a footprint opposite the junction. This notation includes joint spectral sectors of commuting quantum inputs. The junction carries a common integer-valued observable $K$. Put

$$
 T=L/c,\quad \omega=2\pi/T,\quad
 \rho c g^2=2\pi\hbar,\qquad s=x_1+x_2+x_3.
$$

Each profile is a normalized triangle $`f(y)=w^{-1}(1-|y|/w)_+`$ on the periodic coordinate, $w=L/5$. Write $h(y)=f(y-L/2)$. The separation of footprints is $L/10$. As in R187's elastic field, one register acts throughout each footprint. The finite speed refers to the gaps between registers. This idealization gives no microscopic model of an extended register.

During a rotation apply the Hamiltonian below for $2T$. Vacuum constants are subtracted. The free uniform modes are untouched and can be factored out throughout.

```math
 H=\hbar\omega K+
 \sum_{i=1}^3\int dy\left\{
 \frac{\pi_i^2}{2\rho}+\frac{\rho c^2}{2}
 (\partial_y\psi_i-g h K)^2
 -\rho c^2g\,a x_i u(t) f\,\partial_y\psi_i\right\},
```

$$
 u(t)=1+r\cos(\mu\omega t),\qquad
 \mu=5/2,\qquad r=\pi\sqrt{7/15}.
$$

Here $\pi_i$ is canonical momentum. Take $K\ge0$ for now. The Hamiltonian is **affine** in the source strengths. Completing the square costs at most $\rho c^2g^2a^2u^2\int f^2/2$ per ring because $fh=0$. The shifted string is a unitary translation of the free nonuniform field plus a nonnegative uniform-strain term. This provides a lower bound independent of the junction occupation. One may define the evolution first in each $K$ sector by forced oscillators, then take the direct sum. The square integrable first derivatives of the profiles suffice for finite excitation energy on each sector over the pulse.

Exactly at the end, apart from free evolution the result is

$$
 \boxed{W(s)=\exp[-i\kappa s K]},\qquad \kappa=4\pi a .
$$

Every nonuniform string mode returns on **all** initial states. Reversing $a$ gives the inverse. The controls never include a product of source strengths. A static source added to a free oscillator produces only a quadratic phase. Here the multiplication of the junction occupation by strain is essential.

## 2. Checking the return and its timing

Write $F_n=\int f(y)e^{-2\pi i n y/L}dy=\mathrm{sinc}^2(\pi n/5)$, $G_n=(-1)^nF_n$, with $\mathrm{sinc}(v)=\sin(v)/v$. The nonuniform mode frequencies are $|n|\omega$. Both the static and cosine forces have zero Fourier integral at each mode over $2T$. Thus each forced trajectory closes. In a sector $K=k$ the phase angle in $e^{i\Phi_i}$ on one ring is

$$
 \frac{\Phi_i}{2\pi}=
 -k^2\sum_n |G_n|^2+
 \sum_{n\ne0}|kG_n+a x_i F_n|^2+
 \frac{a^2x_i^2r^2}{2}
 \sum_{n\ne0}\frac{n^2|F_n|^2}{n^2-\mu^2}.
$$

For a real oscillator of mass $\rho$ with interaction $-F(t)q$, the phase apart from scalar loading terms is $`\int F q_{\rm driven}\,dt/(2\hbar)`$ for the initially resting classical response. This follows from the scalar commutator of free coordinates at two times. The response to a constant contains $1-\cos(n\omega t)$. The response to the cosine contains $(\cos(\mu\omega t)-\cos(n\omega t))/(n^2-\mu^2)$ after taking out $\omega^{-2}$. Integrating over $2T$ gives the displayed terms by orthogonality, including the factor $1/2$. The first term is the direct loading of $K$. Normalization uses $\rho c^2g^2(2T)/(2L\hbar)=2\pi$.

Parseval gives $\sum_{n\ne0}|F_n|^2=7/3$ and $\sum_{n\ne0}\bar F_n G_n=-1$. The remaining sum is $-10/\pi^2$. To see this set $d=1/5$ and write it as

$$
 \frac{1}{\pi^4d^4\mu^2}\sum_{n\ne0}
 \sin^4(\pi nd)\left[\frac1{n^2-\mu^2}-\frac1{n^2}\right].
$$

For $0\le v\le1$, the periodic series with coefficients $1/(n^2-\mu^2)$ sums to $-\pi\cos(\pi\mu(1-2v))/(\mu\sin(\pi\mu))$, as direct Fourier integration verifies. It vanishes at $0,d,2d$. Expanding the fourth power therefore kills the first fraction, including its zero mode. In the second term use $\sum_{n\ne0}(1-\cos(2\pi nv))/n^2=2\pi^2v(1-v)$, obtained by integrating the quadratic for its Fourier coefficients. The fourth-power sum with $1/n^2$ is $\pi^2d/2$. Consequently the $x_i^2$ coefficient vanishes, while $\Phi_i=2\pi(-k^2-2ka x_i)$. The $k^2$ phase is a whole number of turns and the free junction rotation is also an identity. This proves §1.

**Independent starts.** A source may start its own full $2T$ drive up to $T/10$ earlier or later than the $2T$ junction window. An arbitrary initial cosine phase is also allowed. Isolated self terms still close with identical phases by time translation and orthogonality to both quadratures. In the mixed term integrate the constant junction drive first. The time-symmetric response uses $`\int_0^{2T}\sin(|n|\omega|t-v|)\,dv`$, which equals $2(1-\cos(n\omega t))/(|n|\omega)$ inside the window and zero outside. Summing the resulting weights $\bar F_nG_n(1-\cos(n\omega t))$ yields

```math
 -\frac L2\int f(y)[h(y+ct)+h(y-ct)]\,dy.
```

This is zero within $T/10$ of each end. The shifted drive therefore covers all the nonzero weight, and its cosine part still integrates to zero over two circuits against a $T$-periodic function. The argument concerns isolated rotations, with padding if required. The estimates below use aligned windows and the stated cosine phase. Exact duration, wave spectrum and coupling calibration remain inputs.

## 3. The three-source phase and the whole square root

At the junction use oscillators $b_m$, $K=\sum_{m\ge1}m b_m^\dagger b_m$. Denote displacement by $D(\alpha)=\exp\sum_m(\alpha_m b_m^\dagger-\bar\alpha_m b_m)$. Conjugating by $W(s)$ gives $`C(\alpha)=D((e^{-im\kappa s}\alpha_m)_m)`$. Multiplying four displacements gives

```math
 C(\alpha)D(\beta) C(-\alpha)D(-\beta)
 =\exp\left[2i\,\mathrm{Im}\sum_m
                 \alpha_m\bar\beta_m e^{-im\kappa s}\right]I .
```

The strings and junction both return up to their free evolution, including on joint input states. The Weyl identity here is the scalar commutator of two linear generators. The exact construction uses four rotations and four local displacements.

**One oscillator.** Choose $\kappa=\pi/2$ and $\alpha_1=-\beta_1=\sqrt{\pi/16}$. The phase is $(\pi/8)\sin(\pi s/2)$. At $x_1,x_2,x_3=\pm1$ this equals $-(\pi/8)x_1x_2x_3$. With ideal R187 preparation of a probe of population difference $v$ and other signs $u,w$, its coherence is $\sqrt{1-v^2}\exp[-i(\pi/4)uw]$. At $v=0$ the two diagonal and two off-diagonal products are $-i,+i$. Hence R187's score is $R=(|-i-i|+1+1)/2=2$, and the comparison of populations $v=\pm1/43$ at the same other signs is $`\mathrm{Re}\,L=1-43^{-2}`$. This meets the preferred joint decision while individual coherences can differ from the reduced model.

**All phases on an interval.** The desired R187 middle-window function is

$$
 \phi(s)=-2N\lambda\int_0^1
       \left(\sqrt{1+\eta b(t)s/N}-1\right)dt,\qquad
 b(t)=[4t(1-t)]^3,\quad N=3,\quad\lambda=768768,\quad\eta=1/36 .
$$

Take $\kappa=\pi/12$. Multiply the real analytic function on $[-12,12]$ by a smooth cutoff equal to one on $[-3,3]$ and zero near the endpoints, then extend periodically. Write its real Fourier series as $p_0+2\mathrm{Re}\sum_{m\ge1}p_m e^{-im\kappa s}$. Choose $\alpha_m\bar\beta_m=i p_m$ with both magnitudes $\sqrt{|p_m|}$. A common phase supplies $p_0$ if needed. This yields the full $\phi$ on the stated interval, even for continuum labels. Repeated integration by parts gives finite $S_j=\sum_{m\ge1}m^j|p_m|$ for every fixed nonnegative $j$. The displacements therefore exist on Fock space. This is a programmed spectrum. It assumes the target function as input. Agreement of all those phases alone cannot explain why nature should select that function.

## 4. Energy, control and the clock

A displacement $D(\alpha)$ takes a window $T$ with local Hamiltonian

$$
 \hbar\omega K+\frac{i\hbar}{T}\sum_m
 \left(\alpha_m e^{-im\omega t} b_m^\dagger-
       \bar\alpha_m e^{im\omega t} b_m\right).
$$

In the rotating frame the force is constant. The end rotation is a whole turn on every occupation. Completing the square bounds this Hamiltonian below by $-\hbar\sum_m|\alpha_m|^2/(T^2 m\omega)$, and likewise for the other pulses. The total duration is $12T$ for aligned windows. A classical clock sets the schedule, including the $5\omega/2$ modulation and drive phases at the junction frequencies. The exact comb can require unbounded frequency support. The controller's motion and gravitational stress have not been derived. This construction is externally timed.

Here are explicit costs for a vacuum start. Condition on the source labels. At the edges of each pulse the junction is coherent with each amplitude at most $2\sqrt{|p_m|}$ in magnitude by the displacement rectangle. This bound holds through the displacement ramps. During wave interactions $K$ is conserved, so independent Poisson occupations at launch give

$$
 \langle K\rangle\le4S_1,\qquad
 \langle K^2\rangle\le16S_1^2+4S_2.
$$

Energy below is in units $\hbar/T$. Each ring immediately loads $\pi(10/3)\langle K^2\rangle$ when switched on. The absolute mean switching work at both ends totals twice this amount since the wave returns. The transient free wave energy above vacuum is at most

$$
 1000\pi\left(\sqrt{\langle K^2\rangle}+|a|(1+r)\right)^2
$$

per ring. Indeed the driven mode velocity and frequency times displacement combine into the integral of a rotated acceleration. Its spatial norm is at most $`2T c^2 g\|f'\|_2(|k|+|a|(1+r))`$ with $`\|f'\|_2^2=250/L^3`$. Square, multiply by $\rho/2$ and average. This is a conservative peak bound.

The wave observable multiplying $-a x_i u(t)$ in dimensionless units is

```math
 Y_i=\frac{T}{\hbar}\rho c^2g\int f\partial_y\psi_i\,dy .
```

It has infinite operator norm. Conditional on $k$ and the labels its distribution in the evolving state is Gaussian, since a linear drive takes the vacuum to a coherent state. Put

```math
 D_*=4\pi(7/3),\qquad
 d_*=|a|(1+36r/11),\qquad
 \sigma_*^2=\pi\sqrt{2500/3}.
```

The absolute mean is at most $`D_*(|k|+d_*)`$. In fact the mean is $2\pi$ times the sum over $n\ne0$ of

$$
 \bar F_n\left[(kG_n+a x_i F_n)(1-\cos n\omega t)
 + a x_i F_n r\frac{n^2}{n^2-\mu^2}
       (\cos\mu\omega t-\cos n\omega t)\right].
$$

Use $|n^2/(n^2-\mu^2)|\le36/11$ and Parseval. The vacuum variance of the smeared gradient before multiplying by the dimensional factors is $\hbar\sum_{n\ne0}|2\pi n/L||F_n|^2/(2\rho c L)$. Cauchy–Schwarz bounds it by $`\hbar\|f\|_2\|f'\|_2/(2\rho c)`$, giving variance at most $`\sigma_*^2`$ for $Y_i$.

Thus the root mean square of $Y_i$ is at most $`J=D_*(\sqrt{\langle K^2\rangle}+d_*)+\sigma_*`$. The integrated root mean square exposure to each source over the four rotations is at most $8|a|(1+r)J$. This finite state-dependent quantity coexists with **infinite operator norm exposure**. The absolute work from varying each source envelope is at most $|a|J[2(1+r)+20r]$ per rotation by total variation. In a displacement window the absolute mean work from the local drive is at most $8S_0+8\pi S_1$ including both switches by the amplitude bound. These work bounds concern integrals of absolute mean power and jumps. Net mean work is zero after a complete ideal cycle with degenerate data, restored mediators and controls off. Resources for preparing and operating the external controller are additional.

## 5. Replacing the comb by a finite junction

Now require only an error $\epsilon\in(0,1]$ in joint state vector norm, uniformly in the source cube, with a specified initial blank junction and vacuum nonuniform waves. Free uniform coordinates are factored out in their own interaction picture. No normalizable free-particle vacuum is assumed. The target is the same blank and waves times $e^{i\phi(s)}$. The estimate also holds on arbitrary superpositions of these source sectors since they stay orthogonal. We first limit $K$ to integers in $[-M,M]$ with degeneracies allowed. During rotations use $\hbar\omega(K+M)$ to keep the free junction energy nonnegative. The return in §1 is unchanged.

Let $\ell=\phi'(0)=-\lambda\eta(16/35)$. Supply $\ell s$ by independent local scalar Hamiltonians $-\hbar\ell x_i/T$ in one window $T$. These count in the source norm. For $P=1024$, $\kappa=\pi/12$, define

```math
 G(z)=\exp\{i[\phi(\arcsin(z)/\kappa)
                 -\ell\arcsin(z)/\kappa]/P\}.
```

For $|s|\le3$, $z=\sin(\kappa s)$ satisfies $|z|\le1/\sqrt2$ and inverts exactly. The sum of absolute Taylor coefficients of $\arcsin(z)/\kappa$ is $6$ by positivity and its endpoint limit. For the exponent of $G$, multiplication of absolutely summable series and the binomial expansion give an absolute coefficient sum at most

$$
 \frac{2N\lambda B_2}{P}
 \left[1-\sqrt{1-1/18}-1/36\right]<0.610,\qquad
 B_2=\int_0^1 b(t)^2dt=\frac{4^6(6!)^2}{13!}.
$$

Here $6\eta/N=1/18$ and all moments of $b$ above the first are at most $B_2$. The absolute coefficient sum of $G$ is therefore below $e^{0.610}<2$. Its Taylor truncation at degree $M$ evaluated at $\sin(\kappa s)$ gives a trigonometric polynomial $p=\sum_{|j|\le M}c_j e^{-ij\kappa s}$ satisfying

```math
 \sum_j|c_j|\le2,\quad
 |p-G|\le 2\,2^{-(M+1)/2}=:\delta .
```

Indeed the Fourier coefficients of a sine have absolute sum one. Taking $M=\lceil2\log_2(24P/\epsilon)\rceil$ gives $\delta\le\epsilon/(12P)$. Directly expanding $e^{i\phi}$ would lead to much larger constants.

**One coherent correction.** At the junction implement $U=B W(s)A$ with blank-to-blank matrix element $p/2$. To do this choose the states $A|0\rangle$ and $B^\dagger|0\rangle$ with component magnitudes $\sqrt{|c_j|/2}$, the first carrying phase $\arg c_j$. Pad each to unit length on separate extra zero-eigenvalue states. Complete each state to a unitary by an orthonormal basis. With $R_0=I-2|0\rangle\langle0|$ use

$$
 -U R_0 U^\dagger R_0 U .
$$

The inverse rotation in $U^\dagger$ is §1 with $-a$. On the blank the corrected amplitude is $(3-|p|^2)p/2$, and the orthogonal part of $U|0\rangle$ is multiplied by $1-|p|^2$, by direct multiplication. Since $\delta<0.1$, $|1-|p|^2|\le2.1\delta$. The joint error from the desired blank times $G$ is below $5\delta$. No outcome is discarded. The reflections and basis choices are fixed local operations, independent of the source values. Each can use one interval $T$ and a bounded Hermitian generator with spectrum in $[0,2\pi\hbar/T]$ by diagonalization, absorbing the common minus sign locally.

Repeat this unitary $P$ times. Telescoping against exact returns gives total error below $\epsilon/2$. There are $3P$ rotations and the aligned time including the linear window is $(14P+1)T$. This construction trades the frequency comb for many fixed operations. Its finite local gate choices encode the desired law.

## 6. A bounded source with logarithmic cost

Spectrally clip each $Y_i$ in the source term to $[-Q,Q]$, preserving affine dependence on the labels. The change is confined to that source footprint. The junction and free string Hamiltonians are still allowed unbounded spectra. For

```math
 b_* = |a|(1+r),\qquad
 Q=D_*(M+d_*)+2\sigma_*
       \sqrt{\log(36 b_*P\sigma_*/\epsilon)}
```

the **sum of integrated source operator norms** obeys

```math
 \boxed{\mathcal A=\sum_i\int
      \|\partial_{x_i} H(t)\|\,dt/\hbar
      \ \le\ 3|\ell|+18 b_*P Q
      = O(\log(1/\epsilon)).}
```

Only the clipped source terms and local linear phases depend on the inputs. The factors in the second term are three sources, three rotations per corrected operation, $P$ repetitions and duration $2T$. A path $x_i=-q$ for all $i$ has integrated generator norm in $q$ bounded by this same sum.

To verify the error, Duhamel's formula bounds the change on the initial vector by integrating the norm of the generator difference on the **unclipped** trajectory. There each rotation starts with vacuum fields even if the finite junction has residual amplitude on other states. Within a rotation $K$ is conserved, so the conditional Gaussian bounds of §4 apply with $|k|\le M$. Free uniform modes factor out. For a centered Gaussian $Z$ of standard deviation $`\sigma\le\sigma_*`$ and $v\ge0$,

```math
 \sqrt{\mathbb E[(|Z|-v)_+^2]}
 \le \sigma_* \exp[-v^2/(4\sigma_*^2)] .
```

Shift the positive tail integral by $v$ and bound its density by the original density times $\exp(-v^2/(2\sigma^2))$. Applying this with $`v=Q-D_*(M+d_*)`$ bounds the total clipping error by $`18 b_*P \sigma_* \exp[-v^2/(4\sigma_*^2)]=\epsilon/2`$. The formula applies to the coherent trajectories in the free energy domain here, or by finite-mode approximation and convergence of the smeared fields. For finite junction cutoff the mode force is $O(n^{-3/2})$ since $F_n=O(n^{-2})$. Integration by parts on each smooth interval gives coherent displacement $O(n^{-5/2})$, so the sum of squared displacements weighted by $n^2$ is finite. The unclipped trajectory belongs to the free energy operator domain and switches are treated interval by interval. Clipping a smeared field still uses its entire footprint. The integrated estimate never requires the clipped trajectory itself to be Gaussian.

This upper bound and the [square-root lower bound](Rigidity.md) give logarithmic order under the stated common return accuracy and source coordinate. The lower bound concerns the continuum requirement. A finite table of settings can be much easier. The upper bound does **not** count the total apparatus energy or its Hilbert-space dimension as source norm.

**Single-sine variant.** For $(\pi/8)\sin(\pi s/2)$ choose $P=1,\ell=0,\kappa=\pi/2$ and use the degree-$`M`$ exponential series in $\sin(\kappa s)$ with $h_0=\pi/8$. Its absolute coefficient sum is at most $e^{h_0}<2$ and its tail at most $e^{h_0}h_0^{M+1}/(M+1)!$. Make this at most $\epsilon/12$ and use the same coherent correction and clipping proof. Then $M=O(\log(1/\epsilon)/\log\log(1/\epsilon))$ suffices by the factorial lower bound, and the integrated norm has this upper order as well.

| Target | Joint error budget | Maximum absolute occupation label | Sufficient integrated norm bound, rounded up |
|---|---:|---:|---:|
| Single sine | $10^{-3}$ | 5 | 1,710 |
| Single sine | $10^{-6}$ | 7 | 2,245 |
| Full square root | $10^{-3}$ | 50 | 1,901,125 |
| Full square root | $10^{-6}$ | 70 | 2,627,254 |

The [replay](carrier.py) checks the spectral cancellation, start offsets, Weyl loop, finite correction and resource estimates. Large constants leave practical feasibility open. This result separates exact from approximate erasure with a specified notion of exposure. It supplies a causal alternative with an engineered nonlinear junction. It does not establish an autonomous clock, a gravitational stress law, or selection of the square root by observation.
