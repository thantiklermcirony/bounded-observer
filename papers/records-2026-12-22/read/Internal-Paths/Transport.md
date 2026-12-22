[All studies](../../ORDER.md) · [Original source](../../collection/Internal-Paths/Transport.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One moving particle can compare two paths and leave a signed record

[Comparison to realise](../One-Proof/README.md) · [Earlier moving clock](../Locality/Walk.md) · [Dense calculation](../../collection/Internal-Paths/transport.py) · [Results](../../collection/Internal-Paths/transport.txt)

A particle enters a fork. Each rail acts on a different part of its internal state. Where the rails meet, the particle writes $+1$, $-1$ or $0$ on a stationary pointer. A failed passage writes zero and counts in the average. One fixed Hamiltonian does the splitting, the transformations, the recombination and the writing.

For two words $A=A_d\cdots A_1$ and $B=B_d\cdots B_1$ of $n\times n$ contractions, pad either word by identities as needed. Write $\tau(A)=\mathrm{tr}(A)/n$. **The pointer mean at a specified finite time is exactly**

$$
G(A,B)=\mathrm{Re}\big(\tau(A)\overline{\tau(B)}\big).
$$

There is also an unsynchronised version. For a particular path length and a uniformly unknown time within one period, the mean is exactly $G/2$. The factor is independent of both words. Neither version conditions on the clock position or on success.

The physical input is substantial. Each letter must be available as a **coherent amplitude** with a consistent relative phase on the two rails. This construction supplies the clock and routing in a finite model. It does not convert an arbitrary instrument given only by its classical results or quantum channel into that stronger resource.

## 1. The graph and its initial state

Use layers $j=0,\ldots,N$ with $N\ge m=d+3$. There is one mobile excitation with two rails $a=0,1$, a route label $f=0,\ldots,d$ and two $n$-level data registers. The live route is $f=0$. A failure at letter $r$ occupies a distinct mode $(a,r)$ on its own rail. The stationary pointer has three states, labelled $0,+1,-1$ modulo three. The total dimension in this sector is

$$
6(N+1)(d+1)n^2 .
$$

Prepare the particle at layer zero, rail zero, live route. The data state is $I_{n^2}/n^2$ and the pointer is zero. This preparation uses a definite launch position and clean labels. It requires no auxiliary coherent beam or entangled reference outside the graph.

Each link acts between consecutive layers. It has a forward unitary $U_j$ on the labels and the pointer, with the reverse hop its adjoint. Only one link touches the pointer. A forward matrix element is a hopping amplitude from one mode to another in the next layer. The two live rails mix at the fork and the junction. Between them every operation is confined to a single rail. This is locality on a specified graph. A dense internal matrix can still require many connections at one crossing.

| Crossing | Forward transformation |
|---|---|
| $1$ | Real splitter $`S=2^{-1/2}\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)`$ on the rail. |
| $r+1$ for $1\le r\le d$ | Mix the live and fresh failure modes on each rail using the dilation below. Bypass all other modes. |
| $d+2$ | Apply $S$ to the two live modes only. |
| $m=d+3$ | Increment the pointer modulo three on live rail zero. Decrement it on live rail one. Leave it unchanged on every failure route. |
| $m+1$ through $N$ | Propagate without changing any labels. |

The pointer value is already present after crossing $m$. There is no externally timed final pulse, basis rotation or feedback. Inspecting the prescribed pointer observable is the readout.

**One apparatus for a finite menu.** If all words of length at most $d$ over an alphabet $\Sigma$ including identity are needed, add a stationary pair of letter labels at each of the $d$ stations. Replace its link by

$$
\widetilde U_{r+1}=\sum_{x,y\in\Sigma}|x,y\rangle_r\langle x,y|\otimes U_{r+1}(x,y).
$$

Here $U_{r+1}(x,y)$ is the link for the two selected letters. The orthogonal blocks make this unitary. Every classical program is conserved in both hopping directions and leaves no indication of which rail was occupied. One Hamiltonian now accepts the whole menu through its initial conditions. This costs $d$ additional cells with $|\Sigma|^2$ settings each, multiplying the total Hilbert space dimension by $|\Sigma|^{2d}$. The calculation below works within individual program sectors.

## 2. Why the losses do not imitate interference

Let $C=A_r\otimes I$ on rail zero or $C=I\otimes B_r$ on rail one. On the ordered pair of routes $(0,r)$ within that rail choose

```math
J(C)=
\begin{pmatrix}
C & \sqrt{I-CC^\dagger}\\
\sqrt{I-C^\dagger C} & -C^\dagger
\end{pmatrix}.
```

The roots exist by contraction. A singular value decomposition gives $`C\sqrt{I-C^\dagger C}=\sqrt{I-CC^\dagger}\,C`$, which cancels the off-diagonal blocks of $J(C)J(C)^\dagger$. Its diagonal blocks are identity. Each gate acts nontrivially on just one data register and its route modes.

In a forward product the fresh failure mode starts empty, so the live amplitude after a crossing is precisely $C$ times its previous value. Every failed component bypasses later forward gates. The backward evolution is reversible and can undo a failure. Section 3 proves that this causes no extra term in the readout.

Put $L=A\otimes I$ and $R=I\otimes B$. For a pure data input $v$ the two live components immediately before writing are $K_\pm v$ with $K_\pm=(L\pm R)/2$. The failed components occupy mutually orthogonal routes. Writing copies the live signs into orthogonal pointer states while retaining the rail labels. Thus the pointer is diagonal after discarding the particle. On the stated mixed input

$$
p_\pm=\frac{\mathrm{tr}(K_\pm^\dagger K_\pm)}{n^2},\qquad
p_0=1-\frac{\mathrm{tr}(A^\dagger A)+\mathrm{tr}(B^\dagger B)}{2n}.
$$

Indeed $K_+^\dagger K_++K_-^\dagger K_-=(L^\dagger L+R^\dagger R)/2\le I$. The trace of $R^\dagger L$ factors into $\mathrm{tr}(A)\overline{\mathrm{tr}(B)}$, so $p_+-p_-=G$. Dividing by $p_++p_-$ would change the quantity being tested.

## 3. The clock is part of the Hamiltonian

Take $\hbar=1$, $\omega>0$ and

$$
H=\omega\left[NI-\sum_{j=1}^N\sqrt{j(N+1-j)}
\left(|j\rangle\langle j-1|\otimes U_j+
|j-1\rangle\langle j|\otimes U_j^\dagger\right)\right].
$$

Write $V_0=I$, $V_j=U_j\cdots U_1$ and $D=\sum_j|j\rangle\langle j|\otimes V_j$. In $D^\dagger H D$ every link has identity in place of $U_j$, since $U_jV_{j-1}=V_j$. Hence on each occupied layer the data and pointer have **exactly** the forward product $V_j$ applied to the launch state, even with an arbitrary number of reverse hops.

The remaining path matrix equals $\omega(NI-\sum_{\ell=1}^N X_\ell)$ on the symmetric subspace of $N$ auxiliary bits, with $X_\ell$ the flip of bit $\ell$. This is a calculation of the path propagator. No such bits are needed in the graph. The uniform unit vector of strings with $j-1$ ones has $N+1-j$ upward neighbours per string, with $j$ predecessors at each destination. Normalising gives the coefficient $\sqrt{j(N+1-j)}$. The flips commute, so the amplitude at layer $j$ is

$$
c_j(t)=e^{-iN\omega t}\sqrt{\binom Nj}
(i\sin\omega t)^j(\cos\omega t)^{N-j}.
$$

The spectrum consists of $2k\omega$ for $k=0,\ldots,N$, and the launch mean energy is $N\omega$ in this convention. At $`t_*=\pi/(2\omega)`$ the last amplitude is one. The full output then occupies layer $N$ with no residual clock uncertainty.

At any time the reduced pointer probabilities in order $0,+,-$ are

$$
(1-F(t),0,0)+F(t)(p_0,p_+,p_-),\qquad
F(t)=\sum_{j=m}^N\binom Nj x^j(1-x)^{N-j},
\quad x=\sin^2(\omega t).
$$

Tracing the orthogonal layer states removes cross terms. The score mean is $F(t)G$, with no contribution from an unfinished or failed path.

## 4. What if the observer has no clock reading?

**A window.** For $`|\omega(t-t_*)|\le\delta`$, put $r=N-m+1$. An unfinished trajectory in the binomial formula requires at least $r$ missing successes. A union bound over subsets of size $r$ gives $1-F\le\binom Nr\delta^{2r}$. For $N=8$, $m=5$ and $\delta=1/5$, the mean differs from $G$ by at most $14/78125=0.0001792$ throughout the window. This holds for any sampling distribution supported there.

**No time stamp.** Choose $N=2m-1$. Complementing the successes now exchanges the finished and unfinished events, without a tie. Thus

$$
F(t+\pi/(2\omega))=1-F(t).
$$

Uniform sampling over any full period $\pi/\omega$ gives $\mathbb E[S_{\rm pointer}]=G/2$. Scoring the same three outcomes as $0,+2,-2$ then gives an unbiased estimate of $G$ on each trial. Equivalently the period average of the prepared state commutes with $H$ and has the same signed mean. The ensemble is specified by the launch and time averaging. An arbitrary stationary state need not have this property.

**Unknown sampling law.** For a matched graph with identity words on both rails the ideal signed mean is one at transfer. If the two runs share the same distribution of launch-to-read delays, their means are $\bar F G$ and $\bar F$. Their ratio recovers $G$ when $\bar F>0$. This is an identity of population means. At small $\bar F$ the ratio is sensitive to statistical error.

## 5. A dense test with genuine losses

The [replay](../../collection/Internal-Paths/transport.py) uses $\omega=1$ and

```math
A_1=\tfrac15\begin{pmatrix}3&-2\\4&3/2\end{pmatrix},
\quad A_2=\mathrm{diag}(1,i/2),\qquad
B_1=\tfrac15\begin{pmatrix}3&2i\\4i&3/2\end{pmatrix},
\quad B_2=\mathrm{diag}(-1/2,-i).
```

Each matrix has singular values $1,1/2$. The two normalised traces are $3/10+3i/40$ and $-3/20-3i/20$. All four failure routes receive positive probability. The exact distribution at transfer is

$$
(p_0,p_+,p_-)=(39/64,107/640,143/640),\qquad G=-9/160.
$$

The program diagonalises the complete 648-dimensional Hamiltonian and evolves all four launch columns. It compares the full output, including failure amplitudes, with a separate direct product calculation. With nine edges the dimension is 720. Summing the density matrices projected onto each degenerate energy space gives the unsynchronised mean $-9/320$. The [two clocks](../One-Proof/Counterexample.md) compared separately with identity give $1/2$ and zero at transfer. These are independent numerical checks of the algebra. No physical trials were performed.

Run `python transport.py` with Python 3.10 or later and NumPy. The [saved output](../../collection/Internal-Paths/transport.txt) records the tested values. Numerical tolerances are $2\times10^{-11}$ for pointer and spectral checks and $6\times10^{-8}$ for the transfer amplitudes affected by square roots near zero.

## 6. Physical price and scope

* The largest hopping strength is $\omega\sqrt{\lfloor(N+1)^2/4\rfloor}$. Holding it below a fixed budget $J$ requires $`t_*\ge\pi\sqrt{\lfloor(N+1)^2/4\rfloor}/(2J)`$. The record is reversible. At $\pi/\omega$ it has been erased by the return. The early response is generally small but nonzero.
* The graph uses clean routes, two tracial registers, coherent access to the letters and a calibrated real splitter. An extra phase $e^{i\phi}$ multiplying the entire second word changes the mean to $\mathrm{Re}(e^{-i\phi}\tau(A)\overline{\tau(B)})$. Common complex conjugation leaves the original score unchanged. A hidden environment distinguishing the live rails can erase interference. Relative path control is a physical assumption even without an outside phase reference.
* Replacing $H$ by $H+\Delta H$ changes the mean of the unit-norm score by at most $`2|t|\|\Delta H\|`$ at a fixed time, by integrating the difference of the two unitary propagators and bounding the two terms in the expectation. The calculation supplies no fabrication tolerance or preparation mechanism for a particular laboratory.
* The gates for the entire intended alphabet must be supplied. The construction establishes finite realisability under these resources. It does not derive access to those resources from the exchange law, select a unique dynamics, or provide an irreversible memory.
