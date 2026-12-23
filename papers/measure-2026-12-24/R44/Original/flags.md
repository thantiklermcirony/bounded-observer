# A pair of flags that can be read late

Local derivation after R43. Finite quantum dynamics are assumed. The probability bounds concern a uniformly sampled read time in any sufficiently long interval. Nothing here guarantees success for an adversarially chosen time.

**Relation to the other R44 calculations.** This original grid separates every pair of labels and gives the limiting joint flag state. The [finite-window proof](../Windows/README.md) uses a different grid, controls each flag separately and reduces the required observation time. The [intermediate-sector analysis](../Intermediate/README.md) retains the original grid. The [reader](../Reader/README.md) instead adds irreversible terminal events. The [original code](flags.py) and [saved output](flags.txt) accompany this calculation.

## What the probes need

On two visible data qubits use $X_i,Z_i$ and initially $|++\rangle$ in the $X$ basis. On an arbitrary hidden space let $S,T$ be Hermitian involutions. In hypothesis C they commute. In hypothesis Q they anticommute. They appear only in the existing interaction

$$
 H_0=B/2=[Z_1(S+T)+Z_2(S-T)]/4 .
$$

A hidden reference may be entangled with the hidden inputs. The visibility convention forbids direct read access to either. The data and new flags start independently of both. Write $U(t)=e^{2\pi itH}$. Use the same phase compensation as in R43 if starting with the five-qubit R42 device. A hidden Hamiltonian commuting with both involutions factors out of the accessible statistics. We omit it for energy bounds.

Choose two flags of dimensions $m,n\ge2$. Each starts in $F_d=d^{-1/2}\sum_{j=0}^{d-1}|j\rangle$. Put $P_d=|F_d\rangle\langle F_d|$ and $Q_d=I-P_d$. Our Hamiltonian, on throughout, is

$$
 H=H_0+(X_1-I)A+(X_2-I)D,
 \qquad A=\mathrm{diag}(a_j),\quad D=\mathrm{diag}(b_k).
$$

Here $A,D$ act on different flags. The identity subtractions are physical single-flag Hamiltonians. They cannot be discarded as common phases. Use

$$
 g=1/(2\sqrt3),\quad
 a_j=g+j/(32m),\quad b_k=-g+k/(32\cdot66mn)
$$

with zero-based indices. The common baseline is exactly R43's resonant field $g(X_1-X_2)$. With power-of-two dimensions, write $j,k$ as weighted sums of binary digits. Each added term touches at most two qubits, and each flag begins as a product of plus states. This uses $O(\log(mn))$ flag qubits and assumes the coupling precision shown. Alert if the final flag test gives $Q_m\otimes Q_n$. In binary encoding this is the event that each register contains at least one minus result in its local X measurements.

## Theorem 1. One-sided readout without a timestamp

For every hidden state in C, the alert has probability zero at every time. In Q the mean alert probability over any interval $[\tau,\tau+L]$ obeys

$$
 \left|\bar P_{\mathrm{alert}}-s\right|
 \le \frac{12s}{\pi\Delta L},\qquad
 s=(1-1/m)(1-1/n),\qquad
 \Delta\ge\frac{1}{34848 mn},
$$

where $\Delta$ is the smallest separation of energies from distinct flag labels in the four-dimensional blocks below. Equal prior success by guessing Q on alert, C otherwise, tends to $(1+s)/2$. The limiting success for $m=n=64$ is 98.449707%. At any fixed dimension the bound is conservative. The apparatus can evolve for a long time before providing useful information.

### Proof under C

Simultaneously diagonalize $S,T$. On equal signs, $H_0=\pm Z_1/2$. The second data bit stays $+$ and its flag is unchanged because $(X_2-I)|+\rangle =0$. Opposite signs exchange the roles. Entanglement with hidden reference systems changes nothing, since each orthogonal hidden sector evolves independently and is traced away. In fact the alert amplitude vanishes before taking that trace.

### Proof under Q

Write $R=(S+T)/\sqrt2$, $W=(S-T)/\sqrt2$. These are anticommuting Hermitian involutions. Fix a normalized hidden-reference vector $\psi$. The following four vectors give a common orthonormal basis for the occupied subspace at every pair of flag labels:

$$
 |++\rangle\psi,\quad |-+\rangle R\psi,\quad
 |+-\rangle W\psi,\quad |--\rangle WR\psi .
$$

Any operation on the hidden factor is extended by the identity on the reference. Each $H$ block preserves this span, acting as

```math
 M(a,b)=\begin{pmatrix}
 0 & c & c & 0\\
 c & -2a & 0 & c\\
 c & 0 & -2b & -c\\
 0 & c & -c & -2(a+b)
 \end{pmatrix},\qquad c=1/(2\sqrt2).
```

The minus sign is $RW=-WR$. The initial vector is $e_0$. Thus the reduced flag matrix has entries $\langle u_\beta(t),u_\alpha(t)\rangle/(mn)$ for $\alpha=(j,k),\ \beta=(j',k')$, with $u_\alpha=e^{2\pi it M(a_j,b_k)}e_0$. This formula is independent of $\psi$. The reduced flag and external reference are in a product state under Q, because tracing the two data signs keeps only products with identical visible sign pairs and their accompanying hidden unitaries cancel on tracing out the hidden system. A purification gives the same claim for mixed initial hidden states. In C a reference may record which sector is active. The zero false-positive result still holds.

### Explicit separation

The matrix at $(g,-g)$ has levels $-3g,-g,g,3g$ from R43 or direct substitution. The diagonal perturbation has norm less than $1/8$ throughout the containing field rectangle. The eigenvalues are therefore simple, their absolute values less than one and distinct bands separated by at least $1/\sqrt3-1/4$. These estimates apply also along the interpolating paths between grid points.

For either visible axis split a normalized eigenvector as $v_++v_-$ by that X sign. The off-diagonal block joining the two sign spaces is $c$ times a unitary. Projecting the eigenvalue equation on the negative space yields $`c\|v_+\|\le2\|v_-\|`$ by the energy norm bounds. Thus $`\|v_-\|^2\ge1/33`$. Differentiating the simple eigenvalue equation gives partial derivatives in $[-2,-2/33]$ with respect to either field coordinate.

In one band, a change of $j$ by at least one contributes a shift of magnitude at least $2/(33\cdot32m)$. Any change in $k$ can compensate by less than $2/(66\cdot32m)$. If $j$ agrees and $k$ differs the gap is at least $2/(33\cdot32\cdot66mn)$. This proves the stated $\Delta$. The full norm bound also follows by decomposing the entire physical Hilbert space into such four-vector copies for an orthonormal hidden basis in Q. Under C the active two-state levels are $-a\pm\sqrt{a^2+1/4}$ or $-b\pm\sqrt{b^2+1/4}$ for the occupied sectors only. The full norm under either hypothesis is below one by the common R43 norm $\sqrt3/2$ and the same $1/8$ perturbation estimate.

### Unknown time and sharp limiting test

For nonzero $\omega$, the magnitude of the uniform average of $e^{2\pi i\omega t}$ is at most $1/(\pi|\omega|L)$, independent of the interval start. Each $u_\alpha$ has four spectral components whose squared norms sum to one, so their norm sum is at most two. Consequently each off-diagonal averaged flag entry is bounded by $4/(\pi\Delta Lmn)$, while all diagonals are $1/(mn)$. Each row of the alert projector has absolute sum $4s$ and diagonal $s$. Multiplying the off-diagonal bound by the total off-diagonal absolute sum $3smn$ proves the claim.

The limiting density under Q is $I_{mn}/(mn)$. Under C, each active two-state pair has distinct energies for different values of the active field, since $-a\pm\sqrt{a^2+1/4}$ have opposite signs and are strictly decreasing, likewise for $b$. Its limit is therefore

$$
 q I_m/m\otimes P_n+(1-q)P_m\otimes I_n/n,
$$

where $q$ is the probability of equal hidden signs. These two limiting flag states commute. Comparing their probabilities on the four joint projector outcomes gives exactly the stated rule for $1/n\le q\le1-1/m$, in particular $q=1/2$ in R43's tracial example. Hence this rule is optimal for measurements on the two flags alone in the long-window limit under those priors and hidden preparations. It is minimax over unknown $q$ because its performance is independent of $q$ and the $q=1/2$ optimum is the same. No bound here optimizes over different Hamiltonians.

## Theorem 2. A limit on a single ready bit

Take the R43 commuting device with all four hidden sign pairs represented and positive initial weight on each, for instance its tracial initial state. Add a single initially pure register $|r\rangle$ with no direct hidden access. Allow arbitrary static visible-only and register-only terms. Every visible-register coupling may involve just one data qubit and the register. Suppose the alert is the entire orthogonal complement of $|r\rangle$, and require exactly zero C alert probability at every time. Then the alert also vanishes in Q. This statement applies to a single ready bit. A register with multiple nonalert states lies outside it.

Indeed, each C sign sector must evolve entirely within the ready subspace. For every register vector $w\perp r$, the block $L_w=\langle w| H|r\rangle$ is independent of the hidden hypothesis and has the form $L_1\otimes I+I\otimes L_2$ including scalar terms. It annihilates every occupied data trajectory in C and in particular $|++\rangle$. Differentiating this condition at zero and subtracting the two sectors $\pm Z_1/2$ shows $L_w|-+\rangle =0$. Subtracting the $\pm Z_2/2$ sectors gives $L_w|+-\rangle =0$. In the X basis these three equations kill both off-diagonals in each $L_i$ and force the remaining diagonal sums to vanish at $--$ as well. Hence every $L_w=0$. The ready subspace is invariant in Q too. Two flag qubits and a joint alert suffice by Theorem 1. This is a minimum register qubit count under the single-bit, zero-false-positive and visible-locality conventions, excluding additional dynamical ancillas.

## An alternative with one multi-site trigger

If a term may couple the register to both visible sites at once, use $`H_*=B/2+g(X_1-X_2)`$ and add $|--\rangle\langle --|\otimes A$ with a single uniform register of dimension $m$ and distinct diagonal potentials $\lambda_j$. Under C the trigger is unreachable. Under Q take the chain basis $v_0=|++\rangle\psi$, $v_1=Bv_0$, $v_2=Vv_1$, $v_3=Bv_2$, $V=(X_1-X_2)/2$. R43 gives $v_3=-|--\rangle ST\psi$, orthogonal to $v_0$. The vectors $v_1,v_2$ are orthogonal by the same identity, and all four have unit norm. The four-site path has couplings $(1/2,2g,1/2)$ and last-site potential $\lambda_j$. Consecutive leading characteristic polynomials cannot share a root because all three couplings are nonzero and the recurrence terminates at the constant polynomial one. Two different last-site potentials cannot give a common root since their characteristic polynomials differ by a nonzero multiple of the third leading polynomial. The preceding averaging argument gives limiting Q flag density $I_m/m$ and unchanged C flag. The detection probability from any deviation from the initial register is $1-1/m$ in the limit, with finite-window error at most $4(1-1/m)/(\pi\Delta L)$ for the actual smallest inter-sector gap. The test is optimal for these limiting flag states. This version explicitly pays for a three-site trigger.

## Operational boundary

Every fixed finite Hamiltonian returns arbitrarily close to its initial unitary up to phase at unbounded times. Partition the torus of relative integer-time eigenphases into small boxes and take positive differences of visits to a repeatedly occupied box. This gives arbitrarily large return times. No fixed finite closed apparatus with the same initial visible state can sustain a permanent nonzero gap between its two readout probabilities at all late times. For this pair one may apply the argument to both spectra together. The alert is consequently a record with a uniform-in-start bound on the fraction of times at which it can be missed. The latch can reset. More precisely the time fraction with Q conditional miss probability at least $\eta>0$ is at most $(1-s+12s/(\pi\Delta L))/\eta$ by Markov's inequality. No distribution of external visits, reliable preparation, irreversible readout or unlimited energy precision has been derived. Finite perturbations can accumulate during long waits. In particular a fixed calibration error cannot be assumed harmless as the desired failure probability goes to zero.

The companion script checks the physical matrices with a coherently retained reference and tests the signed-square and finite-window formulas numerically. No hardware trial was performed.
