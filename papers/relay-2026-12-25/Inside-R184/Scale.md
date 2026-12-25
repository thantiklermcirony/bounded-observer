# Can an expanding world finish the comparison?

**Daniel John Murray · Bounded Observer · R184 · A conditional model of backreaction**  
[Guide](README.md) · [Main](Main.md) · [Seven positions](Seven.md) · [Energy price](Price.md) · [Replay](scale.py) · [Transcript](scale.txt)

Imagine two clocks that continue accumulating phase forever. Will the device comparing them eventually finish? In the expanding model below, the probability of finding its marker at the end can stay **below 9/16 at every finite time**. Leaving the energy of the device out of the expansion equation incorrectly predicts certain arrival. Two early measurements can distinguish that case from one where certain arrival is possible.

The same model also permits a perfect relative-clock test on a geometry driven by the energy of the test itself. In the seven-position version the two answers have identical expansion histories even though an energy measurement can separate them.

These are calculations within a specified semiclassical model. The geometry is homogeneous and classical. It responds to the quantum **mean** energy. We assume how each term changes with volume. The results give conditions for compatibility and ways to fail the test. They establish no redshift law for a physical clock in nature.

## 1. Which energies have to scale together?

Use the finite registers, pulse $S$, relative phase $W=\exp(-i\tau H_A/\hbar)$, data energy $H_0=H_A+H_R$ and positive marker generator $K$ of [Main](Main.md). The program gates commute with $H_0$ and $[K,H_0]=0$. Let $a$ denote a spatial scale factor, normalized to one at launch. Initially consider the bare energy
$$
 H_{\rm bare}(a)=u_A(a)H_A+u_R(a)H_R.
$$
Require the *same* pulse $S$ to preserve this bare energy at every scale in the experiment. Since $[S,H_0]=0$,
$$
 [H_{\rm bare}(a),S]=(u_A(a)-u_R(a))[H_A,S].
$$
A nonzero order signal rules out $[H_A,S]=0$. Thus the two bare terms must have a common scale $u$ under this requirement. More quantitatively, if $p_j$ is the minus probability for setting $j>0$, integration of the commutator with the exponential gives

```math
 \|[H_{\rm bare}(a),S]\|_{\rm op}
 \ge |u_A(a)-u_R(a)|\,\frac{2\hbar\sqrt{p_j}}{j\tau}.
```

This follows because $`2\sqrt{p_j}\le\|[W^j,S]\|_{\rm op}\le j\tau\|[H_A,S]\|_{\rm op}/\hbar`$. Different scales would require a change to the assumed gates, conservation law or available energy exchange.

There is **no corresponding equality forced on the marker scale** $v(a)$. Take the laboratory Hamiltonian
$$
 \mathcal H(a)=u(a)H_0+v(a)K,\qquad u(1)=v(1)=1,\qquad u,v>0 . \tag{1}
$$
For any one history define the two accumulated times in proper-time units,

```math
 s(t)=\int_0^t u(a(t'))\,dt',\qquad b(t)=\int_0^t v(a(t'))\,dt'.
```

The propagator on that history is $\exp[-i(sH_0+bK)/\hbar]$, since the operators commute even at different scale factors. A single common reparametrization of the static generator, up to phase for every input on a prescribed history, would require $u=v$ when $H_0,K,I$ are linearly independent. This follows by differentiating the propagator.

In the weighted path of [Main §2](Main.md), with $L$ links and coupling $g$, the probability of being at the last site and the probability of being there with a minus output are
$$
 Q(a)=\sin^{2L}\theta(a),\qquad Q_-(a)=Q(a)p_j,\qquad \theta=gb/\hbar. \tag{2}
$$
Replace static time by $b$ in the marker motion and by $s$ in the free data evolution. The latter commutes with both gates and the readout. Thus wherever $Q>0$ the conditional answer is unchanged. A rare success and guaranteed transfer are different requirements. The programmed relative step $\tau$ is a third calibration. It is a phase operation on a link, and neither elapsed time integral is required to equal $j\tau$. Each probability concerns a single reading after undisturbed evolution. The weighted chain uses the [perfect transfer construction of Christandl and collaborators](https://arxiv.org/abs/quant-ph/0309131).

## 2. Let the laboratory source its geometry

Assume a compact, spatially flat Friedmann cell of physical volume $V a^3$, with $V$ its launch volume, in units with tensor speed one. Treat the laboratory energy as an isotropic homogeneous source spread over that cell. Use no other fluid or cosmological constant. Write $\kappa=8\pi G_{\rm N}/3$, $\alpha=\kappa/V$ and $h=\dot a/a$ in proper time. For a positive lapse $N$ the following reduced action specifies the model, with primes denoting an arbitrary parameter derivative,
$$
 \int\left[-\frac{V a(a')^2}{\kappa N}
 +\frac{i\hbar}2(\langle\Psi|\Psi'\rangle-\langle\Psi'|\Psi\rangle)
 -N\langle\Psi|\mathcal H(a)|\Psi\rangle\right]d\lambda .
$$
Use a normalized initial state. A purification with an inert auxiliary factor gives the same equations for a density matrix. The lapse equation and the quantum equation in the proper-time gauge are

```math
 h^2=\alpha\,\frac{u E+v J}{a^3},\qquad
 i\hbar \dot\Psi=\mathcal H(a)\Psi,\qquad
 E=\langle H_0\rangle,\quad J=\langle K\rangle. \tag{3}
```

Both expectations are constant by commutation. On the expanding branch with $E,J>0$ the scalar equation $\dot a=ah(a)$ has the increasing solution given by quadrature for smooth positive $u,v$. Inserting it in §1 solves the coupled system. Different initial energies can produce different histories. The factorized propagator is asserted along each solution.

The density and pressure of this source are

```math
 \rho=\frac{uE+vJ}{Va^3},\qquad
 P=-\frac{E\,du/da+J\,dv/da}{3Va^2}.
```

Hence $\dot\rho=-3h(\rho+P)$ and $\dot h=-3\kappa(\rho+P)/2$, in agreement with the scale equation. Changes in the physical laboratory energy obey $`d(uE+vJ)=-P\,d(Va^3)`$. The gravitational constraint includes the offset that makes $K$ positive. Removing that offset as a quantum phase while keeping the same gravitational source rule would change the model. Extra rest energies, vacuum energies, registers with gaps or external devices would require explicit source terms.

This follows the type of mean-energy prescription studied in [Quantum backreaction on a classical universe](https://arxiv.org/abs/2109.12752). R179 used a related finite prescription for oscillators whose operators change with expansion. Here commutation makes the reduction exact within (1)–(3). The spatial averaging, gravitational action and volume dependence remain assumptions. In particular, a layer of the program has no assigned spatial location in the metric. These equations do not solve an inhomogeneous stress tensor around a localized device.

## 3. Two independent readings of expansion

Take the explicit laws
$$
 u=a^{-1},\qquad v=a^{-3}.
$$
The first term has $P=\rho/3$ on its own and the second $P=\rho$ on its own. These powers are choices of constitutive law. A zero reading of the order bit on a particular preparation does not erase the second source. The expansion equation becomes
$$
 a^6 h^2=\alpha(Ea^2+J). \tag{4}
$$
Two distinct scale readings with measured $h$ predict a third. The intercept and slope recover $\alpha J,\alpha E$ and their ratio. Equal initial total energy alone is insufficient. At matched launch $h$, changing the share $J$ changes $\dot h/h^2=-2-J/(E+J)$.

**Connection to R176.** In a homogeneous extension with spatial curvature parameter $k$, the usual Einstein constraint replaces $h^2$ in (4) by $h^2-Y$ with $Y=-k/a^2=-R^{(3)}/6$. This follows by adding $NVka/\kappa$ to the action density above. For a material reading $T$ with nonzero rate, the expansion per tick is $E_T=h/\dot T$. If a tensor wave independently calibrates $c_T^2=1/\dot T^2$ in the same length units, then the observable combination is
$$
 a^6(E_T^2/c_T^2-Y)=\alpha(Ea^2+J).
$$
At matched matter, scale and rate, the slope of $E_T^2$ against $Y$ is $c_T^2$ as in R176. Here we have assumed the Einstein branch and its tensor characteristic. The reduced action by itself has no tensor modes. The R176 local classification does not derive (1) or the rule for spatial averaging. All remaining calculations use the flat branch.

## 4. Expansion can leave too little time for the marker

For $r=\sqrt{J/E}$ direct integration of (4) yields

```math
 \begin{aligned}
 s(a)&=\frac{\sqrt{Ea^2+J}-\sqrt{E+J}}{E\sqrt\alpha},\\
 b(a)&=\frac{D(a,r)}{\sqrt{\alpha J}},\qquad
 D(a,r)=\mathrm{asinh}\,r-\mathrm{asinh}(r/a).
 \end{aligned}                                                    \tag{5}
```

In fact $dt/da=a^2/(\sqrt\alpha\sqrt{Ea^2+J})$. Proper time and $s$ both diverge as $a$ goes to infinity, while $b$ approaches the finite limit $b_\infty=\mathrm{asinh}(r)/\sqrt{\alpha J}$. With $u=v=a^{-1}$ both integrals instead diverge. More generally, for $u=a^{-p},v=a^{-q}$ and both energies positive the tail of $db/da$ is a constant times $a^{(1+\min(p,q))/2-q}$ to leading order. Convergence requires and suffices that $2q>3+\min(p,q)$.

Let $`T_*`$ be the first **static** transfer duration under $K$ alone. Finite-time certain arrival requires and suffices that $`T_*<b_\infty`$. Equality means the ideal endpoint is approached only at infinite expansion. For the weighted path $J=gL$, $`T_*=\pi\hbar/(2g)`$, and the condition becomes

```math
 \boxed{\ \sqrt J\,\mathrm{asinh}\,\sqrt{J/E}>
                     \pi\hbar L\sqrt\alpha/2\ }.                   \tag{6}
```

If it holds, the first arrival scale is

```math
 a_*=\frac{r}{\sinh(\mathrm{asinh}\,r-T_*\sqrt{\alpha J})}.
```

If it fails with strict inequality in the other direction, the supremum of the endpoint probability is $\sin^{2L}(g b_\infty/\hbar)<1$.

**Combined energy threshold.** For a perfect family of relative-clock answers, [Main §3](Main.md) gives the R183 floor $`E_*=2\pi\hbar d/((d+1)\tau)`$. At fixed $V,G_{\rm N},L,\tau,d$ the infimum launch energy for that family and finite certain arrival on this path is

```math
 E_*+J_*,\qquad
 \sqrt{J_*}\mathrm{asinh}\,\sqrt{J_*/E_*}=\pi\hbar L\sqrt\alpha/2.
```

The left side of (6) is strictly increasing from zero to infinity with $J$ and decreases with $E$. Thus the bound is necessary. The input saturating the data floor and any $`J>J_*`$ realize the requirement with $g=J/L$. The infimum itself is excluded by the infinite arrival scale.

The same translation works for the optimizations in [Price](Price.md). Replace $\pi L/2$ by the sharp static infimum of $`JT_*/\hbar`$ in the chosen class, for example $\pi$ for scalar paths with $L\ge2$. Use a zero marker floor, a freely rescalable positive generator, the same redshift for all its terms, and a marker independent of the input after removing the gates. To see sufficiency above threshold, choose a static transfer with cost strictly below $J b_\infty/\hbar$ and rescale it to launch mean $J$. The product $`JT_*`$ is unchanged. Dress each layer by the corresponding program prefix to restore the gates without changing the marker motion or mean. No bound on bandwidth follows from this optimization. Very large stress fluctuations in a low-mean construction would call the mean-source approximation into question.

## 5. Two early readings can predict whether certain transfer is possible

The expansion equation need not be timed with an independent proper-time clock to test this example. Suppose we can measure the scale ratio from the launch volume, prepare independent copies, and estimate endpoint probabilities at two known scale factors $`1<a_1<a_2`$. Assume the weighted path in (2) and identify the first rising part of the signal, for example by tracking its rise from launch. Put
$$
 z_i=\arcsin\big(Q(a_i)^{1/(2L)}\big),\qquad
 \frac{z_2}{z_1}=\frac{D(a_2,r)}{D(a_1,r)}.                         \tag{7}
$$
The ratio on the right is strictly increasing with $r$ from $(1-1/a_2)/(1-1/a_1)$ to $\log(a_2)/\log(a_1)$. An exact ratio outside that open interval contradicts this model with positive finite $E,J$. Inside, it fixes $r$ uniquely. The first reading then sets the overall factor, giving both a third prediction and the entire remaining phase budget,

```math
 \theta(a)=z_1\,\frac{D(a,r)}{D(a_1,r)},\qquad
 \theta_\infty=z_1\,\frac{\mathrm{asinh}\,r}{D(a_1,r)} .
```

Certain endpoint transfer occurs at finite scale exactly when $\theta_\infty>\pi/2$.

For the monotonicity proof use $`D(a,r)=\int_1^a r\,dx/(x\sqrt{x^2+r^2})`$. The ratio of the integrands at $r'>r$ is strictly increasing in $x$. Its weighted average on the added interval $(a_1,a_2)$ therefore exceeds that on $(1,a_1)$. The same argument holds for $a_2=\infty$, so the limiting phase factor increases with $r$ as well. The limits in (7) follow by expanding at small $r$ and taking the large-$`r`$ limit of the integrand on each finite interval. The fitted $r^2$ must also agree with the intercept divided by the slope of (4) when those measurements are available.

There is a simple way to exclude phase wraps with one additional calibration. From (4), $db/da=1/(a\sqrt{\alpha(Ea^2+J)})\le 1/(ah(1))$. It suffices to verify $(g/(\hbar h(1)))\log a_2<\pi/2$. Only a bound on this launch ratio is needed.

### A finite separation

Take $L=2$, $E=1024$, $J=65025$ in common energy units, so $r=255/32$. The ratio sets the example. The absolute energies can be rescaled with a corresponding choice of $\alpha$ and time units. The R183 example with $d=3$ and $\tau=3\pi\hbar/(2E)$ attains this bare energy. The three marked scale factors
$$
 a_1=85/42,\qquad a_2=17/4,\qquad a_3=85/8
$$
give $D(a_i,r)=i\log2$ since $r/a_i=\sinh((4-i)\log2)$. At infinite scale the value is $4\log2$. Compare three choices of $\alpha$ at fixed $E,J$ with $\theta(a_1)=\sqrt J\log2/(2\hbar\sqrt\alpha)$. Changing $\alpha$ here can mean changing the launch volume.

| First phase | $Q(a_1)$ | $Q(a_2)$ | $Q(a_3)$ | Prediction |
|---|---|---|---|---|
| $\pi/12$ | $(7-4\sqrt3)/16$ | $1/16$ | $1/4$ | Approaches $9/16$ from below |
| $\pi/8$ | $(3-2\sqrt2)/8$ | $1/4$ | $(3+2\sqrt2)/8$ | Approaches one at infinite scale |
| $\pi/6$ | $1/16$ | $9/16$ | $1$ | Certain arrival at $a_3$ |

All three rows satisfy $g/(\hbar h(1))=z_1 r/(\sqrt{1+r^2}\log 2)<1$. A one-sided calibration at 1 therefore suffices to exclude wraps through $a_2$, since $\log(17/4)<3/2$.

If the expansion equation leaves out the energy $J$ but the marker still uses the same generator, it gives $b_\infty=1/\sqrt{\alpha E}$. For the first row the resulting limiting phase is $\pi r/(12\log 2)>\pi/2$. That prediction reverses the conclusion.

Even with absolute errors up to $10^{-4}$ on **both** early probabilities, the outer rows are distinguishable in this model with the marked scales given exactly. For the first row the allowed phases in radians lie in $[0.260,0.264]$ and $[0.522,0.525]$. The largest permitted ratio is below the right side of (7) at $r=12$. Thus $r<12$ and $\theta_\infty<6/5$. For the third row the respective intervals are $[0.523,0.525]$ and $[1.046,1.049]$. Their smallest permitted ratio gives $r>6$ and $\theta_\infty>19/10$. The [replay](scale.py) verifies the bounds using rational power series with remainders. They are deterministic error allowances. Estimating probabilities to this precision needs its own sampling budget. Without identification of the first rise, phase wraps can give other fits.

## 6. Two opposite answers can source precisely the same geometry

Switch to [the seven-position Hamiltonian](Seven.md), keeping both scale laws. After the gates are removed, write $J_+,J_-$ for the two **dimensionless matrices** there. Use $J$ without subscript for the mean marker energy. At launch both answers give $J=21g/4$. Choose inputs with the same sharp bare energy $E$, for instance different phase states in [Main §4](Main.md) at the same setting. Thus (3) gives exactly the same $a,h,\rho,P$ throughout, including on opposite certain answers. Along the common history the first perfect transfer occurs at $b=\pi\hbar/g$ if reachable. The finite-arrival threshold is now

```math
 \sqrt J\,\mathrm{asinh}\,\sqrt{J/E}>\frac{21\pi\hbar\sqrt\alpha}{4}.
```

Both arms acquire the same bare phase. The two answer sectors have the known relative transfer phase in [Seven](Seven.md), which matters for later coherent reuse.

In fact $J_-=(21/2)I-DJ_+D$ with $D_{kk}=(-1)^k$. Since these matrices are real, all position probabilities agree between answers at every common $b$, by complex conjugation and signs. The order-bit probabilities at arrival are unchanged by this equality. The geometry, position distribution and first four instantaneous energy moments can all agree while the spectra remain disjoint.

To see the last assertion, fix the scale and write the instantaneous energies on this bare shell as $E/a+(g/a^3)x$. The possible $x$ are integers on the minus sector and half-integers on the plus sector. The two sets are disjoint with a closest gap of $g/(2a^3)$ in physical energy. Resolution must therefore improve during expansion to keep distinguishing them by energy. This statement assumes the bare shell is known and the measurement sufficiently local in scale. Overlapping contributions from other bare energies need a separate analysis.

The first sign-dependent centered moment is the fifth. In the launch vector the shortest closed walk using a sign-dependent diagonal goes from 0 to 1 to 2, stays at 2, then returns. Hence the fifth central moment for a definite sign is
$$
 \pm(21/16)(5/2)(3/4)(g/a^3)^5
 =\pm(315/128)(g/a^3)^5 .
$$
The common variance is $(21/16)(g/a^3)^2$. These are also the instantaneous moments during evolution because $H_0$ and $K$ have time-independent joint spectral probabilities. The calculation shows precisely which information the assumed gravitational source discards. It does not prove that every theory of gravity discards that information.

## What is still assumed

The redshift law changes the transfer schedule while leaving the programmed phases fixed. Demonstrating those gate matrices in an actual expanding medium would require a microscopic implementation. Neither conservation by the gates nor the relative-clock test fixes $u$ and $v$. The spatial averaging, the mean source, the launch energy origin and the abilities to read a volume ratio and a register all need independent justification. For a definite bare energy the weighted path already has marker variance $Lg^2$ at launch, so replacing the mean source by a gravitational response to individual energy components can change the analysis.

The [transcript](scale.txt) checks the expansion and pressure coefficients, the pilot inequalities and the seven-position spectral and moment calculations. The coupled evolution, monotonicity and reachability results are written arguments. No expansion or order signal was measured in a laboratory.
