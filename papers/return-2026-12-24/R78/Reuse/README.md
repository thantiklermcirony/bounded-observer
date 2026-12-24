# Can one measurement check the previous one?

**R78 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Finite battery result](../Terminal/README.md) · [Lean](Reuse.lean) · [Compiler](Lean-log.txt) · [Calculation](check.py) · [Results](results.txt)

Prepare an energy eigenstate, let the meter act repeatedly, record one sign on each pass, then read the energy. There is no measurement of the signal in a rotated basis.

**Three passes suffice to identify the entire ideal two-outcome qubit instrument**, up to an unknown phase origin and reflection, provided each pass applies the same independent instrument to the signal alone. A fourth pass gives a test of that assumption with an explicit error margin.

The qualification matters. A single three-level battery can store the phase **between** the signal and the battery. A second construction reproduces the same bit and energy statistics for arbitrarily many passes, including secret phase changes, although the signal alone has zero coherence after every pass. To distinguish these constructions, transfer only the signal to a separate meter.

## 1. What to measure

Use the conventions of [Terminal](../Terminal/README.md). The high and low energy states have $X$ signs $+1,-1$. $Z$ exchanges them and $Y=-iZX$. For the completely positive maps of the two recorded signs write
$$
E=M_++M_-,\qquad D=M_+-M_-.
$$
The sum $E$ is trace preserving. A letter $D$ means include that pass's sign in the product. A letter $E$ means ignore it, while still operating the meter. Read words from left to right in time.

For input sign $x=\pm1$, let $m_x$ be the mean sign product and $n_x$ its mean after multiplying by the final energy sign $t$. Form the observable matrix

```math
L_w=\frac12
\begin{pmatrix}
m_++m_-&m_+-m_-\\
n_++n_-&n_+-n_-
\end{pmatrix}.
```

For independent identical passes this is the upper left block of the composed maps in Pauli coordinates $`(I,X\,|\,Z,Y)`$. For example the word $DE$ uses $ED$ in matrix order. No intermediate energy is measured.

The **ideal data** needed for identification are

| Word | $L_w$ |
| --- | --- |
| $E$ | $\mathrm{diag}(1,1/2)$ |
| $D,DE,ED,DDD$ | zero for each |
| $DD$ | $\mathrm{diag}(1/4,-1/4)$ |
| $DED$ | $\mathrm{diag}(3/16,-1/16)$ |

Only six preparation and stopping choices are needed, the two energy signs at each of lengths one through three. Randomize the stopping decision and keep it inaccessible to the meter. Use the whole data set to check the other products too.

The two-pass prediction is especially simple. The mean of $s_1s_2$ is $1/4$ and that of $s_1s_2 t$ is $-x/4$. A positive correlation in the records comes with a signed reversal in the energy response.

## 2. Why these seven matrices suffice

**Assumptions.** The two input eigenstates and terminal energy test are trusted. The only system passed between uses is one qubit. Each use is the same pair of quantum operations, with no shared memory, feedback, drift or postselection. A choice of common phase convention is harmless. We require no particular Hamiltonian or battery for this identification theorem.

### First recover the unmeasured directions

In the stated basis write real matrices

```math
E=\begin{pmatrix}U&V\\ W&F\end{pmatrix},\qquad
D=\begin{pmatrix}0&B\\ C&G\end{pmatrix}.
```

The single-pass data fixed $U$ and the zero block. Write $P=\mathrm{diag}(1/4,-1/4)$ and $K=\mathrm{diag}(3/4,1/4)$. The other five matrices give
$$
BC=P,\quad VC=BW=0,\quad BGC=0,\quad BFC=PK.
$$
Both $B,C$ are invertible, so $V=W=G=0$ and $FC=CK$. The two columns of $C$ are the independent coherence directions written by the first pass. What seems to remain free is their angle and length.

### Positivity fixes the angle

Write $`F=\begin{pmatrix}u&v\\w&z\end{pmatrix}`$. Its eigenvalues give trace 1 and determinant $3/16$. Complete positivity of $E$ requires
$$
(u-z)^2+(v+w)^2\le1/4.
$$
To see this, take the unnormalized Choi matrix $J_T=\sum_{ij}|i\rangle\langle j|\otimes T(|i\rangle\langle j|)$ of $T=E$. On $|+,-\rangle,|-,+\rangle$ both diagonals are $1/4$ and the squared off-diagonal magnitude is $[(u-z)^2+(v+w)^2]/4$. The minor must be nonnegative. But the left side of the inequality is also
$$
(\mathrm{tr}F)^2-4\det F+(v-w)^2=1/4+(v-w)^2.
$$
Thus $v=w$. The two eigenvectors are orthogonal. Choose a phase origin around $X$ to put them along $Z$ and $Y$, allowing signs in their coefficients. Now
$$
E=\mathrm{diag}(1,1/2,3/4,1/4),\qquad
D(I)=A Z,\quad D(X)=-B_0 Y,\quad D(Z)=a I,\quad D(Y)=b X.
$$
At this point only $aA=bB_0=1/4$ is known about the gains.

### Positivity also fixes both lengths

Use normalized Bell vectors $|T\rangle=(I\otimes T)(|++\rangle+|--\rangle)/\sqrt2$. Direct expansion gives
$$
J_E|Y\rangle=0,\qquad
\langle X|J_D|Y\rangle=\tfrac12[i(a-A)+(b-B_0)].
$$
Indeed $J_E$ has weights $(5/4,1/4,1/2,0)$ in the order $I,X,Z,Y$. Both $J_E+J_D$ and $J_E-J_D$ are positive. Their expectations on $|Y\rangle$ sum to zero, so both vanish there. A positive matrix annihilates any vector with zero expectation. Hence $J_D|Y\rangle=0$, forcing $a=A$ and $b=B_0$. The measured products give $|a|=|b|=1/2$.

This recovers both $M_\pm=(E\pm D)/2$, including the full signed response

```math
D^*(H)=a\{Z,H\}/2-ib[Z,H]/2
```

for every Hermitian qubit operator. A half-turn of the phase convention can set $a>0$. Complex conjugation still reverses $b$ without changing the table. The absolute ratio $|b/a|=1$ follows from the measured table and the instrument assumptions.

**Optional orientation test.** Insert a trusted signal rotation $\exp(i\phi X/2)$ between two passes. It conserves energy. Then

```math
L_{DD}(\phi)=
\begin{pmatrix}
a^2\cos\phi&ab\sin\phi\\
ab\sin\phi&-b^2\cos\phi
\end{pmatrix}.
```

A known quarter turn fixes the sign of $ab$. Without a trusted sense of rotation the conjugation ambiguity remains.

## 3. Realization and resource accounting

For an explicit realization use a battery with levels $0,1,2$, amplitudes $(1/2,1/\sqrt2,1/2)$ and a fresh degenerate pointer initially at zero. The operator $K_s$ vanishes away from the two pairs it exchanges.
$$
|+,0,0\rangle\leftrightarrow|-,1,1\rangle,\qquad
|-,2,0\rangle\leftrightarrow|+,1,1\rangle.
$$
With gap units and $\hbar=1$, evolve for $2\pi$ under $H_{\rm free}+(I+K_s)/4$. Apart from a common phase the unitary is $I-K_s^2-iK_s$. Read the pointer in the sign basis of the matrix with zero diagonal and upper right $i e^{i\theta}$. Contraction with the input battery and tracing its output gives precisely the diagonal $E$ above and $A=a=\cos\theta/\sqrt2$, $B_0=b=\sin\theta/\sqrt2$. The table uses $\theta=\pi/4$.

There is a prediction for every longer run without intervening rotations. An odd number of signed letters gives the zero block. For $2d$ signed letters in a word of length $n$, pair each signed letter with the next in order, using each letter once. Let $g$ count ignored passes inside those pairs. Then

```math
L_w=\mathrm{diag}\big(a^{2d}(3/4)^g,\;(-b^2)^d(1/4)^g(1/2)^{n-2d-g}\big).
```

Indeed each signed letter switches between the diagonal and coherence subspaces. Each ignored pass multiplies the current direction by its eigenvalue under $E$.

For independent aligned batteries one run of length three consumes three prepared slots, each with mean energy one, and three clean pointer bits. These counts describe the construction. They do not establish a minimum energetic cost or include preparation and reset work.

Only **relative** phase matters. Replacing each slot by amplitudes $u_n e^{in\psi}$ with the same $\psi$ rotates all axes together. Independently uniform phases instead erase both pair readings. Averaging the common phase leaves a joint state commuting with total energy. For three slots it is a mixture of their normalized projections onto total levels $0,\ldots,6$ with weights
$$
(1,6,15,20,15,6,1)/64.
$$
These follow by cubing $(1+2z+z^2)/4$. An energy-preserving preparation can split a packet at level $k$ into the corresponding normalized projection and leave its source at zero. This uses only superpositions within fixed total energy. The correlated mixture reproduces the table, so the table cannot establish independent preparation.

### Reusing the unchanged swap

On every branch that fires, the battery finishes at level one. Every other branch started outside the two active input states and stays outside them. With the same signal and battery, a fresh pointer sees no active input on the next pass. It gives a fair independent bit and preserves the previous energy. This remains true with intervening energy phases. The two-pass parities vanish, while the energy contrast stays $1/2$. Renewing just the pointer fails to renew the instrument.

## 4. A memory that can pass every parity test

Begin with the same size battery in the stationary level $n=1$ and an energy input. Total energy $k$ is then 1 or 2. In either sector encode a logical qubit as
$$
|+\rangle_L=|+,k-1\rangle,\qquad |-\rangle_L=|-,k\rangle .
$$
Use the same target Kraus matrices in both doublets, now acting **within** a fixed energy. On each remaining single level leave the state unchanged and return a fair sign. The resulting operation commutes with total energy. A fresh degenerate sign and Kraus label per pass allow its isometry to be completed within each sector. The battery itself is reused.

For each initial energy the encoding intertwines all outcome maps, signal energy tests and rotations about $X$. Consequently this construction reproduces every history distribution at every length, even with unannounced choices of phase. Yet the two battery labels differ, so tracing the battery leaves the physical signal diagonal in every conditioned history. Coherence survives in the relation between the two systems.

**Separating intervention.** Randomly route the signal alone to a second isolated copy with its own initial apparatus state. Block all communication of battery, records and memory between copies, with independent preparations in a common phase convention for the aligned model. For the logical implementation the transfer destroys the off-diagonal terms. For genuinely independent passes it changes nothing. Any additional shared channel defeats this inference.

| Two passes, high input | Mean $s_1s_2$ | Mean $s_1s_2t$ | Mean $t$ |
| --- | ---: | ---: | ---: |
| Fresh aligned swap meters | 1/4 | −1/4 | 1/4 |
| Same signal and spent swap battery | 0 | 0 | 1/2 |
| Fresh swap meters with output energy dephasing | 0 | 0 | 1/4 |
| Reused logical battery | 1/4 | −1/4 | 1/4 |
| Logical implementation with signal-only transfer | 0 | 0 | 1/4 |

## 5. What finite errors allow

**A controlled failure of uniqueness.** Add an independent random $X$ flip before and after every fresh swap, retaining coherence fractions $p,q$ respectively. Use flip probabilities $(1-p)/2$ and $(1-q)/2$. The read gains become $p/2$ and the write gains $q/2$ at the balanced setting. Each inter-pass gap sees only $pq$, since the attenuations commute with all phase rotations. At the ends the initial state and final test are diagonal. Every allowed sequence therefore agrees for
$$
(p,q)=(0.64,1),\quad (0.8,0.8),\quad (1,0.64).
$$
Only the middle example has equal read and write coefficients. Such examples can lie arbitrarily close to the ideal data. Exact identification at the positivity boundary cannot be used as exact certification from noisy data.

**A finite-error prediction for pass four.** Write $L_j$ for the block with $j$ consecutive signed letters. For any fixed real four-dimensional transfer matrix $`D=\begin{pmatrix}A&B\\C&G\end{pmatrix}`$ define
$$
A=L_1,\quad R=L_2-A^2=BC,\quad T=L_3-A^3-AR-RA=BGC.
$$
If $R$ is invertible, block multiplication gives
$$
L_4=L_2^2+ARA+AT+TA+TR^{-1}T.
$$
This identity is independent of positivity. In operator norm, if $`\|L_1\|,\|L_2-P\|,\|L_3\|\le e=0.01`$, put $r=1/4+e+e^2$ and $f=e+e^3+2er$. Then $`\|R\|\le r`$, $`\|T\|\le f`$ and the least singular value of $R$ is at least $1/4-e-e^2$. Thus

```math
\|L_4-I/16\|\le e(1/2+e)+e^2r+2ef+
\frac{f^2}{1/4-e-e^2}<0.0064.
```

Use simultaneous uncertainty bounds on the true blocks, with the fourth pass held out. A violation rules out the fixed qubit description under the stated input and readout controls. Passing this test still admits the logical battery.

## Replay

Run **python -B check.py** with NumPy and assertions enabled. The calculation starts with the 12-dimensional Hamiltonian. It verifies 126 parity blocks through six passes, the phase controls, the fixed-energy mixture, both reuse models, the gain ambiguity and the held-out identity. These are calculations, with no laboratory observations.

Run **lean -j4 -DwarningAsError=true Reuse.lean** with the project's Mathlib path. Lean checks the real block identification, spectral data, scalar positivity implications, orientation formula, fourth-pass algebra, noise arithmetic and selected resource identities. The Choi and physical implementation arguments are written proofs. The quantum matrix calculations are independent numerical checks.
