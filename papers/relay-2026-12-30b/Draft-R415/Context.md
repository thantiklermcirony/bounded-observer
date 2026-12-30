# What supplies the direction of a measurement?

**Daniel John Murray · Bounded Observer R415 · 30 December 2026 · Written argument for review**

[Study guide](README.md) · [R413 on the missing sign](../Draft-R413/Orientation.md) · [R414 on the effective detector](../Draft-R414/Direction.md)

A real, time-independent Hamiltonian with no switching can read the sign of an imaginary amplitude. Even a rough promise that a visit falls **after** launch can suffice. The distinction to audit is between a real generator and a real measurement pulled back to the input.

## A sharp test for the timing assumption

Fix a product basis with conjugation $K$ and set $\hbar=1$. The two equiprobable signals are the eigenstates of Pauli $Y$ with signs $s=\pm1$. The apparatus starts in the same real state $\sigma$ either way. The total Hamiltonian $H$ is real symmetric and remains fixed. A single terminal binary effect $P$ is real. A signed delay $t$ has known probability law $\mu$, independent of the signal. Its actual value is hidden from the decoder. There is no intervening monitoring. Negative times mean comparison with the reversed evolution from the same boundary state.

Write $\mu^-$ for the reflected law and $\mathrm{TV}(\mu,\mu^-)=\sup_A|\mu(A)-\mu^-(A)|$ over Borel sets. Over all such finite apparatuses, with no common dimension or energy limit,

$$
 \boxed{\sup(2P_{\rm correct}-1)=\mathrm{TV}(\mu,\mu^-).}
$$

This is a comparison of possible timing conventions. A choice of the positive half-line in the model already supplies orientation.

**Upper bound.** For $U_t=e^{-itH}$ one has $\overline{U_t}=U_{-t}$. With $P$ denoting the plus answer, the effective signal effect is

```math
 F_t=\mathrm{Tr}_{A}\!\left[(I\otimes\sqrt\sigma)U_t^\dagger P U_t(I\otimes\sqrt\sigma)\right],
 \qquad \overline{F_t}=F_{-t}.
```

Thus a symmetric sampling law gives a real averaged effect. For general sampling let $p(t)$ be the plus-answer probability on the plus signal. On the minus signal it is $p(-t)$. The bias is $`\int p\,d(\mu-\mu^-)`$ and $0\le p\le1$, proving the bound.

**A pointer-only construction.** Prepare $n$ pointer qubits independently in $|+x\rangle=(|0\rangle+|1\rangle)/\sqrt2$. Use

$$
 H=-\frac{\omega}{2}Y_S\otimes\sum_{j=1}^n Y_j .
$$

Every term is real symmetric. On sign $s$ the pointer evolves by a product of rotations $e^{is\omega tY/2}$. Direct multiplication gives independent $Z$ signs of mean $s\sin(\omega t)$ conditional on $s,t$. The signal stays unchanged. The final readout is diagonal on the pointer and requires no measurement of an individual $Y$. For one pointer at $t=\pi/(2\omega)$ the effective effect is $(I+Y_S)/2$. The real matrix generating the motion has produced a nonreal effective effect.

For a coarse positive window $`0<a\le t\le b`$, set $\omega=\pi/(a+b)$ and use an odd number of pointers. Majority voting has error at most

```math
 \cos^n\!\left(\frac{\pi a}{a+b}\right).
```

Indeed the chance $p$ of a correct individual sign is at least $(1+\sin(\omega a))/2$. In the binomial lower tail each probability monomial is bounded by $[p(1-p)]^{n/2}$, and the sum of binomial coefficients is at most $2^n$. For the interval $[1,2]$, seven pointers suffice for error at most $1/128$. The symmetric pointer subspace of dimension $n+1$ suffices, since the launch, Hamiltonian and vote preserve it and its count basis is real. The total spectral width is $n\omega$. Exact success throughout an interval of positive length is impossible for a single finite device. The difference of the two response probabilities is analytic and vanishes at zero.

**General achievability.** For any continuous compactly supported function $f:\mathbb R\to[0,1]$, choose $R$ covering its support with both sampling tails beyond $[-R,R]$ arbitrarily small. Take $0<\omega R<\pi/2$. Given the mean $u$ of the measured signs, output plus with probability $f(\arcsin(u)/\omega)$. This is a fixed real effect. On the plus signal the law of large numbers gives limiting plus probability $f(t)$ for $|t|\le R$. Bounded convergence controls the average. On the line, regularity of finite Borel measures lets such functions approximate an indicator of a set attaining the total variation, in the integral against $\mu+\mu^-$. This proves the supremum, including for discrete or singular laws. The construction uses a growing family of apparatuses.

## Stationary correlations and internal clocks

If $[P,H]=0$ in the launch model, $F_t=F_0$ and the bias vanishes. Commutation with a *bare* energy need not imply commutation with the full generator including the interaction. The pointer vote above generally fails the latter test. This is why the construction leaves R414's theorem intact. Its premise concerns the complete effective measurement.

Consider instead a stationary joint density $\Omega$ of clock and system. A clock outcome of positive probability with effect $B$ gives the conditional system state

```math
 \rho_B=\frac{\mathrm{Tr}_{C}[(B\otimes I)\Omega]}
                  {\mathrm{Tr}[(B\otimes I)\Omega]} .
```

If $\Omega$ is real, $\overline{\rho_B}=\rho_{\bar B}$. A real clock event leaves a real conditional state. A pair of conjugate clock labels may reveal opposite signs, and merging the labels removes that distinction. This statement concerns a single joint reading. A detector that acts again after the clock fires needs a specification of the additional dynamics.

Stationarity by itself allows a hidden reference. Give two qubits identical excitation energies. The state $(|01\rangle+i|10\rangle)/\sqrt2$ is stationary under the additive Hamiltonian. Conditioning the clock on $|+x\rangle$ gives the system $(|1\rangle+i|0\rangle)/\sqrt2$. The phase was present in a degenerate total-energy sector. Alternatively start from the real state $(|01\rangle+|10\rangle)/\sqrt2$ and condition on $|\pm y\rangle$. Now the orientation enters through the choice of clock label. These conditional examples assume the indicated clock effects are available. Individual clock effects can fail energy invariance.

## What to check in a proposed implementation

1. Reverse the signed schedule while keeping the same real launch and pointer labels. The sign bias must reverse. Pool both schedules equally and it must vanish. A surviving bias calls for checking the initialization, effects, selection and dependence of the visit on the signal.
2. Include readiness and rejected trials. A first-click rule presupposes an order of visits and can disturb the clock. Its outcome law needs a fresh derivation. The theorem uses one independent observation time.
3. Specify the physical reversal operation. Basis conjugation squares to $+I$. For the spin reversal in [R378](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R378/Quantum.md) the antiunitary can square to $-I$. The pointer model uses abstract qubits.
4. Charge the clock for announcing and retaining the result. [R342](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-29/Inside-R342/Clock.md) and [R413 §6](../Draft-R413/Timing.md) price exact readiness and holding at discrete ticks. The interval construction supplies a readable window and assumes someone samples it.

## Prior work and scope

* [Gour, Sanders and Turner](https://arxiv.org/abs/0811.3980) treat reference states for an antiunitary reversal convention. [Hickey and Gour, Theorem 2](https://arxiv.org/pdf/1801.05123#page=5) characterize free operations for imaginarity using real Choi matrices and real Kraus operators. A real Hamiltonian constrains the pair of opposite evolutions.
* [Page and Wootters](https://doi.org/10.1103/PhysRevD.27.2885) describe evolution via stationary correlations. [Loveridge and Miyadera](https://arxiv.org/abs/1905.08078) formulate invariant relative-time observables. [Kuypers and Rijavec](https://arxiv.org/abs/2406.14642) study interactions that allow the clock itself to be measured. The extra question here is which preparations and clock labels are fixed by conjugation.
* [Woods, Silva and Oppenheim](https://arxiv.org/abs/1607.04591) account for finite clock control and back-reaction. [Erker and colleagues](https://arxiv.org/abs/1609.06704) model ticks driven by thermal reservoirs. The signed-sampling calculation assumes neither reservoir dynamics nor an entropy-production law. It quantifies the orientation already available in the timing rule. It gives no derivation of a thermodynamic arrow.

These are conditional mathematical arguments. No experiment, independent formal verification or priority claim is reported.
