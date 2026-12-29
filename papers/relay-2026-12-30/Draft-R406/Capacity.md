# Which memories can release a prescribed number of singlets?

**Daniel John Murray · Bounded Observer R406 · 30 December 2026 · Written theorem for review**

[Dimension count](Supply.md) · [Energy and imperfect release](Energy.md) · [Earlier two-call result](../Draft-R405/Release.md) · [Checks](capacity.py) · [Output](capacity.txt)

Suppose a reader sees a perfect singlet on every successive pair of outputs for the first $N$ pairs. The device keeps its memory between calls. How much memory must be available at each energy? The final counts give an exact answer even when every call has to use the same gate. At minimum size the gate has a forced shift structure. One remaining degree of freedom in a mixed preparation can change what the reader gets back.

## 1. Energy and support

Take $N\ge1$, $T=2N$ and a qubit $Q$ with Hamiltonian $h=\mathrm{diag}(0,\Delta)$, $\Delta>0$. Let the memory $\mathcal M$ have finite dimension $D$, Hamiltonian $K$ and initial state $\rho$. The incoming qubits are independent of it and of each other. Assume each input is full rank, as for any finite inverse temperature. Each qubit and the current memory undergo the same unitary $U$ with
$$
 [U,h\otimes I+I\otimes K]=0.
$$
Each output is isolated. There is no reset, other environment, feedback or selection. The target on the ordered outputs is $\Psi_N=\psi^{\otimes N}$ with $\psi=(|01\rangle-|10\rangle)/\sqrt2$. This is an energy eigenvector of energy $N\Delta$.

Let $\Pi_E$ be the memory energy projection, $`d_E=\mathrm{rank}\,\Pi_E`$ and $r_E=\mathrm{rank}(\Pi_E\rho\Pi_E)$. Missing levels have zero counts. Define
$$
 S=\bigoplus_E\mathrm{ran}(\Pi_E\rho\Pi_E),\qquad r=\dim S=\sum_E r_E .
$$
For stationary $\rho$, $S$ is its support. For a coherent preparation the smallest energy-invariant space containing its support can have larger dimension. It is precisely $S$, since the range of each compressed state is the projection of the original support onto that energy.

**Theorem.** A conserving gate with perfect release for the first $N$ pairs exists if and only if

```math
 \boxed{\displaystyle
 d_E\ \ge\ \sum_{j=0}^{T}\binom Tj\,r_{E+(N-j)\Delta}
 \quad\text{at every }E .} \tag{1}
```

It suffices to check the finite union of levels generated on the right. Summing gives $D\ge 2^T r=4^N r$. Each occupied starting energy $e$ requires both $e-N\Delta$ and $e+N\Delta$. Thus the spectral width is at least $2N\Delta$. Any full-rank preparation of the whole finite memory fails (1) for $N>0$.

**Example.** At $\Delta=1$, $T=4$, take one occupied direction at energy 2 and two at energy 3. The minimum multiplicities at energies 0 through 5 are the coefficients of $(1+x)^4(1+2x)$, namely $1,6,14,16,9,2$. The 48-dimensional memory with those multiplicities works. Moving one level from energy 2 to 0 preserves the dimension and destroys the possibility. With a single preparation eigenvector at energy $e$, the required multiplicities reduce to $\binom{2N}{j}$ at $e+(j-N)\Delta$.

## 2. Why the final energy counts suffice

Write $\mathcal U_T$ for the ordered product of the $T$ interactions, each acting on its own qubit and the shared memory. If success has probability one, projection onto the orthogonal complement of $\Psi_N$ annihilates the image of the whole input support. Indeed the probability of failure is a sum of squared norms with strictly positive eigenvalue weights there. Full rank on the qubits gives every input string with every vector in the support of $\rho$.

The success property extends to $Q^{\otimes T}\otimes S$. To see this, first choose a basis input string of fixed excitation number. Project the initial state vector onto any total energy, thereby projecting its memory part onto a selected $E$. This projection commutes through $\mathcal U_T$ and preserves the target output line tensored with memory. Varying strings and taking spans gives the extension, including all superpositions.

It follows that there is an isometry $W:Q^{\otimes T}\otimes S\to\mathcal M$ such that

```math
 \mathcal U_T(x\otimes s)=\Psi_N\otimes W(x\otimes s),\qquad
 KW=W\left(\sum_{i=1}^T h_i + K_*\right),\qquad
 K_*=K|_S-N\Delta I_S . \tag{2}
```

Identities on the other factors are understood. The last equality follows by removing the target energy. A string with $j$ excitations and a starting direction of energy $e$ needs one final memory direction of energy $e+(j-N)\Delta$. Orthogonality of all these images proves necessity.

Conversely, assume (1). Regard $S$ as an abstract extra register with energy $`K_*`$. The slot space $Q^{\otimes T}\otimes S$ now fits into $\mathcal M$ separately at each energy by (1). Choose a conserving isometry $W$ that maps $\Psi_N\otimes s$ to the actual initial memory vector $s$ for every $s\in S$. This prescribed map preserves inner products and energy. Complete orthonormal bases in each sector to define $W$ on all other vectors.

In these coordinates use the same cyclic permutation on every call,
$$
 |b\rangle\otimes |q_1,\ldots,q_T\rangle\otimes s
 \longmapsto
 |q_1\rangle\otimes|q_2,\ldots,q_T,b\rangle\otimes s. \tag{3}
$$
It commutes with the joint energy. Transport it through $I_Q\otimes W$ and extend by identity on the orthogonal complement. This defines one unitary on $Q\otimes\mathcal M$. It releases the stored singlets and stores the incoming string exactly. The logical slots are the image of an isometry in the given physical memory. The construction pays for all their dimensions and their initial pure pair content.

For a fixed call duration $\tau>0$ and $\hbar=1$, diagonalize this unitary inside each total energy space and choose a Hermitian logarithm there, giving a time-independent generator $H$ with $e^{-i\tau H}=U$ and $[H,h\otimes I+I\otimes K]=0$. This is a joint interaction of one qubit with the entire memory. The derivation imposes no spatial locality inside memory, no bound on interaction strengths, and no mechanism generating arrival times.

## 3. What a successful device must do at minimum size

Assume now that a given gate succeeds and $D=2^T r$. Use the isometry $W$ **from its final output** in (2) as memory coordinates. It is onto. Call the last register $S$ the spectator for the slot permutation. It may interact with the outgoing slot.

**Rigidity.** There is one two-factor unitary $g$ on $Q\otimes S$ commuting with $`h\otimes I+I\otimes K_*`$. At each call, first apply $g$ to the first slot and the spectator, leaving the other $T-1$ slots untouched. Then perform (3). The prepared memory necessarily satisfies
$$
 W^\dagger s=g_1^\dagger g_2^\dagger\cdots g_T^\dagger(\Psi_N\otimes s), \tag{4}
$$
where $g_i$ acts on slot $i$ and $S$. The order matters since the gates share $S$.

### The last call

Let $x$ denote the first $T-1$ inputs, $b$ the last input, and $r_0=|1\rangle$, $r_1=-|0\rangle$. After $T-1$ calls the earlier $N-1$ pairs already factor as $\Psi_{N-1}$ since the last call leaves them alone. Take $\Psi_0=1$. Expand the state as
$$
 \mathcal U_{T-1}(x\otimes s)
 =\Psi_{N-1}\otimes\frac1{\sqrt2}\sum_{a=0}^1
 |a\rangle\otimes F(r_a\otimes x\otimes s).
$$
This defines a linear map $F:Q^{\otimes T}\otimes S\to\mathcal M$ since the $r_a$ form a basis. Comparing coefficients of $|a\rangle$ in (2) gives for every $z\in Q$
$$
 U\big(b\otimes F(z\otimes x\otimes s)\big)
 =z\otimes W(x\otimes b\otimes s). \tag{5}
$$
Fixing any unit $b$ proves that $F$ preserves inner products, and the dimension equality makes it onto. Consequently $D_0=F^\dagger W$ is unitary. On memory written in the $W$ coordinates, (5) says that every call first applies $D_0$ to the memory and then performs (3). This uses the common-gate premise.

### Why the decoder leaves the last $T-1$ slots alone

We prove by induction that $D_0$ acts as the identity on the last $j$ slots tensored with a unitary on the others and $S$, starting with the vacuous assertion $j=0$.

Suppose the assertion holds for some $j\le T-2$. At each call the last $j$ slots pass through the decoder unchanged, shift one slot towards the front and are followed by the newly appended input. Hence after $T-1$ calls the last $j+1$ inputs occupy the last $j+1$ slots unchanged. More explicitly, the oldest of these inputs has encountered exactly $j$ further decoders, always while it was in the last $j$ slots, and every younger input has encountered fewer. There is no operation involving these inputs except their placement and the permutations. For product basis inputs, the remaining outputs and memory factors are independent of these $j+1$ values. Linearity extends the resulting identity factor to correlated inputs.

In the displayed expansion of $\mathcal U_{T-1}$, project the earlier outputs onto $\Psi_{N-1}\otimes|a\rangle$ and use $W^\dagger$ on memory. The surviving map is $D_0^\dagger(r_a\otimes x\otimes s)/\sqrt2$. By the previous paragraph it carries the last $j+1$ factors of $x$ identically and its other factors depend only on $a$, the earlier inputs and $s$. Since the two $r_a$ span $Q$, this proves the identity factor for all of $D_0^\dagger$, and therefore for $D_0$. Induction leaves just the first slot and $S$.

By (2) the physical energy in these coordinates is the sum of all slot energies and $`K_*`$. The shift conserves the sum, so the remaining gate $g$ must conserve the energy of its two factors. During the first $T$ calls each original slot encounters $g$ once and no appended input reaches it. Equation (2) requires the original slots and spectator to emerge as $\Psi_N\otimes s$. Running their ordered interactions backwards proves (4). Conversely the prescribed initial subspace in (4) and this shift with any conserving $g$ give (2).

## 4. What comes back and what the initial state costs

* **One prepared direction.** For $r=1$, $g$ is a qubit rotation commuting with $h$, hence diagonal in the energy basis. Every input returns exactly $T$ calls later with the same rotation. The stored state in (4) is $\Psi_N$ up to a phase, since applying the same qubit unitary to both members of a singlet multiplies it by the determinant.
* **A spectator can change the delay.** Let $r=2$, $`K_*=h`$ and $g$ exchange the first slot with the spectator. Take the initial code (4). During the first $T$ calls the outgoing string is still $\Psi_N$. On call $T+1$ the spectator supplies the original label $s$, and the first input appears on call $T+2$. This example is energy conserving. A mixed preparation can therefore defeat an inference of exact delay $T$ at its own minimum dimension.
* **Thermal balance.** Suppose the memory starts Gibbs distributed *within* $S$ at the inverse temperature $\beta$ of the inputs. Its state on the abstract $S$ in (2) is proportional to $`e^{-\beta K_*}`$ because the energy offset is constant. Thus the final memory is $`W(\gamma_h^{\otimes T}\otimes\gamma_{K_*})W^\dagger`$, with $\gamma_H=e^{-\beta H}/\mathrm{Tr}(e^{-\beta H})$. At minimum size this is exactly $\gamma_K$ by (2). Every later fresh input leaves the joint Gibbs product invariant. The subsequent outputs alone are independent thermal qubits and each subsequent disjoint output pair has singlet probability $q/(1+q)^2$ for $q=e^{-\beta\Delta}$.

The first $N$ pairs consume a specially restricted initial support. A Gibbs state on the entire memory could never give this perfect supply at finite inverse temperature. Establishing (1) or (4) in an actual device requires more than observing a finite string of successes. The [checks](capacity.py) use all input basis columns in small synthetic examples, including a degenerate prepared energy, extra unused levels, diagonal rotations, exchange and partial exchange. The exact classifications above are written mathematical arguments.
