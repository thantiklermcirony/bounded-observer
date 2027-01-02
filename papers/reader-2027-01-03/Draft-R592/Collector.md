# A stationary receiver attains the aperture bound on every prefix

**R592 · Four cyclic rails, one local port, three quanta**

[The code](../Draft-R591/Signs.md) · [The aperture bound](../Draft-R591/Aperture.md) · [Local CPU simulation](collector.py) · [Replay](collector.txt)

A global relative sign is spread around a ring. Does a stationary observer have to store everything that passes, or visit many sites, to get the best possible reading? **Four local memory modes suffice.** After $k$ of $N$ ticks the best probability of reading an equally likely sign is exactly

$$
 \boxed{\displaystyle
 P_k=\tfrac12+\tfrac12 f^2\big[f+\sqrt2(1-f)\big],\qquad f=k/N .}
$$

One schedule works for **any chosen stopping tick** $1\le k\le N$. At half a circuit the optimum is $0.650888348$ and after one circuit it is one. The schedule need not know the stopping time. The final readout can disturb the memory. This is a guarantee for one terminal decision, without a claim that every prefix can be read successively on the same trial.

## 1. What the port sees

Here $N$ counts sites. [R591 Signs](../Draft-R591/Signs.md) used that letter for the reference count, which here is always two. Four distinguishable bosonic rails $x=p,q,r,s$ pass a single site together, one bin per tick per rail. The bins are orthogonal. A cyclic shift advances them without dispersion or mixing. The port can address all four rails at that site. Its only input at tick $j$ is the four bins now arriving. No output reaches an unvisited bin or returns before the decision. There is no other copy, correlated phase standard or side channel. Internal memories and controls start independent of the sign and origin. A measurement can be adaptive and use arbitrarily large private memory for the upper bound.

For each rail the populated mode has creation operator

$$
 A_x^\dagger=N^{-1/2}\sum_{j=0}^{N-1}\rho_x^j b_{xj}^\dagger,\qquad
 |\rho_x|=1,\quad \rho_x^N=1 .
$$

All orthogonal inputs are vacuum. The known phase progressions obey $\rho_p/\rho_q=\rho_r/\rho_s$, the rail version of the equal difference $p-q=r-s$. The absolute phases $z_x$ acquired by an unknown common translation obey the same identity $z_p/z_q=z_r/z_s=e^{i\theta}$. Apart from a global factor, the state is

$$
 |\Psi_\sigma(\theta)\rangle=\tfrac12\sum_{h=1}^2
  (-i)^{h-1}e^{ih\theta}\big(|0,h\rangle+i\sigma|1,h-1\rangle\big),
 \qquad |i,j\rangle=|i,1-i,j,2-j\rangle_{p,q,r,s}.
$$

The sign $\sigma=\pm1$ has equal prior probabilities. The result is both the **uniform-average optimum** in $\theta$ and the **worst-case optimum** over an unknown common phase. In the latter case the worst case is taken after averaging the two equally likely signs at each fixed phase. An unknown uniform cyclic start gives the same average whenever the common winding difference is nonzero modulo $N$. Indeed averaging the character $(\rho_p/\rho_q)^j$ kills the only inter-sector coherence, whose charge difference is one. If that character is trivial, a cyclic shift alone does not implement the assumed phase average. A known or biased phase distribution may allow a different optimum.

## 2. Why no one-way receiver can do better

Even a receiver allowed to store all $4k$ input modes has only the reduced state of the first $k$ bins per rail. An adaptive instrument up to that tick is a quantum channel on this prefix, including all classical records. Its final binary effect therefore pulls back to an effect on the prefix. The same argument covers stopping early with a decision required by tick $k$. Discarding inconclusive trials changes the problem.

Split each $A_x^\dagger$ into normalized plane modes inside and outside the prefix. The coefficients are $\sqrt{f}$ and $\sqrt{1-f}$. At $k=N$ the outside term is absent. Different rails remain orthogonal on both parts. Tracing the outside is exactly four independent vacuum losses with equal transmission $f$, even for the rail containing two identical quanta. All other prefix modes are vacuum. By [R591 Aperture](../Draft-R591/Aperture.md) this gives the displayed upper bound after common averaging. The worst-case success of any one policy cannot exceed its average.

## 3. A coherent update at one site

At tick $t=0,\ldots,N-1$ act on each rail separately. Write $m_t$ for its local memory mode, initially vacuum, and $o_t$ for the outgoing bin. In the one-particle amplitude convention, equivalently on Heisenberg annihilation operators, use

```math
 \begin{pmatrix}m_{t+1}\\ o_t\end{pmatrix}
 =\frac{1}{\sqrt{t+1}}
 \begin{pmatrix}\rho\sqrt t&1\\ -\rho&\sqrt t\end{pmatrix}
 \begin{pmatrix}m_t\\ b_t\end{pmatrix}.
```

The rows are orthonormal. The first step stores the incoming bin exactly. The passive bosonic lift conserves particle number and acts on a repeated creation operator by the same linear substitution on each factor. In particular a two-particle input is not approximated by a two-level occupation cutoff.

By induction,

$$
 m_k=\frac{\rho^{k-1}}{\sqrt k}\sum_{j=0}^{k-1}\rho^{-j}b_j .
$$

This row is the normalized prefix mode up to the phase $\rho^{k-1}$. Each outgoing row is orthogonal to that occupied input profile, hence carries only vacuum. More directly, an incident amplitude $\rho^t/\sqrt N$ meets memory amplitude $\sqrt{t/N}\rho^{t-1}$ and cancels exactly at the outgoing bin. This is a statement about the occupied subspace and holds for its coherent superpositions and Fock states as well. Thus the stationary memories retain everything relevant in the prefix. They have the same reduced state as the four transmitted modes in section 2 up to rail phases. The phases of the two amplitudes in each fixed $h$ sector agree because the two rail phase differences are equal. A common phase between sectors may change, which the readout ignores.

## 4. What to measure, including partial arrivals

Count the total signal number $a$ in $p,q$ and total reference number $b$ in $r,s$, without resolving the rail within either pair. Their probabilities, identical for both signs, are

```math
 \Pr(a,b)=f^a(1-f)^{1-a}\binom{2}{b}f^b(1-f)^{2-b},
 \quad a\in\{0,1\},\quad b\in\{0,1,2\}.
```

With $a=1$ write $|i,j\rangle_b=|i,1-i,j,b-j\rangle$. In each two-dimensional sector $h=1,\ldots,b$ use the relative measurement with eigenvectors

$$
 (|0,h\rangle_b\pm i |1,h-1\rangle_b)/\sqrt2 .
$$

Guess fairly on the one-dimensional edges and whenever a pair is absent.

| Arrival | Conditional success | Reason |
|---|---:|---|
| $a=0$ or $b=0$ | $1/2$ | No sign after averaging the common origin |
| $a=1,b=1$ | $(1+1/\sqrt2)/2$ | One lost reference leaves two aligned coherence contributions |
| $a=1,b=2$ | $1$ | Both occupied sectors give the sign exactly |

For one surviving reference the two-dimensional interior sector has probability $3/4$ conditional on $(a,b)=(1,1)$. Its unnormalized diagonal entries are both $3/8$, and its upper off-diagonal is $-i\sigma/(2\sqrt2)$ after common averaging. Each edge has probability $1/8$. Thus the interior alone succeeds with probability $(1+2\sqrt2/3)/2$. Counting both edges gives the table. For all three arrivals the two sector vectors at opposite signs are orthogonal. The weighted sum gives $P_k$. These measurements are optimal for the average because they measure the positive and negative subspaces of the difference of the sign states. For a binary effect $0\le E\le I$, the maximum of $\mathrm{tr}(E(\rho_+-\rho_-))$ is the sum of the positive eigenvalues.

Every effect used here commutes with the surviving common phase rotation. Loss into vacuum is covariant under that rotation. Consequently the success of this **same** policy equals $P_k$ at each fixed common phase, attaining the worst-case upper bound too. Independently averaging the two pair phases removes the sign completely. Then every receiver succeeds with probability $1/2$.

## 5. A quantitative failure mode

Let the actual progression be $e^{i\omega_x}$ and program the mixer for $e^{i\widehat\omega_x}$. Write $\delta_x=\omega_x-\widehat\omega_x$. The memory amplitude and intensity for one incident quantum are

$$
 \lambda_x=\frac{e^{i(k-1)\widehat\omega_x}}{\sqrt{Nk}}
     \sum_{j=0}^{k-1}e^{ij\delta_x},\qquad
 \eta_x=|\lambda_x|^2=
 \frac{\sin^2(k\delta_x/2)}{Nk\sin^2(\delta_x/2)} .
$$

At exact tuning take the continuous value $k/N$. For $k\ge2$ the first positive zero is $2\pi/k$ radians per tick. A single tick is insensitive to slope. If all detunings agree, the new memory-only optimum is the opening formula with $f$ replaced by $\eta$. The optimal receiver with fully known rail progressions can always retune. The loss described here is specific to actually discarding the mismatched outgoing bins.

**Unequal detunings.** A stronger prediction holds when the four transmissions differ. Write

$$
 Z=\lambda_p\overline{\lambda_q}\lambda_s\overline{\lambda_r},
 \qquad w=(\eta_r+\eta_s)/2 .
$$

The optimal memory success after calibrating the relative phase and the success with unchanged relative Y bases are respectively

```math
 \begin{aligned}
 P_{\rm opt}&=\tfrac12+\tfrac12|Z|\,[w+\sqrt2(1-w)],\\
 P_Y&=\tfrac12+\tfrac12\mathrm{Re}(Z)\,[w+\sqrt2(1-w)] .
 \end{aligned}
```

To verify this, trace the unavailable outputs separately in each rail. In the two transmitted-reference sectors the lower off-diagonals of the sign difference are $iZ\eta_s/2$ and $iZ\eta_r/2$. Losing a low reference from the first sector or a high reference from the second contributes to the same surviving lower off-diagonal, respectively $iZ(1-\eta_s)/\sqrt2$ and $iZ(1-\eta_r)/\sqrt2$. The square root accounts for the two identical quanta on one side of each coherence. No other sign difference survives the common phase average. Each Hermitian block has eigenvalues equal to plus and minus the magnitude of its off-diagonal. A phase calibration aligns all three blocks. Fixed Y uses only their imaginary parts. A zero in **any one** rail destroys the entire invariant sign in the memories, even with the other three rails perfectly collected.

## 6. Four qubits of coherent memory between ticks

The retained signal pair contains at most one quantum, giving three occupation states. The reference pair contains at most two, giving six states. Of these $3\cdot6=18$ combinations the two extreme three-particle occupations $|0,0\rangle_2$ and $|1,2\rangle_2$ never occur. They would require all three particles to be retained from an absent initial column. Every other occupation can be obtained by deleting particles from an occupied column.

Consequently the entire memory between completed ticks fits isometrically into **16 dimensions, or four qubits**, independent of the number of sites. The same encoding works at every tick. One can decode it locally before a tick, apply the four splitters, and re-encode the memory afterwards. This requires temporary registers during the tick. For $`0<k<N`$ the common-phase and sign average is diagonal and strictly positive on all 16 allowed states. Indeed the input average is the uniform mixture of the four occupied columns, and loss with $`0<f<1`$ gives positive probability to every deletion. Hence 16 is also necessary for a lossless isometric encoding of this full support. It need not be necessary for the binary decision alone. At full capture the averaged rank drops to four. The size of the timing control is a separate cost.

## 7. Checks and resources

[The local simulation](collector.py) uses statevector Aer on CPU, with level-2 compilation into single-qubit gates and controlled NOTs. The [recorded output](collector.txt) has no sampling error model or hardware data.

* A four-by-four two-qubit gate embeds the one-excitation splitter. For $N=4,\ldots,8$ the circuit reproduces 220 complex prefix amplitudes, including 25 first zeros. A vacuum component fixes the phase convention for this transfer calibration only. The sign experiment uses precisely three particles. Two compiled swap operations were represented by output-wire permutations. Ignoring those permutations initially gave zero memory amplitude at the first tick in two controls. The replay explicitly restores output order before embedding each gate.
* A separate 12-qubit first-quantized simulation uses $N=4$. Each particle has a rail bit and a three-bit slot label for the memory, the four bins and three padding values. The two reference particles are symmetrized and undergo identical single-particle transformations. The code traces all nonmemory slots and maps the symmetric pair back to physical Fock coordinates. All 32 input states and four stopping ticks were checked. The four-point phase grid averages every relevant nonzero harmonic exactly. Both signs, the unknown common shift, independent shifts, all arrival counts, the fixed Y effects and the optimum from diagonalizing the reduced differences were tested.
* An independent NumPy calculation uses direct single-particle retained and lost amplitudes instead of the update circuit. It checks 256 unequal detuning settings and the separate sector contributions to both predictions.

| Ticks out of four | Best joint decision | Fixed relative Y | Independent phases |
|---:|---:|---:|---:|
| 1 | 0.540958130 | 0.540958130 | 0.500000000 |
| 2 | 0.650888348 | 0.650888348 | 0.500000000 |
| 3 | 0.810374391 | 0.810374391 | 0.500000000 |
| 4 | 1.000000000 | 1.000000000 | 0.500000000 |

The physical construction uses four local mode memories and four two-mode operations per tick, plus the final joint measurement. The controller has to count ticks, know the progressions, preserve phase coherence and set the varying mixing ratios. The simulation registers address an entire input for verification. The receiver itself couples only the passing modes to the memories. The final measurement and the memory ranks are evaluated from the reduced matrices. No autonomous device, driving-energy budget, implementation of the readout under strict local conservation, noisy hardware or relativistic field detector has been demonstrated. The theorem concerns this single traversal and access model.

