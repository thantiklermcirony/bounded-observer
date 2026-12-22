[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Cycles/Signed.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which interaction lets a reader learn while giving everything back?

[Digital obstruction](Recovery.md#4-exact-return-on-infinitely-many-sizes-forces-a-constant-record) · [Three-size digital reader](Phase.md) · [Hamiltonian proof](../../collection/Inside-Cycles/Dual.lean) · [Polynomial proof](../../collection/Inside-Cycles/Rigidity.lean) · [Clock bound](../../collection/Inside-Cycles/Duration.lean)

A probe can record a phase proportional to $1/n$ and return the entire incoming state, for every $n$. Two capabilities make the difference in the model below. The probe can reverse the sign of the simultaneous interaction between two overlapping pairs. The reader can physically exchange the two outer carriers conditional on the probe. Removing either capability in the specified way forces every exactly reusable finite reader to give a constant record on an infinite list of sizes.

**Exact return and exact identification have different costs.** One pulse suffices for exact return with an informative probability. Perfectly distinguishing neighbouring large sizes requires a growing interaction time, even if the apparatus can use any number of the digital gates for free.

## 1. The signal and the probe

Use the three labelled modes of the [renewal experiment](../Inside-Matter/Renewal.md#2-why-the-old-state-survives) at one site. Let $A$ test the singlet on 23, $B$ the singlet on 12, and $S$ exchange carriers 1 and 3. There is a singlet in 23 and an arbitrary incoming state on 1, with all external partners untouched. Call this placement $U$ and the exchanged placement $V=SU$. Put $x=1/n$. The two contractions give

$$
AU=U,\quad BU=xV,\qquad AV=xU,\quad BV=V.
$$

It follows that on the span of these placements, for all incoming states together,

$$
K=A+B-I=xS .
$$

This identity is restricted to the reachable space. On the common kernel of $A$ and $B$, $K=-I$. That space must stay unoccupied. The two contractions act identically on the arbitrary incoming information, so a proof on the placement index also protects the outside correlations.

Let $X,Y,Z$ denote the probe Pauli matrices. Use units $\hbar=1$ and let $g$ include the coupling scale. Define

$$
H=gK\otimes Z,\quad P_\pm=(I\pm S)/2,\quad
C=P_+\otimes I+P_-\otimes X.
$$

Equivalently $C$ applies $S$ only when the probe is in the minus eigenspace of $X$. Because $XZX=-Z$, $C^2=I$ and $S^2=I$,

$$
CHC=gxI\otimes Z,\qquad
C e^{-itH} C=I\otimes e^{-igtxZ}.
$$

[Dual.lean](../../collection/Inside-Cycles/Dual.lean) proves the reduction and all-time matrix identity in the probe basis interchanging $X$ and $Z$. The physical evolution sets its complex exponential parameter to $-igt$. The source returns for every probe input and every duration. The $n=1$ case follows directly with $U=V$. The pulse has nonpolynomial dependence on $x$, so the finite digital obstruction remains valid.

**A binary version needs only classical feedback.** Start the probe in $|+\rangle$, the positive $X$ eigenstate. The first $C$ acts trivially. Immediately before the second one the joint state is

```math
\cos(gtx)\,U|+\rangle-i\sin(gtx)\,V|-\rangle .
```

Measure $X$, record the outcome and apply the physical exchange on minus. Both branches return the source exactly. The minus probability is $\sin^2(gt/n)$, strictly decreasing with $n$ for fixed $`0<gt\le\pi/2`$. A coherent final control is useful when retaining the phase for further processing. The classical alternative still requires the signed interaction and a real exchange operation. A change of names alone cannot put a particle back in its original mode.

## 2. A normal form for every finite exact-return reader in this model

Start in $U$ with a fixed finite workspace. Allow the digital gates of [Recovery](Recovery.md), including controlled $A,B$ reflections and controlled $S$. Add a finite sequence of pulses

$$
\exp[-iK\otimes G_j],\qquad G_j=G_j^\dagger .
$$

Each $G_j$ acts on the workspace and includes duration and strength. It can differ at every step. Independent workspace gates may intervene. A finite tree of outcome-dependent choices, durations and stops is covered by deferring measurements, retaining every history and making the $G_j$ block diagonal, using zero on idle branches. A time-varying pulse with commuting workspace generators integrates to a single $G_j$. Different pulses need not commute. The analysis assumes finitely many such stages, independent of the true size. It does not cover general continuously driven noncommuting controls inside a pulse, arbitrary operations on the carriers, postselection, or an unbounded stopping time.

**Claim.** Suppose the reader restores the source with certainty on infinitely many distinct positive integers $n$. It then restores it for all sizes. The final purified workspace signal is exactly reproducible by a workspace-only circuit with the same pulses replaced by $e^{-ixG_j}$ and with fixed intervening gates. It is also reproducible with the opposite signs and potentially different fixed gates.

**Proof.** For $n>1$ write $b=\sqrt{1-x^2}$ and $D'=(V-xU)/b$. In the ordered directions $U,D'$,

```math
A=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
B=\begin{pmatrix}x^2&xb\\xb&b^2\end{pmatrix},\qquad
S=\begin{pmatrix}x&b\\b&-x\end{pmatrix}.
```

Write the spectral projections of $G_j$ as $E_{j,\lambda}$. Each pulse is the sum of terms

$$
P_\sigma\otimes E_{j,\lambda}\ e^{-i\sigma\lambda x}
\qquad (\sigma=\pm1).
$$

Every path from $U$ back to $U$ uses an even number of off-diagonal factors on the placement index. Those factors contain $b$, so replacing $b^2$ by $1-x^2$ leaves polynomial coefficients. Group equal frequencies. The workspace vector in the returned sector is

$$
F(x)=\sum_{\omega} p_\omega(x)e^{-i\omega x}
$$

for finitely many real frequencies, with vector polynomials $p_\omega$. These are unnormalized branch amplitudes. Keeping the branches avoids divisions by probabilities.

Exact return says $`\|F(x)\|^2=1`$ on a set accumulating at zero. The squared norm has a real-analytic continuation to the entire real line by the displayed formula, so this equality is an identity. Distinct exponential frequencies are linearly independent over polynomials. To isolate one frequency $\omega$ in a zero sum, apply $\prod_{\nu\ne\omega}(\partial_x+i\nu)^{d+1}$ for a common upper bound $d$ on polynomial degree. Each other term is killed, and every surviving factor acts invertibly on polynomials multiplying $e^{-i\omega x}$.

The zero-frequency part of the squared norm is therefore

```math
\sum_\omega \|p_\omega(x)\|^2=1
```

as a polynomial identity. Each real and imaginary coordinate is bounded on the entire real line and thus constant, the step formalized by [ClosedRun.constant](../../collection/Inside-Cycles/Rigidity.lean). Normalization leaves no amplitude outside $U$ at any physical size.

Now substitute $x=1$ **in the polynomial coefficients alone**, keeping the exponential argument free. The grouped coefficients are constant, so the returned vector is unchanged. At that endpoint $b=0$, all digital gates preserve $U$, and $SU=U$. Only the positive exchange sign contributes. The resulting circuit has fixed workspace gates and pulses $e^{-ixG_j}$. At the formal endpoint $x=-1$ the same argument uses $SU=-U$, giving pulses $e^{+ixG_j}$. Neither endpoint is a claim that a negative dimension exists. This proves the claim. $\square$


## 3. Two ways to lose the signal

**Only forward pulses.** Write $l_j,u_j$ for the smallest and largest eigenvalues of $G_j$ and $L=\sum_j l_j$, $M=\sum_j u_j$. The two workspace representations force every occupied frequency into

$$
[L,M]\cap[-M,-L].
$$

A nonconstant signal requires $`L<0<M`$. In particular if all $G_j$ are positive semidefinite, even allowing arbitrary on/off control and physical swaps, the only possible frequency is zero. This statement refers to the signs of the coefficients multiplying $K$. An overall energy shift of the full apparatus has no bearing on it. Likewise, a pulse using $(A+B)\otimes G_j$ in place of $K\otimes G_j$ differs by a known workspace rotation. The term $I\otimes G_j$ is a probe operation, so its phase must be tracked.

**No physical exchange at all.** Allow either sign of pulse, but the only digital operations on the source now come from $A$ and $B$. Under $x\mapsto-x$ these two projectors and $K$ are conjugated by $\mathrm{diag}(1,-1)$ on the placement index. The returned vector is therefore even. Its constant Fourier coefficients obey $p_\omega=p_{-\omega}$. If a largest positive frequency $`\omega_*`$ occurred, the coefficient at $`2\omega_*`$ in the squared norm would be $`\|p_{\omega_*}\|^2>0`$. That contradicts constant norm. The same proof works with a fixed number of unconditional swaps by replacing evenness with fixed parity. A swap conditioned on an outcome or a quantum control falls outside this second obstruction.

Together these arguments isolate the roles of sign and exchange in this pulse family. They do not say every signed schedule works. Section 1 supplies one that does.

## 4. A quantitative limit and a three-size clock

The workspace representation gives a cost bound even when arbitrary digital gates intervene. Set

$$
T=\tfrac12\sum_j(u_j-l_j).
$$

For signed pulses $G_j=g_jt_j Z$ this is $\sum_j |g_j|t_j$. Subtract the midpoint of each spectrum in the workspace representation, changing only an overall phase. The derivative of the final unit vector with respect to $x$ now has norm at most $T$ by the product rule. Two orthogonal outputs lie at spherical distance $\pi/2$ on the unit sphere with real inner product $`\mathrm{Re}\,\langle\cdot,\cdot\rangle`$. Their connecting path has length at most $T|x-y|$. Hence perfect discrimination requires

$$
T\ \ge\ \frac{\pi}{2|x-y|}.
$$

The signed probe of section 1 attains equality for a given pair. Its two final probe states have inner product $\cos(T(x-y))$. The bound is $\pi n(n+1)/2$ for $n$ versus $n+1$. This is the usual Hamiltonian discrimination geometry, as in [Aharonov, Massar and Popescu](https://arxiv.org/pdf/quant-ph/0110004#page=3), applied after the exact-return reduction. A circuit guaranteed to return only on a finite promise, such as [Phase](Phase.md), need not obey that reduction.

**Example.** To distinguish 2, 3 and 4 with exact return even outside the list, use two independent plus probes with signed pulse areas $3\pi$ and $6\pi$. Each pulse includes its exchange controls. Pairwise overlaps equal $\cos(3\pi\Delta)\cos(6\pi\Delta)$ where $\Delta$ is the difference of inverse sizes. This vanishes for $1/12,2/12,3/12$. Measure in a basis extending the three orthogonal outputs. Other sizes can be assigned one of the same labels, so the promise still matters for identification.

The total $9\pi$ is minimal for clocks of the form $\sum_k\sqrt{w_k}e^{-i\omega_k x}|k\rangle$ with $|\omega_k|\le T$, $\sum_k w_k=1$. Indeed the three required zeros set the first three Fourier moments of $z=\omega_k/12$ to zero under the weights. Thus the weighted mean of

$$
(\cos z+1/\sqrt2)(\cos z-1/\sqrt2)^2
$$

is zero by expanding in cosines of orders 1, 2 and 3. For $T<9\pi$ this expression is nonnegative and vanishes only at $\cos z=1/\sqrt2$, contradicting zero first moment. [Duration.lean](../../collection/Inside-Cycles/Duration.lean) checks the bound using a related cubic with the lower endpoint $\cos(T/12)$. This argument assumes orthogonal clock labels for the frequencies. The pairwise bound alone gives $6\pi$ for general pulse sequences on this trio when exact return is required on infinitely many sizes.

## 5. A calibration error that mimics a different size

Suppose the two interaction strengths are $g+\delta$ and $g-\delta$ and the centering term is calibrated at $g$. Conjugate $[gK+\delta(A-B)]\otimes Z$ by the same $C$. Since $A-B$ anticommutes with $S$ and $iS(A-B)=bY_{\rm source}$ in the displayed basis, the result is

$$
H'=gxI\otimes Z+\delta bY_{\rm source}\otimes Y,\qquad
(H')^2=\Omega^2 I,\quad \Omega^2=g^2x^2+\delta^2 b^2.
$$

For initial $U|+\rangle$ the probability of missing the original placement is $\delta^2 b^2\sin^2(\Omega t)/\Omega^2$. The probe reads

$$
\langle X\rangle=\cos(2\Omega t),\qquad
\langle Y\rangle=(gx/\Omega)\sin(2\Omega t).
$$

These expressions use their continuous limits at zero. A frequency estimate from $X$ alone can mistake imbalance for a different size. Checking the original placement and the second probe quadrature tests that ambiguity. Even with perfect balance, an independent calibration of $g$ or a comparison with a known reference is needed to resolve $g/n$ into its factors.

## 6. Prior work and status

[Fiurášek, Filip and Cerf, equations 10 and 14–17](https://arxiv.org/pdf/quant-ph/0505212#page=2) diagonalize the same pair of maximally entangled projectors. Equal weights give eigenvectors proportional to $U\pm V$ and eigenvalues $(1\pm1/n)/2$ for $(A+B)/2$. The overlap-dependent frequency of the sum of two projectors is familiar from [Farhi and Gutmann's analogue search, equations 8–11](https://arxiv.org/pdf/quant-ph/9612026#page=3). [Zhu, Hafezi and Grover, equations 1–3](https://arxiv.org/pdf/1607.00079#page=2) propose sign control of a many-body Hamiltonian by a probe qubit. These are precedents for the ingredients.

[Simultaneous exchange in a quantum-dot spin chain](https://doi.org/10.1103/PhysRevX.10.031006) establishes a relevant experimental capability for spins. It does not establish this entire signed reader, the available control algebra for arbitrary $n$, or the accuracy of the required operations. [Hamiltonian simulation by qubitization](https://arxiv.org/abs/1610.06546) addresses approximation at finite accuracy. Exact simultaneous evolution in this calculation is an additional physical input. Finite products of separate reflections do not inherit it by taking an approximation theorem as an equality.

The formal files establish the singlet reduction, circuit identity, polynomial constancy step and three-frequency clock bound. The extension to finite schedules of pulses, the general pairwise bound and the mismatch analysis are analytic arguments in this note. No experimental or priority claim is made.
