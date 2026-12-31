# R522 · A message in an unordered packet

One packet contains $n$ qubits. The receiver has no agreed spatial axes and no reliable ordering. Exactly $\ell$ qubits disappear at unknown locations. At most $b$ of the survivors can be arbitrarily corrupted at unknown locations. Put $m=n-\ell$, with $0\le\ell\le n$ and $0\le b\le m$.

**The maximum number of classical messages distinguishable with zero error is**

$$
\boxed{M_0=1+\left\lfloor\frac{\lfloor n/2\rfloor}{\ell+2b+1}\right\rfloor.}
$$

Six qubits suffice for a bit against one corruption. If one qubit also disappears, eight are necessary and sufficient. Disjoint entangled pairs suffice for every code size in the formula. Fully separable preparations cannot transmit even one perfect bit under both unknown symmetries.

[NumPy and exact arithmetic checks](packet.py) · [Results](packet.txt)

## Model

The carrier is the full tensor product $(\mathbb C^2)^{\otimes n}$. A single code and measurement must work for every permutation, every common rotation $U^{\otimes n}$ with $U\in SU(2)$ and every allowed error. The sender may choose arbitrary mixed or entangled states. Arbitrary joint decoding is allowed. There is no shared ancilla, order tag, timing channel or report of the damaged positions. The packet size, loss and error budget are known. The result assumes this qubit structure and symmetry group.

Corruptions can be arbitrary channels on the selected qubits, even acting jointly. The proof also permits a channel on the erased and damaged inputs together that returns just the damaged outputs and leaves all clean qubits untouched. Local randomness, correlations among the damaged positions and an unobserved environment are allowed. A measurement on the entire packet followed by local rewriting would require extra access to the clean qubits.

## 1. What survives the two unknown symmetries

On $r$ qubits write $J_a=\frac12\sum_i\sigma_a^{(i)}$ for the three total spin coordinates, with $\sigma_a$ the Pauli matrices. Let $P_{r,k}$ be the spectral projector of $J^2=\sum_a J_a^2$ with eigenvalue $j(j+1)$, where

$$
j=r/2-k,\quad k=0,\ldots,\lfloor r/2\rfloor,\quad
d_{r,k}=2j+1,\qquad f_{r,k}=\binom rk-\binom r{k-1}.
$$

The rank is $d_{r,k}f_{r,k}$ with an out-of-range binomial taken as zero. The zero-qubit space is one-dimensional at $k=0$.

To see the branching rule directly, add one qubit and put $D=\sum_a J_a\otimes\sigma_a$. The Pauli multiplication and spin commutator identities give $D^2=J^2\otimes I-D$. On any previous spin-$`j`$ path the eigenvalues of $D$ are among $j,-j-1$. Its trace there is zero. Since the new square is $J^2\otimes I+3I/4+D$, a path of dimension $2j+1$ splits into spins $j+1/2,j-1/2$ of dimensions $2j+2,2j$. The second term disappears at $j=0$. Previous partial spin squares commute with every later total spin coordinate, so the argument iterates. The index $k$ stays put or increases by one, subject to the new endpoint. Counting paths gives $f_{r,k}$ by Pascal's identity.

Averaging a state over all permutations and common rotations gives exactly

```math
\mathcal T_r(\rho)=\sum_k \mathrm{Tr}(P_{r,k}\rho)\,\omega_{r,k},
\qquad \omega_{r,k}=P_{r,k}/(d_{r,k}f_{r,k}).
```

Here is a dimension check independent of a choice of coupling order. Expand a permutation-invariant Hermitian matrix in Pauli strings. At weight $s$ its coefficients form a real symmetric tensor on three axes. Rotation invariance requires the associated homogeneous polynomial to be constant on the unit sphere. It vanishes at odd degree and is a multiple of $(x^2+y^2+z^2)^{s/2}$ at even degree. Thus the invariant space has at most $\lfloor r/2\rfloor+1$ dimensions. The listed nonzero projectors are invariant and independent, and averaging preserves each projector probability. This proves the formula.

## 2. Exact error intervals

Keep $q=m-b$ clean qubits, treating unused error positions as harmless. Starting in sector $k$, the clean subsystem can have only indices $z$ with

$$
\max(0,k-\ell-b)\le z\le\min(k,\lfloor q/2\rfloor).
$$

Indeed the other $\ell+b$ inputs could each have increased the index by zero or one. The clean spin projector commutes with the total square and survives operations on the other positions. This support argument includes entanglement between clean and damaged qubits. Attaching $b$ outputs to the clean subsystem gives $z\le u\le\min(z+b,\lfloor m/2\rfloor)$ for the received index. Taking the union gives

$$
I_k=\big[\max(0,k-\ell-b),\ \min(\lfloor m/2\rfloor,k+b)\big]\cap\mathbb Z.
$$

Every allowed endpoint pair has a path. Take the steps keeping the index constant first, followed by the required increases. The endpoint bound then guarantees legality throughout.

**Every listed output can actually occur under one averaged attack.** Average the unknown rotation and permutation, erase $\ell$ qubits, replace $b$ uniformly chosen survivors by independent maximally mixed qubits, and hide the positions. Averaging the input permutation amounts to choosing the erased labels and the survivor ordering uniformly. Replacement commutes with common rotations. This is a mixture of permitted operations. Although the decoder need not know any distribution of disturbances, zero error for every disturbance implies zero error for this mixture.

Write $N(q,z;r,k)$ for the number of legal branching paths from $(q,z)$ to $(r,k)$. The averaged output from $\omega_{n,k}$ is $\sum_u W_{ku}\omega_{m,u}$ with

$$
W_{ku}=\sum_z
\frac{f_{q,z}N(q,z;n,k)}{f_{n,k}}
\frac{d_{m,u}N(q,z;m,u)}{2^b d_{q,z}} .
$$

For the first fraction count the rank of the joint clean and total spin projectors inside sector $k$. Each of the $f_{q,z}$ starting paths has $N(q,z;n,k)$ continuations of dimension $d_{n,k}$. The reduced state is invariant under clean permutations and rotations, hence uniform within each clean sector. The second fraction follows by counting the paths after adjoining $b$ maximally mixed qubits. The final random placement restores full permutation invariance. Every term is nonnegative, so $W_{ku}>0$ exactly for $u\in I_k$.

## 3. Packing and the converse

For $`i<j`$, the two integer intervals are disjoint exactly when $j-i>\ell+2b$. Clipping cannot create a gap because both intervals are nonempty and their endpoints are ordered.

Use the indices $0,\ell+2b+1,2(\ell+2b+1),\ldots$ through $\lfloor n/2\rfloor$. One pure preparation for index $k$ is $k$ singlets and $n-2k$ identical spin-up qubits along any local axis. Singlets contribute zero spin and the remaining spins are maximal. Measure the surviving total spin square and decode its interval. The sender may also randomize the packet ordering and axis before transmission.

Conversely an arbitrary encoder, including a superposition across many sectors, becomes a probability distribution on the indices under the averaged attack. Each occupied index contributes its entire interval with positive probability. Two different messages cannot share an output sector, since there they give the identical state $\omega_{m,u}$. Pick one occupied index per message. The separation inequality gives the stated maximum.

Three further consequences follow.

* **A finite gap.** Define $\Delta=\min_{|i-j|\le\ell+2b}\sum_u\min(W_{iu},W_{ju})>0$, allowing $i=j$. Any fixed code with more than $M_0$ messages has worst-case error at least $\Delta/2$. Under the averaged attack choose for each message a single index maximizing its decoding success. Two chosen indices are too close. The sum of the two successes is at most $2-\Delta$ by classical testing on the output sectors. Replacing the chosen indices by the original encoders cannot improve the successes.
* **Several packets.** If each packet separately faces arbitrary rotation, permutation and its own loss and error budget, $t$ equal packets transmit exactly $M_0^t$ messages even with joint encoding and decoding. Partition the indices into consecutive bins of width $\ell+2b+1$, truncating the last. Two label tuples in the same product bin have overlapping output support under the product attack. The product code attains the bound. A single common unknown rotation across all packets is a different model.
* **Preparation resources.** Every product vector has nonzero projection onto maximal spin, since some single-qubit ray has nonzero overlap with every factor and its tensor power lies in maximal spin. Convex mixing cannot cancel that weight. All fully separable messages therefore share an output sector. Pair entanglement already attains the unrestricted count.

## Boundaries and checks

Unknown order differs from restricting the carrier to the totally symmetric subspace, as for identical bosons in one spatial mode with only the qubit degree of freedom. That restriction permits only $k=0$, so rotation averaging alone makes all messages identical. Conversely, if order is retained, even three undamaged qubits permit three rotationally distinguishable subspaces by resolving the two copies of spin one half. Independent rotations of every qubit remove all distinctions after averaging. The full two-symmetry average also destroys entanglement with an outside reference, so it cannot transmit an unknown quantum state perfectly without extra resources.

The script checks exact branching weights and exhaustively searches the index subsets in 680 cases through $n=14$. Independently, it builds the spin matrices and performs physical rotation and permutation averages through $n=6$, checks 255 sector and error cases and tests joint unitary disturbances on the erased and damaged inputs. The rotation integration dephases the two Euler azimuths and uses Gauss–Legendre quadrature in the cosine of the polar angle. Matching input and output Hamming weights leave only even powers of the half-angle sine and cosine, giving polynomial degree at most $n$. These are model checks.

Bartlett, Rudolph and Spekkens explain communication without common axes and the role of ordering in the multiplicity spaces. [Original paper, p. 2](https://arxiv.org/pdf/quant-ph/0302111#page=2). Bacon, Chuang and Harrow describe the simultaneous rotation and permutation decomposition. [Schur transform, p. 2](https://arxiv.org/pdf/quant-ph/0407082#page=2). Jennings explicitly discusses the multiplicity-free joint group action. [Appendix, p. 8](https://arxiv.org/pdf/1011.4252#page=8). Ouyang studies deletion correction for permutation-invariant quantum codes under a different access model. [Deletion channels](https://arxiv.org/abs/2102.02494). No priority claim is made.
