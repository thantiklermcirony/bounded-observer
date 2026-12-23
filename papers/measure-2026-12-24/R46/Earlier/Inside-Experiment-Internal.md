Earlier programme note · Inside-Experiment/Internal.md · Links to omitted assets shown as archive paths.

# How long can a gravitating autonomous reader keep a reliable answer?

Chapter guide (archive file `README.md`) · Calculation (archive file `internal.py`) · Output (archive file `internal.txt`) · Previous clock comparison (archive file `../Chronological/Clock.md`)

**Result.** In the model below a clock, local input, buffer, record and later report evolve with a single time-independent Hamiltonian. Their energy gravitates throughout. The clock can write an accurate record that persists over a prescribed interval of proper time. For a fixed initial number density in an initially contracting dust congruence, the minimum excitation needed to keep error below $\epsilon$ over the last half of an allowed operating interval has order $\log^2(1/\epsilon)$, if the family may choose the interval's duration. The required number of occupied energy levels has order $\log(1/\epsilon)$. A minimum *absolute* duration adds a lower bound on the error.

The result concerns autonomous processing **after a binary input has reached a material carrier**. The internal clock, code and memory have finite dimension for each target error. The gravity model uses the expected mass per carrier in a pressureless continuum. This does not implement reception from a distant source or the engineering of the interaction matrix.

## 1. One classical spacetime and quantum internal state

Set light speed to one. Each element of pressureless matter carries a normalized quantum vector $\psi$ on a fixed finite Hilbert space, with proper Hamiltonian $M=m_0 I+H$, $m_0>0$, $H\ge0$. All controls and clock dynamics are included in $H$, with no explicit time, velocity or position dependence. The lower edge of the internal spectrum fixes the mass calibration. A constant added to $M$ changes the gravity even though it leaves internal transition probabilities unchanged.

A precise hybrid law is the Einstein–Hilbert action with zero cosmological constant plus the following action on the carrier trajectories, integrated over a conserved number measure $dN$,
$$
 \int dN \int \left[
 \frac{i\hbar}{2}(\psi^\dagger d\psi-d\psi^\dagger\psi)
             -(\psi^\dagger M\psi)d\tau\right],
 \qquad d\tau=\sqrt{-g_{\mu\nu}dx^\mu dx^\nu}.
$$
Use independent complex amplitudes in the variation and select normalized initial data. The state equation is $i\hbar\dot\psi=M\psi$. Hence the norm, $E=\langle H\rangle$ and $m=m_0+E$ are constant on each carrier. The trajectory variation gives $\nabla_U U=0$ because the only velocity dependence is through $d\tau$ and $m$ is conserved. Variation of the metric at fixed labels gives

```math
 G_{\mu\nu}=8\pi G\,\nu m U_\mu U_\nu,\qquad
 \nabla_\mu(\nu U^\mu)=0,\qquad U^\mu U_\mu=-1.
```

Here $\nu$ is proper number density and $U$ the four-velocity. The quantum phase term is independent of the metric. This prescription is exact for the chosen action, which neglects finite-size stresses, internal multipoles, motion of quantum centers of mass and fluctuations of the source. The internal spin notation below denotes a matrix representation on scalar internal levels, with no spin coupling to spacetime. A timelike trajectory's proper time parametrizes the equations. No external function of that time turns gates on or off.

## 2. A clock inequality independent of the clock design

Suppose the correct completed report has a fixed effect $0\le P\le I$ on the entire carrier and is certainly absent on the prepared state, $\langle P\rangle_0=0$. It should be present with probability at least $1-\epsilon$ throughout $[a,b]$, $`0<a<b`$. An error here is a wrong **or absent** report. These are single-time probabilities for repeated preparations. Repeated projections along one history could disturb the dynamics.

Let $f(z)=\langle\psi(0),e^{-iHz/\hbar}\psi(0)\rangle$. The effect $I-P$ is identity on the initial vector, so
$$
 |f(t)|^2\le 1-\langle P\rangle_t .
$$
This applies also to a mixed preparation by purification with a noninteracting zero-energy label. The spectral weights in $f$ are probabilities at nonnegative energies, so $|f|\le1$ on the lower complex half-plane and $f(-iy)\ge e^{-y E/\hbar}$ for $y>0$ by Jensen's inequality. The disk submean bound for $\log|f|$ transported to that half-plane gives

```math
 -yE/\hbar\le\log |f(-iy)|
 \le \frac1\pi\int_{-\infty}^{\infty}\frac{y\log|f(t)|}{t^2+y^2}\,dt .
```

For an explicit argument map the disk center to $-iy$ by $z=-iy(1+w)/(1-w)$, apply the circular mean bound at radius $r<1$, then take $r\uparrow1$ using Fatou on $-\log|f|$. The boundary measure becomes $`y\,dt/[\pi(t^2+y^2)]`$. This is related to the positive-energy analytic restrictions in [Facchi and Lonigro](https://arxiv.org/abs/2309.03625).

Divide by $y$, use $|f(t)|=|f(-t)|$ and take $y\downarrow0$ by monotone convergence. We obtain

```math
 \int_0^\infty\frac{-\log(1-\langle P\rangle_t)}{t^2}\,dt
 \ \le\ \int_0^\infty\frac{-\log|f(t)|^2}{t^2}\,dt
 \ \le\ \frac{\pi E}{\hbar}.
```

In particular
$$
 \boxed{\log(1/\epsilon)\left(\frac1a-\frac1b\right)\le \frac{\pi E}{\hbar}.} \tag{1}
$$
One exact hit is possible. An interval of perfect hits starting from a certainly blank report would violate (1).

The requirement of an exactly blank report can be relaxed. If the initial completed-report probability is at most $\delta$, splitting the overlap at $P+(I-P)$ and applying Cauchy–Schwarz gives $|f(t)|\le\sqrt\delta+\sqrt\epsilon$ on the operating interval. In (1) replace $\epsilon$ by $(\sqrt\delta+\sqrt\epsilon)^2$ when this is below one. The same change works for the dimension bound below.

There is a separate dimension cost for $a=b/2$. Suppose $s$ distinct eigenvalues have positive spectral weight in $f$. At the times $t_j=jb/(2s)$ write $f(t_j)=\sum_\ell p_\ell z_\ell^j$ with $|z_\ell|=1$. Multiply $B(z)=\prod_\ell(1-z/z_\ell)$ by the Taylor polynomial through degree $s-1$ of $1/B$. The product has constant one, no terms of degrees 1 through $s-1$, degree at most $2s-1$, and vanishes at every $z_\ell$. The sum of its absolute coefficients is at most
$$
 2^s\sum_{j=0}^{s-1}\binom{j+s-1}{s-1}=2^s\binom{2s-1}{s}\le8^s.
$$
Take its expectation under $p_\ell$. All nonconstant terms sample the desired interval, so $1\le8^s\sqrt\epsilon$. Hence $\epsilon\ge64^{-s}$ regardless of level spacing or energy degeneracy. This spectral argument is related to the finite reference comparison (archive file `../Chronological/Clock.md`).

## 3. Gravity restricts the time available

Assume the local congruence is irrotational and initially nonexpanding, with no caustic before the end of the experiment. Define the local linear volume factor $y=(\nu_0/\nu)^{1/3}$, starting at one. The expansion is $\theta=3\dot y/y$. The timelike [Raychaudhuri equation](https://arxiv.org/pdf/gr-qc/0608002#page=3) follows here by differentiating the velocity divergence, commuting derivatives and splitting the projected gradient into trace and shear $\sigma$. For geodesic irrotational dust,
$$
 \dot\theta=-\theta^2/3-\sigma_{\mu\nu}\sigma^{\mu\nu}-4\pi G\nu m,\qquad
 \ddot y=-\frac{y}{3}\sigma_{\mu\nu}\sigma^{\mu\nu}
         -\frac{4\pi G\nu_0 m}{3y^2}.
$$
Require $y\ge\eta$, $0<\eta<1$, throughout the operation. This limits compression of the material carrying the apparatus. It is a chosen survival criterion. A light sheet and a timelike material volume have different focusing equations.

The velocity becomes negative immediately. Multiply the acceleration comparison by $2\dot y$ and integrate. Then $\dot y^2\ge(8\pi G\nu_0m/3)(1/y-1)$. Integration with $y=\cos^2 u$ yields
$$
 b\le \frac{D_\eta}{\sqrt{m_0+E}},\qquad
 D_\eta=\sqrt{\frac3{8\pi G\nu_0}}
 \left(\arccos\sqrt\eta+\sqrt{\eta(1-\eta)}\right).
$$
A closed homogeneous dust solution starting at maximum expansion attains this comparison. Its initial scale factor obeys $a_0^{-2}=8\pi G\nu_0m/3$. No Euclidean spatial metric is assumed in the bound.

Combining with (1) for $a=b/2$ gives
$$
 \boxed{\displaystyle
 \frac{E}{\sqrt{m_0+E}}\ \ge\
 \frac{\hbar}{\pi D_\eta}\log(1/\epsilon).} \tag{2}
$$
Thus $E\ge(\hbar\log(1/\epsilon)/(\pi D_\eta))^2$. Adding clock energy also shortens the available time. For an arbitrary report interval of duration $D=b-a$, (1) gives the weaker but timing-independent bound
$$
 \boxed{D\log(1/\epsilon)\le \pi D_\eta^2/\hbar.} \tag{3}
$$
At fixed nonzero $D$ this imposes an error floor even if energy can vary. The assumptions on compression, vorticity, initial expansion and source matter. Initially expanding dust or vacuum repulsion need not have the same deadline.

## 4. Autonomous construction with the same orders

Take a path clock with $N+1$ levels $j=0,\ldots,N$, with $N$ a positive multiple of eight. Its bare Hamiltonian $H_c$ has diagonal $\hbar\omega N/2$ and

```math
 (H_c)_{j,j+1}=(H_c)_{j+1,j}=
 -\frac{\hbar\omega}{2}\sqrt{(j+1)(N-j)} .
```

It is $\hbar\omega\sum_{\ell=1}^N(I-X_\ell)/2$ on the symmetric space of $N$ two-level factors. Hence the energies are $0,\hbar\omega,\ldots,N\hbar\omega$. Starting at zero, the level at proper time $\tau$ has law $\mathrm{Bin}(N,p)$ with $p=\sin^2(\omega\tau/2)$ by multiplying the two-level amplitudes. This uses the weighted perfect-transfer construction of [Christandl and colleagues](https://arxiv.org/abs/quant-ph/0309131) and a [Feynman circuit Hamiltonian](https://arxiv.org/abs/2309.09331).

Use a two-state input $X=\pm1$ and three three-state registers for the buffer $B$, record $R$ and report $D$, with blank 0 and signs $\pm1$. A controlled swap interchanges blank and the control's sign on its target, acting trivially when the control is blank. This is a reversible copy on the specified binary basis. For a superposed input it entangles the systems.

| Clock link entering level | Operation | Contents of $(B,R,D)$ after a forward passage with sign $x$ |
|---:|---|---|
| $N/8$ | $X$ controls $B$ | $(x,0,0)$ |
| $N/4$ | $B$ controls $R$ | $(x,x,0)$ |
| $3N/8$ | $X$ controls $B$ again | $(0,x,0)$ |
| $N/2$ | $R$ controls $D$ | $(0,x,x)$ |

Let $W_j$ be the ordered product of the listed gates through $j$, and set
$$
 W=\sum_j |j\rangle\langle j|\otimes W_j,\qquad
 H=W(H_c\otimes I)W^\dagger .
$$
Only the four listed hopping links change. The reverse terms undo the same operations. This is the complete Hamiltonian from initial preparation until the end. In particular no gate receives work from a prescribed switch. All internal registers and controls together occupy $54(N+1)$ dimensions. Degenerate bare register energies, specified couplings and their available strength are assumptions. The operating energy is present in the initial state. No price for assembling the machine is inferred.

Start at level zero and three blanks. At any later time the vector at level $j$ is exactly the clock amplitude times $W_j$ applied to the original registers. Both signs have identical spectral probabilities $2^{-N}\binom Nj$, mean excitation $E=N\hbar\omega/2$, and standard deviation $E/\sqrt N$.

Choose $\omega b=4\pi/3$. Throughout $[b/2,b]$, $p\ge3/4$. The joint event of an empty buffer and both records correct therefore has failure probability

```math
 \Pr(j<N/2)\le(\sqrt3/2)^N ,
```

by the binomial exponential moment at $-\log3$. The maximum failure occurs at either endpoint. At $3b/4$ both records are certainly correct. For $0\le\tau\le b/8$ the premature probability of a nonblank $R$ is at most $\Pr(\mathrm{Bin}(N,\sin^2(\pi/12))\ge N/4)$, also exponentially small by the binomial moment bound. A reporter coupled at the fourth link uses the actual record after the buffer has been restored. At $3b/2$ the full clock dynamics would return to the initial blank state if the spacetime and material still exist. The operating guarantee stops at $b$.

For a finite homogeneous example let the initial spatial section be a torus, with physical volume selectable independently of the initial number density. This is one choice within the preceding comparison. The contracting spatially flat dust equations have
$$
 y=(1-\tau/t_c)^{2/3},\qquad
 t_c=\frac1{\sqrt{6\pi G\nu_0(m_0+E)}}.
$$
For the deadline at $y=\eta$ put $D_f=(1-\eta^{3/2})/\sqrt{6\pi G\nu_0}$, so $b=D_f/\sqrt{m_0+E}$. Choose
$$
 C=\frac{2\pi N\hbar}{3D_f},\qquad
 E=\frac{C^2+C\sqrt{C^2+4m_0}}{2},\qquad
 \omega=\frac{2E}{N\hbar}.
$$
This solves $E/\sqrt{m_0+E}=C$ and gives the required clock rate exactly. The shrinking lifetime and increasing excitation are solved together. Taking $N$ of order $\log(1/\epsilon)$ attains the orders in §§2–3. The operating interval itself then shrinks as $1/\log(1/\epsilon)$. The construction has no fixed absolute storage-time guarantee at arbitrarily small error.

The calculation (archive file `internal.py`) uses $\eta=1/2$, $\hbar=D_f=m_0=1$. These are normalized examples for the continuum model.

| $N$ | Deadline | Energy $E$ | Largest premature write probability before $b/8$ | Largest failure on $[b/2,b]$ |
|---:|---:|---:|---:|---:|
| 16 | 0.029815 | 1,123.94 | 0.01910 | 0.007470 |
| 32 | 0.014917 | 4,492.77 | 0.000992 | 0.000600 |
| 64 | 0.007460 | 17,968.07 | 0.00000360 | 0.00000459 |
| 128 | 0.003730 | 71,869.27 | $6.47\times10^{-11}$ | $3.40\times10^{-10}$ |

### A check against leaving the deadline fixed

Change the hopping frequency in every carrier to $\lambda\omega$ while keeping $m_0,\nu_0$ and the torus volume fixed. Use the contracting solution of the initial constraint for the *new* density. The mean excitation becomes $\lambda E$, so the clock angle at the fixed compression event $y=\eta$ changes by the factor
$$
 S(\lambda)=\lambda\sqrt{(m_0+E)/(m_0+\lambda E)} .
$$
Throughout the final half of the new interval the binomial parameter stays strictly above $1/2$ on the first clock passage when $`3/4<S(\lambda)<9/8`$. An interior margin gives exponential accuracy as $N$ grows. The edge $S=9/8$ puts the end of the interval exactly at $p=1/2$, where the error tends to $1/2$. At large excitation the first upper edge in the frequency factor therefore tends to $81/64$. Keeping the old deadline would put it at $9/8$.

For $\lambda=1.2$ and $N=128$ the probability at the required compression event is **0.93235**. Evolving the detuned clock to the original deadline instead gives **0.000231**. The latter is a failed control that ignores the mass dependence of the stopping event. This example varies the family of initial data, including its expansion rate. It makes no claim about an abrupt frequency change in one universe. A detector for the compression event itself has not been supplied.

## 5. Same gravity and initial readings, different report

The clock can arrive at the same position with opposite internal currents. This allows a direct control with identical mass distributions and exactly blank initial registers.

Take the two complex-conjugate clock packets
$$
 v^\pm_j=\sqrt{\binom Nj}\cos(\pi/12)^{N-j}(\pm i\sin(\pi/12))^j.
$$
Delete all components at $j\ge N/8$ and normalize. Every surviving clock level has $W_j=I$. The initial position probabilities and all register values agree for the two preparations. The Hamiltonian is real, so the spectral probabilities also agree. In both preparations $E=N\hbar\omega/2$ since adjacent amplitudes are in phase quadrature. Thus the two solutions have the same gravity under the source law of §1.

At $3b/8$ the untruncated clock distributions would have parameters $3/4$ and $1/4$, respectively. This calculation in the undressed clock frame follows by evolving rotations through another $\pi/2$. Projection and normalization change any event probability by at most $\sqrt{\ell}$, with $\ell=\Pr(\mathrm{Bin}(N,\sin^2(\pi/12))\ge N/8)$, by the pure-state trace distance. The difference in completed-report probabilities is therefore at least
$$
 1-2\big[\sqrt\ell+(\sqrt3/2)^N\big].
$$
For $N=128$ numerical diagonalization gives **0.99859 versus 0.00145** at the same time. The difference is due to a phase current invisible to the initial level probabilities and mass spectrum. It is a test of the chosen clock response. A measured internal current would already distinguish the preparations.

## 6. Exact mass, relative time and a limit of the model

A sharp mass state of the whole time-independent carrier is stationary in proper time up to phase. A mixture diagonal in energy is stationary too. No fixed record effect initially blank can then develop a nonzero probability. More generally an effect commuting with the entire Hamiltonian is constant even for a nonstationary preparation. Thus a comparison at a given proper time assumes that the indicated records can be inspected or coupled onwards. The fourth gate gives one such internal transfer. Its presence does not supply an arbitrarily long chain of self-verifications.

For comparison take $|\psi_0\rangle$ from §4 and let $\Pi_j$ project onto $j\hbar\omega$ for the dressed $H$. An auxiliary clock has levels $\ell\hbar\omega$, $0\le\ell\le N$. The vector
$$
 |\Psi\rangle=\sum_{j=0}^N \Pi_j|\psi_0\rangle\otimes |N-j\rangle
$$
has exact combined excitation $N\hbar\omega$ and is normalized. Conditional on the auxiliary phase ket
$$
 |\theta\rangle=(N+1)^{-1/2}\sum_\ell e^{-i\ell\theta}|\ell\rangle,
 \qquad \theta=2\pi k/(N+1),
$$
one gets $e^{-iH\theta/(\hbar\omega)}|\psi_0\rangle$ up to phase, with probability $1/(N+1)$ for each auxiliary outcome. This is the [Page–Wootters type of conditional history](https://arxiv.org/abs/1610.04773). Its marginal clock distribution does not advance with worldline proper time. Its unconditioned report probability is constant, namely $\frac12+\frac12[\binom N{N/2}/2^N]^2$ for this example, found by time averaging the binomial law. It costs twice the previous mean excitation at the same $\omega$. Substituting this history into the dust source and claiming the earlier time-dependent deadline performance would count a correlation as a physical process.

The growing-$`N`$ result is a statement about the chosen continuum action. It permits ever stronger hopping couplings, ideal pressureless carriers, unlimited preparation accuracy and a fixed initial density even as the curvature scale decreases. When that scale is comparable to spacing or apparatus size, a continuum model cannot justify its own application. Nor does decreasing fractional internal energy spread alone validate semiclassical gravity. Neither independent experimental confirmation nor selection of Einstein's equation from observation has been established.
