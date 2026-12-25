# Can the visible register interact with something hidden?

**R166 · Two visible pulses, one common clock and a separate test for dimension**

[Overview](README.md) · [Checks](Checks.md) · [Replay](leakage.py) · [Transcript](leakage.txt)

A control can distinguish every site in a register and still miss an extra factor in its state space. There are two questions. Does the register exchange information with that factor? How large could the extra factor be?

One function of time answers the first question in the model below. It can be computed from the trace data in the overview. If separate visible pulses are available, a second method estimates the same function by applying one pulse before a wait and one after it. An interaction can disappear at a particular waiting time. We give both an exact test at two times and a finite-error bound under a bandwidth assumption.

The second question has a different answer. Arbitrarily large independent factors are invisible to all normalized equal-time trace comparisons. A separate swap of the active registers can count the total dimension under a full-trace preparation assumption.

## 1. What the comparison reads

Use the factorization certified or assumed in the [overview](README.md). The active space is $\mathcal H=\mathbb C^d\otimes\mathbb C^m$ with $d=2^n$, $D=dm$. The first factor is the visible register. The second is the multiplicity, a factor on which the reconstructed controls act as the identity. The multiplicity is part of the active space. The external reference used for trace readings lies outside both factors. We have no control over the multiplicity and need no prior value for $m$.

Write $\tau_r=\mathrm{Tr}/r$ on matrices of size $r$, $\tau=\tau_D$, $`\|H\|_2^2=\tau(H^\dagger H)`$. On the space $\mathcal V$ of active matrices use the inner product $\tau(H^\dagger J)$ and the normalized superoperator trace $`\theta=\mathrm{Tr}_{\mathcal V}/D^2`$. Let $L_A(H)=[A,H]$. The time-independent Hermitian drift $K$ is in angular frequency units. Define

$$
U=e^{isK},\qquad \mathcal U(H)=UHU^\dagger=e^{isL_K}H .
$$

Here $U^\dagger$ is the forward propagator in the laboratory. For a visible operator $A$, put $\widehat A=A\otimes I_m$. Use the Pauli axes reconstructed at the origin of time to form

$$
E=\prod_{j=1}^n\left(I_{\mathcal V}-
\frac{L_{\widehat X_j}^2+L_{\widehat Y_j}^2+L_{\widehat Z_j}^2}{8}\right).
$$

Each parenthesis keeps the identity letter at its site and kills the three Pauli letters. Indeed commutation twice with one Pauli gives four times a different Pauli, and vanishes on itself and the identity. Thus $E$ is the orthogonal projection onto the matrices commuting with every visible operation,

```math
E(H)=I_d\otimes\frac{\mathrm{Tr}_{\rm vis} H}{d},\qquad
\mathrm{rank}\,E=m^2,\qquad \theta(E)=1/d^2.
```

Evaluate the same polynomial on all the axes at time $s$ to obtain $E(s)=\mathcal U E\mathcal U^\dagger$. Our reading is

$$
\boxed{C(s)=d^2\theta(E E(s)).}
\tag{1}
$$

The [overview](README.md) explains how normalized trace words in the controls at different times are recovered from squared trace comparisons. Equation (1) is a finite linear combination of those words. With the two profiles $\sum_j X_j,\sum_j j Z_j$, each site derivation costs at most $4n-1$ letters by polynomial interpolation and local brackets. Thus the two projections together cost at most $4n(4n-1)$ letters per expanded word. This is a bound on word length. It does not bound the number of shots needed to estimate derivatives.

The reading starts at one. It equals the squared Hilbert–Schmidt norm of $E\mathcal U E$ as a map on the range of $E$, divided by $m^2$. This follows by cyclicity of the superoperator trace and $E^2=E$. In particular $0\le C(s)\le1$ and

$$
1-C(s)=\frac{d^2}{2}\theta\big((E(s)-E)^2\big).
\tag{2}
$$

## 2. What is being measured

This has a familiar interpretation in quantum information. Treating a unitary as a vector of operators and taking the linear entropy of one side gives operator entanglement. [Zanardi, *Entanglement of Quantum Evolutions*, Eqs. (3)–(6)](https://arxiv.org/pdf/quant-ph/0010074) The distance between a commutant and its evolved image reproduces this entropy in the tensor factor case. [Zanardi, *Quantum Scrambling of Observable Algebras*, Eqs. (2), (7)](https://arxiv.org/pdf/2107.01102) The relation between its initial growth and interaction strength also has a direct precedent. [Zanardi, Dallas, Andreadakis and Lloyd, *Operational Quantum Mereology and Minimal Scrambling*, Eqs. (14)–(16)](https://arxiv.org/pdf/2212.14340) We derive the identities here in the normalization of (1). The experimental question is which measurements of the specified observer give access to them.

Take an operator Schmidt expansion

$$
U=\sum_a\lambda_a A_a\otimes B_a,\qquad
\lambda_a\ge0,\quad\sum_a\lambda_a^2=1 .
$$

The two families are orthonormal for their respective normalized trace inner products. This expansion is the singular value decomposition of the coefficient matrix of $U$ in any two local orthonormal operator bases. On $I_d\otimes H$, compression of $\mathcal U$ by $E$ acts on the second factor as

$$
H\longmapsto\sum_a\lambda_a^2 B_a H B_a^\dagger.
$$

The maps $H\mapsto B_a H B_a^\dagger$ have pairwise inner products $|\tau_m(B_a^\dagger B_b)|^2=\delta_{ab}$ in normalized superoperator trace on that factor. This follows by writing the maps as $B_a\otimes\overline{B_a}$ in matrix coordinates. Squaring the norm of the compression gives

$$
\boxed{C(s)=\sum_a\lambda_a^4.}
\tag{3}
$$

Thus $1-C(s)$ is the operator linear entropy. Since at most $\min(d^2,m^2)$ coefficients are nonzero, Cauchy–Schwarz gives $C(s)\ge1/\min(d^2,m^2)$. Even one reading can give a lower bound $m\ge\lceil1/\sqrt{C(s)}\rceil$. With measurement uncertainty use a valid upper bound on $C(s)$ in that expression.

Equality $C(s)=1$ holds precisely for a product unitary. Only one Schmidt coefficient can be nonzero, and the two factors of a unitary product are proportional to unitaries by taking partial traces of $U^\dagger U=I$. This statement concerns the **operator**. For instance swapping two qubits takes any product vector to a product vector, yet the swap operator has four equal Schmidt coefficients $1/2$ by its expansion in matrix units. Its reading is $1/4$.

## 3. Exact interaction strength

Write the drift in visible Pauli strings $P$ with Hermitian coefficient matrices $B_P$ on the multiplicity,

$$
K=I_d\otimes B_I+\sum_{P\ne I}P\otimes B_P,\qquad
K_{\rm int}=\sum_{P\ne I}P\otimes (B_P-\tau_m(B_P)I_m).
$$

This definition removes all terms acting on just one side. In fact $K_{\rm int}$ is orthogonal to the space of sums $J\otimes I_m+I_d\otimes H$. Hence its norm is the distance from $K$ to the closest independent drift.

**Claim.**

```math
\boxed{-\frac14 C''(0)=\|K_{\rm int}\|_2^2
=\sum_{P\ne I}\left(\tau_m(B_P^2)-\tau_m(B_P)^2\right).}
\tag{4}
```

**Proof.** Differentiating (2), using $E'(0)=i[L_K,E]$ and self-adjointness of $L_K$, gives

$$
-C''(0)=d^2\theta([L_K,E]^\dagger[L_K,E])
=2d^2\theta(E L_K(I_{\mathcal V}-E)L_K E).
$$

The two off-diagonal blocks in the commutator are adjoints up to a sign. On $I_d\otimes H$ the block $(I_{\mathcal V}-E)L_K E$ gives $\sum_{P\ne I}P\otimes [B_P,H]$. The different strings are orthogonal. The prefactor $d^2$ converts the normalized trace on $\mathcal V$ to the average over the $m^2$ input directions of $E$. For each Hermitian $B_P$ the mean squared norm of commutation is the mean squared eigenvalue gap,

$$
\frac1{m^2}\sum_{a,b}(\beta_a-\beta_b)^2
=2\left(\tau_m(B_P^2)-\tau_m(B_P)^2\right),
$$

where the $\beta_a$ are its eigenvalues. This proves (4).

In particular $C''(0)=0$ exactly when $K=J\otimes I_m+I_d\otimes H$. In this case all propagators factor and $C(s)=1$ for every time. The result allows arbitrary interactions among the visible sites. It tests the coupling across the specified division.

## 4. Two exact times or one controlled time

If $C(s_1)=C(s_2)=1$ for two positive times of irrational ratio, then $K_{\rm int}=0$. Indeed by (2), $E$ is invariant at both times, hence also at all integer combinations by the group law. These times are dense since distinct multiples of one time come arbitrarily close modulo the other by the pigeonhole principle. Continuity and (4) finish the proof. Finite precision requires more information.

Suppose an upper bound $a$ on half the spectral width of $K$ is available. For $s>0$ with $2as<\pi$,

```math
2s^2\mathrm{sinc}^2(2as)\|K_{\rm int}\|_2^2
\ \le\ 1-C(s)\ \le\ 2s^2\|K_{\rm int}\|_2^2 ,
\qquad
\mathrm{sinc}(x)=\frac{\sin x}{x},\quad\mathrm{sinc}(0)=1 .
\tag{5}
```

To see this, diagonalize $L_K$ with eigenvalues $\nu_i$ in $[-2a,2a]$. Equation (1) becomes the weighted average of $\cos(s(\nu_i-\nu_j))$ with weights $|E_{ij}|^2/m^2$ summing to one. Replace $1-\cos x$ by $x^2\mathrm{sinc}^2(x/2)/2$. The weighted second moment of the frequencies is $-C''(0)$ and sinc decreases from one to zero on $[0,\pi]$. This proves both inequalities. The upper bound holds at every time.

For an estimate $\widehat C$ within $\epsilon$ of the exact reading, clipped to the unit interval, the corresponding interval for $`\|K_{\rm int}\|_2^2`$ is

$$
\left[
\frac{\max(0,1-\widehat C-\epsilon)}{2s^2},
\quad
\frac{\min(1,1-\widehat C+\epsilon)}{2s^2\mathrm{sinc}^2(2as)}
\right].
\tag{6}
$$

**A missed interaction.** For one visible and one hidden qubit take $K=Z\otimes Z$. The unitary $`U=\cos s\,I+i\sin s\,Z\otimes Z`$ gives $C(s)=1-\frac12\sin^2(2s)$. At $s=\pi/4$ the reading is $1/2$. At $s=\pi/2$ it is one even though $`\|K_{\rm int}\|_2=1`$. This is exactly where the lower factor in (5) first vanishes for $a=1$. A rescaling of $K$ puts a return at any single prescribed positive time.

## 5. Measuring the same quantity with two visible pulses

There is a way to bypass estimates of high derivatives if two independent visible pulses are physically available. Assume that the pulses can be applied at the ends of a common wait without altering the intended clock comparison. Finite-duration pulse errors, imperfect preparation and readout have to be accounted for in any implementation. The reconstruction of a matrix polynomial by itself gives no such gate access.

Draw $A$ and $B$ **independently** from Haar measure on the visible unitary group. An exact finite alternative draws each uniformly from the $d^2$ visible Pauli strings, including the identity. Drive the first arm at baseline for time $s$. On the second arm apply $\widehat A$, wait at baseline for time $s$, then apply $\widehat B$. The two forward paths are $U^\dagger$ and $\widehat B U^\dagger\widehat A$. Their squared full-trace overlap, using cyclicity, is

$$
p_{A,B}(s)=|\tau(\widehat A U\widehat B U^\dagger)|^2.
$$

The inverse arises in the comparison. Neither arm must reverse the drift.

**Visible pulse average.** Both sampling schemes give

```math
\boxed{C(s)=d^2\,\mathbb E_{A,B}\,p_{A,B}(s)
=\frac1{d^2}\sum_{A,B\ \mathrm{Pauli}}p_{A,B}(s).}
\tag{7}
```

For any unitary $V$, conjugation $\mathcal C_V$ has $\theta(\mathcal C_V)=|\tau(V)|^2$. This follows by diagonalizing $V$ and summing the eigenvalues on matrix units. The average of $\mathcal C_{\widehat A}$ is $E$. Indeed, Haar invariance puts every output in the commutant of all visible unitaries and the partial trace over the visible space is preserved. For the finite Pauli average, every nonidentity visible string changes sign under at least one visible Pauli. Pairing the conjugations that differ by this Pauli cancels that string. Thus independence gives

```math
\mathbb E_{A,B}\,p_{A,B}(s)
=\theta\!\left(\mathbb E_{A,B}
[\mathcal C_{\widehat A}\mathcal U\mathcal C_{\widehat B}\mathcal U^\dagger]\right)
=\theta(E E(s)).
```

The factor $d^2$ in (7) matters. At zero time a pair of Pauli choices gives one only when the two strings are identical, which occurs with probability $1/d^2$. Reusing the same Pauli for both pulses would make the scaled answer $d^2$ at zero time instead of one. Sampling independently also matters when both pulses have the correct marginal distribution.

### Shots and error

With the full-reference preparation, measure swap of the **two entire copies**, each comprising its active space and external reference. The random sign $Y=\pm1$ has conditional expectation $p_{A,B}$ in the ideal comparison. Choose a new independent pair of pulses each trial. Suppose the conditional probability of the negative sign differs from its ideal value by at most $\delta$ and trials are independent. The bound may include errors in pulse synthesis. For instance, if the realized relative unitary differs from the ideal one by at most $\gamma$ in normalized Hilbert–Schmidt norm up to phase, the two squared trace magnitudes differ by at most $2\gamma$ by Cauchy–Schwarz. This contributes at most $\gamma$ to $\delta$.

Use $\widehat C=d^2\overline Y$ clipped to $[0,1]$. With probability at least $1-\alpha$, $0<\alpha<1$, after $N$ trials,

$$
|\widehat C-C|\le
d^2\left(2\delta+\sqrt{\frac{2\log(2/\alpha)}{N}}\right).
\tag{8}
$$

Indeed the sign bias is at most $2\delta$. For an independent sign $Y$ the log moment generating function of $Y-\mathbb EY$ has value and derivative zero at zero. Its second derivative is a variance under tilted probabilities on $`\{-1,1\}`$ and hence at most one. Integrating twice gives the upper bound $t^2/2$ at real argument $t$. Independence and the exponential Markov inequality then bound either tail of the centered sample mean at distance $r>0$ by $\exp(-Nr^2/2)$. Taking both tails and clipping gives (8).

For target error $\epsilon>2d^2\delta$, a sufficient budget is

$$
N\ge\frac{2\log(2/\alpha)}{(\epsilon/d^2-2\delta)^2}.
$$

For one visible qubit, $\delta=1/256$ and $`N=16\,384`$ suffice for error $1/8$ with confidence at least $95$ percent. This is a conservative sufficient count. The factor $d^2$ magnifies systematic errors and the shot bound grows as $d^4$ at zero bias and fixed accuracy. Formula (8) applies to the pulse experiment. It does not cover the reconstruction of high derivatives from noisy path data.

## 6. Can a completely silent factor be counted?

Take any device and enlarge its active space by an independent factor of any size $h$. Replace $K$ by $K\otimes I_h+I_D\otimes H$ and all control additions by their tensor products with $I_h$, for arbitrary Hermitian $H$. Every matched-time relative propagator $V$ becomes $V\otimes I_h$. Its normalized trace is unchanged. This obstruction holds even with perfect knowledge of all the squared traces. It permits arbitrarily much extra independent motion. A measured $C<1$ witnesses coupling to a multiplicity, but cannot bound the size of a further silent factor from above.

### A different swap

Assume two independent copies of a pure full-trace preparation between the **entire active space** and the external reference. Supply the additional ability to swap just the active spaces, leaving their references untouched. For active density matrix $\rho$, this sign has expectation $\mathrm{Tr}(\rho^2)$, since $\mathrm{Tr}((J\otimes H)\mathrm{Swap})=\mathrm{Tr}(JH)$ by expanding in matrix units. The full-trace assumption gives

$$
\rho=I_D/D,\qquad
\mathbb E Y_{\rm active}=1/D=1/(dm).
\tag{9}
$$

This can be done before any motion. Exact knowledge gives the total multiplicity $m$ once $d$ has been identified. The operation must include the ostensibly hidden factor. Swapping only the visible register gives $1/d$ regardless of $m$. The ability to swap entire copies for the original trace comparison does not imply the ability to swap their active parts separately.

For the question $m=1$ versus $m\ge2$, compare the mean sign with $3/(4d)$, declaring $m=1$ above this threshold. The ideal gap to the threshold on either side is at least $1/(4d)$. If the mean sign bias is at most $\eta<1/(4d)$ and the trials are independent, either error probability is at most

```math
\exp\!\left[-\frac N2\left(\frac1{4d}-\eta\right)^2\right]
```

by the one-sided bound of Section 5. With $d=2$ and no bias, $512$ trials suffice to put either risk below $5$ percent. The costs of the two swap experiments concern different questions.

This purity test assumes uniform occupation of the whole active space. For example, a full-rank four-level density matrix with eigenvalues $x,(1-x)/3,(1-x)/3,(1-x)/3$ at $x=(1+\sqrt3)/4$ also gives purity $1/2$, the answer for a uniform two-level system. A preparation restricted to a sector can miss the rest altogether. Dimension inference therefore depends on the preparation model. Even with ideal preparation, (9) counts a factor without learning its independent Hamiltonian or proving that it is silent. Equations (4)–(6) concern that separate question of coupling.

## 7. Verification

Run `python -B leakage.py` with Python 3.10 or later and NumPy, leaving assertions enabled. The [script](leakage.py) checks eight visible and hidden dimension pairs, including unequal factors and $m=1$. It computes the projection directly from Pauli derivations, the interaction from partial traces, the operator purity by singular values and the echo by enumerating ordered pulse pairs. It also tests finite times, a return with nonzero coupling, identical probabilities with different silent factors and both swap cautions. Matrix checks use double precision. The sufficient sample budgets use rational inequalities and the elementary bound $e^4>40$. The [transcript](leakage.txt) records constructed checks only. There are no laboratory outcomes or new Lean proofs in this supplement.
