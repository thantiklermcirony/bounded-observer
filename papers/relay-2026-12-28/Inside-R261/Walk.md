# The fastest link and the lifetime of a signal

**R261 · A bound on everything a receding receiver can collect**

[Guide](README.md) · [Sharp rates](Rates.md) · [Fresh contacts](Ports.md) · [Replay](walk.py) · [Results](walk.txt)

The fastest path really reaches the receiver. Yet moving the source one site further back costs roughly another factor of sixteen in probability at large depth. We prove an upper bound valid at every time and a matching exponential rate even for the least favourable polarization in a homogeneous example.

## 1 · The experiment

Consider positions $x\in\mathbb Z$ with a right and a left component. The initial single excitation has norm one and support in $x\le0$. Each tick applies a two-by-two unitary matrix at each position, then translates the right component one site right and the left one site left. These local matrices are called coins. The modulus of each diagonal entry is at most $2/5$. Otherwise each predetermined coin may vary freely with position and time.

At the end of tick $t$ transfer every amplitude at

```math
x\ge b_t=L+\lceil t/2\rceil,\qquad L\in\{1,2,\ldots\},
```

into a fresh outgoing register and leave zero in its place. No outgoing register returns. This is an isometry, realizable by swapping with empty modes. Keep phases if the receiver will decode quantum information. Discarding phases gives the same cumulative first-detection probability. The instantaneous exterior of the unmeasured walk is a different experiment.

**Lifetime bound.** For every such source and every such choice of coins, including a different choice at every tick, the probability of collection by any time is at most

```math
\boxed{\qquad Q_L=4\,16^{-L}.\qquad}
```

Taking the increasing limit gives the same bound over the entire future. Every finite experiment uses finitely many sites for a finitely supported launch. The limit assumes a growing family of finite experiments or an infinite lattice and a supply of empty registers. It does not require conducting an infinite observation.

For a concrete homogeneous example use

```math
C=\begin{pmatrix}c&s\\s&-c\end{pmatrix},
\qquad c=2/5,\quad s=\sqrt{21}/5.
```

The plane-wave eigenvalues satisfy $\lambda-\lambda^{-1}=2ic\sin k$. Their group speeds have magnitude $|c\cos k|/\sqrt{1-c^2\sin^2 k}\le c$. The receiver moves at average speed $1/2$. A direct path moves at speed one. With the initial coin state chosen to go right on the first tick, that path arrives at time $2L$ with probability $c^{4L-2}$. No earlier path can arrive. The receiver therefore lies beyond the largest bulk group speed and within reach of individual links.

## 2 · Proof with a weighted norm

For $z>1$ write $D_z=\mathrm{diag}(z^{-1/2},z^{1/2})$ and

```math
\|\psi\|_z^2=\sum_x z^{2x}\|D_z\psi(x)\|^2.
```

Before removal, shifting the two outputs separates the sites without mixing like components. In these weighted variables the matrix from a single site with coin $U$ is

```math
D_z\begin{pmatrix}z&0\\0&z^{-1}\end{pmatrix} U D_z^{-1}
=\begin{pmatrix}zU_{11}&U_{12}\\U_{21}&z^{-1}U_{22}\end{pmatrix}.
```

The product of its singular values is one. Their squared sum is $2+|U_{11}|^2(z-z^{-1})^2$ by unitarity. Its largest singular value is therefore bounded by the positive $\beta(z)$ satisfying

$$
\beta-\beta^{-1}=\tfrac25(z-z^{-1}).
$$

At $z=4$ this gives $\beta=2$. Write $\psi_t$ for the surviving state and $H_t$ for the ordinary squared norm removed at tick $t$. The normalized weighted cost $`W_t=4^{-t}\|\psi_t\|_4^2`$ can only decrease. At a removed position each unit of ordinary probability costs at least $4^{-t}16^{b_t}/4\ge16^L/4$. Hence

$$
W_t+(16^L/4)H_t\le W_{t-1}.
$$

There is a better starting estimate than the worst possible $W_0$. For input supported in $x\le0$, the very first shifted coin output has squared weighted norm at most 4, since its two multipliers on ordinary squared amplitudes at $x$ are $4\cdot16^x$ and $16^x/4$. There can be no arrival at tick one. Thus $W_1\le1$. Summing proves the bound. The [Lean file](Record.lean) checks the local identities and the telescoping inequality given this scalar recurrence. The reduction of the lattice to the recurrence is on paper.

The argument also bounds an exterior snapshot at a single chosen tick with no earlier removal. It does not allow summing those snapshots as if independent. A mode can recur. See [what changes with feedback](Feedback.md).

## 3 · What an observer can learn

Let $Y$ carry inputs to the coherent record of every arrival up to a chosen time. Conservation gives the exterior channel on single-excitation density matrices

```math
\Phi(\rho)=Y\rho Y^\dagger+
\mathrm{Tr}[(I-Y^\dagger Y)\rho]\,|0\rangle\langle0|,
\qquad Y^\dagger Y\le Q_L I .
```

The zero symbol means vacuum. Put $Z=Y/\sqrt{Q_L}$. The same channel is a mixture with weight $Q_L$ of the valid channel defined by $Z$, and remaining weight $1-Q_L$ of a constant vacuum channel. Thus even with a perfect joint receiver, the trace distance between any two outputs is at most $Q_L$ times the input distance. For $K$ equiprobable messages with no prior information the chance of a correct identification cannot exceed

$$
Q_L+(1-Q_L)/K.
$$

This conclusion includes a receiver who reads the absence of a signal. It assumes one initial excitation, a common fixed device and no additional communication. Repeated preparations, a continually driven source, a moving source with its own power supply or information encoded into the coin choices need separate bounds.

For $L=4$ the lifetime bound is $1/16384$. With two equiprobable messages even the upper limit on success is about 50.0031%. The [direct propagation](walk.txt) for two input directions at the origin gives the following maxima at tick 192.

| Depth | Archive of all arrivals | Unmonitored final exterior | Lifetime bound |
|---|---|---|---|
| 2 | 0.00503766 | 1.94 × 10⁻¹² | 0.015625 |
| 4 | 8.30 × 10⁻⁶ | 6.61 × 10⁻¹⁴ | 6.10 × 10⁻⁵ |
| 8 | 6.54 × 10⁻¹¹ | 4.86 × 10⁻¹⁷ | 9.31 × 10⁻¹⁰ |

The maximizing inputs can differ by column. Raising the diagonal modulus to 0.8 gives a control outside the assumptions. At depth four the best recorded probability reaches 0.365 by tick 192. A bound detached from its coin restriction fails.

## 4 · Scope and prior work

Absorbing probability and time are established quantum-walk questions. [Yamasaki, Kobayashi and Imai](https://arxiv.org/abs/quant-ph/0205045). Fixed-wall calculations already use generating functions and eigenfunctions. [One-dimensional walks with absorbing boundaries](https://arxiv.org/abs/quant-ph/0207008). Exponentially small probabilities beyond the bulk propagation region are known for free walks. [Sunada and Tate](https://arxiv.org/abs/1108.1878). Our specific question concerns a receding detector, the cumulative archive and the weakest input polarization. We make no claim of priority.

The cut is operational. It is not an event horizon. This example shows why a fastest stencil link alone cannot decide whether leakage over the life of an edge can return an unknown message. The result does not transfer numerically to dispersive oscillators, a thermal field, a reflecting finite box or an evaporating black hole.
