# A positive clock for an unknown Hamiltonian

**Daniel John Murray · The Bounded Observer · R208 · 26 December 2026**

[Guide](README.md) · [Fixed probes](Static.md) · [Preparation and detection](Exchange.md) · [Calculation](clock.py) · [Results](clock.txt)

Can the apparatus operate on schedule, then leave the observer time to read an answer, while the unknown system keeps evolving? Here a static Hamiltonian uses independent moving excitations. The drift may be unbounded. The coupling at each crossing is independent of it.

## 1 · What is programmed

Let $H\ge0$ be the drift including stationary instruments. On a specified input $\xi$ of norm one, a trial calls for finitely many supported unitary gates $U_j$ at times $`0<t_1<\cdots<t_n`$. Use the interaction picture $\alpha_t(U)=e^{itH}Ue^{-itH}$. Write $\xi_0=\xi$ and $\xi_j=\alpha_{t_j}(U_j)\xi_{j-1}$. The initial state, available gates and schedule are given. No external hand operates during the trial.

For each gate use the one-excitation space $\ell^2(\mathbb Z)$ of a line with free dimensionless Hamiltonian

```math
 (h\psi)_l=\psi_l-\tfrac12(\psi_{l-1}+\psi_{l+1}).
```

Replace the hop from $-1$ to $0$ by $-U_j/2$ and the reverse by $`-U_j^*/2`$. With $D_j(U)$ acting by identity on negative sites and by $U$ on nonnegative ones, the result is

```math
 h_j(U)=D_j(U)h_jD_j(U)^*,\qquad
 H_K=H+K\sum_{j=1}^n h_j(U_j).
```

Only one link per clock is changed. Each term $h_j(U_j)$ is positive and bounded by two. Thus $H_K$ is positive self-adjoint on the free domain by bounded perturbation, even for noncommuting gates. Total energy is conserved. A term acts on two neighboring clock sites and the support of the gate. This is local in a graph of bounded gates and contacts, assuming that interaction available. A clock may be an internal coordinate of a device. No Lorentz-invariant field for this line is assumed or constructed.

The construction uses the Hamiltonian computer and quantum walk idea. See [Childs](https://arxiv.org/abs/0806.1972) and [Childs, Gosset and Webb](https://arxiv.org/abs/1205.3782). For finite autonomous clocks and back-reaction see [Woods, Silva and Oppenheim](https://arxiv.org/abs/1607.04591). Our use concerns a drifting target, a uniform late read window and contacts that need not commute.

## 2 · A crossing with a summable tail

Fix a unit packet $\phi$ with smooth Fourier amplitude supported on a compact subinterval of $(0,\pi)$ with $`\sin p\ge v_*>0`$. Its free motion $\phi_s=e^{-ish}\phi$ has phase $lp-s(1-\cos p)$. Put

$$
 b(s)=\big(|\phi_s(-1)|^2+|\phi_s(0)|^2\big)^{1/2}.
$$

Let $w(s)$ be the norm on the wrong half of the line, the nonnegative half for $s<0$ and the negative half for $s>0$. Both $b$ and $w$ decrease faster than every inverse power for large $|s|$. In the wrong half the phase derivative $l-s\sin p$ has magnitude at least a constant times $|l|+|s|$. Integrate by parts repeatedly on the compact support, then sum the squared bounds over the half-line. A fixed number of extra sites is harmless. Thus $`\int(1+|s|)b(s)\,ds`$ is finite.

Initialize line $j$ in $\phi_{-Kt_j}$. These independent packets encode the times. Let $\Phi(t)=\bigotimes_j\phi_{K(t-t_j)}$. If the lattice spacing is $a=1/K$ the maximum free group speed is one. [Rail.lean](Rail.lean) checks the dispersion and an optional momentum encoding $p=\pi/2+\arcsin(a u)$ giving energy $K+u$ for $|a u|\le1/2$. Here only a fixed positive-velocity band is needed.

## 3 · Uniform approximation after the last operation

Let $0<\delta$ be less than the first gate time and less than half every successive separation. For fixed $\xi$ and a fixed schedule,

```math
 \sup_{t\ge t_n+\delta}
 \left\|e^{-itH_K}(\Phi(0)\otimes\xi)
       -\Phi(t)\otimes e^{-itH}\xi_n\right\|\longrightarrow0
 \quad (K\longrightarrow\infty).
```

This holds even if $U_j$ does not preserve the domain of $H$. Work in the interaction picture with respect to $H$ alone. The exact generator there is the bounded strongly continuous sum $K\sum_l h_l(\alpha_t(U_l))$. Divide time at the midpoints of successive gate times, with first endpoint zero and last endpoint the requested read time. On cell $j$ compare to

$$
 D_j(V_j)(\Phi(t)\otimes\xi_{j-1}),\qquad V_j=\alpha_{t_j}(U_j).
$$

This vector solves exactly the equation with the $`j`$th gate frozen at $V_j$ and all other lines free. At the start of that cell it differs from $\Phi(t)\otimes\xi_{j-1}$ by at most $2w(K(t-t_j))$, and at the end from $\Phi(t)\otimes\xi_j$ by the same bound. The previous and next comparison vectors need agree only up to these end errors. This avoids imposing simultaneous diagonalization of overlapping gate actions.

The generator mismatch for each other line $l$ is bounded on the comparison vector by $K b(K(t-t_l))$. Indeed the hop difference from identity has norm at most two and acts only on that line's two endpoint amplitudes. On line $j$ the mismatch is exactly

```math
 \frac K2 b(K(t-t_j))
 \|(\alpha_t(U_j)-V_j)\xi_{j-1}\|.
```

For the reverse hop use $`(\alpha_t(U_j)^*-V_j^*)V_j\xi_{j-1}`$, with the same norm by unitarity. Integrate the norm mismatch using variation of constants. Summing over cells and accounting for the end errors bounds the total error by

```math
 4n\sup_{|s|\ge K\delta}w(s)
 + n\int_{|s|\ge K\delta}b(s)\,ds
 +\frac12\sum_j\int_{\mathbb R} b(s)
  \|(\alpha_{t_j+s/K}(U_j)-V_j)\xi_{j-1}\|\,ds .
```

For each inactive line the other cells are disjoint and outside its own crossing interval. Strong continuity and domination by $2b(s)$ give the claimed limit. The bound does not grow with the final read time. For gates with $`\|\alpha_t(U_j)-\alpha_{t'}(U_j)\|\le L_j|t-t'|`$, replace the last term by

```math
 \frac{\sum_j L_j}{2K}\int_{\mathbb R}|s| b(s)\,ds .
```

A bounded commutator gives this condition when the gate preserves the domain and the commutator extends boundedly. This estimate holds on every input, including one entangled with a spectator. A common schedule and sufficiently large $K$ work for any specified finite set of drifts. Under the Lipschitz version only a common bound is needed. Without such a bound there is no uniform guarantee over all Hamiltonians. [Gate.lean](Gate.lean) checks the edge, gauge, commutator and sequential error algebra. The propagation estimates are on paper.

## 4 · Freezing an answer without stopping the target

In [Static](Static.md) let the drift now be the coupled target and probes. Add one degenerate blank pointer per selected probe. A controlled operation conditional on a probe effect $E$ can be the following unitary on a fresh two-level pointer,

```math
 V(E)=
 \begin{pmatrix}
 \sqrt{I-E}&-\sqrt E\\
 \sqrt E&\sqrt{I-E}
 \end{pmatrix}.
```

Functions of $E$ commute and the squared blocks sum to identity. On initial pointer zero, the probability of one is the expectation of $E$. For the fixed binary question use $E=(I+Y)/2$. These gates use no target matrix elements. Their product at the common time produces the full distribution of the probe signs in separate memories. Subsequent free drift acts trivially on the memories, including when they are entangled with the system. This stores probabilities of a specified measurement, without copying an arbitrary quantum state.

Stagger these disjoint gates in a small neighborhood of $T>0$ to use §3. Only slot $j$'s perturbation fails to commute with its gate. Thus $L_j\le 2(3g_j+\omega_j)$ regardless of target energy or unknown matrix elements. Displacement by at most $\eta$ changes the ideal joint output in norm by at most $\eta\sum L_j$ by telescoping. Alternatively simultaneous gates on disjoint slots commute at the nominal time. Their frozen dressings factor, so the same-cell proof applies, bounding each gate difference in operator norm.

Take small stagger first and then large clock scale. The pointer probabilities thereafter differ uniformly from the scheduled probabilities by at most the joint state error. For any two worlds with a positive record difference, a common **finite** scale and schedule maintain a positive difference at every sufficiently late time on the infinite lines. This addresses the known-time variant without an externally thrown final switch. Preparing the clocks and reading the stored bits remain inputs.

## 5 · Finite lines and the costs of the comparison

Truncate each initial packet outside a finite set and renormalize, with total norm error as small as desired. The change stays that small under unitary evolution. Place walls at graph distance at least $D$ from this support on each line. Use the compression of the line Hamiltonian with its endpoint diagonal retained. Removing links outside the box leaves a positive compression. In the interaction picture of $H$ the Dyson series of the joint lines has terms bounded by $(2n K t)^j/j!$. Before $D$ hops a path cannot see the wall. Comparing the two series up to read time $T_{\max}$ gives additional norm error at most

$$
 2\sum_{j\ge D}(2n K T_{\max})^j/j!.
$$

Thus every fixed finite read window is available with finite lines. This is a conservative bound. The infinite future is different because a reflected packet can cross a gate backwards. [Triangle](Triangle.md) exhibits a return signal.

The clock contribution to the initial mean energy is at most $2nK$. Its dimension, bandwidth and preparation accuracy may grow. Near agreement of states does not imply closeness of energy expectations for a sequence of growing generators. The estimate does not rule out recoil or energy exchange. Directional packet preparation is essential. A head initially localized on a single site of an infinite free line spreads in both directions and cannot serve as the directed input of §2.

## 6 · Joining the pulse construction to the clock

[Exchange](Exchange.md) describes preparation and counting by a sequence of linear couplings. A finite approximation there has a finite list of spatial samples and bounded register actions. It can use the present clock construction if a single crossing can apply each required local unitary of the form $\exp(-ih C_x\otimes D)$ on the designated contact and register. The contact $C_x$ must be common in the sense of Exchange, with a matched physical interface. The controlled hop is an additional primitive. It does not follow from the mere abstract existence of $C_x$ in a local algebra.

To see the approximation, work at one fixed resource stage. In the interaction picture the bounded time-dependent coupling is a finite sum $V(t)=\sum_i V_i(t)$ with norm-continuous translates after smoothing, on a compact interval. On a step of length $h$ freezing it costs at most the integral of its modulus of continuity. Replacing the exponential of the sum by the ordered product of individual gates costs at most $`h^2(\sum_i\|V_i\|)^2`$ by the integral expansion with unitary remainder, comparing both to their common first-order expression. Summing the errors over steps tends to zero. Stagger operations within a step at an additional cost tending to zero by norm continuity of the individual translated generators and fixed finite list. Endpoints of piecewise schedules can be separate cuts.

In the distributed version of Exchange the copied label basis permits diagonal conditional operations at the local stations inside each pulse. Communication between pulses uses the stated causal time allowance. The clock argument presumes the local gates and an implementation of the communication links. It supplies no shortcut to communication across the packet. The same crossing construction can execute a finite local circuit of register transfers along supplied paths. If each transfer needs a strictly positive minimum time, the available gaps must cover it and sufficient parallel hardware must be supplied. A real signal-speed bound cannot be replaced by simply ordering a list of nonlocal gates.

For each fixed physical trial first choose finite pulse and spatial approximations, then prepare the clock schedules. Common accuracy holds for a finite list of candidate drifts by taking the stricter tolerances. Unknown pulse convergence constants can prevent advance certification at a particular scale. No infinite gate list or simultaneous large-time and large-bandwidth limit is required.

The result removes time-dependent switching in the model. Its auxiliary sites, prepared timing states, controlled couplings, and common one-particle calibration have been specified by the builder. It does not derive a self-assembling laboratory from a single relativistic field.
