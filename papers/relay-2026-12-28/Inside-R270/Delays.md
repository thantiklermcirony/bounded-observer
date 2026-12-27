# Delayed emissions and the phase of first contact

**Daniel John Murray · R270 · Conditional limit theorem on paper**

[Guide](README.md) · [Geometry](Rays.md) · [Earlier synchronous experiment](Survey.md) · [Direct propagation](flights.py) · [Numbers](flights.txt)

## 1 · What is counted

Two distinguishable walkers on the integer line are emitted at sites $x_A,x_B$ and ticks $t_A,t_B$. With scale $N$ tending to infinity assume

$$
(x_B-x_A)/N\to D,\qquad (t_B-t_A)/N\to T.
$$

The first walker emitted evolves freely until the second launch. Use tick zero for the start of joint propagation. From then on, at each tick record and remove gap $g=x_2-x_1$ equal to zero or one. A survivor by a programmed deadline counts as a miss. Measuring at tick zero as well has vanishing effect in the stated limit. Retain just these three categories. Require reproducible $\rho=(-1)^{x_A+x_B+t_A+t_B}$ within a scan or separate the two classes. An unpulsed run identifies this sign whenever hits occur. The signs are relative to fixed parity at each source and are unchanged by a common translation or shift of the time origin.

The free Fourier steps, with convention $e^{ikx}$, are

```math
V_i(k)=[\sqrt{1-\lambda_i^2}\,\mathrm{diag}(e^{ik},e^{-ik})+i\lambda_i X]C_i,\quad
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
C_i=\begin{pmatrix}c_i&s_i\\s_i&-c_i\end{pmatrix},
```

```math
0<c_i<1,\quad s_i=\sqrt{1-c_i^2},\qquad \lambda_i=h_i/(2N).
```

The fixed exposures $h_i$ control the entire flight of each carrier. A one-tick point launch stays at the initial site with probability $\lambda_i^2$, providing a local magnitude calibration. The parameter $N$ sets the unit for the apparatus. The observer need not know the source coordinates in this unit. There is still a physical time step, translation symmetry, a phase standard, preparation of the rays and a common monitoring protocol.

Choose interior limiting velocities $u,v$ of the unpulsed walks with $u>v$. Require positive flight times

$$
\tau_1=\frac{D-vT}{u-v},\qquad \tau_2=\frac{D-uT}{u-v}.
$$

Use a deadline after the later launch strictly greater in scaled units than $\min(\tau_1,\tau_2)$. Prepare packets on even offsets with matching band polarizations as in [Survey §2](Survey.md). First take $N\to\infty$ at fixed packet width and then let the packets narrow in momentum. Equivalently the limits below hold with matching outer limits of upper and lower accumulation values if small, unwanted bands at a fixed preparation are left unspecified.

**Claim.** In this order of limits, with $P_g$ the unconditioned mass in gap $g$,

$$
P_0+P_1=K=\frac{2(u-v)}{(1+u)(1-v)},\qquad
\rho\frac{P_0-P_1}{P_0+P_1}=\cos(h_1 a)\cos(h_2 b),
$$

$$
a=\tau_1\sqrt{1-u^2},\qquad b=\tau_2\sqrt{1-v^2}.
$$

The result follows from this specific unitary step and monitored boundary. Finite classical mixtures sum the unconditioned laws. One scan in each arm suffices on a known monotone branch, for instance $0\le h_1a,h_2b<\pi$ for positive exposures. Aliasing requires more settings otherwise. If unrecorded launch parities are mixed equally with the same limiting data, the phase contrast cancels exactly.

## 2 · Extension of the contact calculation

We use the [inward-root and normalization calculation](Meet.md), [two-gap renewal proof](Contact.md) and [companion sign projections](Parity.md). The new issue is a phase of order $N$ from propagation before both walkers are present. It changes both the selection of poles and the accumulated clock phases.

Let $n_i$ be the number of ticks already flown by walker $i$ at the start of monitoring and $l_i=n_i/N$. Then $l_1-l_2\to T$ and one $l_i$ vanishes. On a band pair at total momentum $p$, take $k_1=k,k_2=p-k$ and eigenphases $\omega_i$. The source phase divided by $N$ is now

$$
F_N=(x_A k+x_B(p-k))/N+l_1\omega_1+l_2\omega_2.
$$

A common spatial origin can be set to zero. At fixed $p$, $-\partial_k F_N$ tends locally to $`G=D-l_1^*u+l_2^*v`$ where stars denote the limits. Thus $G/(u-v)=\min(\tau_1,\tau_2)>0$. On a sufficiently small closed neighborhood of the selected lifts, both $G$ and $u-v$ have strictly positive margins.

**Localization.** For the proof insert a smooth momentum cutoff around those lifts and project onto the desired bands. Include both single $\pi$ shifts with the corresponding band changes. Use matching cutoffs for the four mathematical sign choices $\lambda_i\mapsto\epsilon_i\lambda_i$. At zero control sign-compatible projectors agree on the lifted bands. At nonzero control the corresponding conjugations give the shifted projectors exactly, since $V_{-\lambda}(k+\pi)=-V_\lambda(k)$. By concentration of the even packets and continuity of the band projections, the discarded norm tends to zero in the stated order of limits. Free propagation preserves that bound and the entire first-record map is a contraction. Thus the localized proof suffices even if other parts of a finite packet miss the deadline or have the wrong order at activation.

The amplitude at gap $d$ contains $e^{iNF_N+ikd}$. For $d\le \delta N/2$ with $-\partial_k F_N>\delta>0$, integration by parts gives decay of arbitrary order in $N+|d|$ on each chart. The estimates hold at fixed preparation width, uniformly in $p$ and after finitely many free steps forward or backward. Hence mass near the detector at activation vanishes, including the errors in shifting the recording sequence by any fixed number of ticks. The Laurent-polynomial estimate of [Contact §4](Contact.md) therefore holds up to a vanishing error. Indeed finitely many deleted projections change the state by at most the sum of the corresponding free trace norms, by telescoping and contractivity. The extra evolution commutes with the joint free step and translation, so its phase drops out of the free spectral estimate. The same domination by the limiting free measure permits omission of small neighborhoods of exceptional frequencies.

**Boundary values on regular patches.** Use the time multiplier approaching $e^{i\theta}$ radially from inside. At a simple pole $`k_*`$ satisfying $\theta+\omega_1+\omega_2=0$ modulo $2\pi$, put $`d_*=\partial_k(\omega_1+\omega_2)`$. Locally the inverse denominator is the distribution

```math
\frac{i}{d_*}\frac1{k-k_*+i0\,\mathrm{sign}(d_*)}
```

plus a smooth remainder. This follows by factoring the simple zero in the radial limit. To avoid moving a smooth cutoff into the complex plane, change to $`y=F_N(k_*)-F_N(k)`$, increasing on the support. The singular factor with its integration differential becomes the same simple pole in $y$ plus a smooth term. Subtract a cutoff times its value at zero from the smooth numerator. The remainder is integrable with oscillatory integral tending to zero by integration by parts. For the constant part the normalized Fourier integral against $e^{-iNy}$ of $i/(y+i0)$ tends to one, that of $i/(y-i0)$ to zero. This is the elementary lower half-plane residue for $N>0$, with removal of the far tail costing $O(1/N)$ by integration by parts. All estimates are uniform on compact regular patches. Thus only inward roots contribute, with multiplier $`1/d_*`$ as in [Contact §5](Contact.md). Away from poles the same nonstationary estimate applies. The return inverse is independent of the preparation and tends to the two identical diagonal blocks there.

**Phase shifts.** At zero control the phase derivative of one band is $r_i=\sigma_i s_i/\sqrt{1-c_i^2\sin^2 k_i}$ with band sign $\sigma_i=\pm1$. Directly $r_i^2=1-u_i^2$ for $u_i=u,v$. At fixed $p,\theta$ the root derivative in $\lambda_i$ is $-r_i/(u-v)$. Consequently the derivative of the full $F_N$ evaluated at that root tends to

```math
l_i^*r_i+\frac{G}{u-v}r_i=\tau_i r_i.
```

The same computation gives derivative $G/(u-v)$ with respect to $\theta$, the time after activation. Thus the two simultaneous $\pi$ lifts have opposite phase shifts $\pm Z$ with $Z=\sum_i\epsilon_i h_i\tau_i r_i/2$, up to $o(1)$ in the exponent. Their zero-control relative factor at gap $g$ is $\rho(-1)^g$. The even-offset polynomial agrees at the lifts. In particular an odd delay changes which gap has the sum of the lifts.

Relative to the full baseline amplitude at the allowed gap, the factors are $\cos Z$ at the same gap and $i\sin Z$ at the other, up to a smooth unit-modulus phase independent of the control signs. This uses the common return blocks. The baseline scalar weight is unchanged because the early phase has modulus one and the lift sum at the allowed gap has exactly its former magnitude. The gap-one detector block is the translated gap-zero block. Therefore the [inward change of variables](Meet.md) still gives $K$ times the free band mass.

For clarity, the two parity signs of [Parity §4](Parity.md) use each carrier's **own** elapsed ticks, including $n_i$. Their product is $\rho(-1)^g$. Projecting the amplitude by the four companion signs gives squared factors $\cos^2(h_1a/2)\cos^2(h_2b/2)$ and $\sin^2(h_1a/2)\sin^2(h_2b/2)$ in the allowed baseline gap. The other two products, with one sine each, occur in the other gap. Their sums and differences give the stated probabilities. The companions are a proof device. No additional observed tag is needed.

For the deadline, apply the shifted-transform calculation of [Contact §6](Contact.md) at frequency shift $w/N$. The phase derivative gives the limiting time $G/(u-v)$, while the smooth factors converge at coincident arguments. Cauchy–Schwarz and the spectral bound remove the regular cutoffs. Choose the selected neighborhoods so that this time stays strictly inside the deadline. The weight and the two phase factors are continuous there, so concentration of the free velocity measure finishes the claim. This order of limits supplies no finite uniform error bound.

## 3 · From the walk back to the proposed geometry

Set $U(w)=(1,w)/\sqrt{1-w^2}$. The recovered readings obey $aU(u)-bU(v)=(T,D)$. In particular the Minkowski product is $C_{uv}=(1-uv)/\sqrt{(1-u^2)(1-v^2)}$. Direct algebra gives

$$
1-K=\frac{(1-u)(1+v)}{(1+u)(1-v)}
=(C_{uv}-\sqrt{C_{uv}^2-1})^2.
$$

For any three distinct ordered velocities satisfying the launch conditions, the predicted excess in [Rays](Rays.md) is strictly positive. Squaring $zU_2=pU_1+sU_3$ gives $z^2-(p+s)^2=2ps(C_{13}-1)>0$. No value of $K$ enters the inversion of this test. A separate route using [contact yields](Rates.md) can compare clocks that are not interchangeable.

## 4 · Finite simulations with a withheld reading

[Direct propagation](flights.py) uses coin $c=0.8$, centers $\pm N$, $h=0.42$ in one arm at a time and Gaussian envelopes on even offsets with width $1.1\sqrt N$, truncated for initial clearance. The four target velocities are $0.6,0,-0.6,-0.75$. Each run uses a separate unpulsed reference. It propagates complex amplitudes, removes both contact gaps at every joint step and checks probability conservation. No limiting rate or contact law computes the outcomes. The prescribed packet preparation uses the known dispersion. The tested width grows together with separation, whereas the proof takes successive limits.

For delay $N/2$ the ideal fit gives $(p,q,r,s)=(8/3,17/6,23/6,8/3)$. The withheld 1–3 pair is $(23/15,17/15)$, and the 2–4 pair is $(19/6,2\sqrt7/3)$. The fitted interval is $-15/4$. The first three ideal yields are $0.75,0.75,0.9375$. The fourth prediction below uses the measured $g$ and fitted $T,X$ only.

| Scale | Delay | Deadline after B | Excess | Fitted S | Predicted j | Read j |
|---:|---:|---:|---:|---:|---:|---:|
| 20 | 10 | 120 | 1.152 | −3.204 | 1.969 | 1.833 |
| 32 | 16 | 192 | 1.217 | −3.444 | 1.896 | 1.808 |
| 40 | 21 | 240 | 1.251 | −3.515 | 1.856 | 1.790 |
| 48 | 24 | 288 | 1.254 | −3.558 | 1.852 | 1.794 |
| Ideal half-delay | — | Late | 1.333 | −3.750 | 1.764 | 1.764 |

See [full output](flights.txt) for the shorter 128-tick deadline at scale 32. It moves the fourth residual from about $-0.088$ to $-0.156$. At scale 40 the actual delay ratio is $0.525$ and the true interval is $-3.724375$. Both changes matter. The finite probability of a hit also drifts with the pulse. Repeated sampling cannot remove this bias. The signs in the table are numerical features of the experiment, not certified inferences about an unknown physical apparatus.

A second [sparse implementation](sparse.py) constructs amplitudes without parity compression. It checks all three outcomes in nine small runs and verifies the amplitude sign under joint pulse reversal in a fourth preparation. See its [results](sparse.txt).
