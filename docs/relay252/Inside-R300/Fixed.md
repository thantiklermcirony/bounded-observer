[Reading edition](../README.md) · [R300 overview](../R300.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R300/Fixed.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html)

# One repeated gate keeps every bit equally readable

Daniel John Murray · Bounded Observer · R300 · 27 December 2026 UTC

[Guide](README.md) · [Optimality](Aim.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R300/fixed.py) · [Output](../../../papers/relay-2026-12-28/Inside-R300/fixed.txt)

A device takes three qubits in succession. Every outside experiment sees three independent acts of dephasing. After the third call, choose which input bit the device should recover. With four active internal states, one fixed gate succeeds with probability

$$
 \frac{1+1/\sqrt3}{2}=0.7886751345\ldots
$$

**for every word and every queried position.** No internal counter or changing program is required. One extra call exposes the difference from fresh dephasing.

Use the two experiments of R299. In one the outside tester may use entangled inputs, keep all returned signals and intervene coherently between calls, with no access to private memory. The required channel at each call is complete dephasing in the binary basis. In the other the bits are independent and fair, a single index is requested independently of the word after all calls, and the decoder sees only the active memory. Every basis input must return unchanged. An inert purification of the initial memory is inaccessible throughout.

## 1. The two-qubit device

Let $X,Y,Z$ be the Pauli matrices. In this section juxtaposition of Pauli symbols means a tensor product. Use

$$
 G_1=YI,\quad G_2=ZX,\quad G_3=ZY,\qquad
 \rho=\frac14\left(I_4+\frac{G_1+G_2+G_3}{\sqrt3}\right).
$$

This state has two equal nonzero eigenvalues. At each call use the incoming bit $x$ as a coherent control for the private unitary

$$
 V_x=(-ZI)^x T,\qquad
 T=\frac{(I_4-iXX)(I_4-iIZ)}{2}.
$$

The whole gate is $\sum_x |x\rangle\langle x|\otimes V_x$. After the third call, read $ZY$ for the first bit, $ZX$ for the second or $YI$ for the third. A positive sign means zero. Each requested Pauli product can be read by local Pauli measurements and multiplication of the signs. The decoder answers one challenge. These measurements do not supply a simultaneous readout of all bits.

## 2. A fixed gate for every odd horizon

Take $N=2k-1$ calls with $D=2^k$ active dimensions. For position $j$ let $b_j$ be twice the desired success probability minus one. Fix any nonnegative $b_j$ with $\sum b_j^2\le1$. The gate below depends only on $k$. The initial state fixes the bias allocation.

On $k$ private qubits use the following $2k$ pairwise anticommuting Hermitian involutions. For $`0\le j<k`$ put

$$
 G_{2j}=Z^{\otimes j}\otimes X\otimes I^{\otimes(k-j-1)},\qquad
 G_{2j+1}=Z^{\otimes j}\otimes Y\otimes I^{\otimes(k-j-1)} .
$$

In each distinct pair exactly one site contributes an anticommutation sign. Every nonempty product of distinct generators has zero trace. For an even number of factors conjugate by one present factor. For an odd number conjugate by one absent factor, which exists since $2k$ is even. Either operation reverses the sign.

Define

$$
 J_i=iG_0G_i\quad(1\le i\le N),\qquad
 Q_{i,i+1}=(I-G_iG_{i+1})/\sqrt2 ,
$$

$$
 T=Q_{1,2}Q_{2,3}\cdots Q_{N-1,N},\qquad V_x=J_1^x T .
$$

Use identity for an empty product. Conjugation by $Q_{i,i+1}$ sends $G_i$ to $G_{i+1}$ and $G_{i+1}$ to $-G_i$, fixing all other generators. Hence $T$ fixes $G_0$ and cycles $G_1,\ldots,G_N$ with no net sign, since the last generator crosses $N-1$ positions. Among those $N$ generators conjugation by $J_i$ reverses just $G_i$.

Start with

$$
 \rho=\frac1D\left(I+\sum_{j=1}^N b_j G_{N+1-j}\right).
$$

The traceless sum squares to $`\|b\|_2^2 I`$, so the state is positive with trace one. At unit norm its rank is $D/2$, exactly the number of inert purifying dimensions required to reach $2^N$ joint dimensions. At smaller norm it has rank $D$.

## 3. What the outside tester sees

For any prefix of length $t\le N$ the private unitary is

$$
 V_{w_t}\cdots V_{w_1}=J_1^{w_t}J_2^{w_{t-1}}\cdots J_t^{w_1}T^t .
$$

For two different prefixes of the same length, the inner product of the purified private vectors is the expectation of a nonempty product of distinct $J_i$, up to phase, in $T^t\rho(T^t)^\dagger$. This follows by commuting the $J_i$ past each other with a minus sign and cancelling repeated factors. The remaining product is a nonempty even product of distinct $G_i$ up to phase. The state is a linear combination of identity and single generators. All terms in the trace therefore vanish.

The purified prefix vectors are orthonormal. Expanding any coherent intervening circuit into basis paths and tracing these vectors removes exactly the cross terms between different paths, proving the required outside channel. This is the history criterion from R299.

## 4. What the inside reader sees

After $N$ calls the active state is

$$
 \rho_w=\frac1D\left(I+\sum_{j=1}^N(-1)^{w_j} b_j G_{N+1-j}\right).
$$

Reading $G_{N+1-j}$ gives success $(1+b_j)/2$ on each word. For each requested bit the two conditional averages are $(I\pm b_jG_{N+1-j})/D$. No binary measurement can have bias greater than $b_j$ since its signed observable has operator norm at most one. Every parity of two or more bits is independent of this register, since the formula contains only single-bit signs.

For a uniform challenge choose $b_j=1/\sqrt N$. More generally, if the request probabilities are $\pi_j$, choose $`b_j=\pi_j/\|\pi\|_2`$ for average success $`(1+\|\pi\|_2)/2`$. The [upper bound](Aim.md) proves optimality. At unit norm the whole-word measurement $M_w=D\rho_w/2^N$ sums to identity and succeeds with probability $2/2^N$, since each $\rho_w$ has purity $2/D$. This also attains the R299 limit (R299) for a different readout.

## 5. One call too many

Use $N+1$ calls on a coherent equal superposition of the all-zero string and the string with ones only at its first and last positions. In the latter branch the two factors $J_1$ cancel because $T^N J_1 T^{-N}=J_1$. The two private unitaries coincide. The returned signals pass a projection onto the prepared superposition with certainty. Fresh dephasing gives one half. This test requires storing and recombining the two alternatives.

The construction permits a degenerate private energy and a diagonal signal energy. Its rotations, signal control, supply of calls and final chosen measurement are physical resources. No claim about their laboratory cost follows from the dimension count.

The uniform bias and parity-oblivious encoding have established precedents. [Chailloux, Kerenidis, Kundu and Sikora, theorem 1](https://arxiv.org/abs/1404.5153) attain the same uniform bias with $\lfloor N/2\rfloor$ qubits for $N\ge2$ in an encoding task where the entire string is given. Here the inputs come one at a time through a fixed operation that must also dephase perfectly against arbitrary outside interventions. No priority claim is made.
