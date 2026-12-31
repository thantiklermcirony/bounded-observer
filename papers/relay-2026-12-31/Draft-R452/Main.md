# How much of a world does a reliable record require?

**Daniel John Murray · Bounded Observer R452 · 30 December 2026 · Research draft for review**

[Guide](README.md) · [Earlier detector](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30b/Draft-R451/Relay.md) · [Literature](Context.md)

A detector that counts changes of a sign can light another detector. What, then, supplies the changes? We replace an external instruction to flip the sign at random times by a finite quantum source. It starts in one pure energy eigenstate of its free Hamiltonian. A single constant interaction generates correlated records in source and laboratory. There is no sample of future event times in the initial preparation.

Three questions have different answers.

1. **Can the apparatus leave an internally checkable record?** Yes, with an explicit accuracy and energy budget over a finite interval in this model.
2. **How expensive is it to work across laboratories?** For the phase process below, the optimal orders of memory, bandwidth and coupling can all be attained at once.
3. **Does observing the laboratory determine what happened in the source?** No. Different physical descriptions with different arrival rates have exactly the same limiting laboratory law. A smallest rate can be inferred within a specified class.

## 1 · What is compared

Time runs from zero to one and $\hbar=1$. The ideal reference has a finite laboratory including a port qubit. It evolves under any fixed Hermitian $C$ of spectral width at most $W$. Independent Poisson arrivals of rate $\lambda>0$ apply the Pauli operator $Z$ to the port. This law is the target against which resources are measured. There are no externally scheduled control gates in the main test. Allow every laboratory start, finite reference and final binary effect.

The competing model has one finite private source of dimension $m$, an independent launch and total Hamiltonian
$$
 H=C+R+V .
$$
Here $R$ acts on the source, $V$ on port and source only, and identity factors are implicit. The source, launch and interaction are chosen once for the width budget, before learning the laboratory. Let $`g=\|V\|`$ and $`K=\min_c\|R+V-cI\|`$. The latter is the spectral half-width of everything outside $C$. The error is the largest absolute probability discrepancy. The **laboratory test** uses only the laboratory output. The **joint test** additionally demands a fixed measurement of the source reporting the count and times, with all joint binary questions specified in [Marked](Marked.md). Measuring or constructing an arbitrary final effect is allowed and is not charged to the private source.

## 2 · Matched resource orders

Write $`T_j=\Pr\{\mathrm{Pois}(\lambda)>j\}`$ and $T_{-1}=1$. Fix $k\ge1$ with

```math
 T_k<\epsilon<T_{k-1}.
```

For fixed $\lambda,\epsilon$ as $W\to\infty$ the minimum resources for probability error at most $\epsilon$ obey
$$
 \boxed{\quad m_{\rm pure}=\Theta(W^k),\qquad
 K_{\min}=\Theta(W),\qquad g_{\min}=\Theta(\sqrt W).\quad}
$$
This holds in either test. In the joint test $m_{\rm mixed}=\Theta(W^k)$ too. For a mixed source with free initial randomness in the laboratory test alone the dimension lower bound proved here is on $m$ times the initial rank. The other two lower bounds require no purity. Each minimum is taken separately. One family attains all three orders at once and starts in a stationary state of the free source.

**Upper bounds.** [Stack](Stack.md) constructs a finite ordered memory with $k$ slots. Its Fourier profile produces a record whose joint probabilities differ from the stopped process by at most
$$
 \delta\le \frac{3e^{2\lambda}}M(8\lambda+4\lambda W+32\lambda^2).
$$
With integer $M\ge2$ large enough to put this below $\epsilon-T_k$, the full law follows by coupling past the cutoff. The construction costs
$$
 m=\sum_{j=0}^k (4M-3)^j,\quad
 g\le 2\sqrt{3\lambda M/8},\quad
 K\le k\pi(M-1)+g .
$$
Thus $M=O(1+W)$ suffices. The construction allows an imprecise inspection time in the sense that the same generator works at each endpoint $t\le1$. The source time-coordinate measurement must be calibrated to that endpoint. Its occupation test needs no such calibration.

**Lower bounds.** [Layers](Layers.md) gives a family of autonomous detectors whose output puts weight on many mutually distinguishable records. Rank limits the private dimension of any pure simulator. [Marked](Marked.md) uses a different argument based on the overlap between the true and reported histories to handle a mixed launch. The laboratory can grow in these tests. [Supply](Supply.md) scans an energy offset with one fixed source and obtains
$$
 \liminf_{W\to\infty}\frac{g^2}{W}\ \ge\
 \frac{-\log(e^{-\lambda}+\epsilon)}{\pi}.
$$
For the bandwidth, use its positive offset $a=W-2\pi(m_0-1)$, where $m_0$ is the number of detector modes, $m_0\to\infty$ and $m_0=o(W)$. The initial lab vector has $C$ eigenvalue zero and the departure sector has energies at least $a$. Center $R+V$ by a scalar. For a purified start $\psi$ and $U=e^{-iH}$, conservation gives $`\|CU\psi\|\le 2K`$ by applying $H$ at the beginning and subtracting the centered source term at the end. The measured departure probability is at most $4K^2/a^2$. The reference departure tends to $1-e^{-\lambda}$ by the dwell-time estimate in Supply, so
$$
 \liminf K/W\ge \tfrac12\sqrt{1-e^{-\lambda}-\epsilon}.
$$
This completes the order comparison. Constants are not claimed optimal.

**Boundary cases.** If $\epsilon\ge T_0$ the source that never acts, reporting the empty record, is sufficient by the no-arrival probability. At a positive critical tail $\epsilon=T_k$ the dimension proof brackets powers $k$ and $k+1$. It does not decide between them. Zero error at every positive detector width is outside the order theorem. In particular no finite bounded source reproduces the full short-time slope on all endpoints.

## 3 · Why the exponent matters

At mean one and a one percentage point tolerance, $`T_4\approx0.00366<0.01<T_3\approx0.01899`$. Thus the required private dimension grows as the fourth power of the permitted laboratory width for pure simulations. This is Hilbert-space dimension. Its base-two logarithm grows as $4\log_2 W+O(1)$ in the specified units. Neither expression counts real particles.

The [R448 result](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30b/Draft-R448/Main.md) treated scheduled controls with a subpower gap in the upper bound. Its [R449 extension](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30b/Draft-R449/Grid.md) covered arbitrary partitions. The variation estimate in Stack also gives an upper bound there. Each scheduled $V_i$ changes the toggled sign by at most $`2\|V_i-I\|`$, and a workspace-only gate commuting with $Z$ costs zero. Thus for every partition and total norm budget $A$, one source with $M=O(1+A)$ suffices. In the all-partitions contract this removes the subpower overhead, in combination with the earlier grouped lower bound. The fixed-detector lower bound here does not need scheduled control.

## 4 · Costs, limits and a test

[Supply](Supply.md) bounds how much of a stationary source must actually have energy to spare. A rare very high energy component cannot substitute for available energy on enough trials. [Band](Band.md) turns the integrated coupling bound into a finite list of measurements. [Witnesses](Witnesses.md) combines the finite source with the R451 relay. The event distribution and the conditional detector response must be checked separately. [Meaning](Meaning.md) exhibits a genuine ambiguity even if the laboratory law is known perfectly. For the Poisson jump class the least rate equals the initial departure slope and its minimizing jump channel is unique.

These are conditional statements of quantum dynamics. The circle labels energy modes in a finite matrix and the detector layers are memory addresses. Neither supplies spatial coordinates for a universe. The time parameter, quantum linear evolution, tensor factors, prepared state, source spectrum, interaction and measurement rules all enter. No derivation of a unique physical Hamiltonian, spacetime, particle content, biological observer or subjective experience follows from this model. The calculations use no experimental data.
