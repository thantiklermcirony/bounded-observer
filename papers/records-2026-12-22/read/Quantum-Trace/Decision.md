[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Trace/Decision.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Three bits written by the same quantum clock

[Guide](README.md) · [Fields and error estimate](Joint.md) · [Spatial resolution](Cutoff.md) · [Scalar checks](../../collection/Quantum-Trace/joint.py) · [Lean algebra](../../collection/Quantum-Trace/Trace.lean)

**Conditional result.** Give the two instruments of [Price](../Autonomous-Reader/Price.md) identical resources and an unknown signed plateau $0.0009\le |x|\le0.001$. In the finite-mode model below, a single time-independent Hamiltonian operates the probes and writes three bits. Two bits report the signs from the two probe windows. The third identifies which of the two designs ran. The probability of getting all three right at any one inspection time in $[3,4]$ is above **99.99%**. At time 3 both analogue readings can also be inspected together to 0.02% of $|x|$ with the same joint probability guarantee. This is a conservative mathematical bound with very large assumed resources. It is neither a measured frequency nor a probability that a theory of nature is true.

## 1. A register inside the dynamics

Use [the seven-field Hamiltonian](Joint.md), $`N=30\,000\,000`$ and $L=10^{33}$. Denote the physical generator by $H_f=L^2 H$. The observables below use normalized fields. Take the smooth outer weight $w=S((4.25-|y|)/0.15)$ and the central bump $h$ of [Cutoff](Cutoff.md). Define fixed operators
$$
 C=\int hT,\qquad M_i=-216\pi\int h\chi_i,\qquad Q=\int w(\Pi_T-1).
$$
$C$ reads the central time. $Q$ subtracts the prepared mean. There is no measurement of the incoming momentum. The three operators $M_1,M_2,Q$ commute strongly. **$C$ and $Q$ need not commute.**

Let $r_b(z)$ be zero below $-b$, one above $b$, and linear in between. Use the same three bounded effects in both designs,
$$
 S_i=r_{0.0008}(M_i)\quad(i=1,2),\qquad
 S_3=r_{10^{-12}}(-Q-0.00465 M_1^2).
$$
No division by a noisy reading occurs. Prepare three degenerate memory qubits in $|000\rangle$. Put $B_j=(I-X_j)/2$ with $X_j$ the bit flip, and $G=\sum S_j\otimes B_j$. Thus $0\le G\le3I$. Write $\delta=10^{-5}$, $a=3-2\delta$, and

```math
 f(c)=\sqrt{2/\delta}\sin(\pi(c-a)/\delta)\,\mathbf 1_{[a,a+\delta]}(c).
```

The complete Hamiltonian is
$$
 \boxed{H_{\rm tot}=H_f+\pi f(C) G f(C).} \tag{1}
$$
The additional term is positive with norm at most $6\pi/\delta$. It is a bounded perturbation, with no explicitly timed pulse. The order in (1) is essential. A sharply varying function of momentum between the two clock factors could move the clock. We will bound that effect on the full evolving state.

The apparatus assumes access to a **collective coupling** over the ball. This is a strong input. A field theory with strictly local transport would have to implement it with propagation delays. The Fourier cutoff already sacrifices strict causal support. The bits have a specified ready state and zero bare Hamiltonian. The energy bound in [Joint](Joint.md) plus $6\pi/\delta$ covers their coupling. Preparation procedures, thermal protection, copying and erasure are outside this model.

## 2. Field accuracy before adding the register

Use the dynamics of $H_f$ as a comparison and write its state as $\Phi_t$. All rms errors below are square roots of second moments about the indicated deterministic values. They include any bias.

By [Joint, equation (2)](Joint.md), the combined energy norm of the deviation from the classical Galerkin trajectory is at most $10^{-15}$ to time 3. It stays below $6\times10^{-15}$ to time 4. To verify the extension, repeat [Cutoff, sections 2–3](Cutoff.md). After the windows there is no forcing other than free probe mass. The differentiated energy bound $K=0.022$ is unchanged. The component bound for the signal in units of $|x|$ is now $1+4(1.03)(0.106)$, and for either probe it is $1.03(10.8)(0.153)$ since $\sinh(4m)/m<10.8$. The combined norm is below $0.00281$ in absolute units. The projected error coefficient $1200$ can be replaced by $3300$ since $60(e^4-1)<3300$. The tube still closes below 0.003. The label velocity error in spatial $L^2$ remains below 0.001. Thus the growth rate 3.7 still works, with rms multiplier $e^{7.4}<1700$. For the central clock the deterministic cutoff error through time 4 is at most $14(3360)K/N^2<2\times10^{-12}$. The physical approximation is to a flat periodic volume throughout.

Through time 3, the rms errors in $M_i,Q$ about their Galerkin centres are at most $4\times10^{-12}$ and $1.8\times10^{-14}$ respectively. Use $`\|h\|_2<14,\ \|w\|_2<18`$ and the divisor $2.6$ for positions. Through time 4 the central time rms error about its Galerkin centre is below $4\times10^{-14}$. Its continuum centre differs from $t$ by at most $6\times10^{-6}$ and equals $t$ exactly for $t\ge2.9$ by the massless cone estimate.

For $a\le t\le a+\delta$ the continuum $Q$ already equals its final value. There are no sources left and the disturbance is still inside the constant weight. The continuum $M_i$ move by at most $6\times10^{-8}$ from their values at 3. Indeed all probe sources are strictly timelike from the readout over this interval. In the tail formula of [Bound, section 2](../Autonomous-Reader/Bound.md) the time derivative of the gain-weighted kernel is bounded by 4. Its source has magnitude at most $0.14(1.09)10^{-3}$ on a support of volume at most $(4\pi/3)(1.01)^3(1.03)$ in spacetime. This gives $|\dot M_i|<0.003$. The deterministic cutoff errors are uniformly at most $10^{-8}$ and $10^{-12}$ by the same estimates as at time 3.

## 3. A comparison with the desired bits

Write $s_1=s_2=\mathbf1_{x>0}$ and $s_3=\mathbf1_{m=1/2}$. These values occur only in the proof. At any fixed time in the write window, consider deviations from the Galerkin centres at most $5\times10^{-8}$ in either probe and $1.6\times10^{-11}$ in charge. The spectral theorem permits ordinary probability estimates for these three observables on $\Phi_t$. On this event,
$$
 |M_i/x-1|\le0.000096+\frac{(6+1+5)10^{-8}}{0.0009}<0.0003,
 \qquad |Q-\Delta Q_{\rm continuum}(3)|\le1.7\times10^{-11}.
$$
Both sign effects are on the correct flat parts of the ramps. The continuum charge loss divided by $x^2$ exceeds $0.00468$ for the light design and is below $0.00462$ for the heavy one by [Price, section 4](../Autonomous-Reader/Price.md). Each of
$$
 0.00468-0.00465(1.0003)^2,\qquad
 0.00465(0.9997)^2-0.00462
$$
multiplied by $(0.0009)^2$ exceeds $1.8\times10^{-11}$. This leaves the full $10^{-12}$ ramp margin. Hence $S_3=s_3$ on the event. This argument applies also at time 3.

For each sign effect the norm $`\|(S_i-s_i)\Phi_t\|`$ is at most $4\times10^{-12}/(5\times10^{-8})=0.00008$. For $S_3$ use only the first probe and the charge. The triangle bound for the bad-event amplitude is $0.00008+1.8\times10^{-14}/(1.6\times10^{-11})=0.001205$. Thus with $G_s=\sum s_j B_j$ and any unit register vector $\zeta$,

```math
 \|(G-G_s)\Phi_t\otimes\zeta\|\le0.001365. \tag{2}
```

Here and below the operators act on the whole product vector.

## 4. How the register disturbs the clock

Compare the true dynamics to the product state evolved by $H_f+\pi f(t)^2 G_s$. The latter is a calculation aid only. Since $\int f(t)^2dt=1$ and $e^{-i\pi B_j}=X_j$, it finishes in the desired basis state. The norm distance of the two evolved states at any time through 4 is at most the time integral of the generator difference on the comparison state, by variation of constants and unitarity. For the gate part use the exact expansion
$$
 f(C)G f(C)-f(t)^2G_s
 = f(C)G[f(C)-f(t)] + f(t)G_s[f(C)-f(t)] + f(t)f(C)(G-G_s).
$$
Only $G_s$, which acts on the register alone, has been commuted through $f(C)$. Both of the first two terms put the clock difference directly on the comparison vector. In the last term $G-G_s$ acts first. By (2) this term contributes at most

```math
 \pi(0.001365)\|f\|_\infty\int |f(t)|\,dt
 =4(0.001365),
```

including the factor in (1). Here $`\|f\|_\infty=\sqrt{2/\delta}`$ and the integral of the half sine is $2\sqrt{2\delta}/\pi$.

In the near interval $[a-\delta,a+2\delta]$ the clock's rms distance from $t$ is at most $2.1\times10^{-12}$. The global Lipschitz constant of $f$ is at most $`\sqrt{2/\delta}\,\pi/\delta`$. The first two terms together, integrated with the factor $\pi$, contribute at most
$$
 36\pi^2(2.1\times10^{-12})/\delta .
$$
Outside this interval $f(t)=0$. Write $d(t)$ for the distance to the window. The Galerkin clock mean is at least $d(t)/2$ away from the window, using the exact continuum centre after 2.9 and the earlier $6\times10^{-6}$ bound before then. The probability amplitude in the support of $f(C)$ is therefore at most $2(4\times10^{-14})/d(t)$. Since the integral of $1/d(t)$ here is below $2\log(4/\delta)<26$, the outer contribution is at most
$$
 (12\pi/\delta)(4\times10^{-14})(26).
$$
The sum of all three bounds is **below 0.00555 in state norm** uniformly through time 4. This includes feedback on the clock. An initially tiny chance of writing early has been counted.

At any one time in $[3,4]$ the ideal joint state is entirely in the correct register subspace. Thus the chance of a wrong bit in the real register is below $0.00555^2$. At time 3 additionally ask for both analogue values within $0.0002|x|$ of the input. In the comparison state, deviations of $5\times10^{-8}$ from their centres suffice, since $0.000096+(1+5)10^{-8}/0.0009<0.0002$. Even demanding that the three field effects also lie on their correct flat parts adds at most $0.001365$ to the bad-event amplitude. These field tests commute with terminal register inspection. The joint failure bound is
$$
 (0.00555+0.001365)^2<0.000048<0.0001 .
$$
This is a single inspection guarantee. It does not assert that repeated interventions leave a whole history intact.

## 5. What is still assumed

Equation (1) uses a calibrated clock mean, known switch shapes and initial amplitude range, a chosen tensor factorization and an engineered nonlinear comparison of spatial averages. It is not a local relativistic implementation of a comparator. No exact noiseless time operator, initial eigenstate of momentum or measured incoming charge is used. The three bits answer a fixed discrimination question. They do not identify a particle spectrum, nor do they store both analogue amplitudes for later use. [A separate linear meter](Meter.md) studies the stronger task of copying a continuous charge value while preserving its momentum. Its disturbance lower bound does not apply automatically to the bounded decision gate.

Prior work on [timing a quantum measurement](https://arxiv.org/abs/1505.03707) and [autonomous finite clocks](https://arxiv.org/abs/1607.04591) addresses related control questions. Here the time used to enable the decision and the momentum entering that decision belong to the same interacting field. Our bounds allow leakage outside the nominal window. We make no priority claim.
