# How much memory does a clock need to keep giving independent ticks?

**R357 · Exact costs and a finite error bound with arbitrary intervening experiments**

[Clock inference](Ticks.md) · [Earlier dephasing bound](../Inside-R347/Capacity.md) · [Clock records and erasure](../Inside-R353/Clocks.md) · [Calculation](cost.py) · [Report](cost.txt)

A device applies one coherent step $U$ or two steps $U^2$. Nobody reads which. It must behave as though it makes a fresh independent choice on every call, even if someone takes each output away and inserts a different signal. How big must a closed reversible device be if nothing fresh ever enters its hidden memory?

**Exact simulation from a pure launch costs one hidden qubit per call** whenever the two steps are observably different and both have positive probability. It makes no difference how rarely the extra step occurs or how close the two motions are. At fixed nonzero error the answer changes sharply. For the same probability $1/3$ of a second step, one example needs exactly 968 qubits for 1,024 calls at 1% error, while another needs between 579 and 586. The difference is how well one can distinguish the two motions.

There is a separate issue of access. For a particular two-state motion a single fixed unitary with just 41 hidden states reproduces **every uninterrupted endpoint channel** through call 20. A device covering arbitrary interventions exactly needs 1,048,576 hidden states from a pure launch.

## 1. What the device promises

Let $U$ be a fixed finite-dimensional unitary. One call of the target acts on the signal by

```math
\mathcal E(\rho)=pU\rho U^\dagger+qU^2\rho (U^2)^\dagger,
\qquad p=1-q,\qquad 0<q<1.
```

The choices are independent of the user and each other. A coherent control register with orthogonal labels, never read or recombined, gives this channel on one call. Returning that register through an interference port or postselecting it would define another task. The simulation need only reproduce the exposed channel process. It need not contain readable tick labels.

The simulator starts once with a hidden register of dimension $d$, independent of the signal and the user. It then applies **one fixed joint unitary** per call on signal and register. No hidden garbage leaves, no random bit enters, and no register is silently replaced. Include the scheduling memory in $d$. Count an initially pure register first. Section 5 separates the case where initial mixedness is supplied. A *scheduled* variant allows a different prescribed unitary on each call and does not count the external schedule.

The user may supply fresh inputs by swaps, retain every output, interleave arbitrary quantum operations, use feedback and perform a joint final test. That equipment is outside the device. Let $D_m$ be the supremum of the absolute probability difference for one final event over all such strategies through $m$ calls. All outcomes count. Early stops can be padded with unused calls. No test has access to the hidden register. The cost is a dimension, independent of the accuracy or circuit size needed to implement a specified unitary.

## 2. A probe fixes the lower bound

Define

```math
s=\min_{\|\psi\|=1}|\langle\psi|U|\psi\rangle|,\qquad
\lambda=\frac{1-\sqrt{1-4pq(1-s^2)}}2 .
```

The expectation range of a unitary is exactly the convex hull of its eigenvalues. A pure superposition realizes any convex weights. Therefore $s$ is the distance from zero to that hull. An ancillary reference cannot lower it since a mixed input also gives convex weights. The quantity $s$ is the smallest possible overlap magnitude of $U\psi$ and $U^2\psi$.

Use a minimizing input on every call and save the outputs. The single target output has trace one and its two possibly nonzero eigenvalues have product $pq(1-s^2)$ by the two-vector Gram determinant. The joint eigenvalues after $m$ calls are

$$
\lambda^j(1-\lambda)^{m-j}
\quad\text{with multiplicity}\quad \binom mj,\qquad 0\le j\le m .
$$

Denote the minimum number of these entries with total mass at least $1-\epsilon$ by $N_\epsilon$. Use $0\le\epsilon<1$. The largest entries come first at small $j$, with ties allowed.

If the initial hidden state has rank $r$, the simulator output for these pure probes has rank at most $dr$. Indeed the joint evolution preserves rank $r$, then tracing out $d$ dimensions multiplies rank by at most $d$. Testing the simulator's output support gives certainty there. Under the target the same test gives at most the sum of the largest $dr$ eigenvalues. To see this, take the projector's diagonal in the target eigenbasis. The entries lie in $[0,1]$ and sum to its rank. Thus

$$
D_m\le\epsilon\quad\Longrightarrow\quad dr\ge N_\epsilon .
$$

The test can depend on the proposed device. It is an existence argument for an allowed distinguishing test. It does not supply cheap tomography of an unknown machine.

**Exact pure cost.** If $U$ is nonscalar then $\lambda>0$, giving $d\ge2^m$ at zero error for $r=1$. Prepare $m$ qubits each in $`\sqrt p\,|0\rangle+\sqrt q\,|1\rangle`$. Control the step count by the first qubit and cyclically shift the register after each call. No qubit controls twice within the horizon. Orthogonality of the final history labels gives the desired mixture for every user strategy, including feedback. This attains the bound with a fixed unitary. For scalar $U$ or deterministic timing one state suffices.

## 3. Compression even when no probe separates the two ticks perfectly

Let $G(m,k)=\sum_{j=0}^{\min(m,k)}\binom mj$, zero for $k<0$. Choose the smallest $k$ with $`\Pr\{\mathrm{Binomial}(m,\lambda)>k\}\le\epsilon`$. Write $d_\epsilon$ for the minimum pure hidden dimension with one fixed unitary. Then

```math
\boxed{\quad N_\epsilon\le d_\epsilon\le
\min\{2^m,\ G(m+1,k+2)-1\} .\quad}
```

For fixed nonscalar $U$, fixed $`0<q<1`$ and fixed $0<\epsilon<1$, this determines $\log_2 d_\epsilon$ **within a bounded additive number of bits** independent of $m$. The constant need not be uniform as the tick choices approach identical motion.

### Rotate the two amplitudes before storing them

For $s>0$, multiply $U$ by a global phase so the nearest point in the hull is $s$ on the positive real axis. Every unit vector then satisfies $\Re\langle\psi|U|\psi\rangle\ge s$. Otherwise moving from the nearest point toward that expectation would decrease the distance to zero. The phase choice leaves both conjugation channels unchanged.

For a minimizing probe the two Kraus vectors $`\sqrt p\,U\psi,\sqrt q\,U^2\psi`$ have real Gram matrix

```math
\begin{pmatrix}
p & \sqrt{pq}\,s\\
\sqrt{pq}\,s&q
\end{pmatrix}.
```

Choose a real unit eigenvector $(a,-b)$ of its smaller eigenvalue with $a,b\ge0$. Rotate the two operators by the same real orthogonal transformation, writing

```math
K_1=a\sqrt p\,U-b\sqrt q\,U^2,\qquad
K_0=b\sqrt p\,U+a\sqrt q\,U^2.
```

This preserves the channel exactly. For every input,

$$
K_1^\dagger K_1\ \le\ \lambda I,
$$

because the negative cross term uses the real part of the expectation just bounded. For $s=0$ simply label the less likely original branch 1. In that case $\lambda=\min(p,q)$. In all cases the bound holds also on entangled inputs by tensoring with the identity. A label 1 in the rotated representation need not correspond to a second physical tick.

### Stop branching after the first excess

Use orthogonal labels for prefixes. While a prefix has at most $k$ ones, evolve from it by the isometry

$$
|\psi,x\rangle\longmapsto
K_0|\psi\rangle\otimes|x0\rangle+
K_1|\psi\rangle\otimes|x1\rangle .
$$

Keep the first prefix that exceeds $k$ as a separate label. Thereafter carry it forward deterministically with a padding symbol and pass the signal unchanged. All stopping histories remain distinct. Each layer of depth $t$ has $G(t,k)$ live prefixes and $\binom{t}{k+1}$ stopped prefixes. The latter are specified by the positions of the first $k+1$ ones through the stopping time. Give every layer, including the start and finish, its own subspace. The total dimension is

$$
\sum_{t=0}^m G(t,k+1)=G(m+1,k+2)-1 .
$$

The equality follows by summing Pascal's identity. Distinct parents have orthogonal child spaces, and each map out of a parent preserves inner products. Together the maps out of layers $0,\ldots,m-1$ give a single isometry on a subspace. Complete orthonormal bases to extend it to **one unitary**. This includes the counter. It makes no promise beyond call $m$.

For any strategy the target and simulator have the same positive contribution from histories with at most $k$ ones. On any normalized previous history, the next conditional probability of 1 is at most $\lambda$. This follows directly from the operator inequality even after an arbitrary user intervention. Couple each successive choice to a fresh uniform number for the purpose of bounding its probability, using thresholds given by that conditional probability and by $\lambda$. The actual count is dominated by a binomial count. The uniform numbers are a proof device only. Thus the common contribution has trace at least $1-\epsilon$ and the remaining positive contributions of each process have trace at most $\epsilon$. This proves the operational bound, including for coherent feedback.

### What this costs in bits

Chebyshev's inequality gives $k=m\lambda+O(\sqrt m)$ at fixed error strictly between zero and one. Also $`G(m,k-1)<N_\epsilon\le G(m,k)`$. For large $m$, moving the cutoff up three places multiplies the count by at most a constant since successive binomial coefficients have ratio $(m-j)/(j+1)$ near $j=k$. Increasing $m$ by one adds at most another factor two by Pascal's identity. Hence

$$
\log_2 d_\epsilon=\log_2 N_\epsilon+O(1)
=m H_2(\lambda)+O(\sqrt m),
$$

where $H_2(x)=-x\log_2 x-(1-x)\log_2(1-x)$. For the last estimate, the coefficient at $j$ lies between $2^{mH_2(j/m)}/(m+1)$ and $2^{mH_2(j/m)}$, by taking the modal term of a binomial distribution with probability $j/m$. Bound each sum by its largest term times the number of terms. For $\lambda=1/2$ the spectrum is uniform and $N_\epsilon=\lceil(1-\epsilon)2^m\rceil$ directly.

## 4. Cases where a shorter exact answer is possible

If $s=0$, the original two unitaries are perfectly distinguishable on one probe. If $U$ has exactly two eigenvalues $u,v$, their two spectral subspaces give another simplification even when $s>0$. Remove the common final $U$ from each alternative. Then the off-diagonal block between the two subspaces is multiplied by $\gamma=p+q u\bar v$, and the diagonal blocks stay fixed. Here $s=|u+v|/2$ and $|\gamma|=1-2\lambda$. Supply the phase of $\gamma$ by a fixed diagonal unitary on the two subspaces, using any phase when $\gamma=0$. The remaining channel is the mixture of identity and the relative sign flip with probabilities $1-\lambda,\lambda$.

In either case the channel has a random-unitary realization whose program probabilities are the eigenvalues in Section 2. With a supplied schedule the minimum pure dimension is **exactly $N_\epsilon$**. Keep the $N_\epsilon$ most probable histories, renormalize their weights, prepare their square roots coherently, and let the history label control the indicated unitary at each call. Conditioning the original distribution on this set changes its total variation distance by the discarded mass. Every experiment maps the hidden history to an event probability in $[0,1]$, so its change is at most that mass.

For one fixed unitary retain complete cyclic orbits of the histories. All earlier weight classes are already rotation invariant. In the final tied class add orbits until the threshold is reached. At most $m-1$ extra labels are needed because each orbit has at most $m$ rotations. The same controlled operation and cyclic permutation now suffice at every call. This gives $N_\epsilon\le d_\epsilon\le\min(2^m,N_\epsilon+m-1)$ for these cases. No exact finite optimum is asserted for arbitrary spectra at nonzero error.

## 5. Initial entropy and reset are different resources

A mixed register whose purification is supplied and left outside the device changes the accounting. The bound $dr\ge N_\epsilon$ implies $d\ge\sqrt{N_\epsilon}$. Counting the purifying space as part of the unitary evolution from a pure launch restores the previous bound. If a mixed resource is admitted separately, the exact cost need not satisfy the pure formula.

**A construction at zero error.** With a supplied schedule, split the history into two blocks. Let $R=2^{\lfloor m/2\rfloor}$ and $S=2^{\lceil m/2\rceil}$ be the numbers of words. Start with a mixture over $R$ labels $x$ with the first block's probabilities. Apply those controlled unitaries. To make an independent second block with probabilities $p_y$, partition $[0,1)$ both into $R$ equal intervals indexed by $z$ and into $S$ intervals of lengths $p_y$. Let $\ell_{zy}$ be the lengths of the nonempty intersections. There are at most $R+S-1$ of them. Inside a register of this dimension perform the map

```math
|x\rangle\longmapsto
\sum_{z,y}\sqrt{\ell_{zy}}\,e^{2\pi i z x/R}|z,y\rangle .
```

The columns are orthonormal by the Fourier sum over $z$, since each equal interval has total length $1/R$. Extend to a unitary. For each classical $x$ the new label $y$ has law $p_y$. Use it to control the second block. Tracing out the final labels gives exactly independent block histories, including with feedback. The initial label was a mixture, so no interference between different $x$ is introduced. A cyclic counter with $m$ positions converts the scheduled sequence into one fixed unitary with dimension at most $m(R+S-1)$. Thus the mixed exact cost in bits lies between $m/2$ and $m/2+O(\log m)$ even with a counter. This uses an unobserved source of initial entropy.

**A finite obstruction.** For two calls with $`0<q<1/2`$ and at least three distinct eigenvalues of $U$, the smallest mixed register has dimension **three**, even if the two unitaries may differ. Here the naive rank bound would give only two.

Suppose $d=2$. The bound requires initial rank two. On the first call every matrix element of the joint unitary between register basis states lies in the span of $U,U^2$. Indeed use half a maximally entangled input and diagonalize the register preparation. The output is a positive sum of outer products of the vectorized matrix elements with strictly positive preparation weights. Each vector must belong to the two-dimensional target support. Removing the deterministic signal step $U$, the joint unitary therefore has form $I\otimes B_0+U\otimes B_1$. The matrices $I,U,U^\dagger$ are linearly independent since a quadratic polynomial vanishing at three distinct eigenvalues must be zero. Unitarity on both sides now gives

$$
B_0^\dagger B_1=B_0B_1^\dagger=0,\qquad
\sum_j B_j^\dagger B_j=\sum_j B_j B_j^\dagger=I .
$$

Both terms must be present. Consequently each maps one input line isometrically onto one output line, with orthogonal lines in both bases. The second call has the same form, since a maximally mixed first input leaves a full-rank register after discarding the first output. In a separate test keep the first entangled output. For each of the two linearly independent target vectors, a projection can annihilate the other and retain this one with positive probability. This prepares the corresponding register output line on that event. Independence requires the second call to give probability $q$ for its second unitary on **either** line. The two conditional probabilities are the squared overlaps with the second call's rank-one input projector and sum to one. This contradicts $2q<1$. The argument compares joint event probabilities, with no free postselection.

Three states suffice even with a fixed joint unitary. Start in the mixture $p|0\rangle\langle0|+q|1\rangle\langle1|$. Apply $U^2$ on label 1 and $U$ otherwise. Then rotate the register by a unitary whose row 1 is $(\sqrt q,\sqrt q,\sqrt{1-2q})$. Either initial label now has probability $q$ on line 1. Repeat the same controlled step and rotation. Tracing out the register yields exactly the two-call process.

**Reset.** If the register must end in its original state independent of all retained outputs, exact simulation is impossible for nonscalar $U$ and a nontrivial choice. Under the probes from Section 2 the joint initial rank is $r$ and the demanded final product has rank $`r\,2^m`$. Restoring only the register marginal does not imply independence. Erasing information into another body makes that body part of the required accounting.

## 6. How a restricted test can miss the cost

Suppose the only query is an uninterrupted wait ending at some chosen $t\le m$. Earlier outputs cannot be taken away or disturbed. The target channel is a mixture of powers $U^{t+j}$ with weights $\binom tj p^{t-j}q^j$. It admits an isometry $V_t$ into the signal and $t+1$ orthogonal labels. The label count can be reduced to the number of distinct eigenvalues of $U$ when smaller, since all powers lie in the span of its spectral projections. Rotating the list of Kraus operators onto a basis of its coefficient space makes the other rows zero.

Use disjoint hidden spaces for different $t$, starting with one blank label at $t=0$. Map $V_t\psi$ to $V_{t+1}\psi$ for all $\psi$ and all $`t<m`$. This preserves inner products on the direct sum of the indicated ranges, so it extends to one fixed unitary. A two-eigenvalue motion costs at most $1+2m$ labels for these queries. The construction makes no promise about the orthogonal directions a user could reach by interventions.

**Even every sign instruction at one port can miss correlations.** Take $U$ to swap two labelled sites, $q=1/3$, and launch at site zero. Two ticks give the identity. A sign at either site changes only a phase on each classical path. For every instruction of length $t$, the ideal return is therefore

$$
f_t=\frac{1+(-1/3)^t}{2},
$$

by averaging the parity of the swaps. This launch moves, so [the calibration result](Ticks.md) applies to the independent model. The example concerns timing inference. The eigenvalues are antipodal, outside the strict width restriction for recovering a continuous Hamiltonian.

For a competing device, partition $[0,1)$ at the thresholds $f_1,\ldots,f_m$ and use at most $m+1$ interval labels. For a point $u$ inside one interval prescribe site zero at $t$ exactly when $`u<f_t`$, starting at zero. Each prescribed trajectory is realized by a definite swap or identity at every step. Prepare interval labels with amplitudes equal to the square roots of the interval lengths. Retain the labels and use a cyclic counter of $m$ positions to drive the controlled operations. This is one fixed reversible update with at most $m(m+1)$ hidden states. Sign phases on distinct labels never interfere at the port. Every permitted return probability agrees through $m$, although the history distribution has at most $m+1$ words instead of $2^m$. Already at $m=20$ this requires only 420 states. The comparison assumes a fresh launch for each instruction, with no intermediate readings. It illustrates the difference between inferring $q$ within the stipulated model and verifying independent timing against other mechanisms.

Even this port can rule out a fixed finite register for an **unbounded** wait. Turn the signs off. A fixed unitary on the signal and $d$ hidden states gives a sum of at most $2d(2d-1)+1$ distinct phase powers, including the constant, by spectral expansion. Subtract the constant offset and compare with $(-1/3)^t$. Distinct exponential sequences are linearly independent on as many consecutive integers starting at zero as there are bases, by the Vandermonde determinant. Matching from zero through $m$ therefore requires $2d(2d-1)\ge m$. This lower bound concerns exact agreement. In a different model where the launch site is an eigenvector of $U$, even a constant return of one can conceal all the timing noise.

## 7. Numbers and limitations

At $q=1/3$ choose eigenvalues $(\sqrt5+2i)/3,(\sqrt5-2i)/3,1$. Their nearest convex combination has $s^2=5/9$, so $\lambda=1/9$. At 1% allowed error and 1,024 calls, [exact integer counts](cost.txt) give **579 to 586 qubits** for a pure fixed device. With $s=0$ the lower bound and cyclic retention in Section 4 both give **968 qubits** after rounding up. The general tree bound in the table is looser. Both exact costs are 1,024. The numbers count dimensions of designed devices, with no allowance for implementing high-precision gates.

Run `python -B cost.py` with NumPy. The count table uses exact integers. The smaller checks complete an actual prefix isometry to one unitary, compare it against independent channels under coherent controls with a reference, test both mixed constructions and reproduce the one-port and undisturbed endpoint examples. Those matrix tests are numerical. The all-strategy bounds are the proofs above.

[Earlier work in this project](../Inside-R347/Capacity.md) gives a sharp curve for a particular fair dephasing model and mixed preparations. [Catalytic quantum randomness](https://arxiv.org/abs/1804.03027) studies reusable quantum randomness and correlations. [Lancien and Winter](https://arxiv.org/abs/1711.00697) study channel approximation with fewer Kraus operators under other approximation criteria. Here the required accuracy concerns the whole sequence under interventions. Nothing in this calculation selects a physical source of independent ticks or shows that a particular one-port observer can implement the distinguishing strategy.
