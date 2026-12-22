[All studies](../../ORDER.md) · [Original source](../../collection/Autonomous-Reader/Quantum.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A moving quantum clock pays for two records

[Guide](README.md) · [Numerical test](../../collection/Autonomous-Reader/autonomous.py) · [Output](../../collection/Autonomous-Reader/autonomous.txt) · [Earlier joint measurement](../Physical-Reader/Joint.md)

A particle passes two fixed interaction regions. The first transfers half a signal into a probe. The second transfers the rest into another probe. Both probes oscillate twice as fast as the signal, so a successful transfer **costs the particle one energy unit per signal quantum**. Its position controls the gates, and its motion responds to them.

For a specified family of clock packets of mass $M$, the worst absolute bias of the two records on any fixed set of signal levels $0$ through $n\ge1$ scales as **$1/M$**, with both upper and lower bounds. The mean kinetic energy is about $M/2$. Even the two lowest levels suffice to see the obstruction. At fixed mean signal energy the bias still goes to zero uniformly as the clock gets heavier. A rare large input can defeat a uniform guarantee on second moments or energy transfer.

This is a model of **one canonical pair**. Its ideal measurement has the same quantum-limited added variances as the earlier joint reader. The model assumes a single signal oscillator already available to the device, fixed spatial couplings and an externally specified time and phase for inspecting the records. The dynamics producing the records have no external time dependence.

## 1. Three oscillators and one moving particle

Set $\hbar=1$, use the signal frequency as the unit of frequency and set the incident mean velocity to one by choosing the length unit. This is nonrelativistic motion. Let $a$ annihilate a signal quantum, $b_1,b_2$ probe quanta. The probes start in vacuum. Define
$$
N=a^\dagger a+J,\qquad J=\sum_{j=1}^2 b_j^\dagger b_j,\qquad
H_0=N+J,\qquad K=P^2/(2M),\qquad [Z,P]=i .
$$
Here $N$ counts all quanta and $J$ counts the ones transferred to the probes. The free oscillators have frequencies $1,2,2$, with vacuum constants removed. Choose this time-independent Hamiltonian
$$
H=K+H_0+W(Z),\qquad
W(z)=i\sum_{j=1}^2 f_j(z)
\left(e^{-iz}b_j^\dagger a-e^{iz}a^\dagger b_j\right).
$$
Take $\lambda=\pi/8$ and the two regions $(s_j,l_j)=(1,4),(5,8)$. On $s_j\le z\le s_j+l_j$ set $f_j(z)=\lambda\sin^2[\pi(z-s_j)/l_j]$, zero elsewhere. The phase varies along the track. It compensates the frequency difference for a particle moving at the design speed. The force is $-\partial_Z W(Z)$.

The Hamiltonian preserves $N$. On the sector $N=k$, $W$ is the sum of $k$ copies of its three-by-three one-particle matrix restricted to symmetric tensors. At most one gate is active and that matrix has norm at most $\lambda$. Thus
$$
H\ge K+(1-\lambda)N+J .
$$
Sector by sector this is a bounded matrix potential added to the free particle Hamiltonian. Their self-adjoint direct sum defines a unitary evolution on the full space. A bound on occupied levels below will restrict inputs only. All canonical commutators retain their usual values.

Prepare the particle independently in

```math
\phi(z)=\frac{2e^{iMz}}{\sqrt{3r}}\cos^2\left(\frac{\pi z}{2r}\right)
\mathbf{1}_{|z|\le r},\qquad r^2=\min(1,52/M).
```

The initial interaction vanishes. The envelope and its first derivative vanish at the edges. The state is in the domain of $K$. Write
$$
A=\frac13-\frac5{2\pi^2},\qquad D=\frac{\pi^2}{3},\qquad
K_0=\langle K\rangle=\frac M2+\frac{D}{2Mr^2}.
$$
The initial position variance is $Ar^2$, momentum variance $D/r^2$, and symmetrized position–momentum covariance zero. These follow by integrating the squared envelope and its squared derivative. At time $t$ the **freely** propagated particle has mean $t$ and variance
$$
\sigma_t^2=Ar^2+Dt^2/(M^2r^2).
$$
We choose deadline $T=14$, one unit beyond both regions. Minimizing $I=\int_0^T\sigma_t^2dt$ gives $r^2=T\sqrt{D/(3A)}/M$ before the support constraint. Rounding the numerator to 52 gives the packet above.

## 2. What the records should say

Write $q_d=(d+d^\dagger)/\sqrt2$ and $p_d=(d-d^\dagger)/(i\sqrt2)$ for any oscillator $d$. At $T$ inspect $`\sqrt2\,q_{b_1}`$ and $`\sqrt2\,p_{b_2}`$ with the known free probe phase removed, meaning replace $b_j$ by $e^{2iT}b_j$ in the final observables. Call these two commuting records $R_1,R_2$.

For comparison only, replace the multiplication operator $W(Z)$ by $W(t)$ along the design path. In the interaction picture of $H_0$ the phases cancel. Each coupling rotates $(a,b_j)$ by angle $\int f_j(t)dt$, sending the probe to $\sin(\theta)a+\cos(\theta)b_j$. The angles are $\pi/4$ and $\pi/2$. The final probe annihilators, in terms of the inputs, are
$$
b_{1,\mathrm{out}}=(a+b_1)/\sqrt2,\qquad
b_{2,\mathrm{out}}=(a-b_1)/\sqrt2 .
$$
Thus the reference records are $q_a+q_{b_1}$ and $p_a-p_{b_1}$. The means reproduce those of the signal. Each added variance is $1/2$ and the added commutator cancels $[q_a,p_a]=i$. On a coherent signal both total variances are one. The second gate acts on the signal left by the first. These are joint estimates of the incoming quadratures. The prescription for inspecting the outputs and both gains stay fixed as $M$ varies.

## 3. A finite-resource guarantee

Here and below biases are absolute differences of means. For a signal supported on levels 0 through $n$, define

```math
\begin{split}
L_1&=\lambda\sqrt{1+(\pi/4)^2},\qquad
L_2=\lambda\sqrt{(1+\pi^2/8)^2+(\pi/2)^2},\\
d&=L_1\sqrt{TI},\qquad h=L_2 I/2,\qquad
\epsilon_n=\min\{1,nh+n^2d^2\}.
\end{split}
```

For $M\ge52$, $d\simeq20.13405/\sqrt M$ and $h\simeq62.26605/M$. The following bounds are uniform over the indicated input space, including entanglement with a passive reference.

| Error relative to the ideal measurement | Upper bound |
|---|---:|
| Total variation of the joint distribution | $\epsilon_n$ |
| Either record mean | $`4\sqrt n\,\epsilon_n`$ |
| Any raw second moment, including the cross moment | $(8n+4)\epsilon_n$ |
| Shortfall in transferred count $\langle N-J\rangle_T$ | $n\min(1,n^2 d^2)$ |
| Probability $p$ of finding the particle at $Z\le13$ at the deadline | $`\min\{1,(\sigma_T+nd)^2\}`$ |
| Error in kinetic energy spent relative to $\langle N\rangle$ | $n\min(1,n^2d^2)+\lambda n p$ |

For example, with $M=10^6$ and $n=2$ the bias is at most **0.00988**, every raw second moment error at most **0.03493**, and the work error at most **0.00479**. These are deliberately conservative guarantees. [The output](../../collection/Autonomous-Reader/autonomous.txt) includes smaller and larger clocks.

### Why a first-order vector error gives a second-order record error

Let $U_s(t)$ be the reference oscillator evolution generated by $H_0+W(t)$. Remove $U_s(t)$ and the free clock evolution from the actual evolution and call the resulting unitary $Y(t)$. It starts at identity and has generator
$$
E(t)=U_s(t)^\dagger\big[W(Z+tP/M)-W(t)\big]U_s(t).
$$
Let $F$ insert the initial clock packet. Throughout the proof take operator norms on $N\le n$. The position derivatives of the one-particle coupling have bounds $L_1,L_2$ by differentiating $f_j e^{-iz}$. At the edges the first derivative is continuous and Lipschitz, which suffices for Taylor's inequality. The spectral distribution of $Z+tP/M$ in $\phi$ has mean $t$. Consequently

```math
\|E(t)F\|\le nL_1\sigma_t,\qquad
\|F^\dagger E(t)F\|\le nL_2\sigma_t^2/2 .
```

The second estimate uses cancellation of the linear Taylor term. No substitution of the free trajectory for the actual trajectory occurs in these inequalities.

Put $D_t=(Y(t)-1)F$. Integration with the exact unitary propagator from $s$ to $t$ acting on $E(s)F$ gives $`\|D_t\|\le nL_1\int_0^t\sigma_s\,ds`$. In particular $`\|D_T\|\le nd`$. Integrating the equation again in the form $i\dot D_t=E(t)(F+D_t)$ gives

```math
\|F^\dagger D_T\|
\le nh+\int_0^T nL_1\sigma_t\|D_t\|dt
\le nh+\tfrac12 n^2d^2 .
```

For any bounded oscillator observable $O$ in this picture expand $(F+D_T)^\dagger O(F+D_T)-F^\dagger O F$. In the two cross terms $O$ passes through the clock insertion. The norm is bounded by $`(2\|F^\dagger D_T\|+\|D_T\|^2)\|O\|`$, hence by $`2\epsilon_n\|O\|`$ using also the trivial bound. This proves the trace distance and total variation estimates. It retains the full disturbance of the particle.

Compressing each quadrature record to these sectors gives norm at most $2\sqrt n$. The squared norm of its action **before** compression is at most $4n+2$ by the triangle and Cauchy inequalities on annihilation and creation. The same form bound holds for the mixed product. This keeps the contribution from raising the highest level. The reference state has no signal quanta left, so $N-J$ annihilates it. Only the squared error contributes to the count shortfall.

For the reference particle the probability at $Z\le13$ is at most $\sigma_T^2$ by the unit margin. The vector norm estimate adds at most $nd$ to the square root of that probability. The interaction is supported there and has norm at most $\lambda n$. **The exact endpoint balance** is
$$
K_0-\langle K\rangle_T=\langle J\rangle_T+\langle W(Z)\rangle_T .
$$
This follows from conservation of $H$ and $N$. It counts the remaining interaction even on a run where the particle has failed to clear a gate. No success selection is used.

## 4. A matching obstruction from recoil

Test $R_1$ on $(|0\rangle+|1\rangle)/\sqrt2$ and $R_2$ on $(|0\rangle+i|1\rangle)/\sqrt2$. Both desired means are $1/\sqrt2$. Call the two desired means minus the actual ones $\delta_1,\delta_2$. Define
$$
V_K=\frac{D}{r^2}+\frac{\pi^4}{18M^2r^4},\qquad
C_M=\sqrt{V_K+1/4}+\sqrt{V_K+1/4+\lambda^2/2}.
$$
Then

```math
\boxed{\max(\delta_1,\delta_2)\ge \frac{1}{2\sqrt2\,C_M^2}.}
```

For our packet $V_K$ is the initial variance of kinetic energy. The centred momentum has fourth moment $\pi^4/(3r^4)$ from the squared second derivative of the envelope. Odd centred moments vanish.

To see the bound, let $v$ be the actual final state on a one-quantum signal input. The vacuum input propagates with just the free particle, $\phi_T=e^{-iKT}\phi$. For the desired one-quantum output take
$$
w=e^{-2iT}\phi_T\otimes
\frac{b_1^\dagger+b_2^\dagger}{\sqrt2}|0,0,0\rangle .
$$
Taking the cross terms with the vacuum output gives
$`\delta_1+\delta_2=\sqrt2(1-\mathrm{Re}\,\langle w,v\rangle)=\|w-v\|^2/\sqrt2`$.
Yet the two vectors differ in mean total energy by one. The actual mean is $K_0+1$. The desired mean is $K_0+2$ because $W$ sends its probe component into the orthogonal signal component. Subtract $K_0+3/2$ from $H$ and call the result $H'$. Conservation and initial separation give $`\|H'v\|^2=V_K+1/4`$. At most one gate acts on $w$ at any position, so $`\|H'w\|^2\le V_K+1/4+\lambda^2/2`$. Consequently

```math
1\le\|w-v\|(\|H'v\|+\|H'w\|)\le C_M\|w-v\|.
```

This proves the claim. The limiting coefficient of $1/M$ on the right of the boxed inequality is $52/(8\sqrt2 D)\simeq1.39708$. Together with section 3 it fixes the **power** of $M$ for the worst bias with these gains and packets. The constants differ. Changing the gain, the probe frequencies, the packet's energy spread or the observable changes this test.

### A small signal whose sign depends on the quantum clock

On the first test state, the ideal **second** mean is zero. It offers another diagnostic. For $M\ge52$, remove the incident carrier and rescale the initial clock variables to $\xi=\sqrt M Z$ and $\pi_\xi=(P-M)/\sqrt M$. Then $Z+tP/M=t+X_t/\sqrt M$ with $X_t=\xi+t\pi_\xi$ in the free picture. The scaled envelope is fixed. In that state
$$
G(t,s)=\langle X_t X_s\rangle=52A+tsD/52+i(s-t)/2 .
$$
The imaginary part is half the canonical commutator. Restrict to one excitation, order the basis as signal and two probes, and put
$$
B_t=U_s(t)^\dagger W'(t)U_s(t),\qquad
C_t=U_s(t)^\dagger W''(t)U_s(t).
$$
The projected propagator has expansion $F^\dagger Y(T)F=1+L/M+o(1/M)$ with

```math
L=-\frac{i}{2}\int_0^T G(t,t)C_t\,dt
-\int_0^Tdt\int_0^t ds\,G(t,s)B_t B_s .
```

Indeed, the exact difference from identity is the integral of $-iF^\dagger E(t)F$ minus the ordered double integral of $F^\dagger E(t)Y(t,s)E(s)F$, using the exact interaction propagator between $s$ and $t$. In the first term apply scalar Taylor expansion under the clock spectral integral. Gate edges have zero time measure. In the second, $\sqrt M E(t)F$ converges on each input vector to the insertion of $X_t\phi$ with oscillator matrix $B_t$, in scaled coordinates. The free comparison estimate gives $Y(t,s)\to1$ strongly, first on smooth clock states of finite position and momentum variance, then by density. The derivative bounds of section 3 and finite $G(t,t)$ dominate both integrals.

Let $R=e^{iH_0 T}U_s(T)$ on this sector. The real parts of $`-(RL)_{b_j,a}`$ are the limits of $M\delta_j$. The imaginary part of $`(RL)_{b_2,a}`$ is the limit of $M\langle R_2\rangle$ on the first test state. Integrating the displayed formula separately on the two regions gives
$$
M(\delta_1,\delta_2)\longrightarrow (1.66338,\ 3.56777),\qquad
M\langle R_2\rangle_{\rm first}\longrightarrow -0.11564 .
$$
If one replaces the particle by a prescribed random straight trajectory with the same first and symmetrized second moments, $G$ loses its imaginary part. This gives **$+0.12971$** for the last coefficient. The full propagation at $M=16{,}384$ gives $-0.11598$. This sign test distinguishes two specified models. A classical controller that responds to the signal would require a separate calculation.

## 5. Which guarantees survive high occupations?

### A uniform first-moment result

Let $\langle N\rangle\le E$ with unrestricted input support. With $p_k$ the incoming number probabilities, $\sum_k p_k\min(4,k^2d^2)\le2d E$. This bounds the squared vector error by orthogonality of the sectors. Hence the total variation is at most $\sqrt{2dE}$. One can also control the unbounded means. Each record connects only adjacent sectors with lowering block norm $\sqrt k$. The difference of the actual and reference mean contributions from $k$ to $k-1$ and back has magnitude at most

```math
4\sqrt k\,\epsilon_k\sqrt{p_k p_{k-1}} .
```

Indeed use the projected error estimate on the lowering block alone, then add its adjoint. Since $\epsilon_k\le k^{1/2}(h+d^2)^{1/4}$ for $k\ge1$, summation gives
$$
|\text{bias}|\le 4(h+d^2)^{1/4}\sqrt{E(E+1)} .
$$
This rate need not be sharp. It uses only the mean incoming energy, so applies even when the signal has long number tails.

### A failure at the second moment

Write $e=\langle N\rangle>0$, $z=\langle J\rangle_T/e$, and $k=K_0/e$. For any input, Cauchy–Schwarz on the two local couplings gives $|\langle W\rangle|\le2\lambda\sqrt{\langle N-J\rangle\langle J\rangle}$. Use $\sum_j f_j^2\le\lambda^2$ pointwise. Energy conservation and $K\ge0$ force $z\le k+2\lambda\sqrt{z(1-z)}$. For $0\le k<1$ this implies
$$
z\le F(k)=
\frac{k+2\lambda^2+2\lambda\sqrt{k(1-k)+\lambda^2}}{1+4\lambda^2}.
$$
For $k\ge1$ take $F(k)=1$. The ceiling approaches $F(0)\simeq0.38151$ as the input becomes large at fixed clock energy. This allows for either gate to remain active.

Fix $E>0$ and feed the vacuum except with probability $E/m$ when the input is the number state $m>E$. Each run has the same incoming clock. The mean count is $E$, but the mean transferred count is at most $EF(K_0/m)$. The sum of the record second moments is $2+2\langle J\rangle$ for these number-diagonal inputs, since terms changing the number by two average to zero. Its shortfall from the reference value can therefore approach at least $2E[1-F(0)]$ at every finite $M$. Uniform second-moment accuracy over this family is impossible.

There is also a coherent-state failure. On a real coherent amplitude $\alpha$ the ideal first mean is $`\sqrt2\,\alpha`$. Exact gain would require $\langle J\rangle\ge\alpha^2/2$, already excluded when $\alpha^2>K_0/(1/2-\lambda)$. Exact gain on **any open amplitude interval** would extend to all real amplitudes. Indeed the coherent number expansion for this first mean contains only adjacent products $e^{-\alpha^2}\alpha^{2k-1}/\sqrt{k!(k-1)!}$ with coefficients bounded by $2\sqrt k$, an entire series. This is a direct number-conserving counterpart of the [earlier calibration argument](../Physical-Reader/Calibration.md).

## 6. Propagate the particle and the three oscillators

[The program](../../collection/Autonomous-Reader/autonomous.py) uses the exact invariant sectors through two quanta. Its input signal is $(|0\rangle+e^{i\pi/4}|1\rangle+i|2\rangle)/\sqrt3$. The ideal means are both $0.80473785$, the raw second moments are $2,2,0.47140452$ in order $11,22,12$, and ideal conversion spends one energy unit on average.

Remove the carrier, move to $\xi=\sqrt M(Z-t)$ and rotate out $H_0$. The kinetic generator becomes $-\partial_\xi^2/2$. The coupling multiplying $i b_j^\dagger a$ becomes $f_j(t+\xi/\sqrt M)e^{-i\xi/\sqrt M}$. The time dependence here arises from changing coordinates in the stated static Hamiltonian. A symmetric split step uses Fourier kinetic propagation and the exact local rotation at each step midpoint, including its symmetric square for two quanta. The code extracts the two one-quantum calibration tests from the independent sector amplitudes. It computes kinetic energy from the outgoing particle spectrum separately from the number transferred.

| $M$ | First mean | Second mean | Transferred count | Kinetic energy spent | Larger calibration deficit from §4 | Proven floor |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 0.30384 | −0.09643 | 0.33681 | 0.27751 | 0.76062 | 0.01792 |
| 64 | 0.77331 | 0.75978 | 0.99666 | 0.99664 | 0.05299 | 0.02037 |
| 1,024 | 0.80273 | 0.80203 | 0.99985 | 0.99985 | 0.00347 | 0.00136 |
| 16,384 | 0.80461 | 0.80457 | 0.99999 | 0.99999 | 0.000218 | 0.000085 |

At mass two the second mean even changes sign. About 58% of the particle probability lies at or before the last gate edge. The remaining interaction contributes about $-0.0593$ to the energy balance. In the heaviest case almost a full quantum has changed hands. Comparing 560 steps and 1,024 grid points on $[-128,128)$ with 1,120 steps and 2,048 points on $[-192,192)$ changes the listed three-level moments and energies by at most $0.00015$ for mass two and $3\times10^{-7}$ for the larger masses. The [log](../../collection/Autonomous-Reader/autonomous.txt) gives the residuals and boundary probability. This is a periodic grid convergence check. The bounds in sections 3–5 concern the line and use no numerical approximation.

The construction leaves the gate geometry, incident preparation and final inspection outside its resource count. The nonrelativistic particle has no strict causal cone. Nothing here implements the spatial averaging of [the massive-field receiver](../Physical-Reader/Receiver.md), solves a gravitational constraint, or pays for permanent memory. The result isolates the quantum transfer, its energy source and a measurable price for imperfect timing in a closed dynamical model during the transfer.
