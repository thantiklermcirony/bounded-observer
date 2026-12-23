# How much clock does a fourth-order signal need?

**R63 · Sharp quantum discrimination and a static gravitating example**  
[Overview](../README.md) · [Checks](check.py) · [Transcript](results.txt)

The preceding matched gravitational launches differ at order $\epsilon^4$ on a fixed laboratory slab. A classical inverse asks for measurements accurate on that scale. A physical reader must first acquire distinguishable states. What does this cost?

For a specified family of quantum clocks with opposite possible changes of rate of magnitude $\delta$, a perfect binary record requires at least

```math
 \boxed{\quad \overline E\,T\ \ge\ 1.380050\ldots\,\hbar/\delta .\quad}
```

Here $\overline E$ is mean local excitation energy, and $T$ is elapsed reference time. The constant is sharp. A clock using just three levels attains it. A bound on the **largest** available excitation energy instead gives the sharp constant $\pi/2$.

A separate static Einstein model below includes the clock's mean mass in the source. At bounded compactness the relevant resource becomes radius times duration. A family with $\delta=\epsilon^4$ and duration proportional to radius needs and achieves size of order $\epsilon^{-2}$ at fixed compactness, or $\epsilon^{-3}$ if the allowed compactness is itself of order $\epsilon^2$.

These assertions have explicit conditions. The static example models a relative redshift. It does not replace the three-dimensional wave launch with a solution containing the same reader. A prescribed final coherent comparison is assumed. The inequalities charge the acquisition of the phase, leaving preparation and the comparison hardware as additional costs.

## 1. The finite apparatus

Use units $c=1$ with $G,\hbar$ explicit. Given equally likely hypotheses $i=0,1$, take a common initial state and the Hamiltonians
$$
 H_i(t)=\sum_j N_{ij}(t) H_j ,\qquad H_j\ge0,\qquad [H_j,H_k]=0 .
$$
Here the fixed finite matrices $H_j$ represent rest energies of regional clocks. The positive rates $N_{ij}$ include redshift relative to a specified time convention. A common identity term contributes no phase information. Rest mass and support cost omitted from the excitation budget must still gravitate. Define

```math
 \Delta_j=\int_0^T (N_{1j}-N_{0j})\,dt,\qquad
 |\Delta_j|\le T\delta,\qquad
 E=\sum_j H_j,\qquad \overline E=\langle E\rangle .
```

A reference outside both regions fixes the endpoint of the interrogation. We permit an arbitrary common final binary measurement, including access to a phase standard. No signal-dependent command, initial state, side channel or postselection is supplied.

**Connection to the wave experiment.** The relevant premise for this reader is a bound on rates, not simply a bound on one component of Ricci. For example a timelike prescribed path with common velocities $v^\mu=(1,\dot x)$ has $N_i=\sqrt{-g_i(v,v)}$. If $`N_i\ge n_*>0`$, $`|v|_{\rm E}\le V`$ and $`\|g_1-g_0\|_{\rm op}\le C\epsilon^4`$ in a common chart, rationalizing gives $`|N_1-N_0|\le CV^2\epsilon^4/(2n_*)`$. The same order holds for matched paths differing by $O(\epsilon^4)$ in position and velocity under uniform metric derivative bounds. For geodesics this follows on a fixed slab by subtracting their first-order systems with $C^1$ metric differences of that order and bounded second derivatives. The chart and event matching must themselves have an operational meaning.

This is how the metric closeness proved for the unloaded R62 launch enters a **conditional lower bound**. For a self-gravitating reader one needs such a bound on the loaded metric and on common timing errors. A lapse can change under a change of coordinates. No coordinate difference alone certifies an available proper-time contrast. A vanishing rate contrast, shorter exposure or poor orientation can make the cost higher. Direct access to matter fields would change the premise.

## 2. Exact optimal mean action

Let the target success probability be $P\in[1/2,1]$ and put $c_P=2\sqrt{P(1-P)}$. Purify a mixed input by an inert reference. This can only increase the available discrimination power. In a simultaneous energy basis, write $p_\alpha$ for the diagonal probabilities and $e_{j\alpha}$ for the energy eigenvalues. The final pure-state overlap is
$$
 Z=\sum_\alpha p_\alpha e^{-i\theta_\alpha},\qquad
 \theta_\alpha=\sum_j\Delta_j e_{j\alpha}/\hbar .
$$
For two pure states the difference of their projectors has trace zero and its squared trace norm is $4(1-|Z|^2)$, by diagonalizing on their span. Taking its positive eigenspace is optimal for a binary decision. Thus success is at most $(1+\sqrt{1-|Z|^2})/2$, requiring $|Z|\le c_P$.

Define the dimensionless constant

```math
 g_*=\max_{x>0}\frac{1-\cos x}{x}
     =0.7246113537\ldots,\qquad
 \tan(x_*/2)=x_*,\quad x_*=2.3311223704\ldots .
```

For $x\ge\pi$ the ratio is at most $2/\pi$, below its value at $2\pi/3$. On $(0,\pi)$ differentiation gives the stated critical equation. Strict convexity of $\tan(x/2)-x$ there, its negative initial derivative and its divergence imply a unique positive root. Hence

```math
 1-c_P\le1-\mathrm{Re}\,Z
 \le g_*\sum_\alpha p_\alpha|\theta_\alpha|
 \le g_*\,\frac{\delta T\overline E}{\hbar}.
 \tag{1}
```

This bound does not require a variance bound. At $\delta=0$ only chance is possible.

**Equality construction.** Supply two time shifts $\Delta_I=T\delta$, $\Delta_O=-T\delta$. In a basis $|0\rangle,|I\rangle,|O\rangle$ take

```math
 H_I=e|I\rangle\langle I|,\quad H_O=e|O\rangle\langle O|,\qquad
 e=\frac{x_*\hbar}{\delta T},\quad p=\frac{1-c_P}{1-\cos x_*}.
```

Prepare $\sqrt{1-p}|0\rangle+\sqrt{p/2}(|I\rangle+|O\rangle)$. Since $`\cos x_*<0`$, $0\le p<1$. The mean energy is $pe$, the overlap is $`1-p+p\cos x_*=c_P`$, and (1) is attained. At perfect success $p=0.592011\ldots$. This construction uses both signs of the rate shift and a coherent comparison including the blank component. The lower bound applies if only one sign is available, but equality is then not assured.

**Energy cap.** If $E\le E_{\max}I$, every phase lies in $[-u,u]$ for $u=\delta T E_{\max}/\hbar$. For $u\le\pi/2$ the overlap has real part at least $\cos u$. It follows, also trivially for larger $u$, that
$$
 \delta T E_{\max}/\hbar\ge\arcsin(2P-1).
$$
Equal amplitudes on the two excited rails alone, with $e=\hbar\arcsin(2P-1)/(\delta T)$, attain this bound. The cap and mean optima address different budgets.

### Time-dependent, noncommuting devices

A weaker order bound survives if the positive regional energies $H_j(t)$ vary and a common control Hamiltonian is added. Assume the full states of apparatus and retained environment have the same initial purification, with no other hypothesis dependence. Now require the **pointwise** bound $|N_{1j}(t)-N_{0j}(t)|\le\delta$. For $\overline E_i(t)=\sum_j\langle\Psi_i,H_j(t)\Psi_i\rangle$,
$$
 |\dot Z|\le\frac\delta\hbar\sum_j
 |\langle\Psi_0,H_j(t)\Psi_1\rangle|
 \le\frac\delta\hbar\sqrt{\overline E_0(t)\overline E_1(t)} .
$$
The common generator cancels in the derivative of the overlap. Apply Cauchy–Schwarz to the positive square roots and then to the sum. Since $Z(0)=1$,

```math
 1-c_P\le\frac\delta{2\hbar}\int_0^T(\overline E_0+\overline E_1)\,dt .
```

This includes coherent processing representable by that common evolution. It does not assert the sharp commuting constant for that larger class or cover a separate strong matter-dependent interaction.

### Can this weaker constant be improved?

For arbitrary time-dependent positive matrices in the larger class the bound is an **infimum**. Here is a two-level example. It uses two independently weighted, generally noncommuting couplings to the *same* qubit. It is not a model of two separated commuting clocks.

Let $\theta$ increase linearly from zero to $\theta_f=\tfrac12\arccos c_P\le\pi/4$. Fix $0<\nu<\pi/8$, put $\varphi=\theta+\nu$, $q=2\hbar\dot\theta/\delta$, and define

```math
 K=q\,\mathrm{diag}(\tan\varphi,\cot\varphi),\qquad
 D=q\begin{pmatrix}0&-i\\i&0\end{pmatrix}.
```

Both $K+D$ and $K-D$ are positive semidefinite by their diagonal entries and zero determinant. Use the common diagonal unitary $i\hbar\dot V=KV$, $V(0)=I$. The two programmable positive couplings are $H_{1,2}=V(K\pm D)V^\dagger/2$. Give them rates $(1+\delta/2,1-\delta/2)$ under one hypothesis and interchange the rates under the other, with $0<\delta<2$.

The common generator is $K$ since $V$ commutes with it. In its interaction picture the two Hamiltonians are $`\pm\hbar\dot\theta\,\sigma_y`$, so the states starting in the first level become $(\cos\theta,\pm\sin\theta)$. Their final overlap is $c_P$. The two expected bare energies are equal at every time. Their common value divided by $q$ for $P>1/2$ is
$$
 \cos^2\theta\tan\varphi+\sin^2\theta\cot\varphi
 =\sin(2\theta)+\frac{\sin^2\nu}{\sin\varphi\cos\varphi}.
$$
Subtract the first term and complete the numerator to the square $\sin^2(\varphi-\theta)$. Integrating the energy gives

```math
 \frac{\delta}{\hbar}\int_0^T \overline E_i\,dt
 = 1-c_P+2\sin^2\nu\log\frac{\tan(\theta_f+\nu)}{\tan\nu}
 \longrightarrow 1-c_P .
```

Each fixed regularization is finite. The peak scale grows without bound at the initial endpoint as $\nu$ decreases. The prescribed rotating couplings also require a control resource. This example explains why a mean-only bound for an abstract driven device cannot simply inherit the commuting constant. It provides no reduction in the cost proved for the static apparatus below.

## 3. Let all the clock mass gravitate

Here is a specific static mean-source model. It shows that positive support, gravitational redshift, and opposite phase shifts can coexist. The preparation uses different static source profiles from the outset. It lacks the equal early histories of R62. It tests cost scaling, not the causal production of those histories.

Use areal radius $r=Rx$, laboratory radius $9R$ and time normalized at infinity. Write $m(r)=R\mu(x)/G$ and
$$
 ds^2=-N(x)^2dt^2+\frac{dr^2}{1-2\mu(x)/x}+r^2d\Omega^2 .
$$
For a static stress tensor with rest density $\rho$, zero radial pressure and equal tangential pressures $P_t$, the equations are
$$
 \mu'=4\pi G R^2 x^2\rho,\qquad
 (\log N)'=\frac{\mu}{x(x-2\mu)},\qquad
 P_t=\frac{\rho\mu}{2(x-2\mu)} . \tag{2}
$$
Primes here mean $x$ derivatives. For verification, let $B=1-2Gm/r$, $\Phi=\log N$. In radial derivatives the mixed Einstein components are
$`G^t{}_t=(B-1)/r^2+B_r/r`$ and $`G^r{}_r=(B-1)/r^2+2B\Phi_r/r`$. The radial conservation equation is $\rho\Phi_r-2P_t/r=0$ for zero radial pressure. These give (2), and the radial Bianchi identity supplies the angular equation. All layers below have continuous mass and lapse with continuous lapse derivative. Their induced metric and extrinsic curvature match at each join, so a jump in volume density introduces no surface stress.

Choose $`0<s\le1`$, $\lambda=s/64$ and

```math
 \mu_0(x)=\begin{cases}
 0& x\le1,\\
 \lambda(x-1)&1\le x\le9,\\
 8\lambda&x\ge9.
 \end{cases}
```

Normalize $N_0$ by the exterior Schwarzschild solution and keep it constant inside $x=1$. For $1\le x\le9$ put $v=1-2\lambda$. Integrating (2) gives
$$
 (\log N_0)'=\tfrac12\left(\frac1{vx+2\lambda}-\frac1x\right),\qquad
 N_0(x)=\sqrt{1-16\lambda/9}\sqrt{9/x}
        \left(\frac{vx+2\lambda}{9v+2\lambda}\right)^{1/(2v)}.
$$
On this interval $0\le (\log N_0)'\le1/(62x)$, so $N_0\ge(35/36)(1-3/62)>0.9$. The numerical check independently integrates the mass formula in (2) from eight radii to the exterior boundary.

Place the clock rails in shells $I=[1,2]$ and $O=[5,6]$. Normalize their spatial profiles by proper volume,

```math
 M_j=\int_j\rho_0\,dV,\qquad w_j=\rho_0\,\mathbf{1}_j/M_j,\qquad
 n_j=\int N_0w_j\,dV,\qquad
 dV=4\pi R^3 x^2\,dx/\sqrt{1-2\mu_0/x}.
```

Both $M_j\ge sR/(64G)$. The rest energy density operator of the clock is $\sum_j w_j H_j$. Integrating this operator against the lapse with proper volume gives precisely the Hamiltonian in §1. This is an effective collective clock per shell, not a derivation of delocalized modes from local quantum field theory.

### Two exact changes of rate

Choose $0<\delta\le\min(10^{-6},s/65536)$. Define $u(x)$ by the values
$$
 u_I=\log(1+\delta/n_I)\quad(x\le2),\qquad
 u_O=\log(1-\delta/n_O)\quad(5\le x\le6),\qquad
 0\quad(x\ge9).
$$
Interpolate over each intervening gap of width three by $u_{\rm left}+(u_{\rm right}-u_{\rm left})(3t^2-2t^3)$ with $t$ the fraction across that gap. Set
$$
 N_1=N_0e^u,\qquad p_i=(\log N_i)',\qquad
 \mu_1=\frac{x^2p_1}{1+2xp_1}.
$$
Equation (2) determines the new matter distribution. Both clock shells retain identical density, pressure and proper volume across hypotheses, since $u$ is constant there. Their averaged lapse changes are **exactly** $+\delta,-\delta$. The exterior metric is identical, fixing a common comparison time. A static reference at $9R$ has proper interval $`\sqrt{1-16\lambda/9}\,T`$ in both trials. The model assumes access to this timing convention.

**Positive source check.** On the gaps $|u'|\le2\delta,\ |u''|\le3\delta$ because $|u_I|,|u_O|\le2\delta$. Put $D_i=1+2xp_i$. Then
$$
 \mu_1-\mu_0=\frac{x^2u'}{D_0D_1},\qquad
 D_0=\frac{x}{(1-2\lambda)x+2\lambda}.
$$
There $D_0\ge1$, $D_1>0.99$, $`|D'_0|\le1/32`$ and $`|D'_1|<0.032`$. Thus $|(1/(D_0D_1))'|<0.066$, and differentiation yields

```math
 |\mu'_1-\lambda|
 \le\left(\frac{36+243}{0.99}+162(0.066)\right)\delta
 <300\delta<\lambda.
```

Both distributions have positive density in the body and $`2\mu_i/x<s/30`$ throughout. Indeed the unperturbed ratio is bounded by $s/32$ and its change is at most $36\delta/0.99$. In particular $0\le P_t/\rho<1/116$ wherever matter is present. The exterior mass is the same in both cases.

### Which part is a quantum source?

Set the clock mean energy $\overline E=sR/(128G)$ and use the perfect mean-optimal state in §2 with $e=\overline E/p$. Each occupied rail has mean local energy $\overline E/2$. Its expected density is at most one quarter of the total density of its shell. Include that expected density **in** (2). The shell's remaining rest density is the difference, with the support carrying the required tangential pressure. Thus the support alone can satisfy the dominant energy inequality even with the clock energy removed from its account.

The clock matter is held static. Its pressureless mean stress requires an outward support force of radial covector component $`\rho_{\rm clock}\,\partial_r\log N`$. The support has exactly the opposite divergence by (2). There is no energy transfer in this static frame. All clock populations are conserved by the diagonal dynamics. The time-independent mean stress used to solve (2) is therefore maintained by the evolving quantum state. Replacing the clock by the same amount of inert held matter preserves this geometry but removes its phase response. Simply adding the clock on top of the specified density would change the metric.

This closes the mean source accounting of a prescribed static phenomenological model. The support stresses, spatial mode profiles and static balance are premises. We have not derived them from a common local material action, established dynamical stability or included a stochastic or quantum response of the metric to stress fluctuations. In the optimal state the variance of the total excitation energy is $p(1-p)e^2$, so replacing the expectation law by a fluctuation-sensitive one is substantive.

## 4. A size and duration bound

For **any** spherical static apparatus of outer radius $R_{\rm lab}$, suppose $2Gm(r)/r\le\chi<1$, the energy density is nonnegative and includes the measured mean rest excitation energy as a nonnegative part. Then

```math
 \overline E\le\int\rho\,dV
 =\int_0^{R_{\rm lab}}\frac{dm}{\sqrt{1-2Gm/r}}
 \le\frac{\chi R_{\rm lab}}{2G\sqrt{1-\chi}} .
```

Here the center is regular with $m(0)=0$. Therefore (1) gives

```math
 R_{\rm lab}T \ \ge\
 \frac{2\sqrt{1-\chi}}{\chi}\,\frac{G\hbar(1-c_P)}{g_*\delta} .
 \tag{3}
```

For the example with $R_{\rm lab}=9R$ and $\chi=s/30$ take

```math
 RT=\frac{128G\hbar}{s\delta g_*}.
```

The phases then realize the perfect discrimination state of §2. This attains the quantum constant for the chosen excitation energy and the order in (3). There is no claim of optimizing the gravitational prefactor. With $T=30R$, $\delta=\epsilon^4$ and $\epsilon\le1/256$, both examples meet the source bounds.

| Allowed loading | $R$ for perfect phase acquisition | Doubling $1/\epsilon$ |
|---|---:|---:|
| Fixed $s=1$ | $`\sqrt{128G\hbar/(30g_*)}\,\epsilon^{-2}`$ | Four times larger |
| Weak $s=\epsilon^2$ | $`\sqrt{128G\hbar/(30g_*)}\,\epsilon^{-3}`$ | Eight times larger |

A fixed-size, fixed-duration apparatus under these assumptions has optimal success tending to chance as $\delta\to0$. A degenerate file cannot change that conclusion by processing the two nearly identical input states. More time, a bigger apparatus, direct matter access or a change of physical model are distinct possibilities. No horizon argument for arbitrary laboratories or bound on all of science is implied.

## 5. What gravity can miss after the read

The two clock outputs have **identical probabilities for every joint energy configuration**, yet at the optimum they are orthogonal. Any measurement commuting with both regional energy projectors is blind on this three-dimensional clock. The preparation and final read must have relative phase access. Independent dephasing in the two shells would erase the entire signal. In particular, the winning measurement cannot be replaced by passive monitoring of the diagonal clock stresses.

For an ideal register with two equal-energy internal flavors, assume its stress operators and subsequent free evolution act as $T_{\mu\nu}^{\rm body}\otimes I_2$ and $U_{\rm body}\otimes I_2$. For identical motional states, **every product of these stresses**, hence every such moment, agrees between the two stored labels. This is stronger than equality of two mean densities and is conditional on the stated tensor factorization. The common rest mass is still present.

At perfect acquisition let $\Pi$ project onto the second final clock state. The abstract copier $(I-\Pi)\otimes I+\Pi\otimes X$ flips a blank degenerate file precisely on that state and preserves the input clock on both actual alternatives. This verifies an endpoint record with unchanged clock energy distributions. In general $\Pi$ does not commute with regional energy, and the copier requires a coherent comparison across the rails. Nothing here supplies a free, local, energy-conserving implementation of that operation or proves equality of the stresses of the electronics while it runs. The clock phase itself is already a distinguishable joint record under the allowed measurement class. A retained file in one small lab is a stronger demand.

## Reproduction and provenance

Six [Lean statements](Cost.lean) check the finite averaging implication of the cosine bound, the three-level equality algebra, the size bound given its two inputs, and three shell calculations. The [compiler log](Lean-log.txt) lists axiom dependencies. The optimum, gravitational and dynamical arguments are written proofs.

Run `python -B check.py` with standard Python 3. The [script](check.py) uses exact fractions for the static margins, numerical quadrature for proper-volume averages and the recovered lapse, and direct complex overlaps for the discrimination examples. The inequalities and extrema are proved above. The [transcript](results.txt) is synthetic. The wave-launch comparison uses the local R62 paper *Can the distinction arrive from outside the laboratory?*, §§4–5. All model-specific calculations here are given explicitly. No clock data or experimental sensitivity estimates are used.
