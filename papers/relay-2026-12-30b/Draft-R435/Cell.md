# A mixed detector that uses every sign

**Daniel John Murray · Bounded Observer R435 · 30 December 2026 · Written derivation**

[Guide](README.md) · [Earlier detector](../Draft-R434/Selector.md) · [Nine coefficients](Small.md) · [Matrices](matrix.py) · [Transcript](matrix.txt) · [Reverse experiment](reverse.py) · [Transcript](reverse.txt)

A pointer can be almost completely mixed. Its many internal configurations supply the different rates. One parity constraint lets the observer read their combined effect.

## 1. One chosen axis

Use the static finite quantum model of [R434](../Draft-R434/Gate.md). The actual Hamiltonian $H$ acts on $n$ known spins and a finite hidden system. The fixed candidate $K$ acts only on the spins. The error we will bound is

```math
 \mathcal E(T)=\sup_{\|X\|_{\rm op}\le1}
 \|e^{iTH}Xe^{-iTH}-e^{iTK}Xe^{-iTK}\|_2
```

over active operators, with normalized Hilbert–Schmidt norm on the full system. This is a trace prediction criterion. No worst case over hidden preparations is implied. Put $D=H-K$ and let $P$ be one singleton Pauli. Supply the full counterterm $-K$, a sign spin $s$, and $h$ pointer spins. In units where the minimum inspection time is 1 set
$$
 B=\sum_{j=1}^h b_j Z_j,\quad R=\prod_{j=1}^h X_j,\quad
 G_P=D+B(P-Z_s),\qquad
 F_P=\frac{(I+R)(I+PZ_s)}4 .
$$
The two factors in this projector commute. All added generator terms act on at most two spins if $K$ contains only field and pair terms. This assumes the necessary connections. It puts no metric on their locations. It does require separate spins and an accurately set generator.

In the forward experiment the launch is uniform on $F_P$, which has one quarter of the total dimension. This is a uniform mixture of product states in local measurement bases. Choose uniformly among pointer $X$ strings with an even number of minus signs, correlate a fair sign with the measured axis, and leave everything else maximally mixed. This preparation has an entropy deficit of two bits. Read red for $R=-1$. An additional test of $P Z_s$ allows the stronger event of leaving $F_P$. It commutes with the pointer readout. Call the latter probability $\ell_P(t)$.

## 2. Why the signs give the correct answer

In the pointer $Z$ basis, $R$ exchanges each sign string $z$ with its complement $-z$. Each such two-dimensional space is invariant under the generator, with $B$ equal to a Pauli $Z$ times $g_z=\sum b_j z_j$. Conditioned on the pair, the pointer starts in its symmetric state. Thus the forward experiment is exactly an equal mixture of the detectors in [R434](../Draft-R434/Selector.md) with full cancellation and no reference qubits. Exchanging the two strings changes the sign of $g_z$ without changing the probability. Repeated magnitudes retain their multiplicities.

The average readiness used in the proof is
$$
 r(t)=\mathbb E_z\sin^4(2t g_z)
 =\frac{3-4\prod_j\cos(4tb_j)+\prod_j\cos(8tb_j)}8.
$$
[Parity.lean](Parity.lean) proves the expectation formula and a lower bound. With [nine pointer spins](Small.md) we have $1\le |g_z|\le2$ and $r(t)>1/16$ throughout $1\le t\le65535$. One additional sign spin brings this to ten auxiliary spins **for one fixed axis**. The R434 device also chose the axis internally. Here a parallel test assigns each axis to its own replicas. The two hardware counts describe different services.

Suppose $r(t)\ge\gamma$, $0<|g_z|\le g_{\max}$, $K$ has spectral diameter at most $\kappa$ and $m$ is a positive integer. Fix $0<\epsilon<2$ and $T_0>0$. Call a prediction bad if some $|T|\le T_0$ has $\mathcal E(T)>\epsilon$. The [R434 transfer bound](../Draft-R434/Selector.md), applied first at each magnitude and then averaged with multiplicity, gives
$$
 \frac1{3n}\sum_P\ell_P(t)\ge
 \delta=\frac{\gamma\epsilon^2}
 {24 n(m+\kappa T_0)^2 C(2g_{\max}T_0/m)^2},
 \qquad C(u)^2=(2+u)^2+u^2.
$$
Every odd parity outcome leaves $F_P$. The bound requires a **common time** across the axes, or a suitable common distribution independent of the settings. It makes no lower-bound claim for any one axis in isolation. When $D$ acts only on the hidden system, $F_P$ is invariant. The coupling vanishes on the subspace $P=Z_s$ and the residual evolution leaves it invariant. No red is possible.

## 3. Starting outside

For any projector $F$ of normalized rank $q$ and unitary $U$, write $\tau$ for normalized trace. The two crossing weights are equal,
$$
 \tau((I-F)UFU^\dagger)=q-\tau(FUFU^\dagger)
 =\tau(FU(I-F)U^\dagger).
$$
Thus the test which starts uniformly **outside** $F_P$ and checks for entry sees red with probability $\ell_P(t)/3$. It has initial deficit $\log_2(4/3)$ bits. In both cases the tested system by itself is maximally mixed. Tensor $F_P$ with an all-zero test on $k$ idle flag spins and prepare the uniform complement of this joint event. Then $q=2^{-k-2}$, the deficit is $-\log_2(1-q)$ and the signal is $q\ell_P(t)/(1-q)$. Padding an already prepared detector with independent flags would give a different experiment.

The signal goes to zero with the deficit. [A joint constraint](Label.md) avoids paying separately for every cell. It explains how a large number of individually uninformative devices can participate in one informative test.
