# One reliable reading and a whole reliable field have different costs

**R59 · A fixed-action limit on the R58 quantum writer**  
[R58 nonlinear mesh](../../R58/Quantum.md) · [R59 alternative writer](../Writer.md) · [Arithmetic and spectrum checks](check.py) · [Replay](results.txt) · [Lean inequalities](Limit.lean) · [Compiler log](Lean-log.txt)

The writer can make every site agree in the previous growing-action limit. Keep the commutator scale fixed instead. Can the same decision survive arbitrarily fine resolution with finite resources?

**No, under an explicit energy and calibration budget.** In fact one threshold and many simultaneous thresholds require different resource scales. The statement below is about the state *after* any preparation or evolution. It applies to the exact nonlinear lattice writer, including cyclically invariant states, whenever the indicated read-time budget holds. There is no Gaussian assumption on the resulting state.

| Question about a calibrated field at fixed area time | Necessary resource order for fixed positive advantage or success | States achieving this order |
|---|---:|---|
| One specified window gives a sign with probability above $1/2$ by a fixed margin | $\eta\log D$ | Shift a Gaussian uniform coordinate by order $\sqrt{\eta\log D}$ |
| Every translated window gives the required sign at once with probability bounded away from zero | $\eta(\log D)^2$ | Shift the uniform coordinate by order $\sqrt\eta\log D$ |

Here $D$ is inverse window length on a circle of circumference one. A single site has $D=N$. A fixed physical aperture has bounded $D$ even as the lattice is refined. The resource is a sum of excitation energy and mean-square calibrated displacement, in the dimensionless units below. A separate dynamical bound relates displacement to a prepared blank and the energy used en route. The upper examples are read-time states. They do not show that the R58 couplings dynamically prepare those states.

## 1. What is being tested

Use $h=1/N$, $x_j=jh$, periodic indices, $s=\log t$ and $1\le t\le3$. Use either the stored field $X=v$ with threshold $\theta=0$, or the output $X=b$ with threshold $\theta=0.022$. These are the two tests at $t=2.4$ in R58. For a window of $\ell$ successive cells set
$$
 W_j=\frac1\ell\sum_{i=0}^{\ell-1} X_{j+i},\qquad D=N/\ell.
$$
The required decision for sign $\sigma$ is $\sigma(W_j-\theta)>0$. The endpoints have zero probability in normal lattice states. All these observables commute. The event of success at all positions is invariant under cyclic translations.

The relevant structural fact about the R58 metric on its field coordinates $(U,r_1,r_2,v,w,b)$ is $G=\mathrm{diag}(H^2,1,1,1,F,1)$. Even though $F,H$ depend on the fields, each chosen $X$ contributes the following exact positive summand to the reduced Hamiltonian in $s$,

```math
 H_X=\frac h2\sum_j\left[P_j^2+t^2\left(\frac{X_{j+1}-X_j}{h}\right)^2\right],
 \qquad [X_j,P_i]=i\eta\,\delta_{ji}/h,\qquad \eta>0 .
```

The other summands can depend on $X$ and its differences, but contain no $P_j$ of this field. There is no assertion here that $H_X$ generates the whole evolution.

Use the real Fourier basis orthonormal for $h\sum_j$. The uniform coordinate and its conjugate are $X_0^{\rm av}=h\sum X_j$, $P_0^{\rm av}=h\sum P_j$. Each positive frequency $`k<N/2`$ has two real basis functions $\sqrt2\cos(2\pi kx),\sqrt2\sin(2\pi kx)$. If $N$ is even, $k=N/2$ has just $(-1)^j$. The canonical pairs in this basis have commutator $i\eta$. The instantaneous frequencies are
$$
 \omega_k=2tN\sin(\pi k/N),\qquad 4tk\le\omega_k\le2\pi tk .
$$
Define the nonnegative resources

```math
 \begin{aligned}
 E&=\langle H_X\rangle-E_{\rm vac}
   =\tfrac12\langle(P_0^{\rm av})^2\rangle+
       \eta\sum_{\alpha\ne0}\omega_{k(\alpha)}
                     \langle a_\alpha^\dagger a_\alpha\rangle,\\
 J&=\langle(X_0^{\rm av}-\theta)^2\rangle,\qquad \mathcal R=E+J .
 \end{aligned}
```

Here $a_\alpha$ are the oscillator annihilators of this summand at this slice. The exact subtraction is $E_{\rm vac}=(\eta/2)\sum_{\alpha\ne0}\omega_{k(\alpha)}=\eta tN\cot(\pi/(2N))$ by summing the sines. The zero mode is a free particle, so $J$ cannot be bounded by its kinetic energy on one slice. Neglecting $J$ would permit a cost-free encoding in an arbitrarily distant uniform offset.

**A dynamical version.** The exact equation for the mean is $(X_0^{\rm av})'=P_0^{\rm av}$ in $s$. Differentiating its centered second moment gives

```math
 \sqrt{J(s)}\le \sqrt{J(0)}+\int_0^s\sqrt{2 E(u)}\,du,\qquad
 \mathcal R(s)\le E(s)+2J(0)+4s\int_0^s E(u)\,du . \tag{1}
```

This follows by Cauchy–Schwarz. One can first use $z^2/(1+z^2/M)$ for $z=X_0^{\rm av}-\theta$ whose derivative is bounded by twice the square root, then pass monotonically to the limit. The bounded multiplier preserves the finite-mesh form domain. The noncommuting interactions cause no extra derivative term because they commute with this multiplier. Thus a fixed blank and bounded excitation energy throughout the finite experiment are sufficient for the obstruction.

## 2. Isolate an almost empty part of the spectrum

All bounds apply to mixed states and to arbitrary entanglement with the other fields or spectators. Purify if needed. Let $\Pi_K$ project onto the oscillator vacuum of all modes of $X$ with $k\ge K$, including the last real mode if applicable. Each nonvacuum sector there costs at least $4\eta K$. Hence

```math
 \|(1-\Pi_K)\psi\|^2\le E/(4\eta K).
```

For any probability operator $0\le T\le1$, the difference between its expectation in $\psi$ and in the **unnormalized** $\Pi_K\psi$ is at most $2\sqrt{E/(4\eta K)}$ by expanding the difference in the two slots. This is a comparison in the proof, without physically discarding adverse runs. On the projected component, every window position is a sum of a low part and an independent classical centered Gaussian high part when measured together. Only the high part is asserted to be Gaussian. The remaining state need not factor across fields.

For integer $a\ge1$ and $`K=2^a<N/2`$ let $Y_j$ denote $W_j-\theta$ restricted to the uniform mode and $`1\le k<K`$. Then, uniformly in the location and window,
$$
 \langle Y_j^2\rangle\le 2J+E+\eta a . \tag{2}
$$
Indeed write the low nonuniform average as $C+C^\dagger$, with $`C=\sum e_\alpha\sqrt{\eta/(2\omega_k)}\,a_\alpha`$ and $e_\alpha$ the window average of the real basis function. In each pair $\sum e_\alpha^2\le2$. Thus

```math
 \|C\psi\|^2\le E\sum_{\alpha}\frac{e_\alpha^2}{2\omega_k^2}
 \le\frac E{16}\sum_{k\ge1}k^{-2}\le E/8,\qquad
 [C,C^\dagger]\le\frac\eta4\sum_{k<K} k^{-1}\le\eta a/4.
```

The last bound uses $a$ dyadic blocks. Consequently $`\|(C+C^\dagger)\psi\|^2\le4\|C\psi\|^2+2[C,C^\dagger]`$. Add the uniform term using the squared triangle bound. The same estimate holds in the unnormalized projection since $Y_j$ commutes with $\Pi_K$.

Put $L=\lfloor(\log_2 D)/3\rfloor$, $m=2^L$, so $m^3\le D<8m^3$. Suppose $L\ge6$. Whenever $K\le m^2$, the variance $V$ of the high average in the vacuum satisfies
$$
 V\ge\frac{\eta L}{152}. \tag{3}
$$
Each pair at $`m^2\le k<m^3/4`$ contributes $\eta |w_k|^2/\omega_k$ with $w_k=\ell^{-1}\sum_{i=0}^{\ell-1}e^{2\pi i k i/N}$. The averaged phases span at most a quarter circle, giving $|w_k|^2\ge1/2$. The $L-2$ dyadic blocks each have harmonic sum at least $1/2$. Therefore $V\ge\eta(L-2)/(8\pi t)\ge\eta L/152$.

## 3. A single position loses even analog information

Suppose $\mathcal R=o(\eta L)$ as $D\to\infty$ at fixed $\eta>0$. Take $K=2^{\lceil 2\log_2 L\rceil}$. The probability cost of replacing the high modes by the projected component tends to zero. If $`p=\|\Pi_K\psi\|^2`$, the low centered window in the normalized component has second moment at most $(2J+E+\eta\log_2 K)/p=o(\eta L)$ by (2). A Gaussian of variance $V$ translated by $y$ has total variation distance at most $|y|/\sqrt{2\pi V}$ from its unshifted law, by integrating its density derivative. Average this bound and use (3).

It follows that the **entire law** of $W_j-\theta$ approaches the same centered Gaussian of variance $V$ in total variation, uniformly over sites. This Gaussian depends on the cutoff and aperture, and its width grows. For any two launch states satisfying the budget, the best equal-prior decision using only this window value tends to chance. A prescribed threshold succeeds with probability $1/2+o(1)$ on either sign. If both $v$ and $b$ meet the budget, project both sets of high modes. Their vacuum is a product, and summing the two translation bounds gives the same indistinguishability for their joint values at a prescribed site.

This also excludes a fixed bounded transition band carrying substantial probability for these observables. It does not bound products with unbounded derivative operators, or the best processing of all Fourier modes or of a full local operator algebra.


## 4. A whole field of decisions costs a second logarithm

Write $p_{\rm all}$ for the probability of $\sigma(W_j-\theta)>0$ at **every** site on this slice. For $L\ge6$,
$$
 \boxed{\displaystyle
 p_{\rm all}\le
 \sqrt{\frac{E}{\eta m^2}}+
 2304\left(\frac{\mathcal R}{\eta L^2}+\frac1L\right)
 +\frac{9(2+152/L)}{\sqrt m}.} \tag{4}
$$
The constants are conservative. In particular, $\mathcal R=o(\eta L^2)$ forces $p_{\rm all}\to0$. If $`\liminf p_{\rm all}\ge p_*>0`$ then $`\liminf\mathcal R/(\eta L^2)\ge p_*/2304`$ by taking a subsequence approaching a finite lower limit. Either one of the two fields suffices to bound the joint R58 event from above.

**Proof.** Project with $K=m^2$. The first term in (4) pays for this comparison. Use just $m$ windows beginning at $\lfloor jN/m\rfloor$, $`0\le j<m`$. The circle distance between any pair of cells from distinct windows is at least $1/m-1/D\ge1/(2m)$. For two point values separated by distance $d\in[1/(2m),1/2]$, the vacuum covariance of the projected high contribution is
$$
 \eta\sum_{k=K}^{\lfloor(N-1)/2\rfloor}
       \frac{\cos(2\pi k d)}{\omega_k}
 \quad\text{plus the last real term if $N$ is even}.
$$
The geometric sum of any consecutive run of phases has magnitude at most $1/|\sin\pi d|\le m$. Summation by parts with decreasing $1/\omega_k$ bounds the magnitude by $\eta m/(4K)+\eta/(4N)\le\eta/(2m)$ including the last term. Averaging preserves this bound. By (3) each pair of standardized high averages has absolute correlation at most

```math
 r_*=\frac{76}{Lm}<\frac12 .
```

Condition on the low positions in the projected component. Call a sparse window good if $`|Y_j|\le d_*=\sqrt{\eta}\,L/24`$. The unnormalized mass where fewer than half are good is at most

```math
 \frac{2(2J+E+2\eta L)}{d_*^2}
 \le2304\left(\frac{\mathcal R}{\eta L^2}+\frac1L\right)
```

by the average of (2) with $a=2L$ and Markov's inequality. No control of a maximum of the low field is needed.

For the remaining configurations let $n\ge m/2$ count good windows. Each wrong-way high excursion beyond $`d_*`$ at a good window defeats the all-site test. Its marginal probability $q$ obeys

```math
 q=\Pr(Z\ge z),\qquad
 z=d_*/\sqrt V,\quad Z\sim N(0,1),\qquad
 q\ge\frac{e^{-(z+1)^2/2}}{\sqrt{2\pi}}
 \ge \tfrac19 e^{-z^2}\ge\frac1{9\sqrt m}.
```

Integrate over $[z,z+1]$, use $(z+1)^2/2\le z^2+1$ and $z^2\le152L/576\le L\log(2)/2$.

For a standardized Gaussian pair of correlation $\rho$ the ratio $R$ of its density to independent normals satisfies $\mathbb E_{\rm ind}(R-1)^2=\rho^2/(1-\rho^2)$. Indeed rotation to the two principal directions gives variances $1+\rho,1-\rho$. A single variance $\lambda$ in $(0,2)$ gives density-ratio second moment $1/\sqrt{\lambda(2-\lambda)}$ by Gaussian integration. Apply Cauchy–Schwarz under independence to $R-1$ and the product of the two centered indicators. The excursion covariance in magnitude is at most $`2r_* q`$. Thus the number of wrong-way excursions has mean $nq$ and variance at most $`nq+2n^2r_*q`$. Its chance of being zero is at most

```math
 \frac1{nq}+\frac{2r_*}{q}\le\frac{9(2+152/L)}{\sqrt m}.
```

This holds for any good subset selected from the low positions, independently of the high vacuum. Integrating over the low positions completes (4).

## 5. The orders can be attained for read-time states

Use the nonuniform oscillator vacuum and an independent real Gaussian uniform mode of variance $\eta$ and mean $\theta+\sigma d$. This pure state respects cyclic translations, has $E=\eta/8$ and $J=d^2+\eta$. The following explicit bounds show why fixed apertures and bare site values behave differently. Replace $L$ here by $\max(1,\lfloor(\log_2 D)/3\rfloor)$ for small $D$.

Extend the centered, window-averaged Gaussian values from the mesh to a trigonometric polynomial using the Fourier modes, with a cosine extension for the last real mode. In each pair the window multiplier obeys
$$
 |w_k|\le\min(1,D/(2k))
$$
by the geometric sum and $\sin(\pi k/N)\ge2k/N$. The same bound holds for the last real multiplier. For the band $k\le D$ including the uniform mode, the point variance is at most $3\eta L$ by the dyadic harmonic sum. Indeed $D<2^{3L+3}$ and each block costs at most $\eta/4$ in addition to the uniform variance $\eta$. For each band $2^j D< k\le2^{j+1}D$, $j\ge0$, the variance is at most $\eta 4^{-j}$ by the multiplier bound and $`\sum_{a<k\le2a}1/k\le2`$ for $a\ge1$. Thus a single window has variance at most $5\eta L$. Choosing $d=C\sqrt{\eta L}$ makes the probability of a wrong sign at a chosen window at most $e^{-C^2/10}$.

For all windows at once, the supremum of a trigonometric polynomial of degree $F\ge1$ on the unit circle is at most twice the maximum on a uniform grid of $64F^2$ points. Each Fourier coefficient is bounded by that supremum, so the derivative has supremum at most $2\pi F(2F+1)$ times it. Interpolation to the nearest grid point proves the claim. This use of a grid requires no independence between points.

Use $F_0=\lceil D\rceil$ for the low band and $F_j^+=\lceil2^{j+1}D\rceil$ for the upper bands. Gaussian tails and a union bound give the following simultaneous events and failure bounds for any $C\ge1$.

| Event | Upper bound on its failure probability |
|---|---:|
| Low-band supremum at most $32C\sqrt\eta L$ | $128F_0^2 e^{-256 C^2 L/6}$ |
| Band $j$ supremum at most $`16C\sqrt\eta\,2^{-j}\sqrt{L+j}`$ | $128(F_j^+)^2 e^{-32C^2(L+j)}$ |

The sum of these upper bounds tends to zero as $L$ grows since $D<8\cdot 2^{3L}$. At bounded $D$ it can be made arbitrarily small by increasing $C$ independently of $N$. For $L\ge1$, $\sum_{j\ge0}2^{-j}\sqrt{L+j}\le 2\sqrt L+1/\sqrt L\le3\sqrt L$. Therefore $d=81 C\sqrt\eta L$ suffices for all windows. Independent copies for two calibrated fields cost the sum of their budgets, with errors bounded by the sum of their errors.

For a fixed positive aperture length $\ell/N\to\alpha$, these states also define an equal-time continuum readout. Fix $d$ once, using the largest required $L$ over the meshes. Use the same independent unit normals for each sine and cosine and for the uniform mode at each mesh size, taking $\omega_k\to2\pi tk$ and the window factors to their integral limits. Each finite set of modes converges uniformly in the starting point under this coupling. The high-band grid estimates make the tails uniformly small in probability, since $D$ stays bounded. For example one can partition above a fixed $D_{\max}\ge D$ throughout and let the first retained tail index tend to infinity. This yields convergence in probability in the uniform norm to a continuous averaged Gaussian field. There is no claim of a pointwise continuum scalar prior to averaging.

## 6. Reading the result physically

* **Bare energy.** One uncoupled kinetic and gradient block alone costs at least $\eta tN\cot(\pi/(2N))\sim 2\eta tN^2/\pi$. Four such blocks occur in R58, from $r_1,r_2,v,b$, with the rest positive in the given ordering. Keeping the bare Hamiltonian bounded at fixed $\eta$ is impossible even before demanding a decision.
* **Excitations above a chosen vacuum.** Subtracting this exact instantaneous zero-point energy leaves $E\ge0$ for each such block. Inequality (4) survives that subtraction. It applies directly to an arbitrary nonlinear state satisfying the displayed budget, including the cyclic sector. Bounded energy after a different prescription for the full interacting Hamiltonian need not bound $E$. Even a zero-point-subtracted block can receive large energy from other fields.
* **Gravitation.** A subtraction in one reduced Hamiltonian is not a prescription for a conserved, renormalized gravitational stress tensor. The geometric time choice and target metric were supplied. This argument neither quantizes the constraints nor proves a divergent gravitational observable. A finite calibrated uniform offset can carry a bit in the read-time examples without an extra gradient cost. Preparation from a common blank is a further physical problem, quantified in part by (1).
* **Observable.** This is a resource threshold for a specified equal-time position test, not a bound for every possible decoder. Derivatives, suitably smeared observables, relays and persistent auxiliary memories are different questions. Fixed width avoids the particular divergence in the two readout examples. The examples establish availability of states, not autonomous transfer from the specified launch at fixed action.

The earlier growing-action estimate for tracking every momentum and derivative, the linearized Gaussian calculation for one bare gate, and the late-time shrinking-region experiment answer different questions. Here states can vary with the regulator, the read time stays finite, field positions can be analyzed without linearizing the dynamics, and simultaneous agreement costs a second logarithm. The remaining dynamical question is whether a finite-width version of the nonlinear writer actually prepares distinguishable states at controlled excitation cost. The [alternative R59 experiment](../Writer.md) changes the couplings and uses three spatial dimensions and a classical background. The quantitative logarithmic laws here are for the one-dimensional R58 matter reduction only.

## Reproduction

Run `python check.py` with Python 3 and assertions enabled. It checks the dyadic bounds and probability constants with rational arithmetic and tests the spectral normalization, filter, correlation and sample error bounds numerically. The [transcript](results.txt) distinguishes those roles. The [Lean file](Limit.lean) checks the finite second-moment and budget algebra with warnings as errors. It takes the analytical estimates as hypotheses. Oscillator decomposition, spectral projection, Gaussian comparisons and the continuum argument above are written proofs.
