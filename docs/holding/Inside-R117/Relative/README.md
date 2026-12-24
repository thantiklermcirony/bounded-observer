[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R117/Relative/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Two different speeds can carry one reusable quantum record

**R117 · 25 December 2026 · Finite model and conditional theorems**

[Energy test](Energy.md) · [Matrix checks](../../../../papers/records-2026-12-25/Inside-R117/Relative/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R117/Relative/check.txt)

Two distinguishable carriers form one device. Either one can carry the slower, two-state excitation. A balanced comparison reveals something about which assignment they have. A repair operation exchanges energy between them and returns the unknown qubit to its exact original encoding. Neither carrier alone can return that qubit. There is a version in which **no fixed protected subsystem survives the family of comparisons**, even if the reader waits until the end of an arbitrarily long, fully reported sequence before repairing the record.

The counterexample separates the energy that a device compares from the energy that it conserves. All controls below are finite energy-conserving gates. Fresh blank registers are explicitly consumed. The model assumes mode access, a selected momentum band, coherent interaction between the two carriers and a known delay. It does not supply a field apparatus or a cost-free perpetual memory.

## 1. An exact test for the extra degree of freedom

Let $Q$ be the total free Hamiltonian of all carriers, with projectors $\Pi_E$. The path selectively delays a part with Hamiltonian $H$ satisfying $[H,Q]=0$. The resolved, irreversible port has one Kraus operator $K_b$ per result, commuting with $Q$, and $F_b=K_b^\dagger K_b$. The input is an unknown pure state encoded by an isometry $W$. A time-covariant recovery may use a finite reference initially independent and returned exactly. It must restore the same encoding, including any entanglement with an outside system.

The [energy test and proof](Energy.md) give a necessary and sufficient condition. For each result $b$ there must be a scalar probability $p_b$ such that

$$
 \boxed{W^\dagger\Pi_E F_b W=p_b W^\dagger\Pi_E W\quad\text{for every }E.}
 \tag{1}
$$

When this holds, the reader can use a controlled unitary that commutes with $Q$. No reference is needed. The criterion compares the **entire distribution** of total energies before and after conditioning on an outcome. Equal conditional means alone are too weak.

If $H=Q$ and the first effect is an injective function of $H$, one occupied energy follows immediately. If there are two compared speeds and $F_0$ distinguishes them, let $P_s,P_f$ denote their projectors. Then (1) is equivalent to

```math
 W^\dagger\Pi_E P_sW=p\,W^\dagger\Pi_E W,\qquad
 W^\dagger\Pi_E P_fW=(1-p)W^\dagger\Pi_E W .
 \tag{2}
```

For $`0<p<1`$, **both speed subspaces in each occupied total energy must have dimension at least $\mathrm{rank}(\Pi_E W)$**. This follows by taking ranks. It is sharp. Orient a copy of the map $\Pi_E W$ isometrically inside each subspace and add the copies with amplitudes $\sqrt p,\sqrt{1-p}$. The sum over energies has the required Gram matrix. The condition permits two local energies because the relative degree of freedom supplies their difference.

## 2. The smallest balanced example with two separate carriers

Set $\hbar=1$ and the selected momentum magnitude to one. Both carriers $A,B$ have three states, a slow doublet $|s,0\rangle,|s,1\rangle$ of energy 1 and a fast singlet $|f\rangle$ of energy 2. These are the values of two linear dispersions on one frozen band. For instance one can take a single momentum mode on each of two equal periodic lines with a common momentum unit. This avoids assuming that localized packets of unequal speed remain together. The interaction addresses whole modes. Let $H=H_A$ and $Q=H_A+H_B$. Use the entire four-dimensional shell of energy 3. Its two assignments are

$$
 |L,j\rangle=|s,j\rangle_A|f\rangle_B,\qquad
 |R,j\rangle=|f\rangle_A|s,j\rangle_B,\qquad
 W|j\rangle=(|L,j\rangle+|R,j\rangle)/\sqrt2 .
$$

There is only one copy of the qubit. Tracing out either carrier gives an erasure channel with probability $1/2$. For instance two orthogonal logical inputs have trace distance $1/2$ at A alone. No individual carrier supplies exact recovery. In this shell the rank bound is saturated. For two separate carriers with one nondegenerate compensating energy label per assignment up to local multiplicity, each product of the paired multiplicities must be at least two. Thus the local dimensions are at least $2+4$ in the asymmetric case with a two-state carrier, or $3+3$ if neither has dimension two. The balanced construction minimizes the larger local dimension.

For loading, use a degenerate source qubit and prepare the carriers in $W|0\rangle$. Swap the source into the code in the energy-3 shell. The source leaves in $|0\rangle$. The initial $W|0\rangle$ is obtainable by a balanced rotation of $|L,0\rangle,|R,0\rangle$ from the first assignment. Logical coherence need never be maintained between different total energies.

### A complete collision

1. Supply two fresh energy-degenerate qubits $F,G$ in $|00\rangle$. Apply a Hadamard to $F$, then the operation $\exp[-i(aQ+\kappa Z_F H_A)]$, then a second Hadamard to $F$. Choose $a=2\pi,\ \kappa=\pi/6$. Both path durations are positive. The common free evolution is identity for these energies.
2. Copy $F$ into $G$ by a controlled bit flip and release $G$ irrevocably to the environment. The remaining label $F$ is a classical record. The two branch operators are $K_0=\cos(\kappa H_A)$ and $K_1=-i\sin(\kappa H_A)$. Their respective amplitudes on $L,R$ are $(\sqrt3/2,1/2)$ and $-i(1/2,\sqrt3/2)$. The first port has probabilities $3/4$ and $1/4$ on the two assignments. It distinguishes them statistically.
3. Each port occurs with probability $1/2$ on the encoded state. Conditional on $F$, rotate the assignment pair $(L,j),(R,j)$ by $+\pi/12$ in port 0 or $-\pi/12$ in port 1, identically for both $j$. In the second port also multiply by $i$ if desired. These real rotations take the corresponding normalized vectors to $(1,1)/\sqrt2$. They mix the local energies while preserving the sum exactly. Extend the rotations by identity on the other shells.

The output is the original code, uncorrelated with the flag and with the discarded registers. In either branch the slow probability of A changes by $1/4$ in repair, compensated by B. All steps commute with total free energy. One may combine them as a fixed scattering unitary with a fresh pair of blank inputs. The released qubit is never used again. Tracing it before repair or after the remaining controlled gate gives the same accessible state.

**Cost.** For $N$ single-cycle restorations with fixed settings there are $2N$ blank degenerate qubits supplied, $N$ retained flags and $N$ released copies. Each retained flag has entropy one bit, independent of the unknown input. In a purification the copies can remain entangled with the flags. Irreversibility here means loss of access. A closed finite unitary on all copies could undo the process. Reusing the finite carriers does not replenish the blank tape. No temperature or heat cost is assumed. The selected gate and blank supplies are resources. No external clock state with coherence between free energies is borrowed. Any finite product of these gates can be used as one fixed collision, with the discard deferred to its end since $G$ never returns. The product is unitary within each total energy. A Hermitian logarithm may be taken separately in each such block, so a finite generator commuting with free energy exists. This is a gate model. Realizing a momentum-selective delay, synchronizing arrivals or switching interactions in a localized apparatus is an additional physical problem.

## 3. A fixed comparison always leaves an algebraic escape

For a single two-speed comparison in this shell, (2) gives $`P_sW=\sqrt p\,V_s`$ and $`P_fW=\sqrt{1-p}\,V_f`$ for orthogonal isometries $V_s,V_f$. Identifying $V_s\psi$ and $V_f\psi$ with $|s\rangle\otimes\psi$ and $|f\rangle\otimes\psi$ makes every function of $H_A$ act only on the first factor. Thus an abstract unaffected factor for this **one comparison** is mathematically unavoidable. The physical carriers individually need not realize it. It is important to distinguish this factorization from an accessible spare copy of the input.

A stronger challenge is to remove even the common algebraic escape. Permit different calibrated energy-conserving mixers, chosen after encoding, and report which one was used along with the port. All the comparisons below still delay A alone with the same two speeds. We now require repair even after a reported sequence without intermediate corrections.

## 4. Four settings with no common unaffected factor

Use the basis of the symmetric code followed by the antisymmetric complement, so $W=\binom{I}{0}$ in these coordinates. The basis change from these coordinates to physical assignment coordinates is $`T=2^{-1/2}\begin{pmatrix}I&I\\I&-I\end{pmatrix}`$. For a two-by-two unitary $U$, apply the following mixer in physical coordinates before the collision and its inverse afterwards,

```math
 M_U=\frac{1}{\sqrt2}\begin{pmatrix}I&U^\dagger\\ U&-I\end{pmatrix}T^\dagger.
```

It sends $W\psi$ to the physical pair $(\psi,U\psi)/\sqrt2$. It commutes with $Q$ since it acts in the shell. In code coordinates the slow-minus-fast observable becomes

```math
 A_U=\begin{pmatrix}0&U^\dagger\\ U&0\end{pmatrix}.
```

Up to a branch phase each resulting Kraus operator is $a I+b A_U$ for real $a,b$ equal to the half-sum and half-difference of the corresponding port amplitudes after removing the phase. Every port is recorded. Use

$$
 U=I,\quad i\sigma_x,\quad i\sigma_y,\quad i\sigma_z
$$

with the ordinary Pauli matrices. These choices give four pairwise anticommuting Hermitian involutions. Their products over the sixteen subsets, in fixed order, form an orthogonal basis of complex four-by-four matrices. Indeed each nonempty product changes sign under conjugation by some generator, so has trace zero. Distinct products are orthogonal by taking their relative product. The only operator commuting with all four settings is scalar. Since each first effect is a nonconstant affine function of its involution, the same holds for the port effects. **There is no common hidden tensor factor or unused invariant subspace in this entire shell.**

Yet every reported finite word of results and settings is exactly recoverable, as proved next. A setting can be supplied as a classical two-bit degenerate control and leaves unchanged. Write $D_U=\mathrm{diag}(I,U)$ and $R_b$ for the assignment rotation in Section 2 with its optional branch phase. After the complete mixed comparison including its inverse mixer, the immediate repair is $M_U^\dagger D_U R_b D_U^\dagger M_U$. Indeed the vector before unmixing has the form $D_U$ acting on the original assignment pair with its port amplitudes. A mixer that merely applies $D_U$ before the pulse would commute with the delay and give no new test. The off-diagonal blocks of $M_U$ are essential. For deferred repair use the recorded word to select a unitary on the same shell. A fixed finite history limit admits a finite table. No claim of a fixed-size reader for unbounded deferred histories is needed.

**What the second comparison can measure.** For an encoded input the two first ports at settings $i,j$ both firing with no intermediate repair have joint probability $1/4+g_{ij}/16$ in the four-setting example. This follows from the calibrated first effects $I/2+A_i/4$, $W^\dagger A_iW=0$ and the calculation in Section 5. Thus identical settings give $5/16$ and distinct ones give $1/4$. This observable correlation survives despite exact logical recovery.

The reporting assumption matters. For instance take settings $I$ and $i\sigma_x$ with a hidden random choice and keep only the common first-port label. The cross compression of the two first-port operators is $a^2 I+b^2 i\sigma_x$, which is nonscalar. Input states orthogonal in the computational basis have overlapping outputs across these indistinguishable alternatives. Exact repair fails.

## 5. The threshold between one comparison and a sequence

Consider **any** family of dichotomic speed assignments in a single energy shell of dimension $2k$, with unknown code dimension $k$. Each setting $i$ has a Hermitian involution $A_i$, the difference of its two spectral projectors. Both speeds participate at each setting. Assume one calibrated port with distinct strictly positive amplitudes at the two speeds. Take all branch operators after a common phase to be real affine functions of $A_i$, as above.

**Theorem.** Exact repair of every reported history of lengths one and two, without intervening recovery, is equivalent to the following pair of relations,

$$
 W^\dagger A_i W=c_iI,\quad |c_i|<1,\qquad
 A_iA_j+A_jA_i=2g_{ij}I.
 \tag{3}
$$

These relations suffice for every finite reported history. A zero-probability history can be ignored.

**Necessity.** Perfect repair of an outcome word with operator $D$ implies $W^\dagger D^\dagger D W$ is scalar by (1). The first-port effect is nonconstant affine in $A_i$, giving the first relation. In code and complement coordinates, $A_i^2=I$ and equal block dimensions imply

```math
 A_i=\begin{pmatrix}
 c_i I & s_i U_i^\dagger\\ s_i U_i & -c_i I
 \end{pmatrix},\qquad s_i=\sqrt{1-c_i^2},
```

where $U_i$ is unitary. The lower-left block divided by $s_i$ is isometric, hence onto. The off-diagonal equation fixes the bottom block. Put $`B=\{A_i,A_j\}`$. Direct multiplication makes $B$ block diagonal. Its two blocks are unitarily equivalent via $U_i$. Denote the upper block by $B_{11}$.

At the first setting use $K=aI+b A_i$ with $a>|b|>0$. Since the second first-port effect is nonconstant affine in $A_j$, exact repair of the pair forces scalar compression of $K A_j K$. Use $A_i A_j A_i=B A_i-A_j$ to obtain

$$
 W^\dagger K A_j K W=(a^2-b^2)c_j I+b(a+b c_i) B_{11}.
$$

The coefficient is nonzero. Thus $B_{11}$ is scalar and so is $B$, proving (3).

**Sufficiency.** The real span of $I,A_1,A_2,\ldots$ is preserved by $X\mapsto(aI+bA_i)X(aI+bA_i)$ using (3). Starting with $I$ and working backwards through any reported history shows its effect belongs to this span. Its compression is scalar. The normalized branch is an isometry on the encoded input and can be undone by a unitary in the same shell. This proves the assertion. The matrix $g$ is positive semidefinite because the square of any real linear combination of the $A_i$ is its $g$-norm squared times the identity.

**Four settings are minimal in this four-dimensional shell** if one requires all reported words to be recoverable and the comparisons to generate the full matrix algebra. With $r$ involutions obeying (3), repeated swaps using $A_i A_j=-A_j A_i+2g_{ij} I$ reduce every product to a linear combination of at most $2^r$ ordered products of distinct indices. At most eight independent products are possible with three settings. Four achieve all sixteen as above.

For one setting, the assignment is invisible to a suitable logical factor. For several settings, exact repeatability can instead give **Clifford relations between comparisons while two distinct speeds remain**. This algebra acts on the chosen comparisons. No spatial metric or universal field equation follows from it.

## 6. A coherent example spanning two total energies

The energy-3 example needs no coherence across distinct total energies. To check the distinction, keep A unchanged and take B with four labels $f_j,s_j$ of energies $2+\delta_j,1+\delta_j$, where $\delta_0=0,\delta_1=3$. Replace the assignment vectors by

$$
 L_j=|s,j\rangle_A |f_j\rangle_B,\qquad
 R_j=|f\rangle_A |s_j\rangle_B.
$$

The offsets are internal energy shifts in B. The logical basis states now have total energies 3 and 6. The same balanced code and the same two assignment rotations give exact recovery, including a superposition of the two total energies. The common duration $2\pi$ removes the deterministic free phase. A source with logical energies $0,3$ can transfer its state to blank carriers in $W|0\rangle$ by a swap on resonant basis vectors. The source returns to zero. Any inter-energy coherence originated in the input. A loses coherence on tracing B, while B gets a perfect qubit only with probability one half and a dephased one otherwise. Neither alone is sufficient.

Here the two total-energy weights persist through every flag. The rotations exchange **local** energy inside each shell. Mixing the total energies to restore a distorted distribution is excluded by (1). The claim of a scalar common commutant in Section 4 pertains to the single shell, since a conserved total energy itself commutes with every allowed closed gate.

## 7. Reproduction and scope

Run `python -B check.py` with NumPy and assertions enabled. The test constructs the full two-carrier gates with flag and released qubit, checks conditional restoration, tests the two-energy version and checks the four-setting algebra and reported words. These are matrix checks. The universal results above are written arguments. There is no experimental claim or claim of priority.
