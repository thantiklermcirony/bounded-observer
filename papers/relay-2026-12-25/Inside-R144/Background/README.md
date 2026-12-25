# When does the world have to wait for the question?

[Study](../README.md) · [Exact moment check](check.py) · [Output](check.txt) · [Faster spin echo](../Echo/README.md)

An observer could learn of a change from something that was already near the change. The first signal need not pay for the whole outward trip. Here is a quantitative condition that restores the round-trip power of time even for entangled, interacting systems.

## The two terms [D]

Use the finite tensor layers and coupling budget $J$ of the [spin result](../Echo/README.md), and an arbitrary initial reference density matrix $\sigma$. Write $D=H_1-H_0$ for a static difference supported at distances at least $d$. Write $\delta$ for half its spectral diameter. Subtracting the midpoint multiple of identity sets the norm to $\delta$ without changing any measurement. Define

```math
K_j(t)=(2Jt)^j/j!,\qquad
r(s)=\tfrac12\|[D,\sigma(s)]\|_1,\qquad
c=\min_{a\in\mathbb R}\|\sigma-aI\|_1 .
```

Here $\sigma(s)$ is the unprobed evolution under model zero, and the one-norm is the ordinary trace norm. We have $0\le c\le1$. The actual experiment starts by a unitary in the laboratory, then permits changes to its local Hamiltonian and finitely many local pulses. All interventions are common to the two alternatives. An ancillary controller can be included in the initial state. The observation is a local binary effect with unconditional probabilities $p_i$ at time $T$.

Then

```math
|p_1-p_0|\le
\int_0^T r(s)K_d(T-s)\,ds
+2c\delta(2J)^{2d}\frac{T^{2d+1}}{(2d+1)!}.
```

If the entire idle trajectory commutes with the distant difference, the first term vanishes. This holds when the two idle trajectories agree, by subtracting their equations of motion. Conversely commutation throughout makes the idle trajectory solve both equations. The state can be correlated, and it need not be stationary. This condition suffices. A particular local detector could miss a change even when the global idle states differ.

## Proof

Let $A(s)$ be the actual propagator of model zero times the initial laboratory unitary times the inverse idle propagator. The prepared state at time $s$ is $A(s)\sigma(s)A(s)^\dagger$. Cut both dynamics after layer $j$ to obtain a relative unitary $A_j$ supported through $j$. The exterior cancels, since the two evolutions used to form this relative unitary agree there.

For nested prefixes the equation for the difference has the source $[V_j,A_j]$ where $V_j$ is the omitted coupling to layer $j+1$. All other difference terms propagate by a unitary on the left and a unitary on the right. Indeed the evolution equation is $i\dot A=H_{\rm actual}A-AH_{\rm idle}$. For $j=0$ the commutator norm is at most $2J$. For $j>0$, subtract $A_{j-1}$ inside the commutator since it is supported strictly before $j$. Integration and induction give $`\|A-A_{d-1}\|\le K_d(s)`$. The last comparison uses the full chain on the larger side. Pulses multiply both relative unitaries on the same side and preserve the estimate.

Conjugating $\sigma(s)$ by the full and truncated relative unitaries gives states at trace-norm distance at most $2cK_d(s)$, by subtracting a scalar identity before expanding their difference. The truncated relative unitary commutes with $D$. Therefore the actual state $\rho_0(s)$ satisfies

```math
\|[D,\rho_0(s)]\|_1\le 2r(s)+4c\delta K_d(s).
```

Transport the final effect backwards from $T$ to $s$ with model one. After centring by half the identity its norm is at most one half. The same cut induction for this observable gives a truncated approximation with error at most $K_d(T-s)/2$. The truncated part commutes with $D$.

Finally differentiate the trace pairing of the forward state from model zero and the backward effect from model one. The matched generator terms cancel. In absolute value the integrated difference is bounded by the integral of the pairing of the backward effect with $[D,\rho_0(s)]$. Its truncated part contributes exactly zero by cyclicity. Multiply the two norm estimates and use the beta integral for $K_d(s)K_d(T-s)$. This proves the bound. The [R143 integral lemma](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R143/Time/TimeCost.lean) formalizes the scalar convolution, not the tensor argument.

In particular, if $r(s)\le C K_m(s)$, the first term is at most $C(2J)^{d+m}T^{d+m+1}/(d+m+1)!$. For an initial unitary supported through layer $d-m$ on an otherwise common idle trajectory, the same relative-unitary proof with $m$ cuts gives this type of bound. At $m=0$ simply bound $r$ by $\delta$.

## All intermediate powers occur

Take exchange hopping of strength one between adjacent qubits at sites zero through $d$, with terminal energy $+n_d$ or $-n_d$, where $n_d$ projects onto occupation. Start in the normalized sum of vacuum and an excitation at $d-m$. The idle experiment here already includes this state. Let the amplitude for the excitation to be at zero be $a(t)$. A measurement of the first spin along $X$ or $Y$ has expectation equal to the real or imaginary part of $a(t)$. This assumes a phase convention between vacuum and one excitation. With a number superselection constraint a separate reference would be needed.

The shortest contributing walk that uses the signed energy goes $m$ steps to the tip, stays there once and goes $d$ steps back. It is unique. Writing $k=d+m+1$, the difference of the two amplitudes starts at $2(-it)^k/k!$. A suitable quadrature therefore gives an absolute probability difference starting at $t^k/k!$. Every integer order from $d+1$ through $2d+1$ occurs without changing the topology or the two Hamiltonians.

For $m>0$ the initial state commutes with the terminal difference. Once it evolves, terminal coherence appears at order $m$. Thus initial commutation alone cannot justify the full round trip. The code checks [860 pairs](check.txt) with integer powers and compares predictions with full spin matrices through six spins. A density interaction in the full example is inactive in the zero- and one-excitation sectors. The general bound does not require this simplification.

**What can be inferred?** An early response can falsify an assumed idle condition or distance under calibrated dynamics. It cannot by itself identify distance, incoming information and the law of transport separately. Silence on the laboratory instrument is weaker than equality of the global idle evolutions.
