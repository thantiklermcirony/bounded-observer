# A fractional gate under slow and rapid controls

**Daniel John Murray · Bounded Observer R447 · Synthetic calculation**

[Main theorem](Main.md) · [Echo](Echo.md) · [Visible error estimate](Action.md) · [Python](root.py) · [Transcript](root.txt)

In one test the examiner applied $X$ to the port before each of 192 visits, then measured the two-qubit laboratory in the Bell basis. The probability of $\Phi^-=(|00\rangle-|11\rangle)/\sqrt2$ was **0.27571069** for fresh independent noise and **0.00066181** for the repeated gate. With a slow sequence on the same two devices, the difference for every terminal event stayed below **0.0045** at all 192 prefixes. The rapid sequence spends a control budget that grows with the number of visits.

## Four calculations

The port and workspace start in $\Phi^+=(|00\rangle+|11\rangle)/\sqrt2$. The code uses $\lambda=0.4$ and either $p=\lambda/N$ or $p=(1-e^{-2\lambda/N})/2$. It compares these states after each laboratory control $V_j$ and the indicated noise step.

1. **Fresh.** On the laboratory density matrix apply the mixture of identity and port $Z$ with flip probability $p$ at every visit.
2. **Rounded.** Apply the same mixture only at multiples of $L=\lceil N/B\rceil$, with flip probability $s=(1-(1-2p)^L)/2$. At an incomplete block no noise from that block has been applied.
3. **Conditioned.** Start a private register in a pure superposition of the $B$-bit words of weight at most $k$. Amplitudes are the square roots of their conditional Bernoulli probabilities. At each completed block apply $W$, which flips phase according to the first bit and rotates that bit to the end.
4. **Repeated gate.** Start with the same conditioned register and apply the same spectral root $G=W^{1/L}$ every visit. This implements a closed unitary with no count of elapsed visits.

The final two computations propagate full joint amplitudes throughout. Partial traces at each step are diagnostics and do not affect the next step. The transcript columns round, truncate and root give the largest trace distances between successive calculations in this list. Total compares fresh noise directly with the repeated gate. The maxima can occur at different visits. The last column gives the sufficient sum bound in [Main](Main.md), with values above one marked as vacuous.

## How the root is computed

Only $m=\sum_{a=0}^k\binom Ba$ words are allocated. For example $B=96,k=2$ uses 4,657 coordinates. Rotation breaks the register into cycles. At fixed port bit, a cycle of length $h$ acts by $|j\rangle\mapsto a_j|j+1\bmod h\rangle$ with $a_j=\pm1$. Set $\phi=0$ for a positive product of the signs and $\phi=\pi$ for a negative product. Its eigenangles before wrapping are $\theta_l=(2\pi l+\phi)/h$, and an eigenvector has entries

```math
h^{-1/2}\left(\prod_{r<j}a_r\right)e^{-\mathrm i j\theta_l}.
```

This follows by advancing one position and checking the closing sign. The code uses a diagonal phase and a Fourier transform on each cycle. Wrap the angles into $(-\pi,\pi]$ **before** dividing by $L$. In particular the eigenvalue $-1$ uses $+\pi$. The program checks $L$ repeated root applications against the direct bit permutation on a complex test vector. For $m\le32$ it also builds the full matrices and checks unitarity, the power identity and the phase range.

## Controls and checks

The slow sequence divides the run into four successive parts. It uses $V_j=\exp(-\mathrm i\theta P_j)$ with $P_j$ successively $X\otimes X,Y\otimes Z,X\otimes I,Z\otimes X$. Taking $\theta=2\arcsin(0.2/(2N))$ gives $`\sum_j\|V_j-I\|=0.2`$. With $B=24,k=2$ and the linear law, the private dimension stays at 301.

| Visits | Block length | Maximum fresh versus repeated distance |
|---:|---:|---:|
| 71 | 3 | 0.004401 |
| 193 | 9 | 0.003925 |
| 767 | 32 | 0.004264 |

For the direct comparison at $N=192$, $B=24$, $k=2$ and $p=0.4/192$, the slow sequence gives 0.004493. The rapid choice $V_j=X\otimes I$ gives 0.275060 and spends $`\sum_j\|V_j-I\|=384`$. Even allowing a workspace-only unitary at each visit cannot make this a fixed budget, since the port changes from $|0\rangle$ to the orthogonal $|1\rangle$. With an even number of $X$ operations, the fresh $\Phi^-$ probability equals the odd parity probability $(1-(1-2p)^N)/2$ since $X$ and $Z$ commute up to sign. This is the explicit terminal test above.

The code checks the three error contributions separately. For the block state $\Phi_j$ and repeated state $\Psi_j$ it checks the vector estimate before dropping the negative sum of squared increments from the proof. With $A_j=\sum_{i\le j}\delta_i$, $`\delta_i=\|V_i-I\|`$, and conditioned next-bit marginal $\bar s\le s$, this is

```math
\|\Psi_j-\Phi_j\|\le
2\sqrt{\bar s}\left(3A_j+A_j^2-\sum_{i\le j}\delta_i^2
+\mathbf 1_{L\nmid j}(1+A_j)\right).
```

It also checks the linear-in-marginal visible bound in [Action](Action.md). With idle controls the two joint trajectories agree at block ends, and with $k=B$ the reduced states there agree with fresh noise. Taking $k=0$ exposes the error from omitting every nonzero script. These finite checks concern the stated preparation and controls. The uniform claim rests on the mathematical estimates.
