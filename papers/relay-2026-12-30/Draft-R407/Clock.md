# A clock inside the evolution

**Daniel John Murray · Bounded Observer R407 · 30 December 2026 · Research draft for review**

[Hierarchy](Hierarchy.md) · [Direct Hamiltonian calculation](dilation.py) · [Results](dilation.txt) · [Sharp test](Contrast.md) · [Any finite dimension](Recurrence.md)

The classical models in the shorter tests can use different instruments. The **physical model** supplying the channels for all the tests is one fixed evolution with one fixed preparation at time zero. This distinction matters when the time of observation can be chosen anywhere in an interval.

## 1. A finite closed implementation on a whole interval

Take $n=k-1$, $c_n,d_n,\eta$ from [Hierarchy](Hierarchy.md), $d=(\eta-c_n)/2>0$. Adopt units $\hbar=1$. Choose $\delta=d/n$ and the instants $t_j=\pi-d+j\delta$ for $0\le j\le n$. A clock with $m=n+1$ levels has generator $G$ with eigenvalues
$$
 \omega_l=2\pi l/(m\delta),\qquad l=0,\ldots,m-1.
$$
Start it at $c(0)$ where
$$
 c(t)=m^{-1/2}\sum_l \exp[-i\omega_l(t-t_0)]|l\rangle.
$$
The vectors $c_j=c(t_j)$ are an orthonormal basis by the sum of roots of unity.

Use a further five-level register. Level zero is idle, the remaining four are active. Its free generator is $L=(|0\rangle\langle1|+|1\rangle\langle0|)/2$. It starts in level zero. In the active sector choose one unitary $V_j$ on qubit and register for each desired channel $B_j$, with $B_0=R$ the reset to zero and $B_{j+1}=E_j$ for $`0\le j<n`$. When the register enters as level one, applying $V_j$ and discarding it should give $B_j$. Indeed, a qubit channel has at most four Kraus operators in a minimal representation, by the rank of its four-by-four Choi matrix. With zero padding, $\psi\otimes|1\rangle\mapsto\sum_{b=1}^4 K_{jb}\psi\otimes|b\rangle$ is an isometry and extends by orthonormal completion. Extend each $V_j$ by the identity on the idle sector.

Let $V$ select $V_j$ according to the clock basis $c_j$. With tensor identities implicit the single, fixed Hamiltonian is
$$
 H=V(G+L)V^\dagger .
$$
Since $V^\dagger$ fixes the initial state, its evolution consists of free evolution followed by $V$. Tracing removes cross terms between different clock basis vectors and between idle and active levels. This gives, **at every time**,

```math
 {\cal E}_t=a(t)\mathrm{id}+(1-a(t))F_t,\qquad
 F_t=\sum_{j=0}^n |\langle c_j,c(t)\rangle|^2B_j,\qquad
 a(t)=\cos^2(t/2).
```

The formula includes time zero. The idle weight decreases throughout $[0,\pi]$, the clock selects $F_{t_j}=B_j$ exactly and $a(t_0)=\sin^2(d/2)\le d^2/4$. Thus the same autonomous motion has a classical simulation for every selection of at most $n$ observations anywhere on this interval and violates [Hierarchy, inequality (2)](Hierarchy.md) at the full tuple.

The environment dimension is $5(n+1)$. The spectral width is $1+2\pi n^2/[(n+1)d]$, of order $n^4$. Rescale $H$ by $\pi/T$ to fit any window $[0,T]$. These are construction costs. There is no bound here on interaction locality or manufacturing precision.

**A cheaper choice.** Write $b=(\eta-c_n)/(\eta+\alpha_n)$ using [Contrast, equation (6)](Contrast.md). Replacing $d$ in the clock schedule by $\sqrt{2b}$ gives $`a(t_0)\le b/2<b`$ and spectral width of order $n^{5/2}\sqrt{\log n}$. This version uses the sharper witness. In either version, order $k$ is a number of snapshots. The initial environment carries an engineered clock and is part of the cost.

## 2. Why a finite closed implementation eventually gives itself away

Let $s$ be the Bloch length of the first output on $I/2$ and $f$ the later channel's fidelity to the identity, defined as its normalized Choi overlap with a maximally entangled state. A classical explanation of this pair implies
$$
 f\le (1+\sqrt{1-s^2})/2. \tag{1}
$$
To prove this, refine the first instrument and write $K_i^\dagger K_i=p_i(I+r_i\sigma_{v_i})$ with unit $v_i$, $0\le r_i\le1$ and $\sum_i p_i=1$. Then $s\le\sum_i p_i r_i$ by the same singular values on either side. Write $L_{\ell i}$ for the Kraus operators of the conditional later channel. The branch contribution to $f$ satisfies
$$
 \frac14\sum_\ell|\mathrm{Tr}(L_{\ell i}K_i)|^2
 \le\frac{(\mathrm{Tr}|K_i|)^2}{4}
 =\frac{p_i}{2}(1+\sqrt{1-r_i^2}).
$$
Indeed in a singular vector expansion each singular value multiplies a vector of diagonal transition amplitudes indexed by $\ell$, of Euclidean norm at most one by trace preservation. Apply the triangle inequality, sum and use concavity and monotonicity to prove (1).

In any finite closed system with a time-independent Hamiltonian, the evolution comes arbitrarily close to the identity at arbitrarily late times. For any proposed delay $D>0$ sample at multiples of $D$. Divide the circle of each of the $q$ distinct energy phases into $M$ equal arcs. Among $M^q+1$ consecutive samples two fall into the same product box. At their difference $u\in[D,DM^q]$ the unitary differs from identity in operator norm by at most $2\pi/M$. This argument does not use rational independence. With a fixed independent environment, the late channel then has $f\ge1-(2\pi/M)^2$ by applying the norm bound to a purification with a Bell input and projecting off the initial Bell line.

If every pair is classical, take $D$ beyond any fixed first time, and $M$ arbitrarily large. Equation (1) forces $s=0$ at that first time. All snapshots must therefore be unital. Every unital qubit channel is a mixture of unitaries. Indeed, proper rotations reduce its real Bloch map to signed diagonal form using singular value decomposition. The four Bell eigenvalues of its normalized Choi matrix are the coefficients of the four Pauli conjugations in this form, nonnegative and summing to one. Undo the rotations by unitary conjugations. For any finite tuple, pre-sample one unitary $U_i$ per channel from its own mixture. Apply $U_1$ and then the successive products $U_{i+1}U_i^\dagger$ while retaining the labels. This is an ordered classical simulation of the whole tuple.

In particular, a genuine higher-order separation invisible to all pairs forever is impossible in this setting. In section 1 one need not wait for a remote approximate recurrence. At $2\pi$ the flag is idle and the visible channel exactly the identity. A pair consisting of $t_0$ and $2\pi$ already violates (1). See also [the extension beyond qubits](Recurrence.md).

## 3. A closed Hamiltonian for all positive times

Keep the finite clock, now with $\delta=1$, $t_0=8/d$, $t_j=t_0+j$. Replace the five-level register by $L^2([0,1],dx)$ and a four-level auxiliary starting at a fixed basis vector. The new generator $L$ multiplies a function by $x$, acting trivially on the auxiliary. The initial unit vector of the continuous part is $g(x)=\sqrt{2(1-x)}$. Let $P=|g\rangle\langle g|$. On $P$ let $V$ act trivially. On $I-P$ let the clock control the same four-dimensional Stinespring unitaries acting on the visible qubit and auxiliary, leaving the continuous coordinate alone. These actions on orthogonal subspaces form a unitary. The same conjugation gives a bounded positive Hamiltonian with absolutely continuous spectrum of width $1+2\pi n/(n+1)<1+2\pi$.

The idle weight is now, with $a(0)=1$,

```math
 a(t)=\left|\int_0^1 2(1-x)e^{-itx}dx\right|^2
 =\left|\frac{2(1-it-e^{-it})}{t^2}\right|^2
 =\frac{4}{t^4}\{t^2-2t\sin t+2(1-\cos t)\}.
```

Direct differentiation for $t>0$ gives
$$
 a'(t)=-\frac{16}{t^5}[t\cos(t/2)-2\sin(t/2)]^2\le0 .
$$
This is a **one-sided** linear spectral density. A symmetric triangle would give revivals. For $t\ge2$, $a(t)\le4(t+2)^2/t^4\le16/t^2$. Therefore $a(t_0)\le d^2/4$. All smaller tuples anywhere on the half-line are classically reproducible. The specified $n+1$ times still violate the witness. Bounded energy range is consistent with this separation. Infinitely many degrees of spectral resolution play a role.

For a finite approximation replace multiplication by $x$ with multiplication by bin midpoints on $M$ equal bins. The cyclic subspace generated by $g$ is spanned by the $M$ disjoint bin restrictions of $g$ and is preserved by the switch. The generator changes in operator norm by at most $1/(2M)$. Integrating the difference of the propagators gives a bound $T/(2M)$ on that subspace for $0\le t\le T$ when comparing the two evolutions in the original common space. Thus output trace distance (half the trace norm), even with a reference, changes by at most $T/(2M)$. This estimate controls observations on finite windows. Exact classical feasibility of all shorter tuples under perturbations does not follow from proximity alone.

## 4. A finite dissipative alternative

Retain the five-level switch, replace its free Hamiltonian by zero and use the free Lindblad jump $J=|1\rangle\langle0|$ at rate one. The free evolution of the initial switch is the diagonal mixture of zero and one with weights $e^{-t}$ and $1-e^{-t}$, since the master equation gives $\dot p_0=-p_0$ and $\dot p_1=p_0$. Conjugate both generator $G$ and jump $J$ by $V$. The Lindblad term $`J\rho J^\dagger-\{J^\dagger J,\rho\}/2`$ transforms covariantly, so the same output formula holds with $a(t)=e^{-t}$. Use $\delta=1$ and $t_0=\log(4/d^2)$. This realizes the all-time example with finite dynamical state space and a time-independent **open** evolution. Its Markovian reservoir is an additional physical assumption.

## 5. What is paid for

The same hierarchy is available at arbitrary fixed observation duration with a finite room, at fixed bandwidth on the whole half-line with continuous spectrum, or in finite state dimension with dissipation. Each device was designed for its chosen order. Section 2 rules out removing both the effective reservoir and the time horizon in a finite closed room. Pure point spectra also allow recurrences on a fixed initial support by finite approximation. No astronomical or microscopic continuum is inferred from a finite observation. See [Context](Context.md) for what this uses from existing research and [clock checks](clocks.py) for numerical examples.
