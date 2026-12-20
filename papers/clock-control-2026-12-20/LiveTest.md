# Did the switch run while the field was quiet?

[Illustrated guide](Did-the-Clock-Run.pdf) · [Single clock](ReturnTest.md) · [Spherical source](Charge.md) · [General band limit](FiniteNull.md) · [Arithmetic](LiveTest.py) · [Output](LiveTest.txt) · [Proofs](ReturnTest.lean)

Interrupt some runs and look at the switch. Use other runs for interference. A device that sits idle except near a scheduled inspection could look active. Choose a fresh random time.

First we show how local quantum switches can identify an exact polarization null. Then we give a finite decision for one spherical source, with separate allowances for two kinds of error. The decision distinguishes two stipulated device models. Realizing either as gravitating matter remains open. No data have been collected.

## 1. A distributed test without a shared mechanical switch

Use the massless continuum and spatial columns of [ReturnTest](ReturnTest.md), now assuming a free bosonic field with linear coupling and incoming vacuum. Take finitely many nonnegative compact smooth spatial profiles $W_j$ of integral one. They may be translated. Each cell couples the same trace plus symmetrized gradient combination applied to **its own** profile. In the one-particle representation the form factors are

```math
 g_j(k)=\widehat W_j(k)g_*(k),\qquad
 g_*(k)=\frac{M(k)^{1/2}[I+i\ell\,\mathrm{sym}(a,k)]}{\sqrt{2r(2\pi)^3}},
 \qquad r=|k|.
```

A fixed nonzero coupling can be included in $M$. Assume $g_j,g_j/\sqrt r$ square integrable and an absolutely continuous spectrum. Let
$$
 H_{\rm free}=d\Gamma(r)+\sum_j K_j,\qquad
 H_{\rm live}=H_{\rm free}+\sum_j P_j\Phi(g_j),\qquad
 K_j=\omega_j(1-X_j)/2,\qquad P_j=|1_j\rangle\langle1_j|.
$$
Start all clocks in their zero states with $\omega_j>0$. The tag can be a coherent superposition of all cell tags off and all on, prepared in advance. Measure their product of $X$ outcomes after a common positive elapsed time $T$. Its mean is the real part of the branch overlap. Compare the local records later. This supplies no internal relativistic design of each extended cell.

**[P] Exact implication.** If the two branch states coincide up to a phase, then $`g_*=0`$ almost everywhere. In particular zero odd-parity probability suffices. Conversely $`g_*=0`$ makes the two evolutions identical. No commensurate clock periods are needed.

The free branch has vacuum means. In the live branch the final annihilation mean is

```math
 -i e^{-irT}g_*(k)\sum_j\widehat W_j(k)\int_0^T e^{irt}\mu_j(t)\,dt,\qquad
 \mu_j(t)=\langle P_j\rangle_{\rm live,t}.
```

The linear field equation gives this identity even when the clocks interact through the field. The occupations are nonnegative and satisfy $\mu_j(t)=\omega_j^2t^2/4+o(t^2)$ near zero by applying $P_j$ to the initial Schrödinger derivative. Along each ray the scalar factor multiplying $`g_*`$, apart from the overall phase, extends to an entire function of radial frequency. It is strictly positive at zero. Its isolated zeros give a set of volume zero by radial integration. Equality of branch states up to phase forces equality of their annihilation means, proving the result. Discrete mode spectra or arbitrary signed unknown weights could defeat this argument.

With rotations the conclusion selects the transverse traceless (TT) plane by [TensorChoice](TensorChoice.md). We never selected runs for returning clocks. Cell subdivision has a cost. For $W_d(x)=d^{-3}W(x/d)$ the integrated absolute third derivative scales as $d^{-3}$. The gradient contribution to the density in [Fixture](Fixture.md) can become expensive as cells shrink. Analyticity also gives no useful tolerance near filter zeros.

## 2. Two hypotheses for a finite decision

Change to **opposite signs**, one two-state switch $P$, one period of duration 1, and a spherical derivative charge. Measure the tag's dark outcome. The second read, performed on other preparations, is the average occupation

```math
 \bar\mu=\tfrac12\int_0^1(\mu_+(t)+\mu_-(t))\,dt.
```

Here $\mu_z$ is the actual probability of finding the switch on with the sign fixed to $z$.

* **Benchmark.** The two sign branches coincide at the calibrated phase, with free clock $K=\pi(1-X)$ and initial position zero. Then $p=0$, $\mu_z(t)=\sin^2(\pi t)$ and $\bar\mu=1/2$. An ideal TT-only coupling to a pure trace with no other sign records has this property if the common evolution preserves the free clock motion. TT alone does not guarantee the clock motion.
* **Alternative.** The sign controls a Newton-normalized scalar coupling of known strength. The very switch that the pilot reads multiplies the charge. Start in a common lab state with clock zero and field vacuum. Common motion, supports and strong backreaction are allowed subject to the bounds below. The clock may fail to turn on.

Use the units of [CausalMeter](CausalMeter.md). With $d^3k$ as one-particle measure let
$$
 g[\rho]=\frac{\sqrt{4\pi}\widehat\rho(k)}{(2\pi)^{3/2}\sqrt{2r}},\quad
 g_q=r^2 g[W],\qquad g_m=g[W_m].
$$
Here $W$ convolves six normalized spherical shells of radius $1/120$ and $W_m$ can be the smoothed ball of CausalMeter. The derivative port is the charge $-\Delta W$, using the spherical rule of [Charge](Charge.md) with a **new dimensionless amplitude $q_0=1$**. This is a stronger specified port than the earlier axial example. An autonomous Hamiltonian illustrating the alternative is
$$
 H_z=d\Gamma(r)+K+m_0\Phi(g_m)+\epsilon K\Phi(g_m)+zP\Phi(g_q),\qquad z=\pm1.
$$
The clock energy contributes to the mass through $\epsilon=t_{\rm P}/T_{\rm physical}\le10^{-4}$. The constant background $m_0$ is finite and the same for both signs. The factors and their quotients by $\sqrt r$ are square integrable, so these linear interactions with bounded device matrices are infinitesimally bounded relative to free field energy. The initial state need not be dressed equilibrium. Preparation and final readout are supplied.

**Calibration boundary.** This is a postulated interaction. Dropping a wave-operator term in a compact classical pulse does not justify doing so at the open endpoints of a live quantum switch. Extra contact, endpoint, drive, recoil and support effects have to be accounted for. No such physical stress assembly has been verified here.

## 3. A signal that survives arbitrary switch dynamics

On $`I=\{1\le r\le2\}`$ assume an exact linear radiation equation. Its source in the Heisenberg picture of each branch has the form

```math
 m_0g_m(k)+z\,g_q(k)P_z(t)+R_z(k,t),\qquad
 \int_0^1\left(\int_I\|R_z(k,t)\|_{\rm op}^2\,d^3k\right)^{1/2}dt\le0.02.
```

The subscript on $P$ denotes its full Heisenberg evolution. A common displacement removes the known numerical source for the proof. Additional sources in this band, even ones common in name but acting on the lab, must fit the allowance unless known to be identical numerical sources. In the example $\epsilon K(t)g_m$ costs below 0.001 since $`\|K\|=2\pi`$ and $`\|g_m\|_I^2\le1.5/\pi`$. No bound on clock response at high frequency is used.

The shell filters give

```math
 \|g_q\|_I^2=\frac1\pi\int_1^2 r^5\,\mathrm{sinc}^{12}(r/120)\,dr,
 \qquad 1.8<\|g_q\|_I<1.9 .
```

Use $\mathrm{sinc}(x)=\sin(x)/x\ge1-x^2/6$ here. Write $\alpha_z$ for displaced output means and $N_z$ for displaced expected band occupation. In the integrated field equation the initial annihilator kills the vacuum and $`\|P_z(t)\|\le1`$. Taking the vector norm and the mean respectively gives

```math
 \sqrt{N_z}\le1.9+0.02<2,\qquad
 d=\|\alpha_+-\alpha_-\|_I\ge1.8\bar\mu-0.04 .
```

For the latter bound the sign difference makes the two occupations **add**. The real part of the kernel after rotation to the middle of the interval is $\cos(r(t-1/2))\ge\cos(1)>1/2$ throughout the band. The residuals together can cost at most 0.04.

Let $u,v$ be the final unit branch vectors after the common displacement, including the entire lab and any purification. Choose their relative phase for this calculation to make $c=\langle v,u\rangle$ real and nonnegative. For any annihilator $A$ of a normalized band mode,
$$
 \langle u,Au\rangle-\langle v,Av\rangle
 =\langle u-cv,Au\rangle-\langle A^\dagger v,v-cu\rangle .
$$
Thus $d\le\sqrt{1-c^2}(\sqrt{N_+}+\sqrt{1+N_-})\le4.25\sqrt{1-c^2}$. The actual measured probability satisfies $p\ge(1-c)/2$ at **any** reference phase. In particular
$$
 \bar\mu\ge0.4\ \Longrightarrow\ d\ge0.68
 \ \Longrightarrow\ 1-c^2\ge0.0256
 \ \Longrightarrow\ p\ge0.0064. \tag{1}
$$
This proves a dichotomy for one and the same alternative. Either the switch is insufficiently active or the field must carry a record large enough to disturb interference. We do not assume that the final field is coherent.

## 4. A proposed counting rule

Freeze the amplitude, calibration, timing, sample sizes and handling of failures before running. Require independent identically distributed trials within each group, including resets, recorded outcomes and any assigned detector failures, a fixed pair of branch evolutions shared between groups, and independent random choices. The choice to inspect may not be visible in advance. For pilot runs choose each sign with probability one half and inspect once at a uniform random time. For interference runs begin with an equal coherent superposition, leave the clock alone and read the tag in the reference basis at the end. Allow at most 0.01 absolute error on the live probability and 0.0005 on the dark probability. These are bounds on all systematic effects on these probabilities combined. Include missing outcomes in that budget with a fixed assignment. Do not discard trials.

| Independent runs | Requirement to pass the benchmark screen |
|---|---|
| 2,048 interrupted runs | At least 922 live |
| 4,096 uninterrupted runs | At most 7 dark |

Both gates must pass. Finite timing resolution needs a budget too. For a time-independent generator with root initial energy variance at most $D$ in these units, the occupation derivative is at most $D$ by the commutator bound $2\Delta H\Delta P$. Uniform midpoint sampling on $n$ equal cells changes the average by at most $D/(4n)$ by integrating the distance to each midpoint. For the displayed model $D$ is finite at fixed $m_0$, though it can be large. The final phase setting and any measurement disturbance before the nominal trigger must also be tested.

For the benchmark, observed live probability is at least 0.49 and observed dark probability at most 0.0005. For the scalar alternative either observed live probability is at most 0.41, or (1) gives observed dark probability at least 0.0059. Exact binomial tails, rounded up here, give

| Event | Upper bound |
|---|---:|
| Scalar passes both gates when activity is below 0.4 | 0.000126 |
| Scalar passes both gates when activity is at least 0.4 | 0.000041 |
| Benchmark misses the live gate | 0.000143 |
| Benchmark misses the dark gate | 0.001268 |

Take the **maximum** over the two alternative cases. For the benchmark use a union bound, below 0.00141 using unrounded terms. The [script](LiveTest.py) uses integer numerators and rational denominators. [Lean](ReturnTest.lean) checks the real-number implications leading to the two alternative thresholds. The dynamical reduction and statistical model are written assumptions and arguments.

Passing both checks would disfavor this specified strong scalar port. Failing a check would call for diagnosis of the entire benchmark including its clock. Neither outcome alone identifies gravity. These are error probabilities conditional on models, never posterior odds that a theory is correct. Weak scalar admixtures, unknown couplings, non-vacuum inputs and drift require other analyses. [FiniteNull](FiniteNull.md) gives a different design allowing retained history. [Outside](Outside.md) describes a receiving instrument that can instead compare the mean delayed response.
