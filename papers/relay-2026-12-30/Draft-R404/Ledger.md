# A finite test for every hidden memory size

**Daniel John Murray · Bounded Observer R404 · 30 December 2026 · Written theorem for review**

[The optimal lossless curve](Arc.md) · [Testing the intervention](Audit.md) · [Calculations](ledger.py) · [Results](ledger.txt)

## 1. The question

An observer keeps one half of a maximally entangled pair. The other half takes $N$ steps inside a device that can remember its past. On separate launches the observer replaces the travelling half at a chosen boundary with half of a fresh pair, then tests just one step. Can the failures and successes in both experiments all come from **one** finite device? How many hidden dimensions must be searched before an apparent contradiction is real?

For the data below no search over hidden dimensions is necessary. **Two real symmetric matrices of size two and two additional real numbers per step suffice.** They form an exact convex feasibility test. A feasible table has an explicit finite realization, even when the device selectively stops. The conclusion concerns the specified experiments only.

### Records and assumptions

Take $d\ge2$, $m=d^2-1$, and $|\Phi\rangle=d^{-1/2}\sum_j |j\rangle|j\rangle$. A calibrated unitary $U$ on the visible $d$ levels defines agreement after one turn. Start in $\Phi$ with independent hidden memory. A successful step is a completely positive trace-nonincreasing map on visible system and memory. All future influences must go through these degrees of freedom. The retained halves are isolated. Every launch uses the same initial condition. A replacement discards just the travelling part, keeping the hidden marginal and giving no other indication of the test. [Audit](Audit.md) examines this assumption.

Record the following probabilities **per launch**, counting early termination as neither a correct nor an incorrect pair.

* $a_t,b_t$ are the weights of agreement and disagreement with $(U^t\otimes I)\Phi$ at age $t$ on an uninterrupted launch, starting at $(1,0)$. Write $q_t=b_t$.
* $r_t$ is the probability of reaching age $t$, replacing, then succeeding in the next step. Of this weight, $p_t$ disagrees with $(U\otimes I)\Phi$ on the fresh pair. Agreement has weight $r_t-p_t$.

All projections used to define these data end that run. Data at other ages come from independent launches. Missing entries can be left as variables. Linear restrictions on averages or simultaneous error intervals can be imposed directly. Survival among the original pairs need not equal survival among the replacements. A dimension cap on hidden memory, fixed microscopic Hamiltonian, or restrictions on available controls would define a narrower problem.

## 2. Exact criterion

For each $t=0,\ldots,N-1$, use matrices $P,Q$ indexed by $0,1$, variables $z,w$, the column $\mathbf 1=(1,1)^T$ and the current $a=a_t,b=b_t$. Require

$$
 P,Q\succeq0,\quad P+Q\preceq\mathrm{diag}(a,b),\qquad
 0\le z\le b,\quad w\ge0, \tag{1}
$$
$$
 a_{t+1}=\mathbf1^T P\mathbf1,\qquad
 b_{t+1}=\mathbf1^T Q\mathbf1, \tag{2}
$$
$$
 R=\frac{P_{11}+Q_{11}+(m-1)z}{m},\qquad
 r_t=P_{00}+Q_{00}+R,\qquad
 p_t=Q_{00}+R-w, \tag{3}
$$
$$
 \left|m\sqrt w-\sqrt{Q_{11}}\right|\le (m-1)\sqrt z . \tag{4}
$$

All probabilities are nonnegative with $p_t\le r_t$ and $r_t,a_{t+1}+b_{t+1}\le a+b$. These conditions may be imposed explicitly. The lower-right entries carry the weight of the previously wrong component. In particular $w$ is the contribution of that component to fresh-pair agreement. It is an auxiliary variable, since no intermediate projection is made.

**Theorem.** These conditions are necessary and sufficient for the given finite table in this model. A single time-independent finite instrument suffices, allowing a counter in the memory. The test also permits time-dependent steps without changing the feasible region.

The constraints are small second-order cone constraints. For example (4) is equivalent to
$$
 m^2w+Q_{11}-(m-1)^2 z\le 2m\sqrt{wQ_{11}} .
$$
Use an auxiliary $l\ge0$ with $l^2\le w Q_{11}$ in place of the square root on the right. The same cone handles each positive $2\times2$ matrix. In particular the test uses an amount of data linear in the number of times. The result does not assert a finite experimental precision at which every pair of models can be separated.

## 3. Why every device satisfies the test

Move to the frame of the proposed motion on the visible part. Thus the comparison is with $\Phi$. Changing the basis on the isolated half of a fresh pair by the conjugate transformation preserves the test. Purify the history, keeping all previous discarded systems as spectators. A successful step is then a contraction $W$ on the travelling part and enlarged hidden space into the travelling part and a possibly larger space. Denote the travelling part by $A$. Put $`B=\mathrm{Tr}_A W/d`$ using the input-output identification in this frame.

Write the incoming vector as $g+h$ in the orthogonal agreement and disagreement sectors $G=\Phi\Phi^\dagger\otimes I$, $D=I-G$. Thus $g=\Phi x$ in tensor notation, $`\|x\|^2=a`$, $`\|h\|^2=b`$. With the spectator half left implicit, $P$ is the real Gram matrix of $GWg,GWh$ and $Q$ that of $DWg,DWh$. Contraction and orthogonality prove (1) for the matrices, and addition proves (2). Cross terms can be negative.

Complete $\Phi$ to a Bell basis $\Phi_i=(F_i\otimes I)\Phi$, $1\le i\le m$, with traceless unitary matrices obeying $\mathrm{Tr}(F_i^\dagger F_j)/d=\delta_{ij}$. Use cyclic shifts times diagonal $`d`$th root phases. In each diagonal Bell block of $W$ the hidden operator is $B$, by cyclicity on the visible index. Write $h=\sum_i\Phi_i y_i$. On discarding both original halves the hidden state is $xx^\dagger+\sum_i y_i y_i^\dagger$. The first part gives replacement survival $P_{00}+Q_{00}$ and agreement $P_{00}$.

Let $Z$ multiply the $m$ wrong directions by successive $`m`$th roots of unity and be identity on the agreeing direction. For the second part replacement survival and agreement are

```math
 R=\frac1m\sum_{k=0}^{m-1}\|W Z^k h\|^2,\qquad
 w=\sum_i\|B y_i\|^2
   =\left\|\frac1m\sum_{k=0}^{m-1}Z^{-k}D W Z^k h\right\|^2 .
```

Averaging removes cross terms. Each Bell vector has visible marginal $I/d$, and the second average retains only equal input and output labels in $D$. Define $z$ to be the mean squared output norm for $`1\le k<m`$. The $k=0$ term gives $P_{11}+Q_{11}$ in survival and has disagreement norm $\sqrt{Q_{11}}$. Apply the reverse triangle inequality and Cauchy–Schwarz to the other $m-1$ terms to get (4). This also proves (3). The phases only enter the proof.

## 4. Why every feasible table has a device

Use memory labels $0$ and $i=1,\dots,m$ called scalar and vector. Now take any **Hermitian** traceless basis $F_i$ orthonormal for the normalized trace. The $\Phi_i$ are still orthonormal although individual ones need not be maximally entangled. Define
$$
 \Omega \xi=\frac1{\sqrt m}\sum_i F_i \xi\otimes|i\rangle,\qquad K=I-\Omega\Omega^\dagger .
$$
Completeness gives $\sum_i F_i^2=mI$ by adding the identity to the basis and evaluating the sum of adjoint products in normalized matrix units. Thus $\Omega$ is an isometry and $K$ a projector on the vector sector. The canonical incoming vector is

```math
 \sqrt a\,\Phi|0\rangle+\sqrt b\,(\Omega\otimes I)\Phi.
```

Its hidden marginal is $a|0\rangle\langle0|+bI_m/m$ on the two sectors.

Choose real column vectors $u,v$ with Gram matrix $P$ and $s,t'$ with Gram matrix $Q$. Attach their coordinates as multiplicity labels in the scalar and vector outputs. Map the two copies of the visible space by

```math
 \sqrt a\,\xi|0\rangle\longmapsto \xi u+\Omega\xi\,s,\qquad
 \sqrt b\,\Omega\xi\longmapsto \xi v+\Omega\xi\,t'.
```

Zero-weight columns vanish by (1) and may be extended by zero. This defines a contraction by (1). The unperturbed vector at the next boundary has multiplicity labels $u+v$ and $s+t'$ respectively, exactly the masses in (2). Rotate each multiplicity space to standard labels independently to continue the construction.

On the remaining subspace $K$ choose a scaled isometry of strength $\sqrt{z/b}$ with orthogonal range to both displayed output sectors (zero when $b=0$). The unperturbed input never uses it. On replacement its survival contribution is $(m-1)z/m$ since $K$ has rank $d(m-1)$. This gives (3) for survival. The scalar contribution to agreement is $P_{00}$ since $`\mathrm{Tr}\, F_i=0`$.

Write the action of $\sqrt b W$ on $K$ as two orthogonal outputs.

* Send the unchanged $K$ component into the vector outputs with multiplicity vector $l$ of norm at most $\sqrt z$. These copies of $K$ are perpendicular to all copies of $\Omega$.
* Send the rest with amplitude $`\sqrt{z-\|l\|^2}`$ into a separate output by an isometry on $K$ whose individual visible blocks are traceless. A construction follows below.

The normalized visible trace of $\Omega\Omega^\dagger$ on the vector labels is $I_m/m$. The vector to scalar block has trace zero. It follows that

```math
 w=\frac{\|t'+(m-1)l\|^2}{m^2}.
```

Choose $l$ along or opposite $t'$ so the numerator is $m^2 w$. When $t'=0$ any direction works. Exactly (4) ensures this is possible. At $b=0$ all vector contributions vanish.

### The traceless isometry

Regard an operator row $L=(L_i)$ as a tuple of traceless matrices, with inner product given by the sum of normalized traces of adjoint products. Keep the rows satisfying $\sum_i L_i F_i=0$, so $L\Omega=0$. Their orthogonal complement within the traceless tuples has the following orthonormal basis:

```math
 (F_i/\sqrt m)_i,\qquad
 ((F_j F_i-\delta_{ij}I)/\sqrt{m-1})_i,\qquad 1\le j\le m .
```

Indeed these are the traceless parts of $`(X F_i)_i`$ for $X=I,F_j$, normalized using $\sum F_i^2=mI$. They span the range of the adjoint of the constraint map. For an orthonormal basis of **all** traceless tuples the sum of $L_i^\dagger L_j$ is $m\delta_{ij}I$. Subtract the displayed complement. For a basis of the kept rows the sum is therefore
$$
 m\delta_{ij}I-\frac{F_iF_j}{m}
 -\frac{(m-2)F_iF_j+\delta_{ij}I}{m-1}
 =\left(m-\frac1{m-1}\right) K_{ij}.
$$
Stack these rows with a separate output label for each and divide by the square root of the positive prefactor. This supplies the required isometry.

### One apparatus

Use a finite number of memory labels large enough for every output, embedding the next incoming sector by the rotations above. Restore the proposed motion by conjugating between consecutive frames. On a counter state $t$ apply the corresponding contraction and increment the counter cyclically. Distinct counter inputs have orthogonal outputs. Extend unused inputs by zero and complete the success contraction with the failure operator $\sqrt{I-W^\dagger W}$. This is a single instrument with an internal clock for the finite horizon. Where a lossless realization is appropriate, the isometries on the used subspaces can instead be extended to unitaries on equal finite spaces. Arbitrary side branches after the final comparison are outside the table.

This construction spends memory on the schedule. It makes no assertion of minimal memory or of an unlimited supply of preparations. Longer horizons might require a larger device. An entire infinite table need not fit a single finite instrument just because every finite restriction has a realization.

## 5. What can be ruled out

A table infeasible even after incorporating simultaneous error intervals rejects at least one model premise at that confidence level. Ordinary and test shots must sample the same apparatus under the stated intervention conditions. A solver's floating-point status alone is insufficient for rejection. Use a verifiable separating inequality, as in the [lossless analysis](Arc.md) and [charge comparison](Charge.md). Feasibility has an equally important meaning. When a table is feasible, even perfect knowledge of those entries cannot exclude every finite device.

If the replacement survival is unrecorded, minimizing $p_t$ for fixed matrices uses $z=Q_{11}$ and gives $Q_{00}+P_{11}/m$ by completing a square. Recording that survival can strictly strengthen inference. With unit survival throughout, $P+Q=\mathrm{diag}(a,b)$ and $z=b$ follow directly from $r_t=1$ and (1), (3) when $a+b=1$. This is sufficient for the lossless curve.

The roots in (4), the small matrices and the factor $d^2-1$ arise from how one spectator comparison divides the possible results. No background spatial metric enters. The construction starts inside finite quantum mechanics, with a selected subsystem, calibrated reference, known comparison and causal control of replacement. It does not derive those resources. [Ledger.lean](Ledger.lean) verifies supporting scalar statements. The full operator equivalence remains a written proof.
