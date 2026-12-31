# The memory cost of a quantum noise law

**Daniel John Murray · Bounded Observer R453 · 30 December 2026 · Written theorem for review**

[Overview](README.md) · [R452](../Draft-R452/Main.md) · [Related work](Context.md)

How much of its own past must a finite source carry to behave as if each moment were fresh? For the experiments defined here the answer is set by one number. It can be defined entirely from the effective dynamics an observer can test. It survives changes of hidden jump labels and offsets.

## Experiment

Fix a finite-dimensional port with a time-independent Lindblad generator $\mathcal L$. A laboratory may attach any finite memory, prepare any joint state of port and memory, and choose any **constant** Hamiltonian $C$ of spectral width at most $W$ on them. Under the reference law the state evolves for unit time by
$$
 -i[C,\cdot]+\mathcal L\otimes I .
$$
The final question is any binary effect. This is a test of ideal quantum Markov dynamics with fixed additive coupling to the laboratory. It may fail to describe a physical reservoir when the laboratory changes. Use $\hbar=1$.

A competing source is a separate finite system, initially independent of the laboratory, with a fixed free generator $H_B$ and fixed Hermitian coupling $V$ acting only on port and source. Its total Hamiltonian is $C+H_B+V$. A fixed local drift on the port can be included in $V$. One design must serve **every** laboratory at the given width, without changing the source state or interaction between settings. It is prepared anew for each trial. There are no intermediate resets, scheduled gates or extra inputs. Charge all private directions, including register and clock states. Define

```math
 m=\dim\mathcal B,\qquad K=\min_{c\in\mathbb R}\|H_B+V-cI\|,\qquad g=\|V\|.
```

Accuracy means absolute event error at most $\epsilon$ uniformly over the experiments. A stronger version also requires one fixed source-only measurement to report the count, times and labels of a specified centered jump representation. The laboratory question may depend on its report.

## The resource theorem

For a unit vector $u$ on the port and a reference of the same dimension, let $P_u=|u\rangle\langle u|$. Set

```math
 R=\max_u -\mathrm{tr}\left[P_u(\mathcal L\otimes I)(P_u)\right],\qquad
 T_j(R)=\Pr\{\mathrm{Pois}(R)>j\}.
```

Set $T_{-1}=1$. For fixed $R>0$, $0<\epsilon<1$ and the strict gap $`T_k(R)<\epsilon<T_{k-1}(R)`$, the smallest pure source dimension obeys
$$
 \boxed{m_{\min}=\Theta((1+W)^k)} .
$$
This holds in the laboratory test and the stronger test. The stronger test has the same exponent for arbitrary mixed starts. With a free mixed start and no source questions, the necessity argument applies to $m$ times the initial rank.

For $k\ge1$ the optimal growth rates of spectral half-width and interaction norm in either test are
$$
 \boxed{K_{\min}=\Theta(W),\qquad g_{\min}=\Theta(\sqrt W).}
$$
One family attains all three orders at once. Constants may depend on the generator and the error tolerance, and can become large at a tail boundary. These claims concern $W$ tending to infinity. They do not give optimal finite prefactors.

## Dependencies

1. [Centering](Rate.md). The maximum loss rate equals the minimum worst total intensity over jump representations. The same variational quantity occurs in [Gardner et al.](https://arxiv.org/pdf/2501.03364#page=4). It is also half the diamond-norm distance from Hamiltonian evolution at the generator level. The maximizing state has special orthogonality and eigenvector properties.
2. [Upper bound](Cap.md). Limit the number of stored jumps. A static extra register coupled only when the last slot is full preserves the no-further-jump component. Simply stopping all dissipation there can fail, even in a laboratory-only experiment. [Counterexample](Failure.md). An extension of the R452 Fourier stack then makes the entire source finite and autonomous, with no timing data sampled at launch. Allocate strictly positive slack between $\epsilon$ and the Poisson tail to the approximations. For $k=0$ the extra register alone suffices.
3. [Necessity](Reset.md). A laboratory uses the departure itself to begin a coherent return toward the maximizing state in a new memory layer. Each return can leave distinguishable evidence of timing. Taking $q=1+\lfloor(W-\mathrm{width}(H_0))/(2\pi)\rfloor$ for sufficiently large $W$ gives the matching dimension lower bound via the R452 support and overlap tests. A common offset scan and conservation give the other two lower bounds. The detector is a mathematical probe. It can be expensive, and the preparation energy and freedom to build any laboratory are essential assumptions.

## What is new in the argument

Even a channel describing the one-way decay of a single prepared excitation can require dimension growing by a high power of the allowed laboratory width. The laboratory itself can re-excite the port by coupling it to another part of the prepared system. Resource limits inferred from the isolated port alone can therefore be misleading. The connection investigated here is between an invariant of the observed generator and the cost of a **single** autonomous source across a family of laboratories. [Earlier work and qualifications](Context.md) separates the mathematical ingredients. There is no claim of priority.

For $R=0$ the generator is Hamiltonian and a one-dimensional source suffices. At $\epsilon=T_k(R)$ the proofs only bracket adjacent dimension powers. A general mixed-launch exponent without reading the source remains open. We assume finite-dimensional quantum dynamics, a time variable, a specified effective generator and a tester family. The scaling law cannot choose which port, which generator or which interactions exist in nature. It gives an operational constraint on candidates and a way to test what their explanations cost.
