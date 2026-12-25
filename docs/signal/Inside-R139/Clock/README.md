[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R139/Clock/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A recorder that gives back its excitation

[Joint Hamiltonian](../../../../papers/signal-2026-12-25/Inside-R139/Clock/check.py) · [Numerical replay](../../../../papers/signal-2026-12-25/Inside-R139/Clock/check.txt) · [File algebra](../../../../papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean) · [Independent reference limits](../Reference/README.md)

Does a lasting record always require abandoning a quantum to an outgoing wave? Here is a finite counterexample when the receiver can bring the branches back together. A single Hamiltonian performs the transfers in order. The data register keeps its answer for a finite time window. There is a cost in preparation, coherence, storage and control.

## 1. A physical encoding with two branches

The source has one excitation of energy $\hbar\Omega$. It can occupy a pump mode, denoted $|0\rangle$, or a pair of counterpropagating daughter modes, $|1\rangle$, with the same total energy and momentum. For example the mixed resonance has daughter momenta $\pm k$ with $k=(\Omega^2-4)/(2\Omega)$, $\Omega>2$, and frequencies $k$ and $\Omega-k$. The two-dimensional basis labels two states within one conserved sector. Its zero label is an excited state.

The object has two stable orthogonal states $|s\rangle$ for $s=\pm1$, taken degenerate. Its sign sets a relative phase. Each cycle consumes one initially blank two-level file with zero energy splitting. In the following recipe $H_2$ is the normalized Hadamard matrix.

1. Apply $H_2$ to the source to split it equally between pump and pair.
2. The object's sign sets the two phases $e^{is\theta}$ and $e^{-is\theta}$. No external operator needs to know the sign. The interaction is diagonal in the sign basis.
3. Apply $H_2$ again. The source state is $\cos\theta|0\rangle+i s\sin\theta|1\rangle$.
4. Exchange this two-state label with the fresh blank. The occupied pair branch converts back to the pump while writing to the file. Both input amplitudes now share the original pump state.
5. Apply $`\frac1{\sqrt2}\left(\begin{smallmatrix}1&-i\\1&i\end{smallmatrix}\right)`$ to the file. The file amplitudes are $(\cos\theta+s\sin\theta,\cos\theta-s\sin\theta)/\sqrt2$.

Every transformation acts within the conserved total charges on these sectors. For $0\le\theta\le\pi/4$ the probability of reading the correct sign from one file is $P=(1+\sin 2\theta)/2$. Opposite file states overlap by $\cos 2\theta$. For an object initially in a superposition the magnitude of its off-diagonal entry after tracing out $K$ files is multiplied by

$$
C=(\cos 2\theta)^K,\qquad C^2=[1-(2P-1)^2]^K .
$$

Thus the pump can be fully returned and every eigenstate label retained, while the coherence of the object is lost. At $\theta=\pi/4$ a perfect record removes the coherence in one pass. For $\theta=\pi/12$, each file gives 75% correct and two files leave 75% of the initial coherence. These are properties of this ideal model, separate from the [microwave device data](../Evidence/README.md). If the measured object is itself a clock whose function depends on phase coherence, this distinction matters.

## 2. Eliminate the external schedule

Let $L=10K$. Put one cursor on a track with sites $0,\ldots,L$. On edge $j$ place $U_j$ from the ordered list of $5K$ operations, then identity for the remaining edges. Use one time-independent Hamiltonian,

$$
H=H_{\rm bare}+\hbar\sum_{j=0}^{L-1}
 \frac{J\sqrt{(j+1)(L-j)}}{L}
 \big(|j+1\rangle\langle j|\otimes U_j+
 |j\rangle\langle j+1|\otimes U_j^\dagger\big).
$$

$H_{\rm bare}$ assigns the common source energy and commutes with these transfers. A constant can shift the ground energy. The hopping part has norm $\hbar J$ as follows from the representation below. Its coherent initial condition and engineered couplings are resources. The clock here is a moving cursor and is independent of the breather's internal oscillation.

At cursor position $j$ change data basis by $U_{j-1}\cdots U_0$. The hopping now acts trivially on data and is the symmetric subspace of $L$ independent two-level flips, each with generator $J\sigma_x/L$. Starting at zero, the probability at $j$ is exactly

$$
\binom Lj p^j(1-p)^{L-j},\qquad p=\sin^2(Jt/L).
$$

The construction combines [Hamiltonian computation and idling](https://arxiv.org/abs/1712.07395) with [engineered perfect transfer](https://arxiv.org/abs/quant-ph/0309131). The implementation propagates the coupled equations directly, including the backward adjoints. It tests the binomial formula against that evolution.

## 3. When is the record reliable?

Use the position flag $j\ge5K$. Throughout that subspace all files are complete and the pump has returned. Its probability is one at $t=\pi L/(2J)$. At any one time in $\pi/3\le Jt/L\le 2\pi/3$, the worst incomplete probability is the binomial lower tail below $L/2$ at $p=3/4$.

| Files | Worst incomplete probability | Conditional single-file correctness at $\theta=\pi/4$ |
|---:|---:|---:|
| 1 | 0.019728 | 1 |
| 3 | 0.000819 | 1 |
| 10 | $2.14\times 10^{-8}$ or less | 1 |

These are single-time probabilities. Repeated measurements of the cursor can change its evolution. A static pointer on the completed sector can read the bit without knowing the precise arrival time. At $t=\pi L/J$ the ideal evolution returns to the initial state up to a common phase. It has undone the files. There is no perpetual memory or erasure for free. The read window grows with the track length. The files remain a finite resource.

A finite isolated Hamiltonian cannot cause an initially empty file to acquire a **different exact constant** occupancy for every time after a finite date. Its expectation is a finite sum of complex exponentials, real analytic in time. Constancy on any open interval forces constancy from the beginning. This statement allows long approximate plateaux, conditioning on a flag, and open systems.

## 4. What is assumed

The controlled phases, blank files, joint access to both branches and precisely wired cursor transitions are assumptions. The track is nearest-neighbour in the cursor coordinate. Shared access to the object and source at multiple edges is an engineered interaction graph. The free continuum potential alone has not been shown to assemble it. The sign is a relative phase imprinted by an object, not the absolute phase of an isolated energy eigenstate. A separated wave receiver that cannot access the source faces the [different budget](../Readout/README.md).

The simulation uses $J=1$ with a Taylor propagator of order 14 and steps close to 0.25. It checks direct amplitude propagation through three file counts, including emergence, reversal, per-file accuracy, object coherence, source reset in the completed subspace and final return. Larger waiting-window probabilities use integer binomial sums.
