# What happens after the last available slot?

**Daniel John Murray · Bounded Observer R453 · 30 December 2026 · Written proof for review**

[Main](Main.md) · [Invariant](Rate.md) · [Finite source proof in R452](../Draft-R452/Stack.md) · [Tests](cap.py) · [Results](cap.txt)

## 1 · A cutoff with a subtle problem

Use the centered representation $H_0,J_a,S$ with $0\le S\le RI$. Extend port operators by the identity on a laboratory memory. For lab Hamiltonian $C$ of spectral width at most $W$, let $B=C+H_0$. The no-jump amplitude over duration $s$ is
$$
 N_s=\exp[(-iB-S/2)s].
$$
Between jumps this is a contraction. A jump of type $a$ multiplies by $J_a$. The ordered-time expansion of the master equation is obtained by variation of constants for the jump term $\rho\mapsto\sum_a J_a\rho J_a^\dagger$. It is a sum of completely positive maps. The product ending in a no-jump interval represents precisely the subchannel of that count and those labels and times. The squared norm on a pure input is the corresponding density.

Conditional on a normalized state, the instantaneous intensity is at most $R$. The no-jump survival has derivative $-\langle N_s u,S N_s u\rangle$, hence is at least $e^{-Rs}$. Using a fresh common uniform quantile at each waiting time couples each wait from below to an independent exponential of rate $R$. A possible infinite wait causes no difficulty. Thus at most $`T_k(R)=\Pr\{\mathrm{Pois}(R)>k\}`$ of the trace has more than $k$ jumps by time one.

After $k$ jumps, simply allowing free unitary motion is problematic. Even histories with no further jump evolve by $N_s$, which in general has state-dependent contraction. The following modification preserves the entire no-further-jump subchannel. No claim of necessity of this particular implementation is made.

## 2 · Keep a common positive part

For a real offset $x$ define $U_x(s)=\exp[-i(B+xS/2)s]$ and the probability measure $\pi(dx)=dx/[\pi(1+x^2)]$, using the same symbol for the measure and the usual constant in its density. Then

```math
 \int U_x(s)\,\pi(dx)=N_s.
```

This is the Cauchy integral used in [An, Liu and Lin, linear combination of Hamiltonian simulation](https://arxiv.org/abs/2303.01029). To see it directly, the continuation $x=z$ into the lower half-plane is contractive because $S\ge0$. Close the integral below. The semicircle vanishes and the pole at $-i$ yields $U_{-i}(s)=N_s$. Commutation of $B$ and $S$ is unnecessary.

The extra step for this application is to average **channels**. For any positive input $\rho$, including a reference extension,

```math
 \int U_x\rho U_x^\dagger\,d\pi-N_s\rho N_s^\dagger
 =\int (U_x-N_s)\rho(U_x-N_s)^\dagger\,d\pi\ \ge0 .
```

Use the original evolution up to the $k$-th jump. Thereafter use this mixture of unitaries for the remaining time, retaining exactly those $k$ labels and times. For $k=0$ use the mixture from launch. The original and modified instruments have a common positive part consisting of **all original paths with count at most $k$**, with their original output densities and reports. For counts below $k$ they are identical. At count $k$ the displayed covariance is the positive surplus in the modified instrument. Both instruments preserve total probability. Their remaining positive parts have equal trace at most $T_k(R)$ for each input, so any joint binary probability differs by at most $T_k(R)$, with no factor of two. This also applies if the histories are discarded.

For a tolerance $\eta>0$, truncate the real offset to $[-X,X]$, sending the tails to zero, then round the retained values with maximum error $\Delta$. The channel event error is at most $2/(\pi X)+R\Delta/2$. The first term bounds the probability of the tails. For the second use the integral equation, $s\le1$, and the pure-state trace distance bound after purification. Both $X$ and the number of discrete labels can be chosen independently of $W$. The state of the extra register is a **pure** superposition with amplitudes the square roots of these probabilities. Its basis is preserved and the register is ignored in the final source read, so it implements the classical mixture. The offset has no influence before reaching the cap.

## 3 · One autonomous matrix

Let $A$ be the number of nonzero centered labels, $`b_a=\|J_a\|`$ and $\Lambda=\sum b_a^2$. Zero labels are omitted. Take the [R452 stack](../Draft-R452/Stack.md) with single-slot space $\mathbb C^A\otimes\mathbb C^{4M-3}$, maximum depth $k$, the same mode energies, and a distinct profile $g_a$ in each orthogonal label with wavefunction $h(x)$ of integral one. Thus the color weight is carried by $J_a$ rather than by $g_a$. At fixed discrete offset $x$ use the generator

```math
 B+H_B+\frac{xS}{2}\otimes\Pi_k+
 \sum_a\left(J_a\otimes L(g_a)+J_a^\dagger\otimes L(g_a)^*\right)
```

with $\Pi_k$ the projector onto the top sector. Take its direct sum controlled by the offset register. Only $C$ touches the lab memory. The source starts empty and stationary under $H_B$. Negative frequency differences cost energy above the source ground, as in R452. For $k=0$ creation is zero and the top sector is the empty one.

Here is the extension of the pairing estimate, including the depth-dependent Hamiltonian. Expand only the creation and annihilation terms. Between vertices the lab propagates with $`B+xS\mathbf1_{\{r=k\}}/2`$ at depth $r$. Remove the scalar spectral midpoint of $B$ throughout. All such lab generators then have norm at most
$$
 D=(W+\mathrm{width}(H_0)+XR)/2.
$$
The slot free motion commutes with depth. In its interaction picture, each matched pair has the scalar profile factors of R452. Give the pair color $a$ with weight $b_a^2/\Lambda$ and use $J_a/b_a$ on creation and its adjoint on annihilation. These are contractions. The two-branch integral now has weight $2\Lambda$ per center.

Moving the two endpoints to their common center on the good set of that proof preserves all branch orders up to adjacent vertices that become coincident. The ordered open depths are fixed. Moving one endpoint changes each of its two adjacent free intervals by at most its displacement. The sum of the absolute changes of all lengths is at most twice the sum of endpoint displacements, even when both ends move. Thus the laboratory replacement term uses $2D$ in place of the variation constant. The boundary and overlap estimates need only norms at most one and apply unchanged. For the same terminal source position and label measurement and any laboratory question, the binary error against the collapsed process is at most
$$
 \frac{3e^{2\Lambda}}{M}\big(8\Lambda+8\Lambda D+32\Lambda^2\big).
$$

To identify the collapsed process, a same-branch pair inserts $-J_a^\dagger J_a/2$ in chronological amplitude evolution, or its bra counterpart. Between cross-branch centers below depth $k$ the free propagation interleaved with all such ordered insertions sums by the Dyson series to $N_s$ and its adjoint. Specifically the weight of each same-branch choice at a center is $b_a^2/2$, its sign is negative, and the factorial is cancelled by sorting on that branch. The two lists of insertion times are independent after ordering the cross-branch centers, since same-branch pairs are adjacent. Each surviving cross-branch pair inserts $J_a$ on the ket and its conjugate action on the bra and supplies its label and time. After the last available slot no new pair can open. The remaining evolution is exactly $U_x(s)$. This gives precisely the modified instrument, with no commuting approximation at the cap.

For fixed slack $\epsilon-T_k(R)>0$ first spend part on the offset discretization, then choose $M=O(1+W)$ for the rest. Dimension is the number of discrete offsets times $\sum_{j=0}^k[A(4M-3)]^j$. Free source width is $2k\pi(M-1)$. Creation plus annihilation has norm at most $2\sqrt{3MR/8}$ by orthogonality of labels and $S\le RI$. The additional terms outside $C$ cost at most $`\|H_0\|+XR/2`$. All three orders can therefore be achieved on the same finite device. The proof uses the constant-generator laboratory contract. No assertion about a changing readout of the offset register or monitoring the private source during evolution is intended.
