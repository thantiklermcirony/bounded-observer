[Reading edition](../README.md) · [R306 overview](../R306.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R306/Dynamics.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R306/index.html)

# What makes a schedule independent inside a finite world?

Daniel John Murray · Bounded Observer · R306 · 27 December 2026 UTC · [Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R306/dynamics.py) · [Replay](../../../papers/relay-2026-12-28/Inside-R306/dynamics.txt)

A source and a reader live in one pure state. The reader's schedule says which packet it will count. Its histogram can be perfectly fair under **every** action by the source, yet a source record can predict the schedule with certainty on some trials. Which physical restrictions rule this out?

The answer depends on the part of the world reachable before the input is committed. Every schedule effect must be scalar **when compressed to that part**. With a fixed finite Hamiltonian and sufficiently rich intervention times, the reachable part can be much larger than the source at a single instant. This yields an obstruction even for a clock that started in a product state.

## 1 · One opportunity to act

Let $\psi$ be a unit vector of the finite complex Hilbert space $\mathcal H$, including any purification. The schedule has a finite set of labels $t$, with effects $M_t\ge0$ summing to $I$. These are evaluated at the same reference time as $\psi$ by pulling back the fixed subsequent dynamics. Write $p_t=\langle\psi,M_t\psi\rangle$.

The source controls a specified unital matrix algebra $\mathcal A$ closed under adjoints. Allow all finite lists of Kraus operators in it satisfying $\sum_i X_i^\dagger X_i=I$, with a separate record for each if desired. Thus every contraction $X\in\mathcal A$ can be one outcome of a source operation. Its other outcome can use $(I-X^\dagger X)^{1/2}$. An outcome with several Kraus operators in the algebra gives a mixture of the corresponding branches. Include any accessible side information in the specification of the algebra. Restricting the hardware to fewer operations can change the answer.

Write $C=\mathcal A\psi$ and let $P$ project onto $C$. This is a linear space reduced by $\mathcal A$, so $P$ commutes with $\mathcal A$. For an event $B$ of schedule labels, sum the effects and probabilities over $B$ to obtain $M_B,p_B$.

**All records.** The schedule has law $p$ conditional on every source outcome of positive probability if and only if

$$
 P M_t P=p_t P\qquad\text{for every }t.
$$

In fact the largest conditional departure in total variation is exactly

```math
 \max_B\|P(M_B-p_B I)P\|.
```

The conditional event probability on an outcome $X$ is $`\langle X\psi,M_B X\psi\rangle/\|X\psi\|^2`$. Every direction in $C$ occurs by rescaling a source operator to a contraction. Maximizing the absolute centered expectation over unit vectors gives the operator norm above. Zero departure is equivalent to the scalar identity. Equivalently, complex polarization recovers every matrix element from diagonal expectations.

**Records ignored.** Require only the unconditional law to stay fixed under every trace-preserving source operation. This holds if and only if each $P M_t P$ commutes on $C$ with the restriction of $\mathcal A$.

For necessity put $q(X)=\langle X\psi,M_t X\psi\rangle$. Given $\sum_i X_i^\dagger X_i=R\le I$, append $(I-R)^{1/2}$ to complete the operation. The sum $\sum_i q(X_i)$ therefore depends only on $R$. It equals $q(R^{1/2})$. This functional on positive operators is additive and homogeneous by combining lists and rescaling. Extend it linearly to $\ell$ on the algebra. Polarizing gives

$$
 \langle X\psi,M_t Y\psi\rangle=\ell(X^\dagger Y).
$$

Replacing $Y$ by $AY$ has the same effect as replacing $X$ by $A^\dagger X$. This gives the commutation. Conversely, commutation on $C$ allows $\sum_i X_i^\dagger X_i=I$ to be used directly in the expectation. A Bell pair with one half measured on each side illustrates how much weaker this is.

Even the all-record condition for one schedule basis can coexist with correlations in another. For example take $(|0\rangle_T|\Phi^+\rangle_{SE}+|1\rangle_T|\Phi^-\rangle_{SE})/\sqrt2$ with $|\Phi^\pm\rangle=(|00\rangle\pm|11\rangle)/\sqrt2$ and allow the source only $S$. Either computational outcome on $T$ leaves $S$ maximally mixed, so every source filter keeps those probabilities equal. In the $X$ basis on $T$, the sign instead agrees perfectly with $Z_S$.

These tests concern a specified measurement on a prepared state. The scalar compression has the same form as the error detection condition for a code. For the broader recovery and observable-algebra questions see [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034) and [Bény, Kempf and Kribs](https://arxiv.org/abs/0705.1574). Neither a recovery operation nor a tensor factor for the clock is assumed here.

## 2 · An interval of access

Let $H$ be a fixed finite Hamiltonian, in units $\hbar=1$. In the interaction picture put

```math
 \mathcal A(s)=e^{isH}\mathcal A e^{-isH},\qquad
 \mathcal D=C^*\bigl(\mathcal A(s)\ \text{for all real }s\bigr).
```

The second expression denotes the unital algebra generated by all these matrices and their adjoints. The free flight is the same between interventions. The schedule effects include the undisturbed flight to readout. Assume the source may place any finite number of instantaneous filters at strictly increasing times in a nonempty open interval before commitment. In this picture a recorded branch is a product $X_n\cdots X_1\psi$ with $X_j\in\mathcal A(s_j)$. Earlier records may choose later actions. All schedule alternatives have a common readout description after the interval.

**Interval theorem.** The two tests of §1 remain exact with $C=\mathcal D\psi$ and the corresponding $P$. The test with records ignored allows feedback based on earlier records, with all trials retained.

Here is a construction that respects time order.

1. In every open subinterval the translates generate the same $\mathcal D$. Indeed, any linear functional vanishing on all the translates there vanishes on them for all real times. For each fixed $A\in\mathcal A$ its evaluation on $e^{isH}Ae^{-isH}$ is a finite sum of exponentials. Vanishing on an interval forces every distinct frequency coefficient to vanish, by taking successive derivatives at an interior point and inverting a Vandermonde matrix. Hence even the linear spans agree.
2. Put $d=\dim C$. There exists one list of at most $d-1$ increasing times for which the **span** of all branch vectors is $C$. Start with $V=\mathbb C\psi$. If $V$ is proper in $C$, some later $\mathcal A(s)$ must enlarge it to $`\mathrm{span}\,\mathcal A(s)V`$. Otherwise $V$ would be invariant under $\mathcal D$ by step 1. Each enlargement preserves the old space because the identity is available. Choose each time leaving an open interval for the next step.
3. For this list, write $N=M_t-p_tI$. Conditional independence makes $\langle w,Nw\rangle=0$ for every branch vector, including zero. Hold the other slots fixed and polarize in the filter at one slot, then repeat in each remaining slot. Homogeneity allows any matrix in the relevant algebra to be scaled to a contraction. The result is $\langle v,Nw\rangle=0$ between **any two** branch vectors on the list. Thus $PNP=0$. This argument uses superpositions of operators within a single slot as allowed filters. It never requires a physical superposition of time orders. The converse follows because all branches lie in $C$.
4. For unconditional invariance, take the same list and leave one later open subinterval. Compare doing nothing with applying $U\in\mathcal A(s)$ unitary on just one specified preceding branch. Complete the other branches identically. Subtracting the equal unconditional probabilities gives zero expectation of $U^\dagger M_t U-M_t$ on that branch. Polarizing the preceding slots again gives zero compression. Since $U$ preserves $C$, the compression of $M_t$ commutes with every such $U$. Unitaries span each finite matrix algebra, as seen by exponentiating self-adjoint elements and differentiating at zero. Step 1 gives commutation with $\mathcal D$ on $C$. Conversely, complete adaptive trees have branch products $W_i\in\mathcal D$ with $\sum_i W_i^\dagger W_i=I$, so the argument of §1 applies.

The exact norm formula in §1 is an upper bound for conditional departures in the interval model. The span argument need not turn an arbitrary vector in it into a single branch.

**A clock the source could later read.** Suppose a nontrivial sharp schedule is itself in $\mathcal D$, for example a later reading in the same $\mathcal A$ under the unchanged free evolution. Because $P$ commutes with $\mathcal D$, the compressed effects are projections on $C$. A scalar projection has value zero or one. Hence such a schedule cannot be exactly independent of every earlier source record under the interval assumptions.

**A sufficient spectral test.** Suppose $H$ is nondegenerate, its nonzero ordered energy gaps are distinct, and some $A\in\mathcal A$ has every off-diagonal entry nonzero in the energy basis. Frequency separation in step 1 then gives all off-diagonal matrix units. Products give the diagonal ones. Thus $\mathcal D$ is the full matrix algebra and $C=\mathcal H$. No nontrivial sharp schedule anywhere satisfies all-record independence. Accidental degeneracy or a selection rule can invalidate this sufficient test. Spectroscopy of energies alone does not supply the matrix elements.

The use of an open time interval has a conceptual parallel in the [timelike tube theorem of quantum field theory](https://arxiv.org/abs/2303.16380). The finite matrix proof here uses a specified Hamiltonian and control algebra. It derives no spacetime geometry or propagation speed.

## 3 · Finite control and precision

For a fixed available list of times, the all-record proof works with the span of products on **that list**, even if it falls short of $C$. A finite choice of filters suffices. Choose contraction bases in each slot and include $(X+zY)/2$ for every pair of basis elements and $`z\in\{1,-1,i,-i\}`$. This realizes the polarization tests. If available times are a finite menu, identities allow every branch to be padded onto the ordered menu. This statement presumes all the required slots can be used together.

One can also specify a fine grid given a bound on the spectral width $W>0$ and the number $L$ of distinct gaps, counting zero. Choose spacing $\Delta>0$ with $W\Delta<\pi$. At $L$ consecutive samples the numbers $e^{i\Delta\omega}$ for distinct gaps $\omega$ are distinct, so Vandermonde inversion recovers their coefficient matrices. Take $d-1$ such blocks in order, reducing $\Delta$ further to fit inside the interval if necessary. In each block, the span can grow whenever still proper, since a single filter can be used at any of those times with identities elsewhere. This supplies a common grid for the all-record test. Upper bounds on $L,d$ also suffice. The argument assumes timing resolution and control of the allowed operations. It gives no guarantee that closely spaced frequencies can be resolved with a given measurement error.

Here is one explicit conditioning bound. Choose $m$ product branches $w_j$ of contractions on a common list of $n$ slots, spanning $C$. Let $\lambda>0$ be the smallest eigenvalue on $C$ of $\sum_j |w_j\rangle\langle w_j|$. Suppose that for all the polarization tests formed from pairs of these branches the conditional schedule differs from $p$ by at most $\delta$ in total variation. Then

```math
 \max_B\|P(M_B-p_BI)P\|\ \le\ \frac{m\,2^n}{\lambda}\,\delta.
```

For $N=M_B-p_B I$, each cross term $\langle w_j,N w_k\rangle$ is a sum with unit-modulus coefficients of the $4^n$ diagonal terms for the paired filters $(X+zY)/2$. This follows by summing with weight $\bar z$ in each slot. The sum of squared branch norms is at most $2^n$, since $\sum_z ((X+zY)/2)^\dagger((X+zY)/2)=X^\dagger X+Y^\dagger Y\le 2I$. Hence each entry costs at most $2^n\delta$. The matrix of entries has norm at most $m$ times that bound. Undoing the spanning matrix on both sides costs $1/\lambda$ by its smallest nonzero singular value. If only outcomes of probability at least $\eta$ have the stated error bound, add $4^n\eta$ to $2^n\delta$ before multiplying by $m/\lambda$, using the trivial bound for omitted diagonal terms.

Small $\lambda$, rare branches and a large number of settings can all defeat an experimental inference. These are deterministic implications given the probability bounds. They do not assign statistical confidence to observed frequencies.

## 4 · How much inaccessible space is needed?

Let the schedule be a projective measurement, with $m$ positive probabilities. A necessary condition is $`\mathrm{rank}\, M_t\ge d`$ for every positive outcome, because $`M_t|_C/\sqrt{p_t}`$ is an isometry. If the orientation of the projections is free, these rank bounds suffice. In mutually orthogonal ranges of the required sizes choose isometries $V_t$ from $C$. Their weighted sum $\sum_t\sqrt{p_t} V_t$ is an isometry. Extend it to a unitary on $\mathcal H$ and pull the range projections back by that unitary. The scalar compression follows. Zero-probability ranges need no embedding. This concerns the orientation of a sharp measurement, with no constraint on its implementation.

Suppose instead the projectors must commute with the access algebra $\mathcal D$. In its finite matrix decomposition each block has the form $\mathbb C^a\otimes\mathbb C^b$ with $\mathcal D$ acting there by $M_a(\mathbb C)\otimes I_b$. To see the decomposition, split first by minimal central projections. Within each simple summand choose a maximal orthogonal family of minimal projections. Their diagonal corners are scalar by spectral decomposition, and any nonzero connecting corner contains a partial isometry identifying two such projections by polar decomposition. Connectivity is forced by the trivial center. Composing identifications through one fixed projection gives matrix units with the common multiplicity $b$.

In each block where $\psi$ is nonzero, let $r$ be its Schmidt rank and $R\subseteq\mathbb C^b$ its right Schmidt support. The accessible span in that block is $\mathbb C^a\otimes R$ by application of matrix units to the Schmidt expansion. Commuting projectors act as $I_a\otimes Q_t$. Applying the isometry argument just to $R$ proves the exact criterion for existence

$$
 \boxed{\ b\ge mr\quad\text{in every occupied block.}\ }
$$

For sufficiency use the same probabilities in every block and distribute unused dimensions arbitrarily. For example two independent sharp alternatives in a block with $r=2$ require at least four hidden dimensions. Hidden dimension alone is insufficient if all of it is already in the Schmidt support.

There is also a dynamical restriction. The full time evolution preserves $\mathcal D$ by construction and fixes each of its minimal central projections by continuity. Within a block expand $H$ in a self-adjoint basis of the second factor consisting of identity and traceless elements. Since $[H,A\otimes I]$ belongs to the algebra for every $A$, each coefficient of a traceless basis element must commute with all $A$, so is scalar. Hence

$$
 H=H_a\otimes I+I\otimes H_b
$$

within that block. The hidden factor cannot subsequently drive the same accessible algebra by an interaction under this unchanged Hamiltonian. A distinct later coupling, a restricted intervention menu or a different readout algebra changes the problem. Pre-existing correlations can still be observed.

## 5 · Fair at every coupling, perfectly predictable on a rare outcome

Take a source qubit $S$ and a timing qubit $T$ initially in $|00\rangle$. The source controls $M_2(\mathbb C)\otimes I$. Let $H=g X_S X_T$ with $X$ the Pauli flip, and read the sign of $X_T$. The sign is conserved by $H$ and commutes with every source filter. Consequently the two probabilities are exactly $1/2$ with source records ignored, even under feedback.

At $g=0$ the probabilities are also fair on every nonzero source branch. At $g\ne0$ the translated source algebra generates $`M_2(\mathbb C)\otimes\mathrm{span}\{I,X_T\}`$. Indeed the commutator with $Z_S$ supplies a nonzero multiple of $Y_S X_T$, and multiplication by source matrices supplies the rest. Its orbit of $|00\rangle$ spans all four dimensions. The sign fails the scalar test.

For a direct witness allow free flight to angle $\theta=gs$ with $0<\theta\le\pi/4$. Write $c=\cos\theta$ and $h=\sin\theta$. The state is

```math
 c|00\rangle-i h|11\rangle
 =\frac{1}{\sqrt 2}\sum_{\sigma=\pm1}
 (c|0\rangle-i\sigma h|1\rangle)_S|\sigma\rangle_{T,X}.
```

Projecting $S$ onto $h|0\rangle-i c|1\rangle$ predicts the plus sign with certainty whenever this outcome occurs. Its probability is $2h^2c^2$. This is the largest probability of any single outcome predicting plus perfectly at that time. Its effect must annihilate the conditional minus vector, so is bounded by the projector onto its one-dimensional orthogonal complement.

Now score **all** trials with just this one opportunity to measure the source. Write $\rho_\pm$ for the two conditional pure source density matrices. For an effect $F$ reporting plus the mean guessing probability is

```math
 \tfrac12+\tfrac12\mathrm{Tr}\,F(\rho_+-\rho_-).
```

The difference has eigenvalues $\pm2ch$. Taking its positive spectral projection is optimal, giving $(1+\sin 2\theta)/2$. Thus for arbitrarily weak positive coupling the worst conditional departure is already $1/2$, while the average advantage for this one read tends to zero. For example at $\theta=0.001$ the perfect plus prediction occurs about twice per million trials and all-trial guessing succeeds about 50.1% of the time. The two estimates concern different uses of a source record.

## 6 · The additional condition for a packet experiment

If a classical source record $j$ with probability $w_j$ gives conditional schedule $q_j$, replacing the joint law by the product with $p$ changes the score of any fixed table $0\le g(j,t)\le1$ by at most

```math
 \sum_j w_j\,\mathrm{TV}(q_j,p).
```

For each $j$ sum the positive differences of the probabilities, and repeat for the opposite sign. This comparison holds with unchanged conditional scoring rules. A timing record that is very revealing on a small fraction of trials may have little effect on an aggregate game. No particular switching threshold follows from the scalar test.

Conversely, even exact independence of the schedule probabilities need not leave the body in the same state. A fair coin that rotates the input on one result and leaves it alone on the other passes the scalar test. At a specified cut **before** the intended packet operation, let $\mathcal I_t$ be the unnormalized map to the body with schedule label $t$. A common preparation channel $\Phi$ on the reachable code requires

$$
 P\mathcal I_t^\dagger(O)P=p_t P\Phi^\dagger(O)P
 \quad\text{for every body observable }O.
$$

This identity is necessary and sufficient for the conditional maps to agree there, including with a reference. Matrix elements follow by polarization, and tensoring an equality of linear maps with the identity preserves it. Setting $O=I$ tests only the probabilities. A coherent schedule also requires a check that its alternatives function as classical records at the scoring stage if a classical mixture is used.

The finite world alone fixes neither the allowed interventions nor the comparison channel. The theorem specifies what to test once those physical choices are made. The proof leaves the clock, ancilla and work costs of the counterfactual filters unspecified. Establishing which filters a particular autonomous observer can actually implement remains a separate physical question.
