[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R140/Pair/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A finite pump with two paths

[Three-site computation](../../../../papers/signal-2026-12-25/Inside-R140/Pair/check.py) · [Outputs](../../../../papers/signal-2026-12-25/Inside-R140/Pair/check.txt) · [Large-source proof](../Cost/README.md) · [Register experiment](../Memory/README.md)

Can the sign of a pair coupling be measured without assuming an outside phase reference? One path with a definite source number fails. A second path drawing on **the same** source can work. It provides a calibrated comparison at the price of another channel.

## Specify the whole sector

Two equivalent paths $l=0,1$ each carry two bosonic species $r_l,a_l$ over a finite spatial basis. A trapped bosonic mode $c$ supplies the pairs. The initial state is exactly $N\ge1$ pump quanta and daughter vacuum. Use real skew propagation matrices $R,A$ and a real pair kernel $V$. Put $s=\pm1$ for a control value. In dimensionless slow time $T$ use the skew generator

```math
B_s^\dagger=\sum_{ij}V_{ij}(r_{0i}^\dagger a_{0j}^\dagger+s\,r_{1i}^\dagger a_{1j}^\dagger),\qquad
G_s=\sum_l(r_l^\dagger R r_l+a_l^\dagger A a_l)+
\frac{c B_s^\dagger-c^\dagger B_s}{\sqrt N}.
```

This is one fixed law during a run. Changing $N$ changes the microscopic coupling to hold the undepleted gain fixed. In a quantum-control version replace $s$ by a conserved degenerate two-level observable. We assume ordinary quantum mechanics and a chosen interaction. No gravitational derivation of the kernel, time or path basis is intended.

The charges $n_c+n_r,n_c+n_a$ are separately conserved, where daughter counts sum over both paths. Both charges are $N$. Writing $K=n_r=n_a$ gives $n_c=N-K$. Each created pair costs exactly one pump quantum, including energy returned on annihilation. With $\Omega=\omega_r+\omega_a$ positive and $T=\alpha t$ the physical Hamiltonian

$$
H=\hbar(\Omega n_c+\omega_r n_r+\omega_a n_a)+i\hbar\alpha G_s
$$

is Hermitian on this finite invariant sector. The carrier part commutes with the rest and equals $\hbar\Omega N$ there. This prices carrier energy only. The drift and interaction terms also belong to the conserved Hamiltonian. No global lower bound on an unrestricted trilinear theory is required or established. The weak limit presumes a valid band of detunings small against the carriers.

Replacing $c/\sqrt N$ formally by 1 gives, on the first path, the equation for $(r,a^\dagger)$ with blocks $(R,V;V^t,A)$. Choose $R=-\partial_X$, $A=\partial_X/3$ under spatial projection and $V$ multiplication by $`\mathrm{sech}\,X/(2\sqrt3)`$ under the same projection. This recovers the [mixed critical envelopes](../Transport/README.md). [Cost](../Cost/README.md) justifies selected observables of this replacement even for a number source, whose mean complex field is zero. The other resonances of the original field, in particular the identical-daughter channel, are omitted.

## What is observed?

On one path with only a sign multiplying its entire vertex, changing the sign multiplies the amplitude at $K$ by $(-1)^K$. Discarding a definite-number pump erases coherence between different $K$, so the sign disappears from **all** daughter data. [Signs](../Signs/README.md) examines a different remedy using a jointly prepared reference.

On two paths define $r_\pm=(r_0\pm r_1)/\sqrt2$ and likewise for $a$. For positive sign the vertex creates $r_+a_+$ or $r_-a_-$. For negative sign it creates $r_+a_-$ or $r_-a_+$. The free terms preserve these labels. With $D_r=n_{r+}-n_{r-}$ and likewise for $a$ this gives, exactly on the occupied subspace,

$$
D_a=s D_r .
$$

This survives pump depletion, reabsorption and spatial dispersion with identical paths. The sign of the product gives the answer. A tie gives none. Reversing $s$ is just a swap of the balanced $a$ paths, and also equivalent on the evolved state to a swap of the $r$ paths. Either side alone therefore has the same reduced state for both signs. The architecture provides a relative path convention, calibrated mixers, indistinguishability within each corresponding mode and joint access to the result. Independent source tags revealing which path emitted a pair could destroy the interference.

## Calibrate a conjugating response without a classical phase

Use a separate run in the positive branch. Add a spectator mode $d$ with carrier energy and charge of $a$. Prepare one quantum in a superposition of $d$ and a normalized $a_+$ packet $g$, with relative amplitude $z$. Keep the same pump. Use both real and imaginary quadratures of the charge-neutral observable $c^\dagger r_{+,f}d/\sqrt N$ for normalized $f$. Its expectation is $`\bar z\,\beta_N/(1+|z|^2)`$ since $d$ annihilates only the first input. Including $d$ keeps both preparations in the same extended charge sector. With the source tag restored implicitly as in Cost,

```math
\beta_N=\langle\psi_{1,N}| f_N(K)\,r_{+,f}|\psi_{0,N}\rangle,\qquad
f_N(k)=\sqrt{(1-k/N)_+}.
```

Here 1 means a seed in $g$ and 0 means a spectator. The factor acts **after** $r$ lowers the pair count. Cauchy–Schwarz gives $|\beta_N|^2\le\langle n_{r+,f}\rangle_{0,N}$. This measurement requires pump access and coherent mode control. It is a different measurement from the remote sign comparison. The two cost tests share a dynamics.

## Reproduction

In the numerical example three sites are at $-2,0,2$ on a ring of period six. For the cyclic forward shift $P$, take $R=\pi(P-P^t)/(3\sqrt3)$, $A=-R/3$ and the sampled diagonal $V$. This is spectral drift with point sampling of the potential, a specific finite model. It is too coarse to approximate the full line. The script enumerates normalized boson occupations in the reachable charge sectors, applies sparse real skew evolution and compares the center-site spectator amplitude, empty occupation, pump loss and two sign measurements. The [best failure column](../Window/README.md) uses unrestricted joint measurements after discarding the pump. The last three rows use a prescribed pump in this same ring.

At $T=6$ and $N=5$ the mean count falls from the undepleted 3.386 to 2.314 pairs, even though the undepleted mean is below five. At $N=1$ the sign is easier to read at this time while the center-site response is almost gone. The best amplifier need not be the best sign detector.
