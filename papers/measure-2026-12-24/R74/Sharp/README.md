# When local gravity forces a reference clock

**R74 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Moving clock](../Walk/README.md) · [Readout](../Experiment/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Sharp.lean) · [Compiler](Lean-log.txt)

Suppose the device responsible for making a step also contributes to the local gravitational source. Can its cost have an exact value while it advances? In the [clock model](../Walk/README.md) a localized start has a calculable energy spread. A joint state of this device and a reference can make **every local source sharp**. The resulting limits on this joint state are surprisingly restrictive.

**Conditional theorem.** On the specified finite circuit sector, require the unchanged R73 edge budget as an operator constraint on the state. Each extra timing term is a local exchange on the advancing device plus a term on an independent reference. Allow arbitrary self-adjoint reference terms. Then the probabilities of all permitted clock cuts must be equal. A pure state requires at least $\binom{2m}{m}/2$ reference dimensions. A mixed state satisfying the sharp constraints needs at least that many dimensions too. At $m=96$ this requires the capacity of **187 qubits**. A second copy of the device's clock suffices, with no copy of the data. The complete state is stationary.

This is a statement about a specific way of coupling a controller to gravity. It does not say a real clock must have a partner of this size.

## 1. Which source is constrained

Use the [cut coordinates, edge slots and dressing](../Walk/README.md). A cut $x$ is a balanced binary string of length $2m$, with $m$ up steps. Let $D=\binom{2m}{m}$. Write $X_j$ for exchange of bits $j,j+1$ **on unequal bits only**, with zero action on equal bits. In physical coordinates it executes the required data gate or its inverse. The unitary change of basis that identifies each cut with the same input data removes these gates simultaneously. All arguments below are in that basis.

For slot $s$ define

$$
Y_s=\sum_{j\equiv s\pmod{64}}g_j X_j,\qquad
L_s=Y_s \otimes I-I\otimes R_s ,
$$

with $1\le j<2m$, all $g_j>0$. The operators $R_s$ are Hermitian on a separate finite reference, tensored with identity on all data. Necessity uses Hermiticity alone. A physical implementation must further keep all shifted spectra nonnegative. The actual source has a positive offset. The minus sign can be implemented by reflecting a positive spectrum about the middle of its band. It does not require negative total costs.

The gravitational model assigns the baseline $B$ plus $L_s$ to slot $s$, where $B$ already pays the meter offset and both timing offsets. Subtract the known material clock, wave and carrier costs from the future minus past log-scale difference. For allowed R73 configurations the remainder is exactly $B$ on every wire. Therefore the new constraint on that sector is precisely

$$
L_s|\Psi\rangle=0\quad\text{for every }s. \tag{1}
$$

This is a strong extra requirement. Other choices allow a fluctuating remainder, a different metric operator, either nonadditive or interacting reference terms, or an expectation-value law. None is ruled out here.

## 2. Isolating a local move even on a folded chain

Fix any data basis component after undoing the gates. Its coefficient matrix $A$ has clock rows and reference columns. Equation (1) gives $Y_s A=A R_s^T$. Because both generators are Hermitian, $Q=A A^\dagger$ commutes with every $Y_s$. This also holds for the reduced density matrix after summing the components.

We need the individual $X_j$. They need not be separately measurable. On three consecutive bits a direct check gives

$$
[X_i,[X_i,X_{i+1}]]=X_{i+1}.
$$

Indeed $X_i^2$ projects onto unequal bits, exactly one of the endpoints of each allowed $i+1$ exchange has unequal bits at $i$, and $X_i X_{i+1} X_i=0$. The reversed identity follows by reflection. Distant terms commute. Thus on a linear combination of $X_j$ in group $s$, taking the double commutator with $Y_{s-1}$ multiplies each coefficient by $g_{j-1}^2$, taking $g_0=0$. No cross term survives since the other contributing indices differ by 64. The analogous right operation gives $g_{j+1}^2$, with $g_{2m}=0$.

For the transfer weights $g_j=\gamma\sqrt{j(2m-j)}$, the difference of the two operations has distinct eigenvalues $4\gamma^2(j-m)$. Since $Q$ commutes with the generators, it commutes with each iterated result. This gives every power moment of the individual commutators equal to zero, entry by entry. Finite polynomial interpolation isolates every $[Q,X_j]=0$. The [Lean proof](Sharp.lean) proves this isolation from the moments and the identity for the eigenvalues.

**Calibration can be changed.** For arbitrary nonzero weights start with $Y_1$. Apply the polynomial $`\prod_{j>1,\,j\equiv1}(1-z/g_{j-1}^2)`$ in the left double-commutator operation. The first coefficient survives, all others vanish. Having isolated $X_i$, its double commutator with $Y_{i+1\bmod64}$ gives $g_{i+1}X_{i+1}$. Induction proves the same conclusion. This argument requires an open end in the clock chain even though the physical slots form a ring.

## 3. Only a string and its reverse of all signs survive

Since $Q$ commutes with $X_j^2$, an entry $Q_{xy}$ can be nonzero only if $x$ and $y$ have the same pattern of adjacent differences. The first sign and that pattern determine all subsequent signs. Thus $y=x$ or $y=\bar x$ where the bar reverses **every sign** without reversing positions. Commuting with $X_j$ itself then equates diagonal entries on neighboring strings and also equates the paired entries. The graph is connected because any word can be sorted into the starting word by adjacent exchanges decreasing the inversion count.

Let $C$ exchange every string with its complement. Consequently $Q=aI+bC$. Conversely $C$ commutes with all exchanges. For normalized reduced states $a=1/D$, $b$ is real and $|b|\le 1/D$ by positivity. Each eigenvalue $a+b$ and $a-b$ occurs on a space of dimension $D/2$. Therefore

- every permitted cut has probability $1/D$,
- the maximum eigenvalue is at most $2/D$,
- every nonzero component $A$ has rank at least $D/2$.

The last claim uses the same argument before normalization, since $\mathrm{rank}(A A^\dagger)=\mathrm{rank}(A)$. Hence even a large data register cannot stand in for the independent reference. A mixed solution supported on the joint kernel contains a pure solution. For a pure solution the Schmidt rank across the reference split is at least $D/2$ and the entanglement entropy is at least $\log_2 D-1$ bits, since tracing out data in the **undressed** description amounts to summing the positive reference matrices $(A^\dagger A)^T$, each bounded above by $2/D$ times its trace. The dressing acts only on the nonreference side. No entanglement entropy claim for a mixed state is needed.

For finite words in [Lean](Sharp.lean) take bits indexed from zero and repeat the last bit indefinitely after the string ends. Extra swaps are identities with zero activity. The structure records the swap, complement and sorting properties. **fromMoments** proves the two-entry classification for all chains with these properties. **cutLaw** takes the same moments and the trace-one condition to the counting probability for every event and shows every cut has nonzero weight. The matrix-to-moment reduction and spectral argument are separate proofs.

## 4. Achievability and the cost of stationarity

Choose $R_s=Y_s^T$ in the same real cut basis. A solution with matching reference labels is

```math
|\Omega\rangle=\frac{1}{\sqrt D}\sum_x |x\rangle\,U_x|\psi\rangle\,|x\rangle_{\rm ref}.
```

Here $U_x$ runs exactly the data operations below the cut. In the basis without the gates the coefficient matrix for the clocks is proportional to the identity. Each application of $Y_s$ on the first clock is exactly matched by the transpose on the second. With the positive offsets of [Walk](../Walk/README.md), the corresponding energy is sharp and nonnegative for every slot. Since $C$ commutes with all generators, restricting the reference to the $+1$ sector of $C$ and using the normalized projector instead of the identity attains the abstract lower bound. That compression need not preserve the physical locality of a chosen reference encoding. The uncompressed implementation keeps the two chains local.

The sum of (1) kills the whole state. Its evolution under the specified total generator is only a phase. The record is available **relative to a clock reading**. For instance, taking the reference bra with components $\langle x|\exp(-i\tau\sum_s Y_s)|x_0\rangle$ recovers the moving state from the starting word $x_0$ up to normalization. That projection would succeed with probability only $1/D$, and these time vectors need not be orthogonal. The [local completion test](../Experiment/README.md) avoids that expensive projection. It uses the many cuts at which the local result is already present.

This construction does not prepare a stationary state by evolving a sharp initial clock under the same generator. The two preparations are inequivalent. Even a classical mixture of synchronized readings fails. On a pair $|x,x\rangle$ an enabled exchange creates the two distinct vectors $|x',x\rangle$ and $|x,x'\rangle$. Their difference has squared norm two. Coherence between histories supplies the cancellation.

## 5. Checks and failure cases

[The numerical tests](check.py) compute the full joint kernel on two small chains and check the compressed rank, a dephased mixture and a state obeying only the total constraint. The latter uses a coefficient matrix proportional to the summed generator itself. It commutes with the sum and fails local commutation. A separate integer test checks the grouped double commutators in the one-particle representation up to length 192. The three-bit proof establishes the corresponding many-particle identity.

This result concerns exact constraints. [A stability bound](Stability.md) treats small deviations in relation to the clock rate. Making all rates small suppresses absolute deviations, while making transfer slow. And if a single exchange weight vanishes, a conserved count on one side of the break can give extra sectors. [The moving model](../Walk/README.md) quantifies a speed cost.
