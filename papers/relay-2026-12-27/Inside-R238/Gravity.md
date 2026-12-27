# A quantized rate sensor that gravitates

**Daniel John Murray · The Bounded Observer · R238 · Mathematical draft for independent review**

[Guide](README.md) · [Calculation](gravity.py) · [Results](gravity.txt)

## 1 · What survives quantization?

The classical clock in R237 records a wave by changing its speed. In a quantized reduction of that same class of actions, one bit can be written with the reference charge growing **linearly** in the wave number. The distinction between a fixed number of quanta and a coherent wave matters even when they cost the same mean excitation energy.

* With number states, four times the wave number in units of reference action suffices for the probability of an incorrect decision to tend to zero. In the same limit the longitudinal geometry concentrates, including a contribution from vacuum energy. The detector changes the wave dynamics, yet discarding it changes the remaining state by vanishing trace distance, uniformly through the run.
* With coherent preparations at that same cost, the specified receiver reaches only **76.41%** average success. No receiver can have vanishing error at a fixed ratio of action to wave number for those inputs. A slowly increasing ratio suffices here.
* An extra gravitating reference permits an energy-preserving joint comparison at a specified gate. The coherent clock compares actions **48 quanta apart**, independent of the wave number. Its reference and phase readout are still collective. The proof does not show how to gather that record at a single event. Section 9 gives a causal obstruction to a literal all-site readout by the stated gate.

This is quantization after a symmetry reduction. It supplies a common Hamiltonian for the two incident modes, a dynamical detector and longitudinal geometry. It does not supply a local quantum theory of the medium or a renormalization of all gravitational modes.

## 2 · A single reduced dynamics

Use the conventions of the [R236 reduction](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R236/Reduction.md) and [correction](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/CORRECTIONS.md). The transverse area per unit label area is time $1\le t\le2$. Longitudinal log scale is $\sigma$, its momentum per reference volume is $-b<0$ and the lapse is $e^\sigma/b$. The signed transverse amplitude $x$ has geometric radial coordinate $\sqrt2 x$. The signed material amplitude $y$ has a matching hyperbolic potential. Each has angular winding $N$ along the longitudinal circle of period $2\pi$. The material current carries canonical rotor pairs $(\chi,I)$ and $(\chi_r,I_r)$. In the notation of R237, Rate §4 choose

$$
 C(I)=1/v(I),\quad D(I)=v(I),\qquad
 v(I)=\frac12-\frac{\pi}{24}\left(I-\frac12\right)
 \quad (1/4\le I\le3/4).
$$

One may extend $v$ smoothly to all actions with $`0<v<1`$. Only the displayed interval is used. This is a **chosen constitutive law**. It has constant impedance $\sqrt{CD}=1$, so the canonical oscillator coordinates for the two velocities agree. Both the time and space derivatives of the material field enter the sensor. In particular at $I=1/2$ the classical limiting phase per unit material share and unit area-time interval is $-\partial_I\log(v)/4=\pi/48$.

With $U(q)=(\cosh(2\sqrt2 q)-1)/8$ and $\epsilon=\hbar/V$ for total normalized carrier charge $V$, put

$$
 h_q(t)=\frac{p_q^2}{2t}+tN^2U(q),\qquad
 e_0=\tfrac14+\tfrac12(I^2+I_r^2),\qquad
 \mathcal H(t)=\frac b{4t}+\frac1b\left[\frac{e_0}{t}+h_x(t)+v(I) h_y(t)\right].
$$

Indeed, before taking area time the material kinetic term is $`C t\,\dot y^2/(2\ell)`$ and the potential term is $-\ell D tN^2U(y)$ for conformal lapse $\ell$. The Legendre transform gives both terms multiplied by $v$. The action density term $I\dot\chi+I_r\dot\chi_r$ fixes the rotor brackets. The lapse constraint is $b p_t+b^2/(4t)+e_0/t+h_x+v h_y=0$. Thus $\dot\sigma=-\partial_b\mathcal H$ contains the wave and detector sources. The speed of the material wave changes with $I$ and the rotor rate contains $v'(I) h_y/b$. There is no switch in this Hamiltonian.

The Schrödinger equation is $`i\epsilon\,\partial_t\Psi=\mathcal H\Psi`$ on $`L^2(db\,dx\,dy)`$ over positive $b$, with $p_q=-i\epsilon\partial_q$, and two retained angular momentum sectors. Use the self-adjoint dilation observable $D_b=-i\epsilon(b\partial_b+1/2)$ representing the symmetric product $b\sigma$. This is momentum in $\log b$ after the unitary change of measure. It differs from the material coefficient $D(I)$.

At fixed $b$ the positive forms have common domain $H^1(\mathbb R^2)$ intersected with the finite $U(x)+U(y)$ form domain. Smooth coefficients on the compact time interval give equivalent form norms and strong propagation for the smooth initial states here by [Kisyński's theorem, reviewed in Theorem 3.10](https://arxiv.org/pdf/2112.11063#page=13). The compact $b$ interval below allows fiberwise propagation as in R236. For the error bound we only insert smooth oscillator comparison states in the exact operator and integrate their residuals. No derivative of the exact solution with respect to $b$ is needed.

## 3 · The prepared clock and the wave

Let $N\ge256$ be an integer and $m$ a positive multiple of four. Take

```math
 V/\hbar=mN,\qquad w=N^{-1/2},\qquad
 \phi_N(b)=w^{-1/2}\cos\frac{\pi(b-1)}{2w}\,{\bf1}_{|b-1|\le w}.
```

The reference scale is held fixed as the transverse periods grow. In angular momentum units choose the two detector states

$$
 |0\rangle=|mN/2-24,mN/2+24\rangle,\quad
 |1\rangle=|mN/2+24,mN/2-24\rangle.
$$

The physical action densities equal these integers times $\epsilon$. Both states have total action density one and $e_0=1/2+576\epsilon^2$. Their velocities are $v_0=1/2+\pi\epsilon$ and $v_1=1/2-\pi\epsilon$. Start in $(|0\rangle+|1\rangle)/\sqrt2$ and use the same real packet $\phi_N$ in both cases. No rotor or longitudinal variable is supplied with the answer.

For either mode the instantaneous harmonic variables are $`z=\sqrt{tN/\epsilon}\,q`$ and $P=-i\partial_z$. Let $L=(P^2+z^2)/2=\hat n+1/2$. Specify the following wave states at $t=1$. A pair lists the shape and material modes in that order.

| Preparation | G, excitation in geometry | M, excitation in matter |
|---|---|---|
| Number states, occupation labels | $(m/4,0)$ | $(0,m/2)$ |
| Coherent states, complex amplitudes | $(i\sqrt{m/4},0)$ | $(0,i\sqrt{m/2})$ |

In both comparisons the leading mean harmonic excitation per unit reference charge is $1/4$ at $v=1/2$. The material kinetic coefficient at that setting is 2, so the coherent canonical momentum mean in M is 1 and the classical velocity is $1/2$ at $b=t=1$. In G the corresponding momentum mean is $1/\sqrt2$. The detector sectors see slightly different initial material energies because the same input wave is used. In the equal population average the harmonic contribution including the vacuum is exactly $1/4+3/(4m)$ before the common factor $1/b$. The nonlinear potential adds $O(N^{-2})$ in mean at preparation by the estimate below. This is equality of a leading mean, not equality of every initial source observable.

The mean reduced Hamiltonian stays bounded uniformly in $N,m$ on the prepared family. The initial bound follows from the preceding expectations, and $\partial_t(\mathcal H/t)\le0$ as forms. At a fixed time the energy observable divided by $t$ commutes with the generator. Equivalently one may iterate the form inequality in time slices and pass to the limit by lower semicontinuity.

Keeping the zero-point term is significant. Since $U(q)\ge q^2/2$, the two modes alone cost at least $(1+v)\epsilon N/(2b)$ for every state. A uniform total mean reduced energy density bound with $b$ bounded above therefore requires $V/\hbar$ at least of order $N$ in this unsubtracted two-mode model. This argument would change if vacuum energy were subtracted. It is not an invariant lower bound across all field theories.

## 4 · Uniform comparison with the exact nonlinear motion

Write the evolving state in the instantaneous oscillator coordinates by the unitary coordinate change $f(q)\mapsto a^{-1/2}f(z/a)$, $a=\sqrt{tN/\epsilon}$. For the wave of speed $\alpha$ equal to 1 or $v_s$ in branch $s$, set $\lambda=N\alpha/b$. After removing the common scalar evolution, the generator divided by the action unit is

$$
 \lambda L+\frac{zP+Pz}{4t}+R,\qquad
 R=\frac{\alpha tN^2}{b\epsilon}\left(U(q)-q^2/2\right).
$$

The additional dilation term comes from differentiating the coordinate change. Define $W(t)=\exp[-iz^2/(4\lambda t)]$. Conjugating the generator by $W$ and subtracting $iW^\dagger\partial_t W$ gives exactly

$$
 \lambda L+\frac{z^2}{8\lambda t^2}+R.
$$

In particular the sign of the correction includes the time derivative. Compare the true evolution to the simple rotation $e^{-i\lambda(t-1)L}$ applied to the original input in these coordinates. In the path with the extra shear $W(t)$ on the left of the rotation the residual contains just the last two terms of the transformed generator. The initial and final shear errors are both included below.

### Bounds on that path

For an unperturbed rotation of any of the inputs, with spectral expectation in that state denoted by $\mathbb E$, one has

```math
 \|z^2\psi\|\le3m,\qquad
 (\mathbb E|z|^{16})^{1/16}\le 2.5\sqrt m,\qquad
 \big(\mathbb E\cosh^4(cz)\big)^{1/4}\le2,\qquad
 c=\frac{2\sqrt2}{N\sqrt{mt}}.
```

For number states $k\le m/2$ the ladder recurrence $z=(a_{\rm osc}+a_{\rm osc}^\dagger)/\sqrt2$ on the span through level $k$ has norm into the next span at most $\sqrt{2(k+1)}$. Applying this twice or eight times gives the first two estimates using $m\ge4$. For coherent states the Gaussian mean has magnitude at most $\sqrt m$ at every rotation, and the variance is $1/2$. The triangle inequality with Gaussian moment bound $\sqrt{j/2}$ for even order $j$ gives the same estimates.

For the last inequality use $\cosh^4 x\le\cosh(4x)$. Normal ordering the oscillator exponential, or applying the ladder relations to its power series, gives

$$
 \mathbb E_k e^{uz}=e^{u^2/4}\sum_{\ell=0}^k
 \binom{k}{\ell}\frac{(u^2/2)^\ell}{\ell!}
 \le e^{u^2(1/4+k/2)} .
$$

For a coherent input the bound is $\exp(u^2/4+|u|\sqrt m)$. Setting $|u|=4c$ gives the claimed fourth norm. Taylor's inequality $0\le U(q)-q^2/2\le q^4\cosh(2\sqrt2 q)/3$ and Hölder now imply

```math
 \|R\psi\|\le\frac{\alpha\epsilon}{3bt}\,80m^2.
```

The two shear errors together are bounded by $3m/(2\lambda)$ using $|e^{ix}-1|\le|x|$. The integrated extra quadratic term costs at most $3m/(16\lambda)$. With $\lambda>2N/5$, $b\ge15/16$ and $\alpha\le1$ the total one-mode norm error for any $1\le T\le2$ is at most

$$
 \frac{27m}{16\lambda}+\frac{80\alpha\epsilon m^2\log2}{3b}
 < \frac{25m}{N}.
$$

This is a Duhamel estimate against the exact hyperbolic evolution. It does not rely on truncating the number of quanta. The estimates hold equally in each sector and uniformly over the support of the packet. The product bound for the two modes and integration over $b$ give **joint state norm error at most $50m/N$**.

## 5 · What the clock reads

Define the two-mode ideal branch operator in instantaneous coordinates by

$$
 B_s(T,b)=\exp\left[-\frac i\epsilon
 \left(\frac b4+\frac{e_0}b\right)\log T
 -\frac{iN(T-1)}b(L_x+v_sL_y)\right].
$$

The relative operator $B_0^\dagger B_1$ is $\exp(i\theta L_y/b)$ with $\theta=2\pi(T-1)/m$. For all four initial states $`\|L_y\psi\|\le m\sqrt{(1/2+1/(2m))^2+1/(2m)}`$. Replacing $1/b$ by 1 **only in the relative operator** costs at most $5w$ in branch 1 and at most $4w$ in the joint normalized state. The common phase retains the full momentum dependence. Thus a comparison state within

$$
 \Delta_{m,N}=50m/N+4/\sqrt N
$$

of the true state is the initial packet and wave acted on by $B_0$ in both sectors with an additional $e^{i\theta L_y}$ in sector 1.

At $T=2$ read out the two orthogonal detector states

$$
 |\pm_\xi\rangle=\frac{|0\rangle\pm e^{i\xi}|1\rangle}{\sqrt2},
 \qquad \xi=\pi/m .
$$

The common vacuum term gives the calibrated phase $\xi$. It is included both here and in the geometry. Return G for plus and M for minus.

**Sharp occupation.** In G the remaining phase is zero, in M it is $\theta m/2=\pi$. Therefore for either input the wrong-port probability is at most $\min(1,\Delta_{m,N}^2)$, by projecting onto the wrong port. For $m=4,N=2^{16}$ this upper bound is below $0.00035$. At every earlier time the ideal relative factor is still scalar on the input. The comparison state factorizes between the clock and everything else.

To measure disturbance, compare the state left after discarding the clock with the same evolution in which both branches use speed $v_0$ independent of rotor action. This reference has the same baseline carrier energy. Its phase-sensitive coupling is absent. In the number experiment the trace distance is at most $\Delta_{m,N}+50m/N$ by the triangle inequality and contraction under discarding. This bounds the change in every single remaining-system outcome probability at any one time. It leaves open continuously monitored histories, unconditional means of unbounded operators and thermodynamic costs of the final projection.

**Coherent occupation.** The material occupation has Poisson mean $\mu=m/2$ in M. In G it is zero. For the final gate put

$$
 u_m=\exp\left[\frac m2(e^{2\pi i/m}-1)\right].
$$

In the comparison state the G decision is correct with certainty. The M success probability is $`(1-\mathrm{Re}\,u_m)/2`$, and the equal-prior success is $`(3-\mathrm{Re}\,u_m)/4`$. Each probability for the true detector differs by at most $\Delta_{m,N}$. The M input's remaining-system disturbance at the final gate is within $\Delta_{m,N}+50m/N$ of $\sqrt{1-|u_m|^2}/2$. Indeed tracing out the clock produces an equal mixture of branch vectors with overlap magnitude $|u_m|$. Their pure-state distance is $\sqrt{1-|u_m|^2}$.

For $m=4$ the equal-prior limit is about 0.76408, with M success just 0.52816. At $m=16$ it rises to 0.88554, with M success 0.77108. At any fixed $m$ the two initial coherent wave preparations have squared overlap $e^{-3m/4}$, so even a measurement on the whole evolved system has success at most $(1+\sqrt{1-e^{-3m/4}})/2<1$. This follows by diagonalizing the difference of the two pure input projectors and using unitarity.

For $m\to\infty$ with $m/N\to0$, the characteristic function tends to $-1$ and the error and disturbance both tend to zero. For example one may use $m=4\lceil\log N\rceil$. At an earlier gate the overlap after removing the vacuum phase tends to $e^{i\pi(T-1)}$. This is 48 times the angle of the **classical** nominal rate sensor in the phase exponent. The coherent-state limit needs an increasing occupation to suppress relative number fluctuations. The number-state solution instead assumes that precise occupations can be prepared in advance.

## 6 · Does the geometry already contain the answer?

**Second theorem.** Read only the longitudinal quantum system at a fixed $T>1$. With number-state inputs its optimal success tends to one half at fixed $m$. With coherent inputs and $m=o(\sqrt N)$ its optimal success is

$$
 P_{\rm long}=\frac12+\frac{1-e^{-m}}4+o(1).
$$

Thus even when both coherent preparations approach the **same sharp macroscopic geometry** as $m\to\infty$, a finely resolved expansion reading can still identify the wave with probability approaching 75%. The result concerns a collective dilation observable. It does not imply that a local clock can resolve it.

### Common evolution and expansion levels

Use a symmetric comparison this time. Replace $v_s$ by $1/2$ in $B_s$ to obtain $`B_*`$. Its branch correction is $e^{\mp i\theta L_y/(2b)}$ with the minus sign for branch 0. Replace $b$ by 1 only in those factors. The same estimate as in section 5 bounds the joint norm error by

```math
 \Delta_* =50m/N+(5/2)w .
```

Let $J=2\hat n_x+\hat n_y$ and define

$$
 E_J=\frac{3}{4m}+\frac{J}{2m},\qquad
 d_J(T)=\frac{\log T}4+E_J(T-1).
$$

After discarding both wave modes and the detector, the comparison state is a mixture of longitudinal packets. The packet at label $J=j$ is identical for both inputs and has wave function

```math
 \psi_j(b)=\phi_N(b)\exp\left\{-\frac i\epsilon
 \left[\left(\frac b4+\frac{e_0}b\right)\log T+\frac{E_j(T-1)}b\right]\right\}.
```

This is exact for the comparison state since the oscillator labels are orthogonal and the discarded branch corrections are independent of $b$. The longitudinal degree of freedom records mode energy through its own canonical evolution. The constant $3/(4m)$ is the two-mode vacuum contribution.

Differentiation shifts the initial dilation by

$$
 \left(-\frac b4+\frac{e_0}b\right)\log T+\frac{E_j(T-1)}b.
$$

With $p_j$ the distribution of $J$ for the input,

```math
 \left(\sum_j p_j\|(D_b-d_j(T))\psi_j\|^2\right)^{1/2}\le 3w.
```

Indeed $`\|D_b\phi_N\|\le\epsilon[(1+w)\pi/(2w)+1/2]\le2\epsilon/w`$. The root mean square of $E_J$ is at most 0.51 since its mean is $1/4+3/(4m)$ and its variance is at most $1/(4m)$. The remaining multiplier error costs at most $w/4+(16/15)[576\epsilon^2+(1/2+0.51)w]$. These terms sum to less than $3w$.

In both number inputs $J=m/2$ exactly. The comparison longitudinal states are identical at every time. Thus $`P_{\rm long}\le 1/2+\Delta_*`$ for the true states. The dilation concentrates at $d_{m/2}(T)$ for fixed $m$. In coherent G and M the respective laws of $J$ are $`2\,\mathrm{Poisson}(m/4)`$ and $\mathrm{Poisson}(m/2)$. The variances of $E_J$ are $1/(4m)$ and $1/(8m)$. For $m\to\infty$ with $m/N\to0$ the dilation laws therefore concentrate at the same point $(\log T+T-1)/4$. This follows by the displayed bound, the variances and contraction of trace distance. No expectation convergence of arbitrary unbounded observables of the exact state is needed.

### Sharp discrimination of the coherent inputs

No longitudinal measurement on the comparison state can outperform observing the label $J$ itself. At even labels $2k$ the ratio of the M and G probabilities is

```math
 R_k=e^{-m/4}\,\frac{m^k k!}{(2k)!},\qquad
 R_{k+1}/R_k=\frac{m}{2(2k+1)}.
```

Its maximum occurs at $k=\ell=m/4$. It is strictly less than one, since

```math
 \log\frac{(2\ell)!}{\ell!}>\int_\ell^{2\ell}\log x\,dx
 =\ell\log(4\ell)-\ell .
```

At odd labels G has zero probability. The optimal rule is exactly **G for even, M for odd**. The Poisson probability of an odd label in M is $(1-e^{-m})/2$.

A dilation measurement that rounds to the nearest $d_j(T)$ and tests parity loses at most $144m^2/[N(T-1)^2]$ in success, by the second-moment estimate and half-gap $(T-1)/(4m)$. The true optimal success is consequently bracketed by

```math
 P_{\rm label}-\Delta_*-\frac{144m^2}{N(T-1)^2}
 \le P_{\rm long}\le P_{\rm label}+\Delta_*,
 \qquad P_{\rm label}=\frac12+\frac{1-e^{-m}}4 .
```

When $m$ grows, resolving adjacent values requires a resolution improving on the scale $1/m$. The two laws can agree in their weak limit and disagree on this increasingly fine test. Any uniformly Lipschitz response to the dilation loses that advantage as both laws concentrate, provided the responses are bounded between zero and one. Convergence in a macroscopic reading is weaker than indistinguishability of all records.

## 7 · What was spent

The branch velocities differ by $2\pi/(mN)$ and each material mode completes order $N$ oscillations. The product leaves a finite relative phase per quantum at fixed $m$. With the number choice the register sees a definite phase shift. In the coherent choice it sees the characteristic function of the occupation distribution. An average classical phase cannot replace that function at fixed occupation.

The two alternatives maintain the same total rotor action. A common rotation of both angles drops out. A displacement of the relative angle by $\delta\chi$ introduces phase $48\delta\chi$. Thus fixing this contribution to a tolerated error does not require angular errors shrinking with $N$. The preparation and final joint projection are still assumed. If the apparatus can read only operators diagonal in the two separate rotor actions, both branches have equal populations for both inputs and the detector alone is useless. The clock gate is specified by area time. An apparatus that enforces it autonomously needs a further construction.

The number inputs are highly engineered. They have no nonzero classical first moment of the wave and are orthogonal already at preparation. Their result concerns transfer of distinguishability to a detector, with a controlled change of the remaining state. It does not permit copying unknown quantum states.

## 8 · Can a stationary comparison recover the phase?

At the gate the detector-only projector does not commute with the instantaneous Hamiltonian. The term $v(I)h_y$ forces any such commuting detector-only effect to be diagonal in these sectors. Even though $v_0-v_1$ shrinks, the frequency difference on dividing by $\epsilon$ is $2\pi h_y/b$. The following extension supplies a reference for an **instantaneously energy-preserving effect**. It still assumes the area gate and joint access to the material mode.

Add a homogeneous free massless scalar with momentum density $p$ and reduced Hamiltonian $p^2/(2bt)$. This follows from $t\dot\varphi^2/(2\ell)$ in the lapse Lagrangian. Its stiff source contributes to the geometry. Restrict the initial momentum to $p>0$ and represent its state by a unitary change of measure on $E=p^2/(2T\epsilon)$ with $T=2$. In $L^2(dE)$ take

```math
 \chi(E)=B^{-1/2}{\bf1}_{0<E<B}\exp(iT\log T\,E).
```

The initial extra numerator $p^2/2$ averages $T\epsilon B/2$ per charge, or $T\hbar B/2$ integrated over the carrier. Its propagation commutes with all the previous terms and multiplies by $`\exp(-iT\log T\,E/b)`$ at the gate. The product leaves a known phase slope $a_b=T\log T(1-1/b)$ on the packet.

Let $S_d$ translate a reference wavefunction towards larger $E$ by $d\ge0$, filling the gap by zero. This is an isometry. Use spectral calculus in $h_y(T)$ to set $d=2\pi h_y(T)$. Define

$$
 X=e^{i\xi}|1\rangle\langle0|\otimes S_d,\qquad
 F_\pm=\tfrac12(1\pm(X+X^\dagger)).
$$

These are positive effects summing to identity because $X+X^\dagger$ is a contraction on the two sectors. At each spectral value the transition from 0 to 1 releases dimensionless frequency $d/b$. Raising the reference by $d$ restores exactly this difference. Thus both effects commute with the total instantaneous evolution group at $T$, including longitudinal momentum and the shape terms. This energy statement concerns the frozen gate Hamiltonian. The prescription includes a continuum reference and a joint conditional translation. It is not a detector-only measurement.

Tracing the reference in each $b$ fiber multiplies the clock coherence in the effect by $`(1-d/B)_+\exp(-ia_b d)`$. The magnitude of the difference from unity is bounded by $d(1/B+|a_b|)$. The off-diagonal error operator on two sectors therefore has absolute value bounded by half that quantity. Integrating the actual state gives an absolute success correction at most

$$
 \pi\langle h_y(T)\rangle\left[B^{-1}+(32\log2/15)w\right].
$$

The material part alone has nonincreasing mean $h_y(t)/t$ by the same form argument as section 3. Its initial mean is at most $1/2+1/(2m)+80/(3N^2)$ by section 4. Thus the final mean is below 1.26. Finite $B$ suffices for any fixed accuracy allowance at large $N$. Choosing $B=\sqrt N$ makes the loss tend to zero. The extra density vanishes but the integrated reference energy scale grows. If the two clock sectors are dephased, both effects give exactly one half regardless of the wave.

For this choice of $B$, the reference shifts the comparison dilation by $p^2\log t/(2b)$ of magnitude at most $`2\epsilon B(16/15)\log2<w`$. The label mixture in section 6 still has the same conditional longitudinal states for G and M, now also averaged over the common scalar momentum. The same proof with $4w$ replacing $3w$ preserves the limiting formula. This construction accounts for a finite comparison reference at any finite scale. Preparation of the phase slope, a physical implementation of the effect and triggering the gate autonomously remain additional tasks.

## 9 · Where this construction ends

The disturbance estimate concerns the evolution before the final joint measurement. Section 8 specifies decision probabilities. A post-measurement state requires an instrument. The proposed reference sequence with vanishing density still spends integrated reference energy growing as the square root of the wave number.

A classical comparison shows why the collective coordinate cannot automatically be read as a local answer. Consider the R237 classical medium with $b=1$, the same speeds and baseline $e_0$, and initial total wave energy $1/4$ on $1\le t\le2$. Keep $\sigma(1)=0$. For each mode its positive energy divided by $t$ is nonincreasing by the damped equation. Hence the total wave energy is at most $t/4$, $|\sqrt2 x|\le1/N$ and

$$
 \sigma(t)\le (e_0-1/4)\log 2+3/8<0.55 .
$$

The causal inequality in carrier coordinates gives

$$
 (z')^2+e^{-1.1-1/N}|\xi'|^2\le1 ,
$$

where $z$ is now the longitudinal coordinate and $\xi$ the two transverse labels. Lifting to the cover and integrating over one unit of area time bounds the initial charge in a final event's past by $(4\pi/3)e^{1.1+1/N}<13$, regardless of the transverse periods. Identifying points on the torus can only decrease the charge in this projection. The global charge here grows as $mN\hbar$ for fixed $\hbar$ in the normalized units.

This bounds delivery of fresh data from every site on that classical background. It does not impose a classical cone on a superposition of metrics, or rule out redundant local encodings. We have not constructed localized algebras for this reduced quantization. In particular an action eigenstate of a homogeneous variable cannot be assigned a tensor product over spatial cells without additional physics. Local preparation, vacuum renormalization outside this truncation and joint implementation of the causal and quantum requirements remain open.

## 10 · Reproduction

Run **python -B gravity.py** with NumPy. The [transcript](gravity.txt) contains coefficient checks, direct Poisson sums, 40 comparisons of longitudinal energy labels, 63 discrete checks of the reference translation and a finite propagation of the material mode at $m=4$. The transverse shape evolution and scalar geometry phase cancel from the material branch overlap separately in each $b$ fiber. The propagation uses the sheared equation of section 4 with a midpoint symmetric split, endpoint shears, a harmonic number basis and the hyperbolic correction expanded through degree 14 at the eigenvalues of the truncated coordinate. The coarse and fine runs use respectively 22 and 32 oscillator levels, $4N$ and $8N$ time steps, and 9 and 13 Gauss–Legendre nodes with the packet weight. Smaller wave numbers in the table illustrate the finite calculation outside the stated analytical range. Grid shift is the largest paired change among the three output probabilities. Node error is the largest fine-node vector difference from the uncorrected rotation. Neither finite comparison certifies a continuum error bound.

The propagation at $N=256$ gives success near 0.998014 in number input M and 0.528051 in coherent input M. The analytical estimates, including their conservative constants, stand separately. These are mathematical calculations on the reduced dynamics and are not empirical data.
